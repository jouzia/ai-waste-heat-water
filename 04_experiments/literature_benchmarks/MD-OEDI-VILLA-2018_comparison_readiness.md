# Villa et al. (2018): 3M Counter-Current DCMD Comparison-Readiness Assessment

DOI: 10.15121/1452747

## Decision

The 3M plate-and-frame counter-current DCMD workbook is the preferred next experimental dataset to assess for model comparison, ahead of Ameen et al. (2020). It is materially better documented: it contains 12 temperature-condition time series, measured inlet/outlet temperatures for both streams, and a Specifications worksheet with membrane and channel dimensions.

**It is not yet approved for quantitative model comparison.** The flow sensor channels contain invalid or physically inconsistent values, the nominal flow description must be resolved by stream, and the current model's membrane and NaCl property inputs are not all directly supplied by the workbook. No simulation or parameter fitting is performed by this assessment.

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
| Feed flow | GDR landing page describes 1 L/min | Nominal only; do not treat invalid sensor channels as validated measurements |
| Permeate flow | Workbook includes distillate-flow sensor channels, but recorded values include negative values and Inf | Not currently reliable; source flow specification and sensor conventions require resolution |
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
- Some flow sensor channels contain negative values or Inf. They must not be silently repaired or substituted.

The HAC intervals in the condition summary describe time-series regression uncertainty in the cumulative-volume slope. They are not replicate-to-replicate experimental uncertainty or instrument uncertainty.

## Current model compatibility

### Reduced-order axial channel model

The model requires stream inlet temperatures and mass-flow rates, membrane area, membrane permeance, membrane thermal conductivity, membrane thickness, and feed/permeate heat-transfer coefficients. The workbook supplies measured stream temperatures, membrane area/thickness, and channel geometry. It does not yet provide a fully defensible pair of stream mass-flow rates or every membrane transport property required by the current model.

### Wyon coupled channel/surface model

The model requires stream temperatures and velocities, channel hydraulic diameter and length, membrane thermal conductivity/thickness/pore radius/porosity, and a compatible salinity basis. Channel length, width and height are documented, so hydraulic diameter and cross-section can be derived with an explicit rectangular-channel assumption. However, the flow-sensor anomaly prevents validated velocities until the nominal flow basis and both stream flow rates are resolved. Membrane thermal conductivity is not established by the workbook. The workbook's 4 g/L NaCl feed must not be silently passed through a natural-seawater salinity/activity model.

## Allowed use now

1. Preserve the 631-row source-linked time series and the 12 derived condition-level flux summaries.
2. Use the four measured temperature channels as source data after row-level quality checks.
3. Use the dataset for flow-sensor provenance investigation, model-input mapping, and sensitivity planning.
4. Treat the 20 °C and 30 °C cold-side groups as potential held-out/development partitions only after the data quality and flow interpretation are resolved.
5. Keep the source workbook checksum, CC BY 4.0 attribution, row locators, and transformation records.

## Blocking items before quantitative comparison

1. Resolve the exact nominal feed and permeate flow-rate specifications from the workbook's Specifications sheet and GDR metadata.
2. Explain the negative and infinite flow-sensor readings from the original sensor columns and workbook notes; do not repair them without evidence.
3. Establish source-supported membrane thermal conductivity and the membrane transport parameterization required by the chosen model.
4. Select an NaCl-compatible water-activity/property treatment. Do not use a natural-seawater correlation as if it were validated for this NaCl dataset.
5. Recompute any derived channel velocity and hydraulic diameter with explicit geometry assumptions and unit conversions.
6. Freeze the condition-level development/held-out split before any parameter fitting.

## Final classification

- Dataset: preferred next quantitative-validation candidate.
- 12 condition-level flux targets: extracted reproducibly from source time series.
- Row-level measurements: 631 source-linked records.
- Numerical stream temperatures: available in workbook time series.
- Channel geometry: available in Specifications sheet.
- Quantitative model comparison: blocked pending flow-rate/sensor resolution and model-specific membrane/NaCl property inputs.
- Parameter fitting approved: no.
- Production solver changes authorized: no.

This assessment promotes Villa 3M only as the next dataset to investigate. It does not claim that the dataset has already validated the model.
