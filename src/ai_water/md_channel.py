"""Reduced-order one-dimensional DCMD channel model.

This module resolves axial bulk-temperature and salinity changes with
finite-volume control volumes. At each cell it solves the steady interface
energy balance:

    q_feed = q_membrane = q_permeate

with membrane heat transfer represented by conductive plus latent terms.
The model is intentionally reduced-order: heat-transfer coefficients and
membrane transport parameters are explicit inputs, while detailed CFD,
property variation, and concentration-polarization correlations remain
outside this layer.
"""

from dataclasses import dataclass
from math import isfinite
from typing import Literal

from .channel_enthalpy import advance_wyon_stream_enthalpy
from .channel_transport import (
    concentration_polarization_coefficient,
    interface_salinity_g_kg,
    vapor_pressure_polarization_factor,
)
from .md import seawater_water_activity, vapor_pressure_driving_force_bar


@dataclass(frozen=True)
class ChannelConfig:
    membrane_area_m2: float
    membrane_permeance_kg_m2_h_bar: float
    latent_heat_kwh_th_per_kg: float
    membrane_thermal_conductivity_w_m_k: float
    membrane_thickness_m: float
    feed_heat_transfer_coefficient_w_m2_k: float
    permeate_heat_transfer_coefficient_w_m2_k: float
    feed_mass_flow_kg_h: float
    permeate_mass_flow_kg_h: float
    feed_cp_kj_kg_k: float = 4.0
    permeate_cp_kj_kg_k: float = 4.18
    feed_salinity_g_kg: float = 35.0
    duration_h: float = 1.0
    cells: int = 20
    water_activity_override: float | None = None
    salt_mass_transfer_coefficient_m_s: float | None = None
    solvent_density_kg_m3: float | None = None
    flow_arrangement: Literal["co_current", "counter_current"] = "co_current"
    counter_current_max_iterations: int = 500
    counter_current_relaxation: float = 0.5
    counter_current_temperature_tolerance_c: float = 1e-6
    counter_current_mass_tolerance_relative: float = 1e-6
    energy_balance_mode: Literal["sensible_cp", "wyon_enthalpy"] = "sensible_cp"


@dataclass(frozen=True)
class ChannelCellResult:
    cell: int
    feed_bulk_temperature_c: float
    permeate_bulk_temperature_c: float
    feed_interface_temperature_c: float
    permeate_interface_temperature_c: float
    feed_salinity_g_kg: float
    interface_salinity_g_kg: float
    concentration_polarization_coefficient: float
    vapor_pressure_polarization_factor: float | None
    flux_kg_m2_h: float
    product_water_kg: float
    feed_heat_kw: float
    membrane_latent_heat_kw: float
    membrane_conductive_heat_kw: float
    # Counter-current interface closure uses the mean of the two permeate-side
    # cell boundary temperatures; the boundary value above is retained for
    # boundary-condition reporting.
    permeate_cell_mean_temperature_c: float | None = None
    feed_enthalpy_balance_residual_w: float | None = None
    permeate_enthalpy_balance_residual_w: float | None = None
    combined_enthalpy_balance_residual_w: float | None = None


@dataclass(frozen=True)
class ChannelResult:
    cells: tuple[ChannelCellResult, ...]
    feed_out_temperature_c: float
    permeate_out_temperature_c: float
    feed_out_mass_kg_h: float
    permeate_out_mass_kg_h: float
    concentrate_salinity_g_kg: float
    freshwater_produced_kg: float
    hot_side_thermal_demand_kwh_th: float
    conductive_heat_leak_kwh_th: float
    latent_duty_kwh_th: float


def _cell_interfaces(
    *,
    feed_bulk_c: float,
    permeate_bulk_c: float,
    feed_h: float,
    permeate_h: float,
    membrane_k: float,
    membrane_thickness_m: float,
    latent_heat_kwh_per_kg: float,
    permeance: float,
    water_activity: float,
) -> tuple[float, float, float]:
    """Solve the coupled steady cell interface temperatures by bisection."""
    if feed_bulk_c <= permeate_bulk_c:
        raise ValueError("feed bulk temperature must exceed permeate bulk temperature")
    alpha = membrane_k / membrane_thickness_m

    def residual(feed_interface_c: float) -> tuple[float, float, float]:
        q_feed = feed_h * (feed_bulk_c - feed_interface_c)
        permeate_interface_c = permeate_bulk_c + q_feed / permeate_h
        dp_bar = vapor_pressure_driving_force_bar(
            feed_interface_c, permeate_interface_c, water_activity
        )
        flux = permeance * dp_bar
        q_latent = flux * latent_heat_kwh_per_kg * 1000.0
        q_conductive = alpha * (feed_interface_c - permeate_interface_c)
        q_membrane = q_latent + q_conductive
        return q_feed - q_membrane, permeate_interface_c, flux

    # Restrict the bisection interval to physically ordered interfaces.
    # At the lower bound, the permeate-side interface equals the feed-side
    # interface; above it, both interfaces remain between the bulk streams.
    low = (
        permeate_h * permeate_bulk_c + feed_h * feed_bulk_c
    ) / (feed_h + permeate_h)
    high = feed_bulk_c
    f_low, _, _ = residual(low)
    f_high, _, _ = residual(high)
    if f_low < 0 or f_high > 0:
        raise ValueError("cell interface energy balance has no physical bisection bracket")

    for _ in range(100):
        mid = 0.5 * (low + high)
        f_mid, _, _ = residual(mid)
        if abs(f_mid) < 1e-8:
            low = high = mid
            break
        if f_mid > 0:
            low = mid
        else:
            high = mid

    feed_interface = 0.5 * (low + high)
    _, permeate_interface, flux = residual(feed_interface)
    return feed_interface, permeate_interface, flux


def simulate_dcmd_channel(
    *,
    config: ChannelConfig,
    feed_in_temperature_c: float,
    permeate_in_temperature_c: float,
) -> ChannelResult:
    """Simulate co-current or counter-current DCMD with explicit axial control volumes."""
    numeric_inputs = (
        config.membrane_area_m2,
        config.membrane_permeance_kg_m2_h_bar,
        config.latent_heat_kwh_th_per_kg,
        config.membrane_thermal_conductivity_w_m_k,
        config.membrane_thickness_m,
        config.feed_heat_transfer_coefficient_w_m2_k,
        config.permeate_heat_transfer_coefficient_w_m2_k,
        config.feed_mass_flow_kg_h,
        config.permeate_mass_flow_kg_h,
        config.feed_cp_kj_kg_k,
        config.permeate_cp_kj_kg_k,
        config.feed_salinity_g_kg,
        config.duration_h,
        config.cells,
        config.water_activity_override,
        config.salt_mass_transfer_coefficient_m_s,
        config.solvent_density_kg_m3,
        config.counter_current_max_iterations,
        config.counter_current_relaxation,
        config.counter_current_temperature_tolerance_c,
        config.counter_current_mass_tolerance_relative,
    )
    if not all(value is None or isfinite(value) for value in numeric_inputs):
        raise ValueError("channel configuration values must be finite")
    if not isfinite(feed_in_temperature_c) or not isfinite(permeate_in_temperature_c):
        raise ValueError("channel inlet temperatures must be finite")
    if config.membrane_area_m2 <= 0 or config.cells <= 0:
        raise ValueError("membrane area and cells must be positive")
    if config.duration_h <= 0:
        raise ValueError("duration_h must be positive")
    if config.membrane_permeance_kg_m2_h_bar <= 0:
        raise ValueError("membrane permeance must be positive")
    if config.latent_heat_kwh_th_per_kg <= 0:
        raise ValueError("latent heat must be positive")
    if isinstance(config.cells, bool) or not isinstance(config.cells, int):
        raise TypeError("cells must be a positive integer")
    if isinstance(config.counter_current_max_iterations, bool) or not isinstance(
        config.counter_current_max_iterations, int
    ):
        raise TypeError("counter-current iteration limit must be a positive integer")
    if config.membrane_thermal_conductivity_w_m_k < 0 or config.membrane_thickness_m <= 0:
        raise ValueError("membrane conductivity must be non-negative and thickness positive")
    if config.feed_heat_transfer_coefficient_w_m2_k <= 0 or config.permeate_heat_transfer_coefficient_w_m2_k <= 0:
        raise ValueError("heat-transfer coefficients must be positive")
    if config.feed_mass_flow_kg_h <= 0 or config.permeate_mass_flow_kg_h <= 0:
        raise ValueError("channel mass-flow rates must be positive")
    if config.salt_mass_transfer_coefficient_m_s is not None:
        if config.salt_mass_transfer_coefficient_m_s <= 0:
            raise ValueError("salt mass-transfer coefficient must be positive")
        if config.solvent_density_kg_m3 is None or config.solvent_density_kg_m3 <= 0:
            raise ValueError("solvent density is required when CP is enabled")
    if config.feed_cp_kj_kg_k <= 0 or config.permeate_cp_kj_kg_k <= 0:
        raise ValueError("heat capacities must be positive")
    if config.energy_balance_mode not in {"sensible_cp", "wyon_enthalpy"}:
        raise ValueError("energy_balance_mode must be sensible_cp or wyon_enthalpy")
    if config.flow_arrangement not in {"co_current", "counter_current"}:
        raise ValueError("flow_arrangement must be co_current or counter_current")
    if config.counter_current_max_iterations <= 0:
        raise ValueError("counter-current iteration limit must be positive")
    if not 0 < config.counter_current_relaxation <= 1:
        raise ValueError("counter-current relaxation must be in (0, 1]")
    if config.counter_current_temperature_tolerance_c <= 0:
        raise ValueError("counter-current temperature tolerance must be positive")
    if config.counter_current_mass_tolerance_relative <= 0:
        raise ValueError("counter-current mass tolerance must be positive")
    if not 0 <= config.feed_salinity_g_kg <= 120:
        raise ValueError("feed salinity must remain within the IAPWS-08 range")
    if config.water_activity_override is not None and not 0 < config.water_activity_override <= 1:
        raise ValueError("water activity override must be in (0,1]")

    cell_area = config.membrane_area_m2 / config.cells

    def march(permeate_temperatures: list[float] | None = None, permeate_mass_flows: list[float] | None = None):
        feed_temperature = feed_in_temperature_c
        permeate_temperature = (
            permeate_in_temperature_c if permeate_temperatures is None else permeate_temperatures[0]
        )
        feed_mass_flow = config.feed_mass_flow_kg_h
        permeate_mass_flow = config.permeate_mass_flow_kg_h
        salt_mass_flow = feed_mass_flow * config.feed_salinity_g_kg / 1000.0
        cells: list[ChannelCellResult] = []

        for index in range(config.cells):
            if permeate_temperatures is not None:
                permeate_temperature = permeate_temperatures[index]
            if permeate_mass_flows is not None:
                permeate_mass_flow = permeate_mass_flows[index]
            feed_salinity = salt_mass_flow / feed_mass_flow * 1000.0
            activity = (
                config.water_activity_override
                if config.water_activity_override is not None
                else (seawater_water_activity(feed_temperature, feed_salinity) if feed_salinity > 0 else 1.0)
            )
            tfm, tpm, flux = _cell_interfaces(
                feed_bulk_c=feed_temperature,
                permeate_bulk_c=permeate_temperature,
                feed_h=config.feed_heat_transfer_coefficient_w_m2_k,
                permeate_h=config.permeate_heat_transfer_coefficient_w_m2_k,
                membrane_k=config.membrane_thermal_conductivity_w_m_k,
                membrane_thickness_m=config.membrane_thickness_m,
                latent_heat_kwh_per_kg=config.latent_heat_kwh_th_per_kg,
                permeance=config.membrane_permeance_kg_m2_h_bar,
                water_activity=activity,
            )
            if config.salt_mass_transfer_coefficient_m_s is not None and feed_salinity > 0:
                previous_flux = flux
                for _ in range(30):
                    cpc = concentration_polarization_coefficient(
                        flux_kg_m2_s=flux / 3600.0,
                        mass_transfer_coefficient_m_s=config.salt_mass_transfer_coefficient_m_s,
                        solvent_density_kg_m3=config.solvent_density_kg_m3,
                    )
                    interface_salinity = interface_salinity_g_kg(feed_salinity, cpc)
                    activity = (
                        seawater_water_activity(tfm, interface_salinity)
                        if config.water_activity_override is None
                        else config.water_activity_override
                    )
                    tfm, tpm, flux = _cell_interfaces(
                        feed_bulk_c=feed_temperature,
                        permeate_bulk_c=permeate_temperature,
                        feed_h=config.feed_heat_transfer_coefficient_w_m2_k,
                        permeate_h=config.permeate_heat_transfer_coefficient_w_m2_k,
                        membrane_k=config.membrane_thermal_conductivity_w_m_k,
                        membrane_thickness_m=config.membrane_thickness_m,
                        latent_heat_kwh_per_kg=config.latent_heat_kwh_th_per_kg,
                        permeance=config.membrane_permeance_kg_m2_h_bar,
                        water_activity=activity,
                    )
                    if abs(flux - previous_flux) < 1e-8:
                        break
                    previous_flux = flux
                else:
                    raise RuntimeError(
                        "CPC/membrane-flux closure did not converge within 30 iterations"
                    )
                cpc = concentration_polarization_coefficient(
                    flux_kg_m2_s=flux / 3600.0,
                    mass_transfer_coefficient_m_s=config.salt_mass_transfer_coefficient_m_s,
                    solvent_density_kg_m3=config.solvent_density_kg_m3,
                )
                interface_salinity = interface_salinity_g_kg(feed_salinity, cpc)
            else:
                cpc = 1.0
                interface_salinity = feed_salinity

            interface_activity = (
                config.water_activity_override
                if config.water_activity_override is not None
                else seawater_water_activity(tfm, interface_salinity) if interface_salinity > 0 else 1.0
            )
            bulk_activity = (
                config.water_activity_override
                if config.water_activity_override is not None
                else seawater_water_activity(feed_temperature, feed_salinity) if feed_salinity > 0 else 1.0
            )
            interface_dp = vapor_pressure_driving_force_bar(tfm, tpm, interface_activity)
            bulk_dp = vapor_pressure_driving_force_bar(feed_temperature, permeate_temperature, bulk_activity)
            pressure_polarization = vapor_pressure_polarization_factor(interface_dp, bulk_dp)

            product_rate = flux * cell_area
            product_kg = product_rate * config.duration_h
            q_feed_w = config.feed_heat_transfer_coefficient_w_m2_k * (feed_temperature - tfm) * cell_area
            q_latent_w = product_rate * config.latent_heat_kwh_th_per_kg * 1000.0
            q_conductive_w = (
                config.membrane_thermal_conductivity_w_m_k / config.membrane_thickness_m
                * (tfm - tpm) * cell_area
            )
            feed_mass_in = feed_mass_flow
            permeate_mass_in = permeate_mass_flow
            feed_mass_out = feed_mass_in - product_rate
            permeate_mass_out = permeate_mass_in + product_rate
            feed_enthalpy_residual_w = None
            permeate_enthalpy_residual_w = None
            combined_enthalpy_residual_w = None
            if feed_mass_out <= 0:
                raise ValueError("feed flow was exhausted inside the module")

            if config.energy_balance_mode == "wyon_enthalpy":
                feed_salinity_out = salt_mass_flow / feed_mass_out * 1000.0
                feed_step = advance_wyon_stream_enthalpy(
                    inlet_temperature_c=feed_temperature,
                    inlet_mass_flow_kg_h=feed_mass_in,
                    outlet_mass_flow_kg_h=feed_mass_out,
                    heat_transfer_w=q_feed_w,
                    salinity_in_g_kg=feed_salinity,
                    salinity_out_g_kg=feed_salinity_out,
                    direction="feed",
                )
                permeate_step = advance_wyon_stream_enthalpy(
                    inlet_temperature_c=permeate_temperature,
                    inlet_mass_flow_kg_h=permeate_mass_in,
                    outlet_mass_flow_kg_h=permeate_mass_out,
                    heat_transfer_w=q_feed_w,
                    salinity_in_g_kg=0.0,
                    salinity_out_g_kg=0.0,
                    direction="permeate",
                )
                feed_temperature = feed_step.outlet_temperature_c
                permeate_temperature = permeate_step.outlet_temperature_c
                feed_enthalpy_residual_w = feed_step.residual_w
                permeate_enthalpy_residual_w = permeate_step.residual_w
                combined_enthalpy_residual_w = (
                    feed_step.residual_w + permeate_step.residual_w
                )
            else:
                # Backward-compatible reduced sensible-cp update.
                feed_temperature -= (
                    q_feed_w / 1000.0 * 3600.0
                    / (feed_mass_in * config.feed_cp_kj_kg_k)
                )
                permeate_temperature += (
                    q_feed_w / 1000.0 * 3600.0
                    / (permeate_mass_in * config.permeate_cp_kj_kg_k)
                )

            feed_mass_flow = feed_mass_out
            permeate_mass_flow = permeate_mass_out

            cells.append(
                ChannelCellResult(
                    cell=index + 1,
                    feed_bulk_temperature_c=feed_temperature,
                    permeate_bulk_temperature_c=permeate_temperature,
                    feed_interface_temperature_c=tfm,
                    permeate_interface_temperature_c=tpm,
                    feed_salinity_g_kg=feed_salinity,
                    interface_salinity_g_kg=interface_salinity,
                    concentration_polarization_coefficient=cpc,
                    vapor_pressure_polarization_factor=pressure_polarization,
                    flux_kg_m2_h=flux,
                    product_water_kg=product_kg,
                    feed_heat_kw=q_feed_w / 1000.0,
                    membrane_latent_heat_kw=q_latent_w / 1000.0,
                    membrane_conductive_heat_kw=q_conductive_w / 1000.0,
                    feed_enthalpy_balance_residual_w=feed_enthalpy_residual_w,
                    permeate_enthalpy_balance_residual_w=permeate_enthalpy_residual_w,
                    combined_enthalpy_balance_residual_w=combined_enthalpy_residual_w,
                )
            )
        return feed_temperature, permeate_temperature, feed_mass_flow, permeate_mass_flow, cells, salt_mass_flow

    if config.flow_arrangement == "co_current":
        feed_out, permeate_out, feed_mass, permeate_mass, cells, salt_mass_flow = march()
    else:
        # Counter-current operation is a two-point boundary-value problem.
        # Solve it by fixed-point iteration on the permeate bulk-temperature profile.
        profile = [permeate_in_temperature_c] * config.cells
        mass_profile = [config.permeate_mass_flow_kg_h] * config.cells
        mass_tolerance = (
            config.counter_current_mass_tolerance_relative
            * max(config.permeate_mass_flow_kg_h, 1.0)
        )
        for _ in range(config.counter_current_max_iterations):
            feed_out, _, feed_mass, permeate_mass, cells, salt_mass_flow = march(profile, mass_profile)
            candidate_t = [permeate_in_temperature_c] * config.cells
            candidate_m = [config.permeate_mass_flow_kg_h] * config.cells
            for i in range(config.cells - 1, -1, -1):
                if i == config.cells - 1:
                    candidate_t[i] = permeate_in_temperature_c
                    candidate_m[i] = config.permeate_mass_flow_kg_h
                else:
                    downstream = cells[i + 1]
                    candidate_t[i] = downstream.permeate_bulk_temperature_c
                    candidate_m[i] = mass_profile[i + 1] + downstream.product_water_kg / config.duration_h
            error_t = max(abs(a - b) for a, b in zip(profile, candidate_t))
            error_m = max(abs(a - b) for a, b in zip(mass_profile, candidate_m))
            relaxation = config.counter_current_relaxation
            profile = [
                (1.0 - relaxation) * a + relaxation * b
                for a, b in zip(profile, candidate_t)
            ]
            mass_profile = [
                (1.0 - relaxation) * a + relaxation * b
                for a, b in zip(mass_profile, candidate_m)
            ]
            if (
                error_t < config.counter_current_temperature_tolerance_c
                and error_m < mass_tolerance
            ):
                break
        else:
            raise RuntimeError(
                "counter-current temperature coupling did not converge after "
                f"{config.counter_current_max_iterations} iterations "
                f"(temperature residual={error_t:.3e} C; "
                f"mass-flow residual={error_m:.3e} kg/h)"
            )
        feed_out, permeate_out, feed_mass, permeate_mass, cells, salt_mass_flow = march(profile, mass_profile)
        # The permeate flows opposite to the feed: its outlet is therefore at
        # the first feed-coordinate cell, not the final cell visited by march().
        # The profile stores each cell's permeate inlet state; cell 0's recorded
        # bulk temperature and its inlet mass plus local product give the true
        # permeate outlet state.
        permeate_out = cells[0].permeate_bulk_temperature_c
        permeate_mass = (
            mass_profile[0] + cells[0].product_water_kg / config.duration_h
        )

    product_total = sum(c.product_water_kg for c in cells)
    latent_total = sum(c.membrane_latent_heat_kw for c in cells) * config.duration_h
    conductive_total = sum(c.membrane_conductive_heat_kw for c in cells) * config.duration_h
    hot_side_total = sum(c.feed_heat_kw for c in cells) * config.duration_h
    concentrate_salinity = salt_mass_flow / feed_mass * 1000.0

    return ChannelResult(
        cells=tuple(cells),
        feed_out_temperature_c=feed_out,
        permeate_out_temperature_c=permeate_out,
        feed_out_mass_kg_h=feed_mass,
        permeate_out_mass_kg_h=permeate_mass,
        concentrate_salinity_g_kg=concentrate_salinity,
        freshwater_produced_kg=product_total,
        hot_side_thermal_demand_kwh_th=hot_side_total,
        conductive_heat_leak_kwh_th=conductive_total,
        latent_duty_kwh_th=latent_total,
    )
