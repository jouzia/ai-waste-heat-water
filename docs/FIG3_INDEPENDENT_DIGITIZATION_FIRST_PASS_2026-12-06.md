# Keshavarzzadeh Figure 3 — independent first-pass extraction

**Date:** 2026-12-06  
**Source class:** secondary-source reproduction; not primary 1999 observations  
**Status:** provisional; not suitable for fitting, scoring, or validation

## Recovered source image

The repository's manual retrieval workflow completed successfully on 2026-12-06. Run [47641064569](https://github.com/jouzia/ai-waste-heat-water/actions/runs/47641064569) uploaded artifact [15983897351](https://github.com/jouzia/ai-waste-heat-water/actions/runs/47641064569/artifacts/15983897351). The verified publisher raster is 685 × 1,567 px with SHA-256:

`6fcc9f6d0bea5130ddda610fd590bfd372b302bb40cdb4be42be37f2eb7b3abc`

The retrieval manifest records DOI 10.1038/s41598-020-73964-7, publisher media URL, CC BY 4.0 status, response URL, and retrieval attempts.

## Extraction performed

A fresh 40-marker first pass was made from the archived publisher raster before opening the repository's prior first-pass and review-pass CSVs. It contains 20 points per panel: five points for each of four legend series. Raw pixel centres are retained alongside linearly calibrated values. The y values remain in the figure's plotted units, (10^3 J_m) in kg m⁻² s⁻¹; no SI conversion was applied.

The two lowest-temperature symbols for 0.55 M and 1.15 M in panel 3a overlap closely; both are explicitly flagged in the CSV for series-identity adjudication. This is a separate extraction pass, but **not yet a protocol-complete independent digitization**: the protocol calls for a fresh high-resolution PDF render, a native digitizer project, a second blinded extraction, and an uncertainty estimate. Those items remain outstanding.

## Calibration

Each panel was calibrated separately using five x-axis ticks (290–330 K) and seven y-axis ticks (0.5–3.5 plotted units). The fitted anchor residuals are recorded in the accompanying YAML. These residuals describe the linear fit to manually read tick positions only; they are not total point-extraction uncertainty.

## Comparison with existing provisional CSVs

After the new CSV was frozen, its calibrated points were compared with the existing first-pass and colour-assisted review-pass files. Several differences cross the predeclared visual-review thresholds (1.0 K or 0.15 plotted flux units):

- Against the prior first pass, panel 3a's 0.55 M series has a maximum temperature difference of about 1.41 K.
- Against the prior first pass, maximum plotted-flux differences exceed 0.15 in panel 3a zero salinity, 0.55 M and 1.15 M, and panel 3b 0.55 M.
- Against the review pass, no series has a maximum temperature difference above 1.0 K, but maximum plotted-flux differences exceed 0.15 in panel 3a zero salinity and 0.55 M.

These are digitization-agreement diagnostics, not physical measurement errors. The differences are not resolved by averaging. Points crossing a threshold require visual adjudication from a fresh PDF render; both prior CSVs and this new CSV remain immutable.

## Interpretation and restrictions

1. Keep the 40 extracted points in a separate secondary-source dataset.
2. Do not copy them into `MD-DCMD-MARTINEZ-1999_observations.yaml`; the primary observation ledger remains empty.
3. Do not fit, score, calibrate, or validate the physical model against these points.
4. Keep the source-caption miscitation and the likely 0.2 mm/0.2 μm unit typo disclosed as unresolved source issues.
5. Do not change `05_validation/FINAL_GATE_STATUS.yaml`; quantitative validation and publication readiness remain false.

## Next steps

1. Render Figure 3 from the original publisher PDF at high resolution and checksum the crop.
2. Repeat extraction without viewing this CSV or the prior CSVs; retain a native digitizer project and calibration screenshots.
3. Compare the repeat against this frozen pass and the two prior provisional files.
4. Adjudicate only visually demonstrable mismatches, preserving every raw extraction.
5. Reassess the source mapping against the 1999 primary article before any model evaluation.
