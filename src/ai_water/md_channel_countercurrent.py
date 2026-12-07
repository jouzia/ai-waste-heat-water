"""Counter-current extension for the reduced-order DCMD channel model.

This solver keeps the same cell physics as md_channel but resolves the
counter-current boundary-value problem by alternating feed-forward and
permeate-backward energy sweeps. It is intentionally separate so the
existing co-current implementation remains backward compatible.
"""

from math import isfinite

from .channel_enthalpy import advance_wyon_stream_enthalpy
from .channel_transport import (
    concentration_polarization_coefficient,
    interface_salinity_g_kg,
    vapor_pressure_polarization_factor,
)
from .md import seawater_water_activity, vapor_pressure_driving_force_bar
from .md_channel import ChannelCellResult, ChannelConfig, ChannelResult, _cell_interfaces


def simulate_countercurrent_dcmd_channel(*, config: ChannelConfig, feed_in_temperature_c: float, permeate_in_temperature_c: float, max_iterations: int = 500, tolerance_c: float = 1e-7) -> ChannelResult:
    """Solve a counter-current DCMD module with fixed inlet temperatures.

    feed_in_temperature_c is the feed inlet at x=0. permeate_in_temperature_c
    is the permeate inlet at x=L. The coupled bulk-temperature boundary
    condition is solved iteratively; no parameter fitting is performed.
    """
    numeric_inputs = (
        config.membrane_area_m2, config.membrane_permeance_kg_m2_h_bar,
        config.latent_heat_kwh_th_per_kg, config.membrane_thermal_conductivity_w_m_k,
        config.membrane_thickness_m, config.feed_heat_transfer_coefficient_w_m2_k,
        config.permeate_heat_transfer_coefficient_w_m2_k, config.feed_mass_flow_kg_h,
        config.permeate_mass_flow_kg_h, config.feed_cp_kj_kg_k,
        config.permeate_cp_kj_kg_k, config.feed_salinity_g_kg, config.duration_h,
        config.cells, config.water_activity_override, config.salt_mass_transfer_coefficient_m_s,
        config.solvent_density_kg_m3, max_iterations, tolerance_c,
    )
    if not all(value is None or isfinite(value) for value in numeric_inputs):
        raise ValueError("counter-current channel inputs must be finite")
    if not isfinite(feed_in_temperature_c) or not isfinite(permeate_in_temperature_c):
        raise ValueError("channel inlet temperatures must be finite")
    if isinstance(config.cells, bool) or not isinstance(config.cells, int):
        raise TypeError("cells must be a positive integer")
    if isinstance(max_iterations, bool) or not isinstance(max_iterations, int):
        raise TypeError("iteration limit must be a positive integer")
    if config.membrane_area_m2 <= 0 or config.cells <= 0:
        raise ValueError("membrane area and cells must be positive")
    if config.duration_h <= 0:
        raise ValueError("duration_h must be positive")
    if config.membrane_permeance_kg_m2_h_bar <= 0:
        raise ValueError("membrane permeance must be positive")
    if config.latent_heat_kwh_th_per_kg <= 0:
        raise ValueError("latent heat must be positive")
    if config.membrane_thermal_conductivity_w_m_k < 0 or config.membrane_thickness_m <= 0:
        raise ValueError("membrane conductivity must be non-negative and thickness positive")
    if config.feed_heat_transfer_coefficient_w_m2_k <= 0 or config.permeate_heat_transfer_coefficient_w_m2_k <= 0:
        raise ValueError("heat-transfer coefficients must be positive")
    if config.feed_mass_flow_kg_h <= 0 or config.permeate_mass_flow_kg_h <= 0:
        raise ValueError("channel mass-flow rates must be positive")
    if max_iterations <= 0 or tolerance_c <= 0:
        raise ValueError("iteration limit and tolerance must be positive")
    if config.water_activity_override is not None and not 0 < config.water_activity_override <= 1:
        raise ValueError("water activity override must be in (0,1]")
    if config.salt_mass_transfer_coefficient_m_s is not None:
        if config.salt_mass_transfer_coefficient_m_s <= 0:
            raise ValueError("salt mass-transfer coefficient must be positive")
        if config.solvent_density_kg_m3 is None or config.solvent_density_kg_m3 <= 0:
            raise ValueError("solvent density is required when CP is enabled")
    if config.feed_cp_kj_kg_k <= 0 or config.permeate_cp_kj_kg_k <= 0:
        raise ValueError("heat capacities must be positive")
    if config.energy_balance_mode not in {"sensible_cp", "wyon_enthalpy"}:
        raise ValueError("energy_balance_mode must be sensible_cp or wyon_enthalpy")
    if not 0 <= config.feed_salinity_g_kg <= 120:
        raise ValueError("feed salinity must remain within the IAPWS-08 range")

    n = config.cells
    area = config.membrane_area_m2 / n
    # Initial profile: weakly perturbed interpolation between the known inlet
    # and an estimated outlet. The subsequent sweeps determine the outlet.
    permeate_profile = [permeate_in_temperature_c] * (n + 1)
    feed_profile = [feed_in_temperature_c] * (n + 1)
    previous_product = None

    for _ in range(max_iterations):
        previous_feed_profile = feed_profile.copy()
        previous_permeate_profile = permeate_profile.copy()

        # Feed sweep: known feed inlet at x=0.
        feed_profile[0] = feed_in_temperature_c
        feed_mass = config.feed_mass_flow_kg_h
        salt_mass = feed_mass * config.feed_salinity_g_kg / 1000.0
        feed_results = []
        for i in range(n):
            tf = feed_profile[i]
            tp = 0.5 * (permeate_profile[i] + permeate_profile[i + 1])
            salinity = salt_mass / feed_mass * 1000.0
            activity = (
                config.water_activity_override
                if config.water_activity_override is not None
                else seawater_water_activity(tf, salinity) if salinity > 0 else 1.0
            )
            tfm, tpm, flux = _cell_interfaces(
                feed_bulk_c=tf, permeate_bulk_c=tp,
                feed_h=config.feed_heat_transfer_coefficient_w_m2_k,
                permeate_h=config.permeate_heat_transfer_coefficient_w_m2_k,
                membrane_k=config.membrane_thermal_conductivity_w_m_k,
                membrane_thickness_m=config.membrane_thickness_m,
                latent_heat_kwh_per_kg=config.latent_heat_kwh_th_per_kg,
                permeance=config.membrane_permeance_kg_m2_h_bar,
                water_activity=activity,
            )
            if config.salt_mass_transfer_coefficient_m_s is not None and salinity > 0:
                # Close the salt-film and membrane-flux equations together.
                # The first interface estimate changes water activity, which
                # changes flux and therefore the CPC; iterate to a consistent
                # final flux/interface-salinity pair rather than retaining a
                # CPC evaluated from the pre-correction flux.
                for _ in range(30):
                    cpc = concentration_polarization_coefficient(
                        flux_kg_m2_s=flux / 3600.0,
                        mass_transfer_coefficient_m_s=config.salt_mass_transfer_coefficient_m_s,
                        solvent_density_kg_m3=config.solvent_density_kg_m3,
                    )
                    interface_salinity = interface_salinity_g_kg(salinity, cpc)
                    activity = (
                        config.water_activity_override
                        if config.water_activity_override is not None
                        else seawater_water_activity(tfm, interface_salinity)
                    )
                    updated_tfm, updated_tpm, updated_flux = _cell_interfaces(
                        feed_bulk_c=tf, permeate_bulk_c=tp,
                        feed_h=config.feed_heat_transfer_coefficient_w_m2_k,
                        permeate_h=config.permeate_heat_transfer_coefficient_w_m2_k,
                        membrane_k=config.membrane_thermal_conductivity_w_m_k,
                        membrane_thickness_m=config.membrane_thickness_m,
                        latent_heat_kwh_per_kg=config.latent_heat_kwh_th_per_kg,
                        permeance=config.membrane_permeance_kg_m2_h_bar,
                        water_activity=activity,
                    )
                    flux_change = abs(updated_flux - flux)
                    tfm, tpm, flux = updated_tfm, updated_tpm, updated_flux
                    if flux_change < 1e-8:
                        break
                else:
                    raise RuntimeError(
                        "counter-current CPC/membrane-flux closure did not converge "
                        "within 30 iterations"
                    )
                cpc = concentration_polarization_coefficient(
                    flux_kg_m2_s=flux / 3600.0,
                    mass_transfer_coefficient_m_s=config.salt_mass_transfer_coefficient_m_s,
                    solvent_density_kg_m3=config.solvent_density_kg_m3,
                )
                interface_salinity = interface_salinity_g_kg(salinity, cpc)
            else:
                cpc = 1.0
                interface_salinity = salinity
            product_rate = flux * area
            q_w = config.feed_heat_transfer_coefficient_w_m2_k * (tf - tfm) * area
            product_kg = product_rate * config.duration_h
            feed_mass_in = feed_mass
            feed_mass_out = feed_mass_in - product_rate
            if feed_mass_out <= 0:
                raise ValueError("feed flow was exhausted inside the module")
            feed_enthalpy_residual_w = None
            if config.energy_balance_mode == "wyon_enthalpy":
                salinity_out = salt_mass / feed_mass_out * 1000.0
                feed_step = advance_wyon_stream_enthalpy(
                    inlet_temperature_c=tf,
                    inlet_mass_flow_kg_h=feed_mass_in,
                    outlet_mass_flow_kg_h=feed_mass_out,
                    heat_transfer_w=q_w,
                    salinity_in_g_kg=salinity,
                    salinity_out_g_kg=salinity_out,
                    direction="feed",
                )
                feed_profile[i + 1] = feed_step.outlet_temperature_c
                feed_enthalpy_residual_w = feed_step.residual_w
            else:
                # Backward-compatible reduced sensible-cp update.
                feed_profile[i + 1] = tf - (q_w * 3.6) / (feed_mass_in * config.feed_cp_kj_kg_k)
            # Steady-state flow energy balance; reporting duration does not affect bulk temperature.
            feed_mass = feed_mass_out
            feed_results.append((tfm, tpm, flux, product_kg, q_w, salinity, interface_salinity, cpc, feed_mass, feed_enthalpy_residual_w))

        # Permeate sweep: known permeate inlet at x=L, travelling backward.
        permeate_profile[n] = permeate_in_temperature_c
        permeate_mass = config.permeate_mass_flow_kg_h
        permeate_enthalpy_residuals = [None] * n
        for i in range(n - 1, -1, -1):
            tf = feed_profile[i]
            tp = permeate_profile[i + 1]
            tfm, tpm, flux, product_kg, q_w, salinity, interface_salinity, cpc, _, _ = feed_results[i]
            permeate_mass_in = permeate_mass
            permeate_mass_out = permeate_mass_in + flux * area
            if config.energy_balance_mode == "wyon_enthalpy":
                permeate_step = advance_wyon_stream_enthalpy(
                    inlet_temperature_c=tp,
                    inlet_mass_flow_kg_h=permeate_mass_in,
                    outlet_mass_flow_kg_h=permeate_mass_out,
                    heat_transfer_w=q_w,
                    salinity_in_g_kg=0.0,
                    salinity_out_g_kg=0.0,
                    direction="permeate",
                )
                permeate_profile[i] = permeate_step.outlet_temperature_c
                permeate_enthalpy_residuals[i] = permeate_step.residual_w
            else:
                permeate_profile[i] = tp + (q_w * 3.6) / (permeate_mass_in * config.permeate_cp_kj_kg_k)
            permeate_mass = permeate_mass_out

        product = sum(x[3] for x in feed_results)
        previous_product = product
        max_feed_profile_change = max(
            abs(current - previous)
            for current, previous in zip(feed_profile, previous_feed_profile)
        )
        max_permeate_profile_change = max(
            abs(current - previous)
            for current, previous in zip(permeate_profile, previous_permeate_profile)
        )
        max_profile_change = max(
            max_feed_profile_change,
            max_permeate_profile_change,
        )
        if max_profile_change <= tolerance_c:
            break
    else:
        raise RuntimeError("counter-current DCMD boundary iteration did not converge")

    cells = []
    latent_total = 0.0
    conductive_total = 0.0
    for i, (tfm, tpm, flux, product_kg, q_w, salinity, interface_salinity, cpc, _, feed_enthalpy_residual_w) in enumerate(feed_results):
        q_latent_w = flux * area * config.latent_heat_kwh_th_per_kg * 1000.0
        q_cond_w = config.membrane_thermal_conductivity_w_m_k / config.membrane_thickness_m * (tfm - tpm) * area
        latent_total += q_latent_w / 1000.0 * config.duration_h
        conductive_total += q_cond_w / 1000.0 * config.duration_h
        cells.append(ChannelCellResult(
            cell=i + 1,
            feed_bulk_temperature_c=feed_profile[i],
            permeate_bulk_temperature_c=permeate_profile[i + 1],
            feed_interface_temperature_c=tfm,
            permeate_interface_temperature_c=tpm,
            feed_salinity_g_kg=salinity,
            interface_salinity_g_kg=interface_salinity,
            concentration_polarization_coefficient=cpc,
            vapor_pressure_polarization_factor=vapor_pressure_polarization_factor(
                vapor_pressure_driving_force_bar(
                    tfm, tpm,
                    config.water_activity_override
                    if config.water_activity_override is not None
                    else seawater_water_activity(tfm, interface_salinity) if interface_salinity > 0 else 1.0,
                ),
                vapor_pressure_driving_force_bar(
                    feed_profile[i], 0.5 * (permeate_profile[i] + permeate_profile[i + 1]),
                    config.water_activity_override
                    if config.water_activity_override is not None
                    else seawater_water_activity(feed_profile[i], salinity) if salinity > 0 else 1.0,
                ),
            ),
            flux_kg_m2_h=flux,
            product_water_kg=product_kg,
            feed_heat_kw=q_w / 1000.0,
            membrane_latent_heat_kw=q_latent_w / 1000.0,
            membrane_conductive_heat_kw=q_cond_w / 1000.0,
            permeate_cell_mean_temperature_c=0.5 * (permeate_profile[i] + permeate_profile[i + 1]),
            feed_enthalpy_balance_residual_w=feed_enthalpy_residual_w,
            permeate_enthalpy_balance_residual_w=permeate_enthalpy_residuals[i],
            combined_enthalpy_balance_residual_w=(
                None if feed_enthalpy_residual_w is None or permeate_enthalpy_residuals[i] is None
                else feed_enthalpy_residual_w + permeate_enthalpy_residuals[i]
            ),
        ))

    feed_out_mass = feed_results[-1][8]
    permeate_out_mass = config.permeate_mass_flow_kg_h + previous_product / config.duration_h
    salt_mass_flow = config.feed_mass_flow_kg_h * config.feed_salinity_g_kg / 1000.0
    return ChannelResult(
        cells=tuple(cells),
        feed_out_temperature_c=feed_profile[-1],
        permeate_out_temperature_c=permeate_profile[0],
        feed_out_mass_kg_h=feed_out_mass,
        permeate_out_mass_kg_h=permeate_out_mass,
        concentrate_salinity_g_kg=salt_mass_flow / feed_out_mass * 1000.0,
        freshwater_produced_kg=previous_product,
        hot_side_thermal_demand_kwh_th=latent_total + conductive_total,
        conductive_heat_leak_kwh_th=conductive_total,
        latent_duty_kwh_th=latent_total,
    )