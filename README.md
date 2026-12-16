# From AI Waste Heat to Water

**An evidence-led research project on AI data-centre waste-heat recovery, direct-contact membrane distillation (DCMD), and net freshwater impact.**

<p align="center">
  <a href="https://doi.org/10.5281/zenodo.25242875">
    <img src="https://zenodo.org/badge/DOI/10.5281/zenodo.25242875.svg" alt="DOI: 10.5281/zenodo.25242875" />
  </a>
  <a href="https://github.com/jouzia/ai-waste-heat-water">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?logo=github" alt="GitHub repository" />
  </a>
  <a href="https://www.kaggle.com/code/shaikjouziaafreenh/from-ai-waste-heat-to-water">
    <img src="https://img.shields.io/badge/Kaggle-Research%20Model-20BEFF?logo=kaggle&logoColor=white" alt="Kaggle research model" />
  </a>
  <img src="https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg" alt="CC BY 4.0" />
  <img src="https://img.shields.io/badge/Language-Python-3776AB?logo=python&logoColor=white" alt="Python" />
</p>

**Researcher:** Shaik Jouzia Afreen H  
**Research area:** Data-centre heat recovery · Membrane distillation · Water-energy nexus · Model sensitivity and validation

---

## Featured research publication

**Heat-Transfer Coefficient Sensitivity and Concentration-Polarization Audit in Waste-Heat-Driven Direct Contact Membrane Distillation (DCMD)**

Published 15 December 2026 · Version 1.0.0 · Zenodo

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25242875.svg)](https://doi.org/10.5281/zenodo.25242875)

This publication reports a deterministic **600-scenario heat-transfer-coefficient (HTC) stress test** and a source-level audit of geometry, thermophysical assumptions, and experimental provenance for a reduced-order counter-current DCMD model.

### Main reported findings

- **600/600 simulations converged** across 12 nominal operating conditions, two energy-balance formulations (sensible_cp and wyon_enthalpy), and independent feed/permeate HTC scaling factors from 0.50 to 1.50.
- The nominal operating envelope was derived from the 3M/OEDI pilot benchmark and covered 40–70 °C and 15–38 g/kg.
- Terminal outlet-temperature changes remained within approximately 1.3 °C of nominal baselines: feed −0.9540 to +1.2570 °C; permeate −1.2530 to +0.9495 °C.
- Predicted freshwater production varied by **−43.11% to +33.03%**, while hot-side thermal demand varied by **−42.01% to +31.89%**.
- A source-reconciliation audit identified a mixed-module parameter association in prior literature: laminar channel dimensions of 50 mm × 5 mm (hydraulic diameter 9.091 mm) were associated with a turbulent hydraulic diameter of 3.000 mm and membrane area of 0.0003 m².
- The audit documented that the optional concentration-polarization solver path uses a prescribed spatially constant mass-transfer coefficient and does not establish a natural-seawater diffusivity closure over 40–70 °C.
- A **53-point, two-pass audited extraction ledger** from Ameen et al. (2020) was established for overall-flux benchmarking only. It is not presented as direct validation of membrane-interface salinity or concentration polarization.

**Interpretation:** the stress test demonstrates substantial output sensitivity to HTC assumptions even when the numerical runs converge. Numerical convergence is not experimental validation. The audit identifies source and closure limitations that must be addressed before stronger predictive claims are justified.

**Publication links**
- [Version 1.0.0 — Zenodo record](https://doi.org/10.5281/zenodo.25242875)
- [All versions — concept DOI](https://doi.org/10.5281/zenodo.25242874)
- [Download the publication PDF](https://zenodo.org/records/25242875)

**Citation**

Shaik Jouzia Afreen H. (2026). *Heat-Transfer Coefficient Sensitivity and Concentration-Polarization Audit in Waste-Heat-Driven Direct Contact Membrane Distillation (DCMD)* (Version 1.0.0). Zenodo. https://doi.org/10.5281/zenodo.25242875

Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

---

## Research question

Under what combinations of AI workload intensity, time-varying thermal conditions, waste-heat recovery efficiency, membrane-distillation performance, cooling and pumping burden, electricity-water intensity, and geographic water stress can waste-heat recovery produce a positive **net freshwater benefit**?

The project treats this as a conditional, falsifiable systems question. It does not assume that waste heat automatically makes desalination energetically or environmentally beneficial.

## Scientific principle

**Gross freshwater production is not equivalent to net freshwater benefit.**

The system boundary distinguishes:

- IT electricity and heat generation;
- recoverable heat and heat-exchanger losses;
- MD thermal duty and gross distillate;
- cooling, pumping, pretreatment, and auxiliary electricity;
- direct water consumption and electricity-related water consumption;
- water withdrawal versus water consumption, where data permit; and
- explicit, bounded counterfactual displacement.

Avoided freshwater consumption must be supported and bounded: a displaced volume cannot exceed distillate production, or a displacement fraction must be between zero and one. The two input forms cannot be combined.

## Evidence-led system architecture

    AI workload
      -> IT electricity and heat generation
      -> cooling architecture and recoverable heat
      -> heat exchanger and MD thermal conditions
      -> membrane-interface heat and mass transfer
      -> gross distillate
      -> cooling, pumping, pretreatment and auxiliary electricity
      -> direct and electricity-related water burdens
      -> explicit counterfactual displacement
      -> net freshwater-consumption change

## Current implementation

The repository contains a modular Python research implementation, including:

- Baseline energy and water accounting with explicit accounting terms.
- Pure-water vapour-pressure calculations using NIST SRD 69 Antoine coefficients.
- MD thermal accounting that separates latent vaporisation duty from membrane conductive heat leak when properties are supplied.
- Axial DCMD channel modelling for feed/permeate temperature and flow changes, with counter-current operation treated as a two-point boundary-value problem.
- Selectable concentration-polarisation modelling and interface-condition handling.
- Hydraulic and pumping calculations based on pressure drop, recovery, flow, and pump efficiency.
- Cooling-burden propagation into auxiliary electricity and direct cooling-water consumption.
- Time-resolved workload-profile primitives for piecewise-constant IT power and source-temperature intervals.
- A source-structured counter-current DCMD runner with explicit engineering property closures.
- Seeded Monte Carlo and Sobol sensitivity utilities.
- Evidence and publication gates that distinguish software smoke tests from empirical validation.
- A standalone binary-NaCl property module at src/ai_water/nacl_properties.py; it is not integrated into the production channel solver.

These are software capabilities, not a statement that every component has been experimentally validated. Membrane-specific transport properties, channel heat-transfer coefficients, source-matched boundary conditions, and geographic electricity-water factors remain evidence-dependent inputs.

## Research and validation status

The project explicitly separates four stages:

1. **Implementation** — a model component or research tool exists in the codebase.
2. **Software verification** — tests establish behaviour for specified test cases.
3. **Experimental validation** — model predictions are compared with source-matched observations under reconstructed boundary conditions.
4. **System-level assessment** — validated component behaviour is combined with realistic workload, cooling, electricity-water, and counterfactual data.

Passing tests or converging simulations do not establish physical validity or experimental agreement.

### Benchmark and provenance constraints

- **Martínez-Díez and Vázquez-González (1999):** registered as a primary DCMD source, but complete numerical observations have not been retrieved. The primary observation ledger remains empty; quantitative reconstruction and validation are blocked. Accessible calculated polarisation quantities are not treated as direct interface-salinity measurements.
- **Villa et al. (2018), 3M/OEDI workbook:** a source-linked candidate benchmark with extracted time-series data. Flow-rate interpretation, membrane pore-size interpretation, effective membrane thermal conductivity, and vapour permeance require further resolution. Its nominal NaCl feed must not be treated as standard seawater.
- **Ameen et al. (2020):** the publication's audited 53-point extraction ledger is restricted to overall-flux benchmarking. It does not independently validate concentration-polarization closure or membrane-interface salinity.
- **Keshavarzzadeh et al. (2020):** used as a secondary-source/method evidence track; secondary figure digitisation is not relabelled as primary experimental extraction.

### Scientific limitations

- The optional CP solver path uses a prescribed spatially constant mass-transfer coefficient; a validated natural-seawater diffusivity closure across the stated temperature range has not been established.
- HTC sensitivity is material: freshwater production and thermal demand change substantially across the tested scaling range.
- The source audit identified a mixed-module geometry/parameter association in prior literature that requires careful reconciliation.
- Source-linked empirical uncertainty distributions, convergence studies, independent held-out evaluation, and a fully coupled site-specific net-water assessment remain future work.

**No claim is made that the complete model is experimentally validated or that an operating data centre has been shown to achieve a positive net freshwater benefit.**

## Reproducible demo

Run the presentation-safe accounting demonstration from the repository root:

    python scripts/run_demo.py

The demo emits a JSON accounting ledger that keeps gross distillate, additional water consumption, declared avoided consumption, and net consumption change separate. Demo values are illustrative and are not validation results.

## Retrieving the open DCMD benchmark

The GDR/NREL Villa et al. (2018) dataset is available under CC BY 4.0. To retrieve the selected configuration and generate a local SHA-256 manifest:

    python scripts/download_gdr_villa.py --dataset clarcor-countercurrent

Use --dataset all to download the full seven-workbook collection (approximately 96 MB). Raw workbooks are written under the git-ignored data/raw/gdr_villa_2018/ directory. Preserve the distinction between the workbook's Specifications, Data, temperature-specific, and Theoretical sheets. Quantitative extraction and source-condition crosswalks must be completed before using these data for model validation.

## Local installation and verification

    python -m pip install -e ".[dev]"
    pytest -q
    ruff check .

Run the full test suite and lint checks before interpreting quantitative output. Record the commit, environment, command, and complete output when reporting verification results. Software tests and lint are separate from empirical membrane-model validation.

## Data provenance and reproducibility

The source register distinguishes primary experiments, secondary reproductions, model studies, and open datasets. Each externally sourced parameter should carry:

- source identifier and source type;
- definition and unit;
- numerical value or distribution;
- transformation and applicability range;
- uncertainty treatment; and
- validation status.

Unknown is a valid state. Unsupported values must not be silently substituted. Scenario-only assumptions must remain visibly labelled, and negative or non-beneficial outcomes must be preserved.

The geographic evidence layer is designed to use official scientific and government sources under their applicable reuse terms, including WRI Aqueduct for basin-level water-risk screening, NASA POWER/MERRA-2 for climate forcing, and India OGD/India-WRIS for dataset-specific Indian hydrological evidence. Exact versions, retrieval dates, licences, transformations, and uncertainty are recorded in the relevant project documentation.

## Repository map

| Path | Purpose |
|---|---|
| src/ai_water/ | Research model and accounting components |
| tests/ | Unit, property, and regression tests |
| scripts/ | Reproducible demonstrations, benchmark retrieval, and analysis utilities |
| SOURCES.yaml | Source registry and evidence status |
| 01_literature/ | Literature matrix and source review |
| 04_experiments/ | Benchmark registry, extraction records, and experimental evidence |
| docs/ | Research design, validation, provenance, assumptions, and audit documentation |

## Related research assets

- **Software repository:** [github.com/jouzia/ai-waste-heat-water](https://github.com/jouzia/ai-waste-heat-water)
- **Research model:** [Kaggle — From AI Waste Heat to Water](https://www.kaggle.com/code/shaikjouziaafreenh/from-ai-waste-heat-to-water)
- **Published audit:** [Zenodo — DOI 10.5281/zenodo.25242875](https://doi.org/10.5281/zenodo.25242875)

## Citation

If you use the published HTC sensitivity and concentration-polarization audit, cite:

> Shaik Jouzia Afreen H. (2026). *Heat-Transfer Coefficient Sensitivity and Concentration-Polarization Audit in Waste-Heat-Driven Direct Contact Membrane Distillation (DCMD)* (Version 1.0.0). Zenodo. https://doi.org/10.5281/zenodo.25242875

For the software, cite the repository and the associated publication where relevant. The Zenodo concept DOI [10.5281/zenodo.25242874](https://doi.org/10.5281/zenodo.25242874) resolves to the latest version of the publication.

---

**Research integrity statement:** This project reports implementation, software verification, source extraction, sensitivity analysis, and experimental validation as distinct forms of evidence. It does not infer physical validity from successful execution, or net freshwater benefit from gross distillate production alone.
