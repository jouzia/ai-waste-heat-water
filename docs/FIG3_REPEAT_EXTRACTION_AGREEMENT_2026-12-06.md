# Secondary Figure 3 repeat-extraction agreement

**Date:** 2026-12-06  
**Source:** Keshavarzzadeh (2020), *Scientific Reports* 10, 16790, Figure 3  
**DOI:** [10.1038/s41598-020-73964-7](https://doi.org/10.1038/s41598-020-73964-7)

## Scope

A second extraction was generated from the archived 685 × 1,567 publisher-hosted Figure 3 raster using OpenCV colour segmentation and connected-component centroids. The repeat CSV was generated before loading or consulting the earlier manual first-pass CSV.

This is a separate image-processing pass on the **same raster**. It is not a fresh render of the publisher PDF and not a second human operator. The publisher PDF was retrievable as a text-layer PDF, but the available PDF page-rendering path failed in this session. The PDF-render requirement therefore remains open. The searchable text layer independently confirms the printed Figure 3 axes: average feed bulk temperature from 290 to 330 K at 10 K intervals, and plotted water mass flux from 0.5 to 3.5 at 0.5 intervals, labelled `J_m × 10³ [kg/m² s]` (publisher PDF, printed page 6; [PDF](https://pmc.ncbi.nlm.nih.gov/articles/PMC7545101/pdf/)). This confirms the printed tick values and multiplier notation, not the pixel-centre locations or the downstream SI conversion.

## Outputs

- `04_experiments/literature_benchmarks/MD-DCMD-CHANNEL-2020-FIG3_repeat_extraction.csv` — 40 marker centres, raw pixel coordinates, calibrated plotted coordinates, component geometry and overlap flags.
- `04_experiments/literature_benchmarks/MD-DCMD-CHANNEL-2020-FIG3_repeat_agreement_summary.csv` — comparison against the 2026-12-06 manual first pass.
- `04_experiments/literature_benchmarks/MD-DCMD-CHANNEL-2020-FIG3_review_pass_agreement_summary.csv` — comparison against the older colour-assisted review pass.
- `05_validation/digitization/MD-DCMD-CHANNEL-2020-FIG3_repeat_extraction.json` — source hash, extraction method, axis anchors and limitations.
- `scripts/repeat_digitize_keshavarzzadeh_fig3.py` — reproducible extractor.

Source image SHA-256: `6fcc9f6d0bea5130ddda610fd590bfd372b302bb40cdb4be42be37f2eb7b3abc`.

## Comparison A — manual first pass (40 points)

| Diagnostic | Result |
|---|---:|
| Maximum absolute temperature difference | 0.33586 K |
| Maximum absolute plotted-flux difference | 0.02665 |
| Temperature review threshold | 1.0 K |
| Plotted-flux review threshold | 0.15 |
| Threshold exceedances | 0 / 40 |

No point crosses either predeclared review threshold in this comparison. The largest temperature differences occur in panel 3b and are relatively systematic across all four salinity series (approximately 0.19–0.22 K mean absolute difference by series). This pattern is consistent with a small calibration/centroid convention offset; calibration residuals have not yet been quantified.

The largest individual discrepancy is the first 0.55 M marker in panel 3a: 0.32605 K and 0.02665 plotted-flux units. It remains flagged for visual review because the first 0.55 M and 1.15 M markers are partially overlapping in this panel.

## Comparison B — older colour-assisted review pass (40 points)

| Diagnostic | Result |
|---|---:|
| Maximum absolute temperature difference | 0.59015 K |
| Maximum absolute plotted-flux difference | 0.18047 |
| Temperature review threshold | 1.0 K |
| Plotted-flux review threshold | 0.15 |
| Threshold exceedances | 2 / 40 |

Two points exceed the plotted-flux review threshold:
- Panel 3a, 0 M, point 5: repeat minus review-pass flux = -0.18047.
- Panel 3a, 0.55 M, point 5: repeat minus review-pass flux = -0.17776.

Neither exceeds the 1.0 K temperature threshold. These are retained as review flags; neither extraction is automatically preferred. The discrepancy is concentrated in the high-temperature end of panel 3a, so the panel's y-axis calibration and the review-pass marker centres require direct visual adjudication.

## Interpretation and limitations

1. The repeat agrees with the manual first pass within the predeclared thresholds, but differs from the older review pass at two high-temperature panel 3a points.
2. These are digitization-agreement diagnostics, not experimental repeatability, measurement uncertainty, or model error.
3. The panel 3a low-temperature 0.55 M / 1.15 M marker assignment remains ambiguous. Preserve both raw detections; do not average them or force a consensus.
4. The panel 3b temperature differences against the manual first pass are relatively systematic. Axis calibration residuals remain unquantified.
5. The printed flux-axis multiplier still requires independent verification before converting plotted values to SI.
6. The source paper's caption cites reference 25 for the symbols, while its validation paragraph identifies reference 37 as Martínez-Díez and Vázquez-González (1999). This citation inconsistency remains documented.
7. The publisher-PDF fresh-render step remains pending. The current repeat is not represented as a PDF-based extraction.
8. All points remain secondary-source-derived and prohibited for fitting, scoring, calibration, or validation.

## Gate status

The primary 1999 observation ledger remains empty. No model equations, coefficients, solver behavior, or validation gates were changed. `FINAL_GATE_STATUS.yaml` remains `INCOMPLETE`; quantitative validation and publication-readiness claims remain disabled.

## Next actions

- Recover a local copy of the publisher PDF and render Figure 3 at high resolution.
- Recalibrate both panels against explicit tick-centre coordinates and report residuals.
- Have a second operator perform a blinded visual extraction from the PDF render.
- Adjudicate the panel 3a low-temperature overlapping markers and two high-temperature review-pass discrepancies without modifying either raw extraction.
- Verify the flux multiplier from the primary 1999 paper before any physical-unit conversion.
