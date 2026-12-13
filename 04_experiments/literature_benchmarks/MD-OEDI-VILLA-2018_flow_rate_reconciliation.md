# Villa 3M DCMD Workbook: Flow-Rate and Channel-Geometry Reconciliation

Source: Villa et al. (2018), GDR/NREL, DOI 10.15121/1452747  
Workbook: `3M 0.2 Micron Plate and Frame Countercurrent DCMD.xls`  
Source workbook SHA-256: `5b80da45f991a8572a8a77372535cf0ba3dc40eb46a3c32c58e09e9d608dd8bb`

## Purpose

Resolve the 1 LPM nominal flow description against the raw time-series flow channels before using the Villa 3M case as a quantitative DCMD benchmark.

The original GitHub Actions artifact `gdr-villa-3m-countercurrent` (artifact ID 11829345287) was downloaded and its raw workbook plus all 12 worksheet CSV exports were inspected. The artifact contains the original workbook and extracted worksheets. No source values were edited.

## Finding 1 — each condition sheet declares both process-stream flows as 1.0 LPM

In all 12 temperature-condition worksheets, the static calculation block contains the following labels and values:

- `Measured Feed Flow Rate = 1.0 LPM`
- `Measured Distillate Flow Rate = 1.0 LPM`

The values appear in the exported worksheet block at columns CO:CQ, Excel rows 4–5. The same block calculates separate mass-flow rates using the workbook's temperature-dependent pure-water density function and calculates velocities using the workbook geometry. These are explicit workbook-declared operating values, not values inferred from the GDR landing-page title alone.

The GDR landing page independently describes the selected 3M workbook as a 1 LPM, 4 g/L NaCl experiment. It does not, by itself, state which stream(s) the 1 LPM applies to. The workbook's two explicit labels resolve that scope for its static calculation block.

## Finding 2 — the time-series flow channels do not agree with the static 1.0 LPM values

Across the 631 extracted time-series records:

| Raw time-series column | Finite records | Sign / value summary | Treatment |
|---|---:|---|---|
| MD Feed Flowrate (High) [LPM] | 631 | All negative; median -0.603429 LPM (absolute median 0.603429 LPM, 39.66% below the static 1.0 LPM value); range -0.611687 to -0.596159 | Preserve signed raw values. A consistent negative sign may encode direction, but the workbook does not document the sign convention. Magnitude is not equal to the static 1.0 LPM declaration. |
| MD Distillate Flowrate (High) [LPM] | 631 | All positive; median +0.424809 LPM (57.52% below the static 1.0 LPM value); range +0.407957 to +0.430598 | Preserve raw values. The magnitude is not equal to the static 1.0 LPM declaration. |
| MD Feed Flowrate (Low) [LPM] | 0 finite; 631 `Inf` | Non-finite throughout | Unusable as a numerical flow series. Preserve `Inf`; do not replace it. |
| MD Distillate Flowrate (Low) [LPM] | 0 finite; 631 `Inf` | Non-finite throughout | Unusable as a numerical flow series. Preserve `Inf`; do not replace it. |
| MD Heating Flowrate [LPM] | 631 | Median +1.256305 LPM; all positive | Separate heating-loop channel; do not substitute for membrane feed flow. |
| MD Cooling Flowrate [LPM] | 631 | Median -0.177115 LPM; all negative | Separate cooling-loop channel; do not substitute for membrane distillate flow. |

The corresponding second measurement block repeats the high-flow sensor values as `Feed Flowrate (LPM)` and `Distillate Flowrate (LPM)`. The repeated columns are not independent measurements.

The raw high-flow signs are internally consistent by stream, so negative feed readings must not automatically be called sensor failure; they may encode direction. However, the absolute sensor readings remain materially different from the workbook's static 1.0 LPM feed and distillate values. No calibration, scaling, sensor range, or signed-direction explanation was found in the exported workbook notes. Therefore the time-series sensor channels cannot currently supersede the explicitly labelled static flow inputs.

## Finding 3 — the workbook provides spacer-aware geometry and two hydraulic-diameter methods

The Specifications worksheet reports:

| Geometry item | Value |
|---|---:|
| Channel length | 1.04 m |
| Channel width | 0.222 m |
| Channel height | 0.0018 m |
| Spacer | Diamond mesh |
| Spacer mesh length | 0.016 m |
| Spacer mesh width | 0.0108 m |
| Filament diameter | 0.0009 m |
| Spacer porosity | 0.921035 |
| Flow area, neglecting spacer | 0.0003996 m² |
| Flow perimeter, neglecting spacer | 0.4476 m |
| Hydraulic diameter, neglecting spacer | 0.00357105 m |
| Hydraulic diameter, porosity method | 0.00251982 m |
| Membrane area | 0.23088 m² |

The sheet also lists membrane porosity (85%) and mean pore radius (0.59 µm) with the explicit note `not used in calculation`. The spacer porosity of approximately 92.10% is a separate geometric quantity and must not be confused with membrane porosity.

The two hydraulic diameters are method-dependent workbook outputs. Do not silently choose one. A model comparison must state whether it uses the clear-channel perimeter method or the spacer-porosity method, and must test the alternative as a geometry sensitivity if the selected correlation requires hydraulic diameter.

## Condition-level flow declarations

The 12 sheets all repeat 1.0 LPM for both feed and distillate streams. Their workbook-calculated mass flow rates differ slightly with temperature because the sheet applies its pure-water density function. The workbook-calculated velocities are constant across the conditions:

| Sheet | Feed mass flow (kg/s) | Distillate mass flow (kg/s) | Velocity, neglecting spacer (m/s) | Velocity, porosity method (m/s) |
|---|---:|---:|---:|---:|
| 20-40 | 0.016529177188 | 0.016634671463 | 0.041708375042 | 0.045284234299 |
| 20-45 | 0.016498235035 | 0.016632794986 | 0.041708375042 | 0.045284234299 |
| 20-50 | 0.016462632547 | 0.016632487203 | 0.041708375042 | 0.045284234299 |
| 20-55 | 0.016425139892 | 0.016638493120 | 0.041708375042 | 0.045284234299 |
| 20-60 | 0.016383842370 | 0.016632522379 | 0.041708375042 | 0.045284234299 |
| 20-65 | 0.016344922460 | 0.016630047761 | 0.041708375042 | 0.045284234299 |
| 30-40 | 0.016532946640 | 0.016588665039 | 0.041708375042 | 0.045284234299 |
| 30-45 | 0.016499033918 | 0.016583841568 | 0.041708375042 | 0.045284234299 |
| 30-50 | 0.016459570732 | 0.016586990379 | 0.041708375042 | 0.045284234299 |
| 30-55 | 0.016426807736 | 0.016587943380 | 0.041708375042 | 0.045284234299 |
| 30-60 | 0.016388690489 | 0.016590432343 | 0.041708375042 | 0.045284234299 |
| 30-65 | 0.016342945747 | 0.016592144175 | 0.041708375042 | 0.045284234299 |

Values are transcribed from the workbook's static calculation block, not recalculated from the anomalous high/low sensor columns.

## Recommended model-input policy

1. Record 1.0 LPM for both streams as the **workbook-declared nominal/measured input** for the primary reconstruction, with a provenance note that the static block labels both streams “Measured”.
2. Do not replace those values with the high-flow sensor medians. Keep the signed sensor series as a separate diagnostic dataset.
3. Do not use the low-flow sensor channels; they are `Inf` for all 631 records.
4. Do not treat heating/cooling-loop channels as membrane feed/distillate flow.
5. Add a flow uncertainty/sensitivity case using the absolute high-flow sensor magnitudes only if a traceable interpretation is established. Until then, show them as an unresolved diagnostic, not a physical alternative boundary condition.
6. Use measured stream temperatures from each time-series sheet, not nominal sheet labels.
7. Record both workbook hydraulic-diameter definitions and keep the selected correlation/geometry method explicit.
8. Do not begin parameter fitting. The membrane thermal conductivity/permeance and NaCl-compatible property treatment still require independent, traceable justification.

## Readiness decision

The flow-rate investigation found a usable workbook-declared baseline of 1.0 LPM for each process stream and documented spacer-aware geometry. This improves the input record but does **not** close the flow measurement discrepancy: the raw high-flow channels disagree in magnitude and the low-flow channels are non-finite. The 1 LPM values can be used for a clearly labelled source-workbook reconstruction, but should not be represented as independently corroborated by the time-series sensors.

Quantitative model comparison remains blocked pending a documented treatment of the flow-channel discrepancy and defensible membrane transport and NaCl property inputs. No model run or parameter fitting is authorized by this audit.

## Provenance and reproducibility

- Original workbook SHA-256: `5b80da45f991a8572a8a77372535cf0ba3dc40eb46a3c32c58e09e9d608dd8bb`.
- Workflow artifact ID: `11829345287`.
- Row-level ledger: 631 records across 12 condition sheets.
- Source landing page: https://gdr.openei.org/submissions/1016
- Licence: CC BY 4.0. Attribute Villa et al. (2018), link the licence, and identify these reconciliation calculations as modifications/analysis.
