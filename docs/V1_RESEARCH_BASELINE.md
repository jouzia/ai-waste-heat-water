# Research Baseline V1 — From AI Waste Heat to Water

**Repository:** `jouzia/ai-waste-heat-water`  
**Baseline date:** 2026-12-13  
**Research milestone:** V1 baseline documentation  
**Python package version:** `0.1.0` (from `pyproject.toml`)  
**Evidence status:** software implementation and verification are established for selected components; independent experimental validation and a positive net-water-benefit conclusion are not established.

> **Versioning note:** “Research Baseline V1” is a documentation and scope-freeze milestone. It is not a claim that the Python package is a production-ready 1.0 release, that all research gates have passed, or that the physical model is experimentally validated.

---

## 1. Research question

Under what combinations of time-varying AI data-centre heat availability, membrane-distillation (MD) performance, cooling and pumping burden, electricity-related water intensity, and local water context can an MD heat-recovery intervention reduce net operational freshwater consumption relative to an explicit counterfactual?

The project treats this as a conditional, falsifiable systems question. It does not assume that waste heat automatically produces a water benefit.

## 2. System boundary and accounting principle

The research architecture follows:

```text
AI workload
  -> IT electricity and heat generation
  -> cooling architecture and recoverable heat
  -> heat exchanger and MD thermal conditions
  -> membrane-interface heat/mass transfer
  -> gross distillate
  -> cooling, pumping, pretreatment and auxiliary electricity
  -> direct and electricity-related water burdens
  -> counterfactual displacement
  -> net freshwater-consumption change
```

Gross distillate is not treated as net freshwater benefit. The accounting framework keeps distinct:

- gross freshwater production;
- additional direct water consumption;
- electricity-related water consumption;
- declared or substantiated avoided consumption;
- net consumption change;
- withdrawal and consumption, where source data support the distinction.

Counterfactual displacement must be explicit and bounded. A declared displaced volume cannot exceed the distillate produced; alternatively, a displacement fraction must lie between zero and one. These two input forms must not be combined.

## 3. Implemented software scope

The repository README and source tree document the following implementation layers:

| Layer | V1 implementation status | Boundary / qualification |
|---|---|---|
| Baseline energy and water accounting | Implemented | Transparent accounting engine; demo values are illustrative. |
| Pure-water vapour pressure | Implemented | NIST SRD 69 water Antoine coefficients. |
| MD thermal balance | Implemented | Separates latent vaporisation duty from membrane conductive heat leak when properties are supplied. |
| Axial DCMD channel model | Implemented | Feed/permeate temperature and flow changes are resolved; counter-current operation is treated as a two-point boundary-value problem. |
| Concentration polarisation | Implemented as selectable model | Exponential boundary-layer CPC formulation; requires source-matched validation. |
| Hydraulic/pumping layer | Implemented | Pressure drop, recovery, flow and pump efficiency can contribute to electrical demand. |
| Cooling burden | Implemented | Cooling duty can propagate to electrical demand and direct cooling-water consumption. |
| Time-resolved workload profile | Implemented as a primitive | Piecewise-constant IT power/source-temperature intervals; not yet coupled to measured workload traces and the full MD engine. |
| Source-structured counter-current runner | Implemented | Follows the published Keshavarzzadeh balance structure with explicit engineering closures; smoke tests are software checks, not source-exact reproduction. |
| Uncertainty tools | Implemented | Seeded Monte Carlo and Sobol estimators; source-linked empirical distributions and study-level convergence/sensitivity evidence remain separate gates. |
| Evidence/publication gates | Implemented | Regression tests prevent empty primary-observation ledgers from being labelled development- or held-out-validated. |
| Binary-NaCl property function | Standalone implementation | `src/ai_water/nacl_properties.py`; not integrated into the production channel solver. |

The package uses Python 3.11 or newer and declares NumPy, Pydantic, PyYAML and IAPWS dependencies. Optional analysis dependencies include pandas, SciPy, Matplotlib, SALib and xlrd. Development dependencies include pytest and Ruff.

## 4. Evidence and benchmark status

### 4.1 Martínez-Díez & Vázquez-González (1999): primary DCMD provenance

- Primary publication: *Journal of Membrane Science* 156, 265–273.
- DOI: [10.1016/S0376-7388(98)00349-4](https://doi.org/10.1016/S0376-7388(98)00349-4).
- The source registry records primary experimental provenance for module/membrane geometry and experimental stability/replication information.
- The accessible publisher account does not provide the complete numerical observations needed for quantitative reconstruction.
- Polarisation quantities in the accessible account are calculated; direct membrane-interface salinity measurement is not established.
- The primary observation ledger remains intentionally empty.
- The source status explicitly records **“raw observations not retrieved”** and that quantitative reconstruction and validation remain blocked.

The separate Keshavarzzadeh (2020) Figure 3 digitisation is a secondary-source-derived evidence track. It must not be relabelled as direct extraction from the 1999 primary paper. The caption/reference discrepancy and plotted-marker provenance require explicit crosswalk and audit.

**V1 decision:** primary-source quantitative validation is blocked. Do not fit parameters or claim independent validation against this benchmark.

### 4.2 Villa et al. (2018): open 3M counter-current DCMD workbook

- Dataset DOI: [10.15121/1452747](https://doi.org/10.15121/1452747).
- Selected configuration: 3M plate-and-frame counter-current DCMD.
- Feed: nominal 4 g/L binary NaCl, not standard seawater.
- Extracted source-linked record: 631 time-series rows across 12 operating-condition sheets.
- Four stream inlet/outlet temperature channels are available.
- Flux targets are derived from cumulative distillate volume versus runtime and documented membrane area; they are not an author-tabulated instantaneous flux series.
- OLS-derived condition fluxes are approximately 2.14–10.53 L m⁻² h⁻¹.
- The workbook's theoretical values matching the OLS-derived flux at displayed precision is an arithmetic cross-check, not an independent measurement.

**Blocking issues:**

1. Static calculation blocks declare 1.0 L/min for both streams, while time-series high-range sensor magnitudes differ and low-range channels contain non-finite values. The sign/calibration convention remains unresolved.
2. The 0.59 µm workbook field is identified as bubble-point pore diameter, not mean pore radius. Mean pore radius/pore-size distribution remains unavailable.
3. Exact 3M effective membrane thermal conductivity and vapour permeance have not been established.
4. The 4 g/L NaCl feed requires a binary-NaCl property treatment; standard-seawater IAPWS-08 activity must not be presented as composition-matched NaCl validation.
5. Quantitative model comparison and parameter fitting remain blocked pending an explicit resolution or documented treatment of these issues.

**V1 decision:** the Villa workbook is a promising, source-linked candidate benchmark, but it is not yet approved for quantitative model comparison or empirical validation.

### 4.3 Other evidence tracks

The repository also registers Ali et al. (2020) as a candidate transient DCMD validation source and Keshavarzzadeh et al. (2020) as a method/secondary-figure source. Each evidence track must retain its own source identity, data provenance, extraction uncertainty and applicability limits. A secondary reproduction is not a substitute for primary observations.

The source register is `SOURCES.yaml`; benchmark-level metadata and observation-ledger paths are recorded in `04_experiments/BENCHMARK_REGISTRY.yaml`.

## 5. Binary NaCl thermodynamic property work

A standalone NaCl property module has been implemented at:

- `src/ai_water/nacl_properties.py`
- Tests: `tests/test_nacl_properties.py`
- Main parameterisation: Partanen & Partanen (2020), DOI [10.1021/acs.jced.0c00402](https://doi.org/10.1021/acs.jced.0c00402).

The module evaluates NaCl osmotic coefficient and water activity from temperature and molality, and provides a g/L-to-molality conversion only when solution density is supplied explicitly. The implemented API domain is 0–100 °C and 0–6 mol/kg. Alpha values are interpolated between the tabulated temperature points used by the implementation.

For the Villa feed, the approximate initial molality of 0.06872 mol/kg uses an explicitly provisional solution-density assumption of 1.000 kg/L. It is not a source-measured density.

The module has dedicated reference-value, limiting-case, monotonicity, domain and conversion tests. The repository metadata records 23 tests passing in GitHub Codespaces. The module remains **standalone**: it has not been integrated into the production channel solver, and the existing solver/property paths have not been silently replaced.

See `04_experiments/literature_benchmarks/MD-OEDI-VILLA-2018_NaCl_thermodynamic_property_audit.md` for the detailed comparison and implementation decision.

## 6. Verification status at the V1 documentation point

### Confirmed in the current working session

- The source-registry integrity test file was run after correcting the status wording for `MD-DCMD-PRIMARY-1999`.
- Result: **3 passed in 0.19 seconds**.
- The source record was independently loaded from `SOURCES.yaml`; the required phrase `raw observations not retrieved` was present.
- The standalone NaCl property module has a recorded result of **23 passing tests** in the repository's benchmark metadata.

### Full-suite status

A previous full-suite run, before the source-status correction, reported **364 passed, 1 failed, 1 skipped**. The single failure was the source-registry status wording addressed in this milestone. The full suite has **not yet been rerun after that correction**, so V1 does not claim a current full-suite pass.

### Verification commands

Run from the repository root:

```bash
python -m pip install -e ".[dev]"
pytest -q
ruff check .
```

The targeted source-registry check is:

```bash
pytest -q tests/test_source_registry_integrity.py
```

Software tests establish code behaviour for tested cases. They do not establish physical validity, experimental agreement, numerical convergence for every study, or positive net freshwater benefit.

## 7. Scientific claims permitted at V1

The repository may accurately claim that it has:

- an evidence-led software framework for accounting for AI-infrastructure heat recovery and net freshwater impact;
- implemented baseline energy/water accounting and multiple MD transport, thermal, hydraulic and uncertainty components;
- source-registered experimental benchmark candidates and explicit validation gates;
- a standalone, tested binary-NaCl water-activity/osmotic-coefficient module;
- documented data-quality, provenance, applicability and model-integration limitations.

The repository must **not** claim that it has:

- independently validated the full DCMD model against the 1999 primary experiment;
- completed quantitative validation against the Villa 3M workbook;
- established exact 3M membrane transport properties;
- integrated the new NaCl property module into the production solver;
- demonstrated a positive net freshwater benefit for an operating data centre;
- established a deployment-ready industrial digital twin or universal water savings per AI workload.

## 8. V1 exit criteria and next research gates

The following are the next gates, not completed V1 results:

1. **Full software verification:** rerun the entire pytest suite and Ruff after the source-registry correction; record the exact commit and outputs.
2. **Primary-source evidence:** continue the legal access/recovery and crosswalk for the 1999 paper; preserve the empty primary ledger until source-located observations are available.
3. **Villa data integrity:** resolve or explicitly bound the flow-rate discrepancy, preserve raw sensor values, and freeze the interpretation before model comparison.
4. **Membrane-property closure:** obtain defensible permeance, effective thermal conductivity and pore-size information, or define traceable uncertainty bounds without presenting them as measured.
5. **NaCl property integration design:** review the solver interface and local bulk-molality coupling before any integration. The standalone function must not replace the existing seawater path globally.
6. **Unfitted quantitative comparison:** freeze source-matched conditions and parameters before the first comparison; report residual metrics and extraction uncertainty.
7. **Independent/held-out evaluation:** define the split before calibration and keep held-out evidence untouched.
8. **System-level accounting:** couple measured or source-supported workload/thermal availability, cooling, pumping, electricity-water factors and a bounded counterfactual.
9. **Uncertainty and sensitivity:** distinguish empirical distributions from engineering priors and scenario grids; report convergence and preserve adverse outcomes.
10. **Research conclusion:** only after the preceding gates, evaluate whether any operating envelope produces a positive net freshwater benefit.

## 9. Version history

| Version | Date | Description |
|---|---|---|
| Research Baseline V1 | 2026-12-13 | First consolidated research/software baseline; records implemented scope, evidence provenance, current limitations and next validation gates. |

---

## Core project rule

**A passing test is evidence of software behaviour, not experimental validation. A modelled gross distillate volume is not, by itself, a net freshwater benefit.** All future versions must preserve the separation between implementation, verification, empirical validation and system-level conclusions.
