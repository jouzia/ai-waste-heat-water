
import math
from itertools import pairwise

import pytest

from ai_water.nacl_properties import (
    debye_huckel_alpha,
    nacl_molality_from_g_per_litre,
    nacl_water_activity,
    osmotic_coefficient_nacl,
)


@pytest.mark.parametrize(
    ("temperature_c", "expected_alpha"),
    [
        (40.0, 1.2068),
        (45.0, 1.2186),
        (50.0, 1.2308),
        (55.0, 1.2436),
        (60.0, 1.2568),
        (65.0, 1.2704),
    ],
)
def test_alpha_matches_published_villa_setpoint_table(
    temperature_c: float, expected_alpha: float
) -> None:
    assert debye_huckel_alpha(temperature_c) == pytest.approx(
        expected_alpha, abs=1e-12
    )


@pytest.mark.parametrize(
    ("temperature_c", "expected_phi", "expected_aw"),
    [
        (40.0, 0.9377710713083383, 0.9976807896162173),
        (45.0, 0.9373081942208519, 0.9976819330340347),
        (50.0, 0.9367807907412310, 0.9976832358491692),
        (55.0, 0.9361780061936809, 0.9976847248759967),
        (60.0, 0.9355106952539962, 0.9976863733015542),
        (65.0, 0.9347788579221773, 0.9976881811266318),
    ],
)
def test_partanen_reference_values_at_villa_feed_molality(
    temperature_c: float, expected_phi: float, expected_aw: float
) -> None:
    molality = 0.06872
    assert osmotic_coefficient_nacl(temperature_c, molality) == pytest.approx(
        expected_phi, rel=1e-11, abs=1e-12
    )
    assert nacl_water_activity(temperature_c, molality) == pytest.approx(
        expected_aw, rel=1e-11, abs=1e-12
    )


def test_zero_molality_is_pure_water_limit() -> None:
    assert osmotic_coefficient_nacl(50.0, 0.0) == 1.0
    assert nacl_water_activity(50.0, 0.0) == 1.0


def test_activity_is_bounded_for_positive_molality() -> None:
    for temperature in (0.0, 25.0, 50.0, 80.0, 100.0):
        for molality in (1e-6, 0.01, 0.06872, 0.5, 1.0, 3.0, 6.0):
            activity = nacl_water_activity(temperature, molality)
            assert 0.0 < activity < 1.0


def test_water_activity_decreases_with_molality() -> None:
    activities = [
        nacl_water_activity(50.0, molality)
        for molality in (0.0, 0.01, 0.06872, 0.1, 0.5, 1.0, 3.0, 6.0)
    ]
    assert all(
        later < earlier
        for earlier, later in pairwise(activities)
    )


def test_g_per_litre_conversion_requires_explicit_solution_density() -> None:
    molality = nacl_molality_from_g_per_litre(4.0, 1.0)
    assert molality == pytest.approx(0.06872, rel=5e-4)


@pytest.mark.parametrize(
    ("temperature_c", "molality"),
    [
        (-0.01, 0.1),
        (100.01, 0.1),
        (25.0, -0.01),
        (25.0, 6.01),
        (math.nan, 0.1),
        (25.0, math.inf),
    ],
)
def test_out_of_domain_inputs_are_rejected(
    temperature_c: float, molality: float
) -> None:
    with pytest.raises(ValueError):
        nacl_water_activity(temperature_c, molality)


def test_alpha_interpolation_is_linear_between_table_points() -> None:
    assert debye_huckel_alpha(42.5) == pytest.approx(
        (1.2068 + 1.2186) / 2.0
    )
