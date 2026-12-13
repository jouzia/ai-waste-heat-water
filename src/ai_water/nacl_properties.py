"""Binary aqueous NaCl thermodynamic properties.

Water activity uses the extended-Hückel osmotic-coefficient formulation of
Partanen & Partanen (2020), J. Chem. Eng. Data 65, 5226–5239,
DOI: 10.1021/acs.jced.0c00402.

The main API accepts molality directly. It does not assume a density or
convert g/L to molality unless the separate conversion helper is called.
This module is independent of the DCMD production solver.
"""

from __future__ import annotations

from bisect import bisect_right
from math import exp, isfinite, log, sqrt

WATER_MOLAR_MASS_KG_MOL = 0.018015
NACL_MOLAR_MASS_G_MOL = 58.44277
HUCKEL_B = 1.4
MAX_MODEL_MOLALITY_MOL_KG = 6.0

# Partanen & Partanen (2020), Table 1. Alpha values at 5 °C intervals.
_ALPHA_TABLE = (
    (0.0, 1.1293), (5.0, 1.1376), (10.0, 1.1462), (15.0, 1.1552),
    (20.0, 1.1646), (25.0, 1.1744), (30.0, 1.1848), (35.0, 1.1956),
    (40.0, 1.2068), (45.0, 1.2186), (50.0, 1.2308), (55.0, 1.2436),
    (60.0, 1.2568), (65.0, 1.2704), (70.0, 1.2846), (75.0, 1.2992),
    (80.0, 1.3143), (85.0, 1.3299), (90.0, 1.3460), (95.0, 1.3626),
    (100.0, 1.3797),
)
_ALPHA_TEMPERATURES = tuple(item[0] for item in _ALPHA_TABLE)


def _finite(value: float, name: str) -> None:
    if not isfinite(value):
        raise ValueError(f"{name} must be finite")


def debye_huckel_alpha(temperature_c: float) -> float:
    """Linearly interpolate Table 1 alpha values over 0–100 °C."""
    _finite(temperature_c, "temperature_c")
    if not 0.0 <= temperature_c <= 100.0:
        raise ValueError("Partanen & Partanen (2020) temperature range is 0–100 °C")
    index = bisect_right(_ALPHA_TEMPERATURES, temperature_c)
    if index == 0:
        return _ALPHA_TABLE[0][1]
    if index >= len(_ALPHA_TABLE):
        return _ALPHA_TABLE[-1][1]
    t0, a0 = _ALPHA_TABLE[index - 1]
    t1, a1 = _ALPHA_TABLE[index]
    return a0 + (temperature_c - t0) / (t1 - t0) * (a1 - a0)


def osmotic_coefficient_nacl(temperature_c: float, molality_mol_kg: float) -> float:
    """Return water osmotic coefficient phi for binary aqueous NaCl.

    Uses I_m = m and |z+ z-| = 1 for NaCl. The implemented API domain is
    0–100 °C and 0–6 mol/kg.
    """
    _finite(temperature_c, "temperature_c")
    _finite(molality_mol_kg, "molality_mol_kg")
    if not 0.0 <= temperature_c <= 100.0:
        raise ValueError("Partanen & Partanen (2020) temperature range is 0–100 °C")
    if not 0.0 <= molality_mol_kg <= MAX_MODEL_MOLALITY_MOL_KG:
        raise ValueError("molality must be in the implemented range 0–6 mol/kg")
    if molality_mol_kg == 0.0:
        return 1.0

    alpha = debye_huckel_alpha(temperature_c)
    b1 = 0.0077 + 3.1853e-3 * temperature_c - 25.17e-6 * temperature_c**2
    b2 = 0.01328 - 364.7e-6 * temperature_c + 2.7e-6 * temperature_c**2
    root_ionic_strength = sqrt(molality_mol_kg)
    x = 1.0 + HUCKEL_B * root_ionic_strength
    debye_term = (
        x - 2.0 * log(x) - 1.0 / x
    ) / (HUCKEL_B**3 * molality_mol_kg)

    return (
        1.0 - alpha * debye_term
        + 0.5 * b1 * molality_mol_kg
        + (2.0 / 3.0) * b2 * molality_mol_kg**2
    )


def nacl_water_activity(temperature_c: float, molality_mol_kg: float) -> float:
    """Return water activity a_w = exp(-2 m M_w phi)."""
    phi = osmotic_coefficient_nacl(temperature_c, molality_mol_kg)
    if molality_mol_kg == 0.0:
        return 1.0
    return exp(-2.0 * molality_mol_kg * WATER_MOLAR_MASS_KG_MOL * phi)


def nacl_molality_from_g_per_litre(
    concentration_g_l: float, solution_density_kg_l: float
) -> float:
    """Convert NaCl g/L solution to mol/kg water using explicit density.

    One litre contains solution_density_kg_l kg of solution. Water mass is
    solution mass minus dissolved NaCl mass. Density is never estimated here.
    """
    _finite(concentration_g_l, "concentration_g_l")
    _finite(solution_density_kg_l, "solution_density_kg_l")
    if concentration_g_l < 0.0:
        raise ValueError("concentration_g_l cannot be negative")
    if solution_density_kg_l <= 0.0:
        raise ValueError("solution_density_kg_l must be positive")
    salt_kg_per_litre = concentration_g_l / 1000.0
    water_kg_per_litre = solution_density_kg_l - salt_kg_per_litre
    if water_kg_per_litre <= 0.0:
        raise ValueError("solution density must exceed dissolved salt mass per litre")
    salt_moles_per_litre = concentration_g_l / NACL_MOLAR_MASS_G_MOL
    return salt_moles_per_litre / water_kg_per_litre
