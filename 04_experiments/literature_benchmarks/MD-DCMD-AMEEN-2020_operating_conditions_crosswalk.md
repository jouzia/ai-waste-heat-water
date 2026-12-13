# Ameen et al. (2020): Operating-Condition Crosswalk

DOI: 10.3390/w12061575

Primary source: Ameen et al., *Water* 12(6), 1575 (2020), Sections 3.1–3.2 and 4.1–4.3, Figures 4, 6 and 8.

## Scope

This audit checks whether the independent-variable metadata in the 53-row provisional CSV match the conditions stated in the paper. It does not certify exact flux values, digitization accuracy, experimental uncertainty, or model validation.

## Source-to-CSV condition mapping

| Figure | Source-reported experiment | CSV rows | Result |
|---|---|---:|---|
| 4 | Feed temperature 45–65 °C in 5 °C steps; NaCl concentrations 0, 15, 35 and 100 g/L; feed flow fixed at 1.07 L/min | 20 | Consistent |
| 6 | Feed concentration 0, 15, 35, 70, 100 and 200 g/L; feed temperature fixed at 60 °C; feed flow 0.3, 0.7 and 1.07 L/min | 18 | Consistent |
| 8 | Feed flow 0.3, 0.5, 0.7, 0.83 and 1.07 L/min; feed temperatures 45, 55 and 65 °C; feed concentration fixed at 35 g/L | 15 | Consistent |

The CSV has the expected independent variable in `x_variable` and `x_value`, and the corresponding operating conditions in the separate feed-condition columns. The per-figure row counts and factor levels match the paper's descriptions.

## Common experimental configuration

The paper reports:
- Flat-sheet PTFE membrane.
- Effective membrane area: 16 cm².
- Membrane thickness: 96 μm.
- Average pore size: 0.22 μm.
- Average porosity: 78%.
- Counter-current circulation of hot feed and coolant.
- Synthetic NaCl solutions prepared in the laboratory.
- Permeate-side temperature and flow rate held constant across tests.

The paper does not state the exact permeate flow rate in the accessible experimental description. Channel width, channel height and hydraulic diameter are not established by the reported membrane area and membrane specifications. These values remain null; no geometry has been inferred.

## Error-bar visibility

Visual inspection of the source PDF shows error-bar marks on experimental points in Figures 4, 6 and 8. The article's accessible method and figure descriptions do not establish their statistical definition or provide numerical endpoints. Therefore:
- Record visible error bars for all three figures.
- Do not interpret them as standard deviation, standard error, confidence intervals or instrument uncertainty.
- Do not digitize or use them as weights unless the authors' definition and numerical values are independently established.

## Flux-value limitations

The paper's figures are plotted experimental results, not author-supplied numerical tables for these 53 points. The CSV values remain provisional visual estimates. The PDF visual check is useful for identifying gross transcription problems, but approximate graph readings or machine-generated figure descriptions must not be treated as authoritative numerical data.

The three reviewed Figure 4 points remain:
- 0 g/L, 50 °C: first pass 12.2; second-pass reviewed provisional 11.2.
- 15 g/L, 50 °C: first pass 11.3; second-pass reviewed provisional 11.0.
- 15 g/L, 55 °C: first pass 11.8; second-pass reviewed provisional 11.3.

Original first-pass values remain preserved in the CSV. No other flux values were changed during this operating-condition crosswalk.

## Decision

The CSV's independent-variable and operating-condition mapping is consistent with Figures 4, 6 and 8. This is a metadata/source-condition crosswalk, not quantitative validation. Keep all 53 fluxes provisional; do not assign uncertainty intervals, fit parameters, infer missing geometry, or claim direct concentration-polarization validation.
