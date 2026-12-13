# GDR 3M DCMD workbook audit and extraction record

Audit date: 2026-10-11

## Source and provenance

- Dataset: Villa et al. (2018), *Membrane Specifications for Multi-Configuration Membrane Distillation Model*.
- DOI: https://doi.org/10.15121/1452747
- GDR source page: https://gdr.openei.org/submissions/1016
- Workbook: `3M 0.2 Micron Plate and Frame Countercurrent DCMD.xls`
- Source download URL: https://gdr.openei.org/files/1016/Countercurrent%20DCMD%203M%200.231m%5E2%201%20LPM%204g%20NaCl_08.11.2017.xls
- Licence: CC BY 4.0; attribute the dataset, link the licence, and state modifications.
- File size: 13,192,704 bytes.
- SHA-256: `5b80da45f991a8572a8a77372535cf0ba3dc40eb46a3c32c58e09e9d608dd8bb`
- Retrieval/inspection artifact: GitHub Actions artifact `gdr-villa-3m-countercurrent`, latest run ID `38426375700`, artifact ID `11829345287`, SHA-256 `4589fe2907e751a80316dcafd0c4fdfe8d2c8aa4703e185afb800a37ab7fb956`, retained until 2027-01-11; contains the raw workbook, worksheet CSV exports, row-level observation ledger (631 rows), and manifests. The raw workbook and generated ledger are not committed to git; the extraction code and workflow are committed.
- Derived flux summary: `04_experiments/literature_benchmarks/MD-OEDI-VILLA-2018_3M_flux_summary.csv`.

## Workbook structure

The workbook contains 12 time-series sheets (`20-40`, `20-45`, `20-50`, `20-55`, `20-60`, `20-65`, `30-40`, `30-45`, `30-50`, `30-55`, `30-60`, `30-65`), plus `Specifications` and `Theoretical`. It does not contain a worksheet literally named `Data`, despite the GDR landing-page description of a general `Data` worksheet. The first number in each condition label is the nominal cold-side setpoint (20 or 30 °C); the second is the nominal hot-feed setpoint (40–65 °C). Use measured temperatures, not nominal labels, in model comparisons.

The `Specifications` worksheet identifies the membrane as 3M, model 0.2 micron, polypropylene, thickness 110 μm, membrane area 0.23088 m², channel length 1.04 m, width 0.222 m, and channel height 0.0018 m. It also reports diamond-mesh spacer geometry (mesh 0.016 m × 0.0108 m; filament diameter 0.0009 m), spacer porosity 0.921035, and two hydraulic-diameter estimates: 0.00357105 m neglecting spacer and 0.00251982 m by the porosity method. It lists membrane porosity 85% and a pore value of 0.59 μm (labelled “Mean pore radius”) but marks those membrane properties as not used in its calculation. The related NREL/CSM GRC manufacturer-property table lists the same 0.59 μm figure as “Bubble Point Pore Diameter” (footnote 2); this radius-versus-diameter/property-definition conflict is unresolved. See `04_experiments/literature_benchmarks/MD-OEDI-VILLA-2018_membrane_property_audit.md`. The GDR page describes a nominal 1 L/min flow and 4 g/L NaCl. Each of the 12 condition sheets' static calculation blocks explicitly labels both the measured feed flow and measured distillate flow as 1.0 LPM; these workbook-declared values are not corroborated by the separate time-series high-range sensor magnitudes.

## Row-level observation ledger

The workflow now exports `artifacts/gdr_villa_exports/observation_ledger.csv` with **631 rows across 12 condition sheets** and checks that the source SHA-256 matches the audited workbook, the ledger has exactly 631 rows, all 12 conditions are present, and each OLS-derived flux can be independently recomputed from the ledger. The maximum absolute difference against the generated condition-level summary is `4.82 × 10⁻⁹ L m⁻² h⁻¹`. Each row records the source DOI, workbook name, workbook SHA-256, worksheet, one-based Excel row, runtime, cumulative distillate volume, measured inlet/outlet temperatures, and selected raw flow/sensor values. Raw non-finite flow values such as `Inf` are preserved as text and not repaired. The `Theoretical` worksheet is excluded. The artifact is reproducible from the public CC BY 4.0 source with `scripts/download_gdr_villa.py` and `scripts/extract_gdr_villa_observation_ledger.py`; the current artifact is temporary (14-day retention), so the source download and extraction scripts remain the durable provenance path.

## Extraction method

1. Downloaded the original workbook and recorded the SHA-256 checksum above.
2. Exported worksheets to CSV using `xlrd` for inspection; the original XLS remains the source of record.
3. For each temperature sheet, selected rows with numeric `Runtime (hr)` and `MD Distillate Volume [L]` in the first measurement block. The actual observations are cumulative volume and time; the workbook's precomputed flux fields were not treated as observations.
4. Fit ordinary least squares to cumulative distillate volume versus runtime over each worksheet's available time-series rows. Divided the fitted volume rate by 0.23088 m² to obtain a derived volumetric flux in L m⁻² h⁻¹.
5. Calculated a Newey–West/HAC slope standard error with a Bartlett kernel and lag (L=lfloor4(n/100)^{2/9}floor), bounded to the available sample. The approximate 95% interval in the summary CSV is a time-series regression interval only; it is **not** measurement uncertainty or replicate-to-replicate uncertainty.
6. Preserved worksheet row ranges, time span, cumulative-volume endpoints, actual average inlet/outlet temperatures, fit diagnostics, source checksum, and a separate cross-check against the `Theoretical` sheet.

## Recomputed ledger-to-summary consistency check

After the row-level artifact was generated, a separate calculation recomputed an ordinary-least-squares slope of cumulative distillate volume versus runtime for each of the 12 worksheets, divided by the documented 0.23088 m² membrane area, and compared the result with the committed condition-level summary. All 12 values matched to within **4.82 × 10⁻⁹ L m⁻² h⁻¹** absolute difference. This confirms arithmetic consistency between the row-level CSV and the summary extraction; it is not an independent measurement, replicate check, or model validation because both are derived from the same workbook.

## Findings and anomalies requiring explicit treatment

- The 12 worksheets contain 20–129 time points each, with zero nonzero alarm flags in the selected time-series rows.
- The cumulative-volume trends are close to linear ((R^2) approximately 0.985–0.999). Derived average fluxes range from about 2.14 to 10.53 L m⁻² h⁻¹ across the 12 nominal conditions.
- The OLS-derived flux matches the `Theoretical` worksheet's summary flux to the displayed precision for all 12 conditions. This shows that the summary value is derived from the same cumulative-volume trace; it is **not an independent observation** and must not be counted as a second validation point.
- The `Theoretical` worksheet's note identifies “CLARCOR QL822” while the workbook filename and `Specifications` worksheet identify a 3M polypropylene membrane. Treat the Theoretical-sheet manufacturer note as a provenance conflict; use the source landing page and Specifications sheet for the provisional membrane identity, and do not use the conflicting note as a model input.
- The time-series sheets include a note such as `20C/40C 0.4LMH`, a `Flux (LMH)` column that is constant at 42.0, and an `MD Water Flux [LMH]` column with near-zero signed values. These do not agree with the cumulative-volume-derived flux and are excluded from the observation target. Do not “correct” them by inserting a decimal point or assuming a unit conversion.
- The static calculation block in every condition sheet declares both measured feed and measured distillate flow as 1.0 LPM, and calculates mass-flow rates and velocities from those values. The high-range time-series feed sensor is negative throughout (median -0.603429 LPM) while the high-range distillate sensor is positive throughout (median +0.424809 LPM); both low-range sensor channels are `Inf` throughout. The signed high-range readings may encode direction, but their magnitudes conflict with the static 1.0 LPM values and the workbook does not document the calibration/sign convention. Preserve all raw values; use the static 1.0 LPM values only as an explicitly labelled workbook-declared baseline, not as independently corroborated sensor measurements.
- The `Theoretical` worksheet contains calculated values and stale/conflicting labels. It is retained only as a processing cross-check, not as raw data.

## Validation status

**Primary time-series observations have been extracted for 12 candidate operating conditions.** This advances data availability but does not yet constitute model validation. Before using these cases quantitatively, the model must be configured with the correct membrane properties, flow arrangement, measured boundary temperatures, and defensible channel heat-transfer coefficients. Freeze a development/held-out split by operating condition before fitting. The two cold-side setpoint groups (20 °C and 30 °C) are a candidate split, not yet a formally frozen validation design.

The raw workbook and the derived summary are CC BY 4.0 material; the summary is a transformed extraction. Cite Villa et al. (2018), preserve the source checksum, and identify the regression/uncertainty transformations.


## 2026-12-13 membrane pore-value source correction

The earlier audit treated the workbook's “Mean pore radius” label and the related GRC manufacturer's “Bubble Point Pore Diameter” definition as unresolved. A second independent source now settles the manufacturer definition: Tilton & DeCaluwe (2018), U.S. Bureau of Reclamation DWPR Report 209, Table 2, explicitly gives 0.59 µm as the **bubble-point pore diameter** for the 3M 0.2 µm polypropylene membrane, with 110 µm thickness and 85% porosity. The workbook label is inaccurate. Store the value as bubble-point diameter; do not use half of it as the mean pore radius without an explicit proxy assumption. See `04_experiments/literature_benchmarks/MD-OEDI-VILLA-2018_membrane_property_audit.md`.
