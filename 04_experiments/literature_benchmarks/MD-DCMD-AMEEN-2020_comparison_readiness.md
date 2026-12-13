# Ameen et al. (2020): Model-Comparison Readiness Assessment

DOI: 10.3390/w12061575

## Purpose and decision

This assessment checks whether the 53 provisional observations from Figures 4, 6 and 8 can be passed to the repository's current DCMD model implementations without inventing experimental inputs.

**Decision: 0 of 53 observations are ready for quantitative, source-matched flux prediction comparison.** All 53 remain useful as provisional visual observations and as qualitative trend evidence. No model run, parameter fitting, or solver change is authorized by this assessment.

This is a boundary-condition readiness audit, not a validation result.

## Model input requirements checked

### Reduced-order axial channel model

The current `src/ai_water/md_channel.py` implementation requires, among other inputs:

- Feed and permeate inlet bulk temperatures.
- Feed and permeate mass-flow rates.
- Feed and permeate heat-transfer coefficients.
- Membrane area, permeance, thermal conductivity and thickness.
- Feed salinity on a g/kg basis and heat capacities.
- Flow arrangement and numerical settings.

Ameen reports feed temperature, feed volumetric flow and NaCl concentration for each figure, plus membrane area and thickness. However, the paper's accessible experimental description gives no numerical permeate inlet temperature or permeate flow rate. It also does not report the feed/permeate heat-transfer coefficients or membrane permeance and thermal conductivity needed as explicit inputs to this implementation. The feed concentration is reported in g/L, whereas this model's salinity input is g/kg; a documented density-based conversion would be required.

The source confirms counter-current circulation, so the flow arrangement is known. That does not resolve the missing numerical boundary conditions and transport inputs.

### Wyon coupled channel/surface model

The current `src/ai_water/wyon_2025_coupled_channel_surface.py` implementation requires feed and permeate bulk temperatures, feed and permeate velocities, hydraulic diameter, channel length, feed salinity on the Reference Salinity basis, membrane thermal conductivity, thickness, pore radius and porosity.

Ameen provides feed temperatures, NaCl concentration, membrane thickness, average pore diameter and porosity. The average pore diameter can identify a nominal radius by halving it, but the paper does not report channel width/height, hydraulic diameter, channel length, or enough numerical permeate-side information to determine the permeate velocity and bulk temperature. Feed volumetric flow alone does not determine channel velocity without channel cross-section and a consistent volumetric-to-mass/property basis.

The Wyon model's `nayar_2016` option is documented in the code as a natural-seawater vapour-pressure treatment with bulk Reference Salinity used as an approximation. Ameen uses synthetic aqueous NaCl. That option must not be presented as a source-matched NaCl model or as concentration-polarization validation. The default Wyon vapour-pressure mode also does not provide an independently validated NaCl activity treatment for this benchmark.

## Figure-level readiness matrix

| Figure | Observations | Source-reported varying/controlled feed conditions | Known common source metadata | Critical missing inputs for quantitative model comparison | Readiness |
|---|---:|---|---|---|---|
| 4 | 20 | Feed temperature 45–65 °C; NaCl 0, 15, 35, 100 g/L; feed flow fixed at 1.07 L/min | PTFE; area 16 cm²; thickness 96 µm; average pore diameter 0.22 µm; porosity 78%; counter-current | Numerical permeate inlet temperature and flow; channel dimensions/length; source-matched heat-transfer coefficients or enough geometry/property data to derive them; membrane transport properties required by the selected model; density basis conversion for feed salinity/flow | Blocked |
| 6 | 18 | NaCl 0, 15, 35, 70, 100, 200 g/L; feed temperature fixed at 60 °C; feed flow 0.3, 0.7, 1.07 L/min | Same common metadata | Same missing permeate-side, geometry, transport-property and unit-basis inputs | Blocked |
| 8 | 15 | Feed flow 0.3, 0.5, 0.7, 0.83, 1.07 L/min; feed temperature 45, 55, 65 °C; NaCl fixed at 35 g/L | Same common metadata | Same missing permeate-side, geometry, transport-property and unit-basis inputs | Blocked |

## What can be used now

1. **Metadata checks:** the feed-side independent-variable levels and row counts have been crosswalked to the paper.
2. **Qualitative trend checks:** the three figures can be used to discuss the observed direction of flux response to feed temperature, feed concentration and feed flow. Such checks are qualitative only and do not establish predictive accuracy.
3. **Digitization review:** the 53 values remain provisional visual estimates. The first-pass values and second-pass readings are retained with their audit trail. Reading agreement is not experimental uncertainty.
4. **Source limitations:** visible error bars occur in all three figures, but their statistical meaning and numerical endpoints are not established. They cannot support weighted fitting or uncertainty intervals.

## What must not be done

- Do not assign a guessed permeate temperature or permeate flow rate.
- Do not infer channel dimensions or hydraulic diameter from membrane area.
- Do not silently substitute the geometry of another DCMD apparatus.
- Do not use assumed heat-transfer coefficients, permeance or membrane conductivity and call the result a source-matched prediction.
- Do not convert g/L to g/kg without recording the density/property basis.
- Do not treat synthetic NaCl as natural seawater.
- Do not claim direct concentration-polarization validation; no membrane-interface salinity measurement is reported.
- Do not fit model parameters to these provisional visual readings.
- Do not interpret digitization repeat-reading differences as experimental uncertainty.

## Upgrade conditions

Reassess quantitative readiness only if reliable source evidence supplies the missing permeate-side numerical conditions and module geometry, and if the remaining model inputs can be derived from traceable source measurements or independently justified property data. Any derived values must be recorded with equations, units, provenance and uncertainty. If those inputs cannot be recovered, retain this benchmark for qualitative trend discussion only.

## Final classification

- Observation count: 53.
- Quantitative model-comparison ready: 0.
- Quantitative model-comparison blocked: 53.
- Qualitative trend evidence: 3 figure-level trends.
- Parameter fitting approved: no.
- Production solver changes authorized: no.
- Validation status remains: candidate.

This assessment does not change the benchmark's validation status or promote the visual readings to quantitative validation data.
