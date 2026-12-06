import pytest

from ai_water import md_channel
from ai_water.md_channel import ChannelConfig, simulate_dcmd_channel


def _config(**overrides):
    values = {
        "membrane_area_m2": 2.0,
        "membrane_permeance_kg_m2_h_bar": 0.5,
        "latent_heat_kwh_th_per_kg": 0.65,
        "membrane_thermal_conductivity_w_m_k": 0.05,
        "membrane_thickness_m": 100e-6,
        "feed_heat_transfer_coefficient_w_m2_k": 1000.0,
        "permeate_heat_transfer_coefficient_w_m2_k": 1000.0,
        "feed_mass_flow_kg_h": 1000.0,
        "permeate_mass_flow_kg_h": 1000.0,
        "feed_salinity_g_kg": 35.0,
        "duration_h": 1.0,
        "cells": 1,
        "flow_arrangement": "co_current",
        "salt_mass_transfer_coefficient_m_s": 1e-4,
        "solvent_density_kg_m3": 1020.0,
    }
    values.update(overrides)
    return ChannelConfig(**values)


def test_channel_rejects_unknown_flow_arrangement():
    with pytest.raises(ValueError, match="flow_arrangement must be"):
        simulate_dcmd_channel(
            config=_config(flow_arrangement="parallel"),
            feed_in_temperature_c=60.0,
            permeate_in_temperature_c=25.0,
        )


def test_channel_cpc_closure_raises_when_flux_does_not_converge(monkeypatch):
    calls = 0

    def oscillating_interfaces(**kwargs):
        nonlocal calls
        calls += 1
        flux = 1e-4 if calls % 2 else 2e-4
        return 50.0, 30.0, flux

    monkeypatch.setattr(md_channel, "_cell_interfaces", oscillating_interfaces)

    with pytest.raises(
        RuntimeError,
        match="CPC/membrane-flux closure did not converge",
    ):
        simulate_dcmd_channel(
            config=_config(),
            feed_in_temperature_c=60.0,
            permeate_in_temperature_c=25.0,
        )



@pytest.mark.parametrize(
    ("overrides", "feed_temperature"),
    [
        ({}, float("nan")),
        ({"membrane_permeance_kg_m2_h_bar": float("inf")}, 60.0),
        ({"salt_mass_transfer_coefficient_m_s": float("nan")}, 60.0),
    ],
)
def test_channel_rejects_non_finite_inputs(overrides, feed_temperature):
    with pytest.raises(ValueError, match="must be finite"):
        simulate_dcmd_channel(
            config=_config(**overrides),
            feed_in_temperature_c=feed_temperature,
            permeate_in_temperature_c=25.0,
        )



@pytest.mark.parametrize(
    ("overrides", "exception", "message"),
    [
        ({"latent_heat_kwh_th_per_kg": 0.0}, ValueError, "latent heat must be positive"),
        ({"latent_heat_kwh_th_per_kg": -1.0}, ValueError, "latent heat must be positive"),
        ({"cells": 1.5}, TypeError, "cells must be a positive integer"),
        (
            {"counter_current_max_iterations": 2.5},
            TypeError,
            "counter-current iteration limit must be a positive integer",
        ),
    ],
)
def test_channel_rejects_invalid_physical_and_solver_controls(overrides, exception, message):
    with pytest.raises(exception, match=message):
        simulate_dcmd_channel(
            config=_config(**overrides),
            feed_in_temperature_c=60.0,
            permeate_in_temperature_c=25.0,
        )
