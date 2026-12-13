# Villa 3M DCMD: 4 g/L NaCl Thermodynamic-Property Audit

**Date:** 2026-12-13  
**Scope:** Feed-solution water activity and salinity basis for the 3M Villa et al. (2018) counter-current DCMD workbook.  
**Decision:** A binary-NaCl thermodynamic basis is identified. No production property model or solver was changed.

## 1. Source composition and concentration basis

The selected workbook describes a feed containing 4 g/L NaCl. This is a binary aqueous NaCl solution, not IAPSO standard seawater.

For an initial conversion only, assume solution density = 1.000 kg/L:
- NaCl per litre of solution: 4.000 g.
- Approximate water mass per litre: 0.996 kg.
- NaCl molality: (4.000 / 58.44277) / 0.996 = approximately 0.06872 mol/kg water.

The density assumption is deliberately explicit. A source-reported solution density was not found in the reviewed workbook metadata. A more exact conversion must use measured or source-supported solution density at the relevant temperature.

## 2. Existing repository paths

### 2.1 Main thermodynamic path

`src/ai_water/md.py::seawater_water_activity` calls IAPWS-08 SeaWater using Reference-Composition Salinity. IAPWS R13-08 defines seawater as IAPSO Standard Seawater, whose solute is sea salt with a characteristic multi-ion composition. It is not a binary NaCl formulation.

Therefore, the default IAPWS-08 water-activity function must not be presented as a validated property model for the Villa 4 g/L NaCl feed. Its use for a synthetic binary NaCl solution would be a composition mismatch.

### 2.2 Current Villa comparison script

`scripts/validate_gdr_3m.py::_nacl_water_activity` uses the source-specific Keshavarzzadeh-style expression:

[
a_w = (1 - 0.5x - 10x^2)(1-x)
]

where (x) is NaCl mole fraction. The script converts 4 g/L to a mole fraction by assuming 1 kg/L solution density and calculates one constant value, approximately **0.998131**.

This is a legitimate reproduction of the selected source-model equation as a named scenario. It is not an independently verified binary-NaCl thermodynamic reference for the Villa experiment. The constant `water_activity_override` is then passed to the channel model, so it remains fixed across all cells even though the channel mass balance updates bulk feed salinity as water is removed.

If the override were simply removed, the current channel model would instead call IAPWS-08 standard-seawater activity. That would not solve the composition mismatch.

## 3. Independent NaCl thermodynamic evidence

### 3.1 Pitzer, Peiper & Busey (1984)

Pitzer, Peiper and Busey, *Thermodynamic Properties of Aqueous Sodium Chloride Solutions*, Journal of Physical and Chemical Reference Data 13 (1984), DOI 10.1063/1.555 expanded the NaCl equation of state from critically evaluated osmotic/activity data. The paper states a validity region of 273 K < T ≤ 573 K, pressure above saturation pressure and below 1 kbar, and 0 < molality ≤ 6 mol/kg.

For a binary NaCl solution, water activity is related to the osmotic coefficient by:

[
ln a_w = -2mM_wphi
]

where (m) is NaCl molality in mol/kg water, (M_w) is water molar mass in kg/mol, and (phi) is the NaCl osmotic coefficient. This is the preferred thermodynamic framework for a source-compatible binary NaCl pathway, provided the correct temperature-dependent Pitzer parameters and coefficient evaluation are implemented.

### 3.2 Independent tabulated check across temperature

The U.S. Department of Energy ONWI-473 technical report (1983), Table 3-1, reproduces measured and calculated water activities for NaCl. At 0.1 molal it gives:
- measured (a_w=0.9966) at 25 °C;
- calculated (a_w=0.9966) at 25 °C;
- calculated (a_w=0.9967) at 60 °C.

The report explains that water-activity temperature variation is small at moderate electrolyte concentration and describes the temperature-dependent osmotic-coefficient basis used by EQ3/EQ6. The table does not contain a direct 0.06872 molal entry, so the following estimate scales (ln a_w) from the 0.1 molal row in proportion to molality. This is a dilute-solution approximation, not a directly tabulated measurement.

At (m=0.06872) mol/kg, that scaling gives:
- approximately **0.997662 at 25 °C**;
- approximately **0.997731 at 60 °C**.

The Villa hot-feed range is 40–65 °C. The 60 °C value is directly within the DOE table's temperature range; 65 °C is supported by the broader Pitzer equation-of-state domain, but a numerical value at 65 °C should be generated from the temperature-dependent Pitzer parameters rather than extrapolated from the 60 °C row. The 20 and 30 °C cold-side temperatures are not the saline feed-side temperature; permeate is treated as fresh water in this simplified activity treatment.

### 3.3 Recent membrane-distillation correlation

A 2026 MD modelling paper reports the NaCl correlation:

[
a_w = 1 - 0.0312m - 0.0014m^2
]

At (m=0.06872) mol/kg this gives approximately **0.997849**. It is a useful independent screening correlation, but the article's accessible text does not establish a primary experimental validation for this specific 4 g/L, 40–65 °C condition. It is therefore not promoted above the Pitzer framework.

## 4. Numerical comparison at the Villa feed concentration

| Treatment | Approximate water activity | Evidence status |
|---|---:|---|
| Existing Keshavarzzadeh-style script equation | 0.998131 | Source-model equation; fixed override |
| 2026 MD NaCl molality correlation | 0.997849 | Published modelling correlation; screening only |
| DOE/Pitzer-based dilute scaling, 25 °C | 0.997662 | Approximation scaled from 0.1 m table value |
| DOE/Pitzer-based dilute scaling, 60 °C | 0.997731 | Approximation scaled from 0.1 m table value |

The Keshavarzzadeh value is higher by about 0.00040–0.00047 than the two independent NaCl screening estimates. In relative terms, it predicts a smaller water-activity depression (1 - (a_w)) by approximately 19–20%. The absolute difference in activity is small, but it affects the saline-side vapour pressure multiplicatively and should not be silently ignored in a model comparison.

These values are not a new validation result and should not be used to calibrate membrane permeance.

## 5. Axial salinity change

The current channel solver tracks feed salt mass and feed mass flow cell by cell, so its calculated bulk feed salinity rises as permeate is removed. However, when `water_activity_override` is set, the override bypasses that cellwise salinity change. The present Villa script therefore applies a constant activity even though its own salt-retention mass balance produces a changing feed concentration.

A future binary-NaCl pathway should:
1. Convert the workbook's 4 g/L initial feed concentration to molality using an explicit solution-density assumption or a source-reported density.
2. Carry salt mass and water mass separately through each axial control volume.
3. Recalculate local bulk molality from local salt and solvent masses.
4. Evaluate (a_w(T,m)) with the binary-NaCl Pitzer formulation or a separately declared screening correlation.
5. Keep membrane-interface concentration polarization separate from bulk axial concentration changes.
6. Keep permeate-side water activity at 1 only where fresh permeate composition is justified.
7. Validate temperature and concentration interpolation against published NaCl activity data before using the property path in quantitative comparison.

## 6. Applicability and implementation decision

| Candidate | Composition match | Temperature support | Decision |
|---|---|---|---|
| IAPWS-08 standard seawater | No: multi-ion standard seawater, not binary NaCl | 20–65 °C is within broad seawater range | Do not use for Villa NaCl feed |
| Keshavarzzadeh source equation | Binary NaCl source-model form | Used as source-model expression; not independently validated for this dilute Villa case | Preserve as named legacy/source-model scenario |
| Pitzer NaCl equation of state | Yes: binary NaCl | 273–573 K and 0–6 mol/kg | Preferred implementation framework |
| (a_w=1-0.0312m-0.0014m^2) | Yes: NaCl | Temperature independent in cited modelling paper | Screening/sensitivity only |
| DOE ONWI-473 dilute scaling | Yes: NaCl | Direct table at 25 and 60 °C for 0.1 m; target 0.0687 m estimated | Independent approximate check |

**No code changes are approved in this audit.** The preferred directly usable parameterization is the traceable extended-Hückel treatment of Partanen & Partanen (2020), which provides NaCl water-activity/osmotic-coefficient equations from 273.15 to 373.15 K and up to saturation. Partanen, Partanen & Vahteristo (2017) provide a traceable dilute-NaCl parameterization over 0–80 °C. Pitzer, Peiper & Busey (1984) remains the foundational broad-range NaCl equation-of-state source. The next implementation should be a separately tested binary-NaCl property function based on the temperature-dependent Partanen parameterization (or a fully evaluated Pitzer equivalent), with molality input and explicit parameter provenance. It should not overwrite IAPWS-08 standard-seawater behavior or the frozen Keshavarzzadeh source equation. The channel model needs an explicit selectable salinity-property strategy so that local bulk molality updates are reflected in local water activity.

Quantitative Villa model comparison and permeance fitting remain blocked by the separate flow-rate discrepancy and membrane-property gaps. This NaCl audit resolves only the thermodynamic-property selection question.

## Sources

1. Partanen, L.J. & Partanen, J.I. (2020). *Traceable Values for Activity and Osmotic Coefficients in Aqueous Sodium Chloride Solutions at Temperatures from 273.15 to 373.15 K up to the Saturated Solutions*. Journal of Chemical & Engineering Data, 65, 5226–5239. DOI: 10.1021/acs.jced.0c00402. https://acris.aalto.fi/ws/portalfiles/portal/53170593/acs.jced.0c00402.pdf
2. Partanen, J.I., Partanen, L.J. & Vahteristo, K.P. (2017). *Traceable Thermodynamic Quantities for Dilute Aqueous Sodium Chloride Solutions at Temperatures from (0 to 80) °C. Part 1*. Journal of Chemical & Engineering Data, 62, 2617–2632. DOI: 10.1021/acs.jced.7b00091.
3. Pitzer, K.S., Peiper, J.C. & Busey, R.H. (1984). *Thermodynamic Properties of Aqueous Sodium Chloride Solutions*. Journal of Physical and Chemical Reference Data, 13, 1–102. DOI: 10.1063/1.555709. https://srd.nist.gov/JPCRD/jpcrd239.pdf
4. INTERA Environmental Consultants (1983). *Geochemical Models Suitable for Performance Assessment of Nuclear Waste Storage: Comparison of PHREEQE and EQ3/EQ6*. ONWI-473, §3.2.1 and Table 3-1. https://lmpublicsearch.lm.doe.gov/lmsites/111832.pdf
5. IAPWS (2008). *Release on the IAPWS Formulation 2008 for the Thermodynamic Properties of Seawater*, R13-08. https://www.iapws.org/relguide/seawater.pdf
6. *Modeling and Performance Analysis of a Hybrid Forward Osmosis–Membrane Distillation System for Seawater Desalination* (2026), Membranes 16(4), 142. https://pmc.ncbi.nlm.nih.gov/articles/PMC13117153/
7. Keshavarzzadeh, A.H. (2020). *Design and bio-inspired optimization of direct contact membrane distillation for desalination based on constructal law*. Scientific Reports 10, 16790. DOI: 10.1038/s41598-020-73964-7.


## 7. Higher-priority temperature-dependent NaCl parameterization found

A stronger direct implementation candidate was located during final source checking: Partanen & Partanen (2020), *Traceable Values for Activity and Osmotic Coefficients in Aqueous Sodium Chloride Solutions at Temperatures from 273.15 to 373.15 K up to the Saturated Solutions*, DOI 10.1021/acs.jced.0c00402. The authors present traceable extended-Hückel equations for NaCl activity and water osmotic coefficients over 273.15–373.15 K and up to saturation. This covers the Villa feed-side temperature range (40–65 °C) and its dilute molality. It is therefore a better direct implementation source than relying on dilute scaling of the 1983 report table or the recent MD correlation.

Partanen, Partanen & Vahteristo (2017), DOI 10.1021/acs.jced.7b00091, is an additional traceable NaCl parameterization over 0–80 °C and is specifically framed for dilute solutions; the authors report agreement with experimental data at least up to 0.2 mol/kg. The Villa estimated initial molality (~0.0687 mol/kg) lies within that dilute range.

**Updated implementation recommendation:** use the 2020 Partanen parameterization as the primary NaCl activity/ osmotic-coefficient source, and the 2017 dilute parameterization as a cross-check. Retain Pitzer, Peiper & Busey (1984) as the broad-range thermodynamic foundation. The DOE table-scaled values above remain approximate cross-checks only; they are not the final property values to hard-code. Obtain the full parameter equations/coefficients from the paper and supporting information before implementation. No solver or property code was modified.


## 8. Calculated Partanen & Partanen (2020) activity values for all Villa hot-feed setpoints

The full open-access Partanen & Partanen (2020) article was inspected. It provides the exact extended-Hückel equations and temperature-dependent coefficients needed for the Villa hot-feed range. For NaCl, (I_m=m), (|z_+z_-|=1), (B=1.4), and:

[
b_1=0.0077+3.1853\times10^{-3}\Delta T-25.17\times10^{-6}(\Delta T)^2
]

[
b_2=0.01328-364.7\times10^{-6}\Delta T+2.7\times10^{-6}(\Delta T)^2
]

where (Delta T=T-273.15\,K), expressed numerically in kelvin (equivalently Celsius degrees relative to 0 °C). The temperature-specific Debye–Hückel parameter (alpha) is taken from the article's Table 1. The osmotic coefficient is evaluated from its Equation (2), then water activity from Equation (3):

[
\ln a_w=-2mM_w\phi
]

Using the provisional initial molality (m=0.06872\,\mathrm{mol\,kg^{-1}}), (M_w=0.018015\,\mathrm{kg\,mol^{-1}}), and the article's published (alpha), (b_1), and (b_2) values gives:

| Hot-feed temperature | Osmotic coefficient (phi) | Calculated (a_w) |
|---:|---:|---:|
| 40 °C | 0.937771 | 0.99768079 |
| 45 °C | 0.937308 | 0.99768193 |
| 50 °C | 0.936781 | 0.99768324 |
| 55 °C | 0.936178 | 0.99768472 |
| 60 °C | 0.935511 | 0.99768637 |
| 65 °C | 0.934779 | 0.99768818 |

These are model-calculated thermodynamic values from the published parameterization, not direct measurements of the Villa feed. Their precision is conditional on the provisional 1 kg/L density conversion. The initial molality should be recomputed if a source-supported NaCl-solution density is obtained.

The current Keshavarzzadeh-style fixed override (0.99813083) is higher by 0.000443–0.000450 across these six hot-side temperatures. It therefore predicts a smaller water-activity depression by approximately **19.1–19.4%** relative to the Partanen values. This comparison concerns only the saline-side activity multiplier; it is not a flux error estimate, because flux also depends on interface temperature, permeance, membrane transport, and heat-transfer closure.

**This is now the preferred initial bulk-feed activity calculation for Villa's six hot-side setpoints.** The next property step is to convert local axial feed salt/water mass inventories to molality and reevaluate the same equation per cell. That must remain separate from membrane-interface concentration polarization. No solver or production code has been changed.


## 9. Standalone binary-NaCl property function added (not solver-integrated)

A separate implementation has now been added:

- Module: `src/ai_water/nacl_properties.py`
- Tests: `tests/test_nacl_properties.py`
- Primary formulation: Partanen & Partanen (2020), Equations (2)–(3) and Table 1.
- Public functions: `debye_huckel_alpha(T_C)`, `osmotic_coefficient_nacl(T_C, m)`, `nacl_water_activity(T_C, m)`, and `nacl_molality_from_g_per_litre(g_L, solution_density_kg_L)`.

The module takes molality as its thermodynamic input. The separate concentration conversion helper requires an explicit solution density and does not infer one. The alpha parameter is linearly interpolated between the paper's 5 °C Table 1 entries; exact tabulated values are retained at the Villa setpoints 40, 45, 50, 55, 60 and 65 °C. The implementation API is conservatively bounded to 0–100 °C and 0–6 mol/kg.

The test file covers the six Villa setpoint alpha values, the six previously calculated osmotic-coefficient and activity reference values at 0.06872 mol/kg, the pure-water limit, activity bounds, monotonic decrease with molality, explicit-density conversion, interpolation, and invalid inputs.

**Verification limitation:** the new files were fetched back from GitHub and their contents verified. The execution environment could not clone the repository because outbound DNS/network access was unavailable, so the repository's pytest suite has **not** been run. Independent local equation checks reproduced the six expected Villa values and checked the activity trend/bounds, but these are not a substitute for running pytest in the repository environment.

**Integration status:** no imports, configuration fields, or call sites in `md_channel.py`, `md_channel_countercurrent.py`, or `scripts/validate_gdr_3m.py` were changed. The production solver still uses its existing fixed Villa activity override, and the new function is not yet connected to cellwise bulk molality or membrane-interface concentration polarization. The standalone function is a tested-in-design candidate, not yet a validated production property pathway. The separate flow-rate and membrane-property blockers remain unchanged.
