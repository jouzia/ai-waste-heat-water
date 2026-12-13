# Villa 3M DCMD Membrane Property Audit

Source case: Villa et al. (2018), GDR/NREL, DOI 10.15121/1452747  
Selected membrane: 3M 0.2-micron polypropylene, plate-and-frame counter-current DCMD  
Workbook SHA-256: `5b80da45f991a8572a8a77372535cf0ba3dc40eb46a3c32c58e09e9d608dd8bb`

## Executive decision

The 3M workbook provides manufacturer-attributed thickness (110 µm), membrane porosity (85%), and a pore-related value of 0.59 µm. It does **not** provide membrane thermal conductivity or a measured water-vapour permeance coefficient.

A literature-supported polypropylene solid-polymer conductivity correlation is available. Combining it with the workbook porosity and a pore-gas conductivity model gives a **model-dependent effective membrane conductivity**, not a membrane-specific measurement. The repository's previous constant 0.0551 W m⁻¹ K⁻¹ is not supported as a representative effective conductivity over the Villa operating range: it came from a parallel mixing calculation using a constant PP solid conductivity of 0.22 W m⁻¹ K⁻¹ and a constant pore-gas value of 0.026 W m⁻¹ K⁻¹.

The 0.59 µm pore value has a material source-definition conflict: the workbook labels it “Mean pore radius”, whereas the related NREL/CSM manufacturer-property table labels the same 0.59 µm figure as “Bubble Point Pore Diameter”. Radius and bubble-point diameter are not interchangeable. Therefore, a source-specific physical permeance cannot yet be established.

**Decision: membrane property inputs remain provisional; quantitative model comparison and parameter fitting remain blocked.** No production solver changes or new fitting were made.

## 1. Source-supported membrane identity and morphology

The selected workbook's Specifications worksheet states:

| Property | Workbook value | Provenance assessment |
|---|---:|---|
| Manufacturer/model | 3M, 0.2 micron | Source label |
| Material | Polypropylene (PP) | Source label |
| Support | Not stated in workbook; related manufacturer-property table says no support | Related source |
| Thickness | 110 µm | Manufacturer-attributed workbook value |
| Membrane porosity | 85% | Listed, but marked “not used in calculation” |
| Pore-related value | 0.59 µm | Workbook labels “Mean pore radius”; related GRC table labels “Bubble Point Pore Diameter” |
| Membrane thermal conductivity | Not supplied | Unknown |
| Membrane water-vapour permeance | Not supplied | Unknown |

The related NREL/CSM GRC paper, *Desalination of Impaired Water Using Geothermal Energy* (Turchi et al., 2017), Table 4 reports the 3M 0.2-micron PP membrane as 110 µm thick and 85% porous, with 0.59 µm under “Nominal Pore Size”; its footnote 2 explicitly defines that column value as **Bubble Point Pore Diameter**. The workbook instead calls 0.59 µm “Mean pore radius”. The numerical equality does not resolve the definitional conflict.

The GRC paper describes separate membrane screening tests in a modified Sepa flow cell at 60/20 °C, equal 1.6 L/min stream flows, and 1 g/L NaCl; its Figure 2 reports the 3M 0.2-micron membrane at approximately 49.3 LMH and 52.5% thermal efficiency, based on three samples. These screening measurements are **not** the same experiment as the 2018 GDR 3M module workbook (4 g/L NaCl, 1 L/min nominal flows, 0.23088 m² area). They cannot be substituted as direct flux/permeance observations for the GDR module.

## 2. Polypropylene solid-polymer thermal conductivity

A 2018 review by Hitsov et al.-based literature correlation reports PP solid-matrix thermal conductivity using:

`k_sm = alpha × 10^-4 × T + beta × 10^-2`

where `T` is absolute temperature in kelvin, `alpha = 12.5`, and `beta = -23.5`.

The corresponding PP values are approximately:

| Temperature | PP solid-matrix conductivity |
|---:|---:|
| 20 °C | 0.13 W m⁻¹ K⁻¹ |
| 40 °C | 0.16 W m⁻¹ K⁻¹ |
| 60 °C | 0.18 W m⁻¹ K⁻¹ |
| 80 °C | 0.21 W m⁻¹ K⁻¹ |
| 100 °C | 0.23 W m⁻¹ K⁻¹ |

A 2026 critical review also summarizes PP solid-matrix conductivity as approximately 0.11–0.16 W m⁻¹ K⁻¹ near 23 °C and 0.20 W m⁻¹ K⁻¹ at 75 °C, while warning that PP conductivity is scattered and depends on crystallinity, additives, and treatment.

These are **solid polymer** values, not the effective conductivity of a porous membrane. They are suitable as an input to a porous-medium conductivity calculation, not as a direct replacement for the model's membrane conductivity.

## 3. Effective conductivity of the porous membrane

The 2026 critical review describes three common effective-conductivity models:

- Parallel (Voigt): `k_m = (1 - epsilon) k_sm + epsilon k_g`
- Series (Reuss): `1/k_m = (1 - epsilon)/k_sm + epsilon/k_g`
- Combined model: `k_m = k_g [1 + 2 zeta (1 - epsilon)]/[1 - zeta (1 - epsilon)]`, where `zeta = (k_sm - k_g)/(k_sm + 2 k_g)`.

Here `epsilon` is membrane porosity, `k_sm` is PP solid-matrix conductivity, and `k_g` is pore-gas conductivity. The review recommends evaluating material properties at the mean membrane temperature and explains that the pore gas is an air/water-vapour mixture. It reports an experimental value of 0.046 ± 0.005 W m⁻¹ K⁻¹ for a different dry Enka PP membrane (100 µm thick, 75% porosity, 0.1 µm nominal pore size). This is useful as an order-of-magnitude external check, not as a direct measurement of the 3M membrane.

### Illustrative calculations using Villa porosity

For a bounded calculation, the workbook porosity (0.85) was combined with:
- PP solid conductivity from the temperature-dependent Hitsov et al. correlation;
- pore-gas conductivity from the review's air/water-vapour mixture equations, with initial pore air at 1 bar and 25 °C;
- the three effective-conductivity formulae above.

The resulting values are:

| Temperature used for material properties | Series model | Combined model | Parallel model |
|---:|---:|---:|---:|
| 20 °C | 0.0250 | 0.0286 | 0.0383 |
| 40 °C | 0.0267 | 0.0309 | 0.0432 |
| 50 °C | 0.0275 | 0.0320 | 0.0457 |
| 60 °C | 0.0284 | 0.0331 | 0.0482 |
| 65 °C | 0.0288 | 0.0337 | 0.0495 |

Units: W m⁻¹ K⁻¹. These are calculated model estimates, not observed material properties. The temperatures are a screening range, not measured membrane mean temperatures; the latter require interface-temperature predictions or measurements. The selected gas-mixture approximation and effective-medium formula are also model assumptions.

### Audit of the previous 0.0551 W m⁻¹ K⁻¹ value

The existing `scripts/validate_gdr_3m.py` sets:
- `POLYPROPYLENE_K_W_M_K = 0.22`
- `VAPOR_K_W_M_K = 0.026`
- `MEMBRANE_POROSITY = 0.85`

It then applies the parallel rule:

`0.15 × 0.22 + 0.85 × 0.026 = 0.0551 W m⁻¹ K⁻¹`.

The arithmetic is correct, but the inputs are not appropriate as a source-grounded baseline for the GDR case:
1. 0.22 W m⁻¹ K⁻¹ is substantially above the PP solid-matrix correlation over the likely 20–65 °C operating-temperature interval (the correlation gives about 0.13–0.19 W m⁻¹ K⁻¹).
2. 0.026 W m⁻¹ K⁻¹ is not the temperature-dependent air/water-vapour mixture used by the critical review.
3. The parallel rule is known to overpredict some experimentally measured effective membrane conductivities. The critical review reports the parallel rule overpredicting the cited Enka PP membrane result by about 13%, while the combined model underpredicts it by about 15%; this is not proof that the combined rule is exact for 3M, but it supports retaining model-form uncertainty.

Therefore, 0.0551 must remain labelled as a legacy illustrative assumption and must not be described as a measured or manufacturer-specified 3M membrane property.

## 4. Water-vapour permeance / mass-transfer coefficient

The GDR workbook does not provide a measured membrane permeance coefficient. The GRC screening paper provides flux and thermal efficiency for a related test campaign, but not a direct, source-isolated permeance coefficient suitable for the GDR 4 g/L module case. Flux divided by a modelled vapour-pressure difference would itself require assumptions about membrane-interface temperatures, salt activity, heat-transfer coefficients, and membrane morphology.

The repository contains two distinct approaches:

1. **Reduced-order channel model:** accepts `membrane_permeance_kg_m2_h_bar` as an explicit input. The coefficient is not derived from 3M morphology inside this model.
2. **Wyon surface reference model:** calculates a local mass-transfer coefficient from pore radius, porosity, thickness, tortuosity, pore pressure, and a vapour-pressure model using a combined Knudsen/molecular diffusion expression. The implementation uses Wyon's tortuosity relation `tau = (2 - epsilon)^2 / epsilon`, assumes a total pore pressure of 1 bar, and defaults to a pure-water vapour-pressure model.

A diagnostic calculation with the current Wyon implementation and the workbook values illustrates why the pore-value conflict matters. At 30–60 °C, the calculated coefficient is approximately:
- 315–404 kg m⁻² h⁻¹ bar⁻¹ if 0.59 µm is interpreted as a **radius**;
- 285–354 kg m⁻² h⁻¹ bar⁻¹ if 0.59 µm is interpreted as a **diameter** and converted to a 0.295 µm radius.

These are model-generated values, not measured 3M permeance. They are conditional on the assumed tortuosity, pressure, gas diffusion relation, and pure-water vapour-pressure closure. The GDR feed is 4 g/L NaCl, so a source-compatible salt activity correction is also required before these numbers could be compared with the observed flux.

The existing `scripts/validate_gdr_3m.py` fits a reduced-order permeance to the six 20 °C cold-side conditions and scores the six 30 °C conditions as a within-workbook held-out group. This is a calibration/held-out-condition diagnostic, not a direct measurement of membrane permeance and not external validation. A fitted coefficient must not be promoted to a measured material property.

## 5. Required next evidence

1. Obtain a manufacturer document or independent characterisation for the exact 3M 0.2-micron PP membrane that defines whether 0.59 µm is a bubble-point diameter, mean diameter, or radius.
2. Confirm whether the 85% porosity is manufacturer-reported for the exact tested sheet and whether it is a measured membrane property or a generic product specification.
3. Obtain direct thermal-conductivity measurement for this membrane, or retain an explicit effective-medium model-form envelope and do not call it measured.
4. Obtain gas permeance / air permeability or pore-size-distribution data for the exact membrane. If unavailable, keep the Wyon dusty-gas coefficient as a theory-based scenario, with pore-size and tortuosity alternatives clearly separated.
5. Keep the 3M GRC screening test (1 g/L NaCl, 1.6 L/min, separate Sepa flow cell) distinct from the GDR workbook test (4 g/L NaCl, 1 L/min nominal, 0.23088 m² module).
6. Do not fit permeance until the development/held-out split, flow-channel discrepancy, NaCl water-activity closure, and thermal-property treatment have been reviewed and frozen.

## 6. Research status

| Parameter | Status |
|---|---|
| Material | PP; source-supported |
| Thickness | 110 µm; source-supported |
| Porosity | 85%; source-listed, not used in workbook calculation |
| Pore radius | Conflicted definition; unresolved |
| Solid PP thermal conductivity | Literature correlation available |
| Effective porous-membrane conductivity | Model-dependent estimate only |
| Exact 3M effective conductivity | Not found |
| Exact 3M water-vapour permeance | Not found |
| Physical permeance from Wyon dusty-gas equation | Conditional estimate only; pore size/tortuosity/salt activity unresolved |
| Quantitative model comparison | Blocked |
| Parameter fitting approval | No |

## Sources

1. Villa, D., Vanneste, J., Cath, T., Turchi, C., & Akar, S. (2018). *Membrane Specifications for Multi-Configuration Membrane Distillation Model*. GDR/NREL. DOI: 10.15121/1452747.
2. Turchi, C., Akar, S., Cath, T., Vanneste, J., Gustafson, E., & Akerley, J. (2017). *Desalination of Impaired Water Using Geothermal Energy*. GRC Transactions, Vol. 41. Table 4 and Figure 2.
3. Cancilla, N., Cipollina, A., Gurreri, L., & Ciofalo, M. (2026). *Direct Contact Membrane Distillation: A Critical Review of Transmembrane Heat and Mass Transfer Models*. Membranes, 16(2), 64. DOI: 10.3390/membranes16020064.
4. Hitsov, I. et al. (2018). *Heat and Mass Transport in Modeling Membrane Distillation Configurations: A Review*. Frontiers in Energy Research, 6, 130. DOI: 10.3389/fenrg.2018.00130.
5. Schofield, R. W. et al. (1990). Experimental effective thermal conductivity of dry air-filled Enka PP membrane as summarized in Cancilla et al. (2026).
