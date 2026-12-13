# Villa et al. (2018): 3M Counter-Current DCMD Comparison-Readiness Assessment

DOI: 10.15121/1452747

## Decision

The 3M plate-and-frame counter-current DCMD workbook is the preferred next experimental dataset to assess for model comparison, ahead of Ameen et al. (2020). It is materially better documented: it contains 12 temperature-condition time series, measured inlet/outlet temperatures for both streams, and a Specifications worksheet with membrane and channel dimensions.

**It is not yet approved for quantitative model comparison.** All 12 condition sheets explicitly declare 1.0 L/min for both feed and distillate in their static calculation blocks, but the time-series high-range sensor channels report different magnitudes and the low-range channels contain Inf throughout. The sensor sign convention and disagreement remain unresolved. The current model's membrane and NaCl property inputs are also not all directly supplied by the workbook. No simulation or parameter fitting is performed by this assessment.

## Why this dataset is preferred over Ameen

- Publicly accessible GDR/NREL workbook under CC BY 4.0.
- One 3M polypropylene plate-and-frame counter-current DCMD configuration can be isolated from the multi-configuration repository.
- Twelve condition sheets cover cold-side nominal setpoints of 20 and 30 °C and hot-side nominal setpoints of 40, 45, 50, 55, 60 and 65 °C.
- The workbook provides time-series measurements of cumulative distillate volume and runtime; the flux target can be derived from the measured volume slope divided by the documented membrane area.
- The row-level extraction contains 631 source-linked records across the 12 condition sheets.
- The selected workbook contains measured feed and distillate inlet/outlet temperatures, unlike the Ameen article's published 2020 text, which reports that temperatures were measured but does not provide the run-level numerical series.

## Source-documented inputs

| Input | Source record | Assessment |
|---|---|---|
| Configuration | 3M plate-and-frame counter-current DCMD | Known |
| Working solution | 4 g/L NaCl | Known nominal condition |
| Membrane material/model | 3M, 0.2 µm, polypropylene | Provisional source identity; retain workbook audit's Theoretical-sheet label conflict |
| Membrane thickness | 110 µm | Reported in Specifications sheet |
| Membrane area | 0.23088 m² | Reported in Specifications sheet |
| Channel length | 1.04 m | Reported in Specifications sheet |
| Channel width | 0.222 m | Reported in Specifications sheet |
| Channel height | 0.0018 m | Reported in Specifications sheet |
| Porosity | 85% | Listed but marked as not used in its calculation; provenance/applicability must be checked before use |
| Mean pore radius | 0.59 µm | Listed but marked as not used in its calculation; verify manufacturer definition before use |
| Cold-side setpoint groups | 20 and 30 °C | Nominal worksheet labels; use measured temperatures for comparisons |
| Hot-side setpoint groups | 40–65 °C | Nominal worksheet labels; use measured temperatures for comparisons |
| Stream inlet/outlet temperatures | Four measured temperature channels in each time series | Available as raw workbook measurements; use extracted row-level values, not setpoint labels |
| Feed flow | Every condition sheet's static calculation block: “Measured Feed Flow Rate” = 1.0 LPM | Workbook-declared baseline; high-range time-series sensor has median -0.603429 LPM and unresolved sign/magnitude discrepancy |
| Distillate flow | Every condition sheet's static calculation block: “Measured Distillate Flow Rate” = 1.0 LPM | Workbook-declared baseline; high-range time-series sensor has median +0.424809 LPM and unresolved magnitude discrepancy; low-range sensor is Inf throughout |
| Flux | Derived from cumulative distillate volume versus runtime | Reproducible derived target; not an author-tabulated instantaneous flux series |

## Data integrity and known anomalies

The workbook audit records:
- 631 extracted time-series rows across 12 temperature sheets.
- 20–129 time points per condition.
- Cumulative-volume traces with R² approximately 0.985–0.999.
- OLS-derived condition fluxes approximately 2.14–10.53 L m⁻² h⁻¹.
- Theoretical-sheet flux values match the OLS-derived values to displayed precision; this is a same-workbook arithmetic cross-check, not an independent measurement.
- A conflicting “CLARCOR QL822” label occurs in the Theoretical worksheet, while the workbook filename and Specifications sheet identify 3M polypropylene.
- A constant 42.0 LMH field and a near-zero signed flux field are inconsistent with the cumulative-volume-derived flux and are excluded.
- The workbook's static calculation block declares 1.0 LPM for both feed and distillate streams in all 12 condition sheets. The block also calculates temperature-dependent mass flow and two channel-velocity estimates. These are explicit workbook-declared values, but they are not corroborated by the time-series sensor channels.\n- Across 631 time-series records, the high-range feed channel is negative throughout (median -0.603429 LPM; absolute magnitude 39.66% below 1.0 LPM), the high-range distillate channel is positive throughout (median +0.424809 LPM; 57.52% below 1.0 LPM), and both low-range channels are Inf throughout. The consistent signs may encode flow direction; no documented sign convention or calibration resolves why the magnitudes differ from 1.0 LPM. Preserve all raw values; do not silently repair or substitute them.\n- The Specifications sheet also provides diamond-mesh spacer geometry, spacer porosity 0.921035, and hydraulic diameters of 0.00357105 m (neglecting spacer) and 0.00251982 m (porosity method). These are alternative calculation methods, not interchangeable constants.

The HAC intervals in the condition summary describe time-series regression uncertainty in the cumulative-volume slope. They are not replicate-to-replicate experimental uncertainty or instrument uncertainty.

## Current model compatibility

### Reduced-order axial channel model

The model requires stream inlet temperatures and mass-flow rates, membrane area, membrane permeance, membrane thermal conductivity, membrane thickness, and feed/permeate heat-transfer coefficients. The workbook supplies measured stream temperatures, membrane area/thickness, and channel geometry. The static calculation block provides a source-declared 1.0 LPM baseline for each stream and corresponding temperature-dependent mass-flow rates. However, the raw sensor channels conflict in magnitude and their sign/calibration basis is undocumented. Every membrane transport property required by this implementation is not supplied.

### Wyon coupled channel/surface model

The model requires stream temperatures and velocities, channel hydraulic diameter and length, membrane thermal conductivity/thickness/pore radius/porosity, and a compatible salinity basis. Channel length, width and height are documented, so hydraulic diameter and cross-section can be derived with an explicit rectangular-channel assumption. The workbook supplies two hydraulic-diameter definitions and velocities for the 1.0 LPM baseline: 0.0417084 m/s neglecting spacer and 0.0452842 m/s using the spacer-porosity method. The selected hydraulic-diameter/velocity method must be explicit; the sensor-derived alternative remains unresolved. Membrane thermal conductivity is not established by the workbook. The related literature provides PP solid-polymer conductivity correlations, but effective porous-membrane conductivity depends on porosity, pore-gas conductivity, and the selected mixing model. The workbook mislabels 0.59 µm as mean pore radius; Turchi et al. (2017) Table 4 and Tilton & DeCaluwe (2018) Table 2 identify it as bubble-point pore diameter. The manufacturer definition is now resolved, but a mean pore radius/pore-size distribution remains unavailable for a Wyon pore-radius input. The workbook's 4 g/L NaCl feed must not be silently passed through a natural-seawater salinity/activity model.

## Allowed use now

1. Preserve the 631-row source-linked time series and the 12 derived condition-level flux summaries.
2. Use the four measured temperature channels as source data after row-level quality checks.
3. Use the workbook-declared 1.0 LPM per stream as a clearly labelled baseline input for reconstruction planning; preserve the high-/low-range sensor records separately as unresolved diagnostics.\n4. Use the two documented hydraulic-diameter/velocity methods as an explicit geometry sensitivity, not as an unqualified single value.
5. Treat the 20 °C and 30 °C cold-side groups as potential held-out/development partitions only after the data quality and flow interpretation are resolved.
6. Keep the source workbook checksum, CC BY 4.0 attribution, row locators, and transformation records.

## Blocking items before quantitative comparison

1. Resolve the discrepancy between the static 1.0 LPM feed/distillate declarations and the high-range time-series sensor magnitudes; establish the sensor calibration and sign convention, or explicitly retain the static workbook values as baseline inputs with a documented limitation.
2. Explain the negative and infinite flow-sensor readings from the original sensor columns and workbook notes; do not repair them without evidence.
3. Use 0.59 µm only as bubble-point pore diameter, not mean pore radius; obtain pore-size distribution/mean-flow-pore data if required. Establish exact 3M membrane thermal/permeance properties, or retain explicit literature/model-form bounds without describing them as measured. See `MD-OEDI-VILLA-2018_membrane_property_audit.md`.
4. Select an NaCl-compatible water-activity/property treatment. Do not use a natural-seawater correlation as if it were validated for this NaCl dataset.
5. Select and document one hydraulic-diameter method for the primary run, and retain the alternative method as a geometry sensitivity.
6. Freeze the condition-level development/held-out split before any parameter fitting.

## Final classification

- Dataset: preferred next quantitative-validation candidate.
- 12 condition-level flux targets: extracted reproducibly from source time series.
- Row-level measurements: 631 source-linked records.
- Numerical stream temperatures: available in workbook time series.
- Channel geometry: available, including spacer details and two hydraulic-diameter methods.
- Quantitative model comparison: blocked pending a documented flow-channel discrepancy treatment and model-specific membrane/NaCl property inputs.
- Parameter fitting approved: no.
- Production solver changes authorized: no.

See the companion flow-rate reconciliation: `MD-OEDI-VILLA-2018_flow_rate_reconciliation.md`. The 1.0 LPM static values provide a usable workbook-declared baseline, but do not resolve the conflicting sensor channels. The companion membrane-property audit concludes that exact 3M effective conductivity and permeance are not reported, and that the pore-radius definition conflicts between workbook and related GRC literature. The current 0.0551 W m⁻¹ K⁻¹ value is a legacy parallel-rule estimate using a high PP solid conductivity input, not a measured 3M property. The pore metric is now correctly identified as bubble-point diameter, but no mean pore radius or exact 3M vapour permeance has been found. This assessment promotes Villa 3M only as the next dataset to investigate. It does not claim that the dataset has already validated the model.


### 2026-12-13 membrane-source correction

The pore-value label ambiguity is no longer an open question: the U.S. Bureau of Reclamation DWPR Report 209, Table 2, explicitly identifies the 3M 0.2 µm membrane's 0.59 µm value as bubble-point pore diameter. The workbook's “Mean pore radius” label is incorrect. This does **not** provide the mean pore radius needed by the Wyon transport input. See `MD-OEDI-VILLA-2018_membrane_property_audit.md` for the source reconciliation. Exact 3M vapour permeance remains unavailable, and no quantitative comparison or fitting is approved.

The Bureau of Reclamation report also gives fitted tortuosity values for the same nominal 3M 0.2 µm membrane in a separate modified-SEPA screening campaign. These are external sensitivity evidence only, not Villa-specific measured properties; see the membrane-property audit for the values and limitations.


### 2026-12-13 binary NaCl thermodynamic-property audit

The Villa feed is 4 g/L binary NaCl, not IAPSO standard seawater. The main IAPWS-08 seawater activity path is therefore not a composition-matched property model for this benchmark. The current comparison script uses the Keshavarzzadeh-style NaCl water-activity expression, yielding approximately 0.998131 under its 1 kg/L density assumption, but applies it as a fixed override throughout the channel. It therefore does not reflect the cellwise increase in bulk feed molality already calculated by the channel mass balance.

An independent NaCl thermodynamic basis has been identified. Pitzer, Peiper & Busey (1984) provide a binary-NaCl equation-of-state framework valid from 273 K to 573 K and 0–6 mol/kg. The DOE ONWI-473 report provides a temperature-dependent osmotic-coefficient basis and tabulated NaCl water activities at 25 and 60 °C. At the estimated initial molality 0.06872 mol/kg, dilute scaling of its 0.1 molal table entries gives approximate activities 0.997662 (25 °C) and 0.997731 (60 °C); these are estimates, not directly tabulated measurements. A 2026 MD correlation gives 0.997849 at the same estimated molality. The Keshavarzzadeh value is thus higher by roughly 0.0003–0.0005.

Preferred future path: implement a separate temperature-dependent binary-NaCl Pitzer activity function and recalculate it from local bulk molality in each axial cell. Do not replace IAPWS-08 standard-seawater behavior or alter the frozen Keshavarzzadeh source equation. No production code, solver, or fitting changes were made. Full audit: `MD-OEDI-VILLA-2018_NaCl_thermodynamic_property_audit.md`.

The final source check identified a stronger implementation source than the DOE table scaling: Partanen & Partanen (2020), DOI 10.1021/acs.jced.0c00402, provide traceable NaCl activity and osmotic-coefficient equations from 273.15 to 373.15 K and up to saturation. Partanen et al. (2017), DOI 10.1021/acs.jced.7b00091, provide a dilute NaCl parameterization from 0–80 °C that covers the estimated Villa feed molality (~0.0687 mol/kg). These are now the preferred implementation/cross-check sources; the Pitzer 1984 equation of state remains foundational. The earlier DOE/Pitzer dilute-scaled values remain approximate cross-checks, not constants to hard-code.

Partanen & Partanen (2020) equations have now been evaluated at all six Villa hot-feed setpoints using the provisional initial molality 0.06872 mol/kg (1 kg/L solution-density assumption). Calculated water activities are 0.99768079, 0.99768193, 0.99768324, 0.99768472, 0.99768637, and 0.99768818 at 40, 45, 50, 55, 60, and 65 °C, respectively. The current fixed Keshavarzzadeh override 0.99813083 is higher by 0.000443–0.000450. This remains a thermodynamic property calculation, not a flux error estimate or validation result. The density assumption must be replaced if a source-supported NaCl solution density is recovered.


### 2026-12-13 standalone NaCl property-function implementation update

The preferred Partanen & Partanen (2020) binary-NaCl property function has now been added as an isolated module at `src/ai_water/nacl_properties.py`, with a dedicated test file at `tests/test_nacl_properties.py`. It accepts local molality and temperature, computes the water osmotic coefficient and water activity, and provides a separate g/L-to-molality helper that requires an explicit solution density.

This is a standalone property implementation only. It has **not** been connected to `md_channel.py`, `md_channel_countercurrent.py`, or the Villa comparison script. The existing fixed Keshavarzzadeh override remains active in the comparison script, and local cellwise molality is not yet passed to the new function. The dedicated test file was executed in GitHub Codespaces with Python 3.14.2 and pytest 9.2.0: **23 tests passed, 0 failed** (`python -m pytest tests/test_nacl_properties.py -v`, 0.08 s). This confirms the standalone function's encoded reference values and tested input/behaviour constraints, but does not validate solver integration or experimental flux agreement. The overall comparison-readiness decision is unchanged: quantitative comparison and parameter fitting remain blocked by unresolved flow-rate and membrane-property issues, as well as pending property-function integration.
