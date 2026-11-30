# Source validation status

Last updated: 2026-09-30

## Current gate

The Keshavarzzadeh (2020) source formulation has been transcribed into a dedicated source-model pathway. The published paper defines a one-dimensional counter-current flat-sheet DCMD control-volume model with membrane mass transfer, feed/permeate mass balances, enthalpy balances, membrane conduction, and an entry-effect Nusselt correlation. The paper compares model results with experimental markers for two flow rates (7 and 11 cm^3/s) and four NaCl concentrations (0, 0.55, 1.15, 1.67 M).

This repository now keeps that source formulation separate from the preferred modern thermodynamic pathway.

## Important provenance limitation

The 2020 Figure 3 caption says the symbols are experimental data but cites reference 25. Reference 25 in the 2020 paper is a Geothermics ground-source heat-exchanger paper, while the Martinez-Diez & Vazquez-Gonzalez 1999 membrane-distillation paper is reference 37. Therefore the Figure 3 markers are not currently treated as independently verified primary-source observations.

The primary 1999 publication is identified by DOI 10.1016/S0376-7388(98)00349-4, but the quantitative observation ledger remains intentionally unpopulated until the primary experimental conditions and flux observations can be extracted and independently checked.

## Eight-case matrix

The frozen matrix contains:

- 7 cm^3/s × 0, 0.55, 1.15, 1.67 M NaCl
- 11 cm^3/s × 0, 0.55, 1.15, 1.67 M NaCl

The case matrix is stored at:
`04_experiments/literature_benchmarks/MD-DCMD-CHANNEL-2020-source_cases.yaml`

No repository default is allowed to fill the missing primary boundary temperatures.

## Validation order

1. Extract primary observations and boundary conditions.
2. Archive source locators and digitization metadata.
3. Freeze the source-model configuration.
4. Run the source model unfitted for all eight cases.
5. Independently re-extract a predefined subset.
6. Compare observed and modeled flux using MAE/RMSE/bias and uncertainty intervals where justified.
7. Only after the development/held-out split is frozen may any calibration be performed.
8. Compare the source model with the modern thermodynamic model as a model-form uncertainty analysis.

## Do not claim

The repository must not currently claim that the source model has reproduced or validated the published experimental Figure 3. Software tests establish implementation integrity only; they do not establish physical agreement.

## 1999 primary-paper text audit (2026-11-30)

A publisher-indexed full-text rendering of the primary article is now accessible at the DOI record:

- Martínez-Díez, L.; Vázquez-González, M.I. (1999), “Temperature and concentration polarization in membrane distillation of aqueous salt solutions,” *Journal of Membrane Science* 156(2), 265–273.
- DOI: [10.1016/S0376-7388(98)00349-4](https://doi.org/10.1016/S0376-7388(98)00349-4)
- Publisher record: https://www.sciencedirect.com/science/article/pii/S0376738898003494

### Primary-text facts now confirmed

The publisher-indexed text identifies the primary flux plots as **Figures 1–3**. These figures display distillate flux against imposed temperatures for the three recirculation rates, with different feed salt concentrations. This corrects the narrower figure locator used when describing the 2020 secondary reproduction: the latter's Figure 3 is not a substitute for inspecting all three primary figures.

The indexed Experimental section confirms:

- Gelman TF200 flat PTFE membrane; 80% void fraction, 60 μm thickness, 0.2 μm nominal pore size.
- Nine feed channels and nine permeate channels; each channel is 55.0 mm long, 7.0 mm wide, and 0.45 mm high.
- Effective membrane transport area: 33.7 × 10⁻⁴ m².
- The set-up is referred to reference [7], which is the separate 1998 channel-spacer paper, DOI 10.1016/S0376-7388(98)00024-6.

The indexed Results section states that plotted flux results are averages of at least three experiments. The four bulk temperatures (feed/permeate inlet/outlet) were held constant within ±0.1 °C; recirculation rates and concentrations had oscillations below 1%. These are reported experimental repeatability/control statements, not pointwise uncertainty bars for the plotted mean fluxes.

### Evidence limitation

This audit used the publisher's indexed full-text rendering, not a downloaded and locally archived primary PDF. The primary Figures 1–3 have **not** yet been visually inspected or digitized in this repository. Exact recirculation-rate values, bulk-temperature definitions/ranges, figure axes/units, plotted marker coordinates, and the maximum-error sentence remain to be transcribed from the full experimental text and figure panels. Do not infer those missing values from the 1998 paper or the 2020 secondary figure.

### Consequence for the benchmark

The primary article is now textually inspectable enough to establish its figure map, membrane geometry, area, and reported repeatability. It is not yet sufficient to populate the primary observation ledger or to validate the 2020 Figure 3 digitization. Keep the eight-case matrix provisional until the primary figure panels and full boundary conditions are independently recovered. The 1998 IECR series remains a separate dataset; the area difference (33.7 vs 34.6 × 10⁻⁴ m²) is still unresolved and must not be normalized away without source evidence.


### Additional primary-text result: polarization interpretation

The indexed Introduction defines the conventional temperature-polarization coefficient as the ratio of the temperature difference at the membrane surfaces to the corresponding bulk-phase temperature difference, and defines the salt concentration-polarization ratio at the hot membrane surface relative to the feed bulk concentration. The authors introduce a separate vapour-pressure polarization coefficient, (f=(p_{m1}-p_{m2})/(p_{b1}-p_{b2})), to represent the effective vapour-pressure driving-force ratio. They explicitly caution that the usual linearized relation between vapour-pressure difference and temperature difference is only an approximation for water or dilute solutions at limited temperature differences; it becomes increasingly inaccurate as feed salinity rises.

The indexed Conclusions section states that, **for the experiments studied**, temperature polarization was important while concentration polarization had an insignificant influence. This is a source-specific reported interpretation, not a universal claim that concentration polarization is negligible in DCMD. It must not be generalized to other salinities, membranes, module geometries, or operating regimes without separate evidence.

This text-level recovery does not resolve the numerical benchmark. The exact three recirculation rates, temperature ranges, plotted values, and the continuation of the maximum-error statement remain unavailable in the accessible rendering. The observation ledger therefore remains empty.
