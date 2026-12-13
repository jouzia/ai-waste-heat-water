# Ameen et al. (2020): Experimental Uncertainty and Geometry Audit

DOI: 10.3390/w12061575

## Dataset
- 53 provisional observations from Figures 4, 6 and 8.
- Flux values are visual estimates, not author-supplied tables.
- Original first-pass flux values are preserved.
- Second-pass screenshot readings are recorded for all 53 observations.
- Three Figure 4 points have reviewed provisional values; the original values remain preserved.

## Experimental uncertainty
- Replicate count, standard deviation, standard error, instrument accuracy and numerical experimental error bars are not reported in the accessible source.
- Digitization uncertainty is not quantified.
- No experimental uncertainty interval is assigned.
- Visible error-bar marks occur in Figures 4, 6 and 8; their statistical or measurement meaning is unspecified and numerical endpoints have not been digitized.
- The visible whiskers are not accepted as quantitative uncertainty and must not be used for weighted fitting.

## Geometry
- Membrane: PTFE.
- Effective membrane area: 16 cm2.
- Thickness: 96 micrometres.
- Average pore diameter: 0.22 micrometres.
- Porosity: 78 percent.
- Flow arrangement: counter-current.
- Channel width, height, hydraulic diameter and exact permeate flow rate are not established.

## Second-pass screenshot digitization audit

| Figure | Points | Mean absolute reading difference | Maximum difference |
|---|---:|---:|---:|
| Figure 4 | 20 | 0.150 kg/m2/h | 1.000 kg/m2/h |
| Figure 6 | 18 | 0.089 kg/m2/h | 0.200 kg/m2/h |
| Figure 8 | 15 | 0.000 kg/m2/h | 0.000 kg/m2/h |

These differences quantify transcription agreement only, not experimental measurement uncertainty or independent-operator digitization.

### Figure 4 reviewed discrepancies

| Feed concentration | Feed temperature | First pass | Second pass / reviewed provisional |
|---:|---:|---:|---:|
| 0 g/L | 50 C | 12.2 | 11.2 |
| 15 g/L | 50 C | 11.3 | 11.0 |
| 15 g/L | 55 C | 11.8 | 11.3 |

The first Figure 4 discrepancy is classified as a likely first-pass transcription error based on visual inspection. All original first-pass values remain preserved. These are provisional visual estimates, not author-confirmed numerical measurements.

## Validation restrictions and decision
- Synthetic NaCl solutions, not natural seawater.
- No direct feed-side membrane-interface salinity measurement.
- No independent concentration-polarization validation.
- No fitting of salt diffusivity, Sherwood correlation or CP closure.
- No parameter fitting is approved.
- Retain all 53 observations as provisional overall DCMD comparison candidates only.
- Do not assign fabricated error bars or infer missing channel geometry.
- Not approved for quantitative independent validation.


## Operating-condition crosswalk correction (2026-12-13)

A source-to-CSV crosswalk was completed against Sections 3.1–3.2 and 4.1–4.3 and Figures 4, 6 and 8 of the published article. The independent-variable levels, fixed conditions and row counts in all three CSV figure groups are consistent with the paper. See `MD-DCMD-AMEEN-2020_operating_conditions_crosswalk.md`.

**Error-bar visibility correction:** visible error-bar marks occur in Figures 4, 6 and 8, not only Figure 6. Their statistical meaning and numerical endpoints are not established in the accessible article. They are not accepted as quantitative uncertainty and must not be used for weighted fitting.

This crosswalk did not alter any flux values. All values remain provisional visual estimates.
