# Phase 1: Checklist and reference triage

No sub-agent was used for Part A: the tool this run executed in exposed no sub-agent facility to this agent, so the whole method ran in one agent (see 07_verification.md).

## Part A: Checklist

### Cards selected

Card root: `plugin/skills/open-paper-reviewer/references/checklists/`.

- Core (all): `core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.
- `physics/condensed-matter/nmr-musr.md` (T-NMR-MUSR): ZF/TF/LF µSR is the paper's main technique.
- `physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): Tc and Hc2 determinations underpin the normal-state argument.
- `physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): the paper proposes a static dilute or defect magnetic state as the source of the relaxation.
- `physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): TΛ is treated as an onset temperature, compared with Tc.
- `physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): impurity phases and sample equivalence are argued.
- `physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): dc magnetization is used to estimate 113 and 327 impurity levels.
- `physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): the TΛ vs Tc comparison is a sub-kelvin temperature comparison.
- `physics/methods/first-principles-evidence.md` (T-FIRST-PRINCIPLES-EVIDENCE): DFT muon-site calculations.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): Eq. (1) fits with fixed n; WHH fits.
- `physics/methods/monte-carlo-inference.md` (T-MONTE-CARLO-INFERENCE): Monte Carlo simulation of the nuclear relaxation.
- `physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): fields, ZFC/FC protocols, residual strain.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): four crystals compared with literature samples.

Techniques with no card: ac-susceptibility Tc determination (partly covered by CL-SUPERCONDUCTIVITY item 4); muon facilities are not covered by `physics/methods/large-facilities.md`, whose scope is synchrotrons, neutron sources and XFELs, so it was not selected. No ad hoc items were needed: the µSR card covers the headline technique.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is the analysis described well enough to repeat (fit functions, code)? | C-AVAILABILITY 2 | Sec. II; SI (missing) |
| P-3 | Same quantity, same value everywhere? | C-CONSISTENCY 1 | Table I vs Fig. 1; Tc of sample D |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | ΔΛ ratio; 800 ppm estimate; Hc2 margins |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1, 3-6 |
| P-6 | Separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 3-5 (80 mT curves reused across figures) |
| P-7 | Is there a comparison where the effect should be absent, shown absent? | C-CONTROLS 1 | Normal-state reference; samples with TΛ = Tc |
| P-8 | Protection against expectation (blind or pre-fixed analysis)? | C-CONTROLS 2 | Fitting of TΛ |
| P-9 | Is each ordinary alternative tested by measurement, not only argued? | C-CONTROLS 3 | Sec. IV.B mechanisms |
| P-10 | Is tier-3 evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H4, H6 |
| P-11 | More than one independent kind of measurement per headline? | C-EVIDENCE 2 | ZF, TF, LF, DFT |
| P-12 | Conclusions no stronger than results? | C-EVIDENCE 3 | Abstract, Sec. V |
| P-13 | Values beyond established limits? | C-EVIDENCE 4 | Λ, Hc2 values |
| P-14 | Every processing step described? | C-PROCESSING 1 | Fit models (SI) |
| P-15 | Unprocessed data shown or available? | C-PROCESSING 2 | Asymmetry spectra |
| P-16 | Robust to processing choices? | C-PROCESSING 3 | Fixed n = 2.5 |
| P-17 | Number of independent samples stated? | C-STATISTICS 1 | 4 crystals, 3 for TF |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | TΛ - Tc gaps |
| P-19 | Analysis choices disclosed? | C-STATISTICS 3 | Which literature data refitted in Fig. 1 |
| P-20 | Scatter matches stated uncertainties? | C-STATISTICS 4 | Fig. 3 |
| P-21 | Each quantity has an uncertainty, with its origin? | C-UNCERTAINTY 1 | Table I |
| P-22 | Uncertainties propagated? | C-UNCERTAINTY 2 | Hc2(0) from WHH and scaling |
| P-23 | Calibration described? | C-UNCERTAINTY 3 | Thermometry, field |
| P-24 | ZF: nuclear vs electronic relaxation separated, and LF used to show static vs fluctuating fields? | T-NMR-MUSR 5 | Figs. 3, 6; Sec. IV.A |
| P-25 | Background from muons outside the sample measured and subtracted; volume fraction? | T-NMR-MUSR 6 | Fit model (SI) |
| P-26 | TF analysis: field-distribution model, components, nuclear contribution? | T-NMR-MUSR 7 | Figs. 3-5 |
| P-27 | Muon site identified and its perturbation considered? | T-NMR-MUSR 8 | Sec. IV.A.1 |
| P-28 | Definition of Tc and agreement between probes? | CL-SUPERCONDUCTIVITY 4 | Sec. II; Fig. 2 |
| P-29 | Critical-field criterion stated and compared across probes? | CL-SUPERCONDUCTIVITY 5 | Sec. III.A; Fig. 2 |
| P-30 | Which phase superconducts (Ru inclusions, 3-K phase)? | CL-SUPERCONDUCTIVITY 6 | Sec. IV.B.3 |
| P-31 | Is the proposed magnetic state static and bulk? | CL-EXOTIC-GROUND-STATES 1 | Sec. IV.B.1; Fig. 6 |
| P-32 | Does the signal belong to the main phase, not secondary phases or surface? | CL-EXOTIC-GROUND-STATES 2 | Sec. IV.B.2-3 |
| P-33 | Is disorder quantified and tested as the cause? | CL-EXOTIC-GROUND-STATES 4 | Sec. IV.B.1, IV.B.3 |
| P-34 | Is the TΛ feature a sharp transition or a crossover? | CL-PHASE-TRANSITIONS 2 | Fig. 3; Eq. (1) |
| P-35 | Bulk thermodynamic signature at the claimed onset? | CL-PHASE-TRANSITIONS 3 | Sec. IV.C (cited thermodynamics) |
| P-36 | Is the width of the transition intrinsic or from inhomogeneity? | CL-PHASE-TRANSITIONS 7 | Tc vs TΛ spread |
| P-37 | Homogeneity within a crystal and batch? | T-CRYSTAL-GROWTH 6 | Samples A-D |
| P-38 | Single grain, no misoriented regions? | T-CRYSTAL-GROWTH 7 | Laue images (SI) |
| P-39 | Which specimen each measurement used, and were checks on that specimen? | T-CRYSTAL-GROWTH 8 | dc susceptibility on pieces from same rods |
| P-40 | Holder/background contributions in magnetization? | T-MAGNETOMETRY 2 | Fig. S4 (SI) |
| P-41 | Signal above detection limit? | T-MAGNETOMETRY 4 | 600 ppm, 1.3% impurity estimates |
| P-42 | Normalisation to impurity fraction? | T-MAGNETOMETRY 5 | Same |
| P-43 | Thermometer, calibration and scale? | T-CRYOGENICS-THERMOMETRY 1 | FLAME, VMS |
| P-44 | Sample temperature equals thermometer temperature? | T-CRYOGENICS-THERMOMETRY 2 | Weak-link mode |
| P-45 | Thermometers in field corrected? | T-CRYOGENICS-THERMOMETRY 6 | TF up to 1 T |
| P-46 | Time to equilibrium after T or field changes? | T-CRYOGENICS-THERMOMETRY 7 | Temperature scans |
| P-47 | Functional and its biases stated? | T-FIRST-PRINCIPLES-EVIDENCE 1 | Sec. IV.A.1 |
| P-48 | Convergence and pseudopotentials stated? | T-FIRST-PRINCIPLES-EVIDENCE 2 | Sec. IV.A.1 |
| P-49 | Structural model (supercell, relaxation)? | T-FIRST-PRINCIPLES-EVIDENCE 3 | Sec. IV.A.1 |
| P-50 | Does the calculation test the interpretation? | T-FIRST-PRINCIPLES-EVIDENCE 7 | Muon-induced scenario |
| P-51 | Model form and components justified? | T-MODEL-FITTING 1 | Eq. (1); spectra fits |
| P-52 | Parameter correlations reported? | T-MODEL-FITTING 2 | TΛ vs n vs ΔΛ |
| P-53 | Residuals and goodness of fit shown? | T-MODEL-FITTING 4 | Figs. 3-5 |
| P-54 | Fixed parameters and sensitivity to them? | T-MODEL-FITTING 6 | n = 2.5 |
| P-55 | How fitted uncertainties were obtained? | T-MODEL-FITTING 7 | Table I |
| P-56 | Simulation validated against data where the quantity does not matter? | T-MONTE-CARLO-INFERENCE 1 | Nuclear Monte Carlo (Fig. S12) |
| P-57 | Field at the sample, remanent field in ZF? | T-SAMPLE-ENVIRONMENT 1 | ZF; LF 0.075 mT |
| P-58 | Thermal and field history (ZFC/FC) stated? | T-SAMPLE-ENVIRONMENT 2 | Fig. 2; TF data |
| P-59 | Strain in the sample (residual mounting strain)? | T-SAMPLE-ENVIRONMENT 4 | "absence of applied strain" |
| P-60 | Yield: how many samples measured and showed the effect? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | 4 of 4 |
| P-61 | Independent preparations? | T-REPRODUCIBILITY-ACROSS-SAMPLES 2 | Different growth rods |
| P-62 | Spread between samples related to measured properties? | T-REPRODUCIBILITY-ACROSS-SAMPLES 3 | ΔΛ vs impurity level |
| P-63 | Comparison with other laboratories' values against their spread? | T-REPRODUCIBILITY-ACROSS-SAMPLES 6 | Fig. 1 |

Dropped as not applicable: T-NMR-MUSR 1-4 (NMR shifts, T1, spectra); CL-SUPERCONDUCTIVITY 1-3 (resistance, shielding fraction, heat-capacity anomaly: the paper's Tc comes from ac susceptibility and is not a claim of superconductivity); CL-EXOTIC-GROUND-STATES 3, 5-8 (spin liquid, ferroelectric, dielectric, density wave, nematic); CL-PHASE-TRANSITIONS 1, 4-6 (order parameter, order, exponents, QCP); T-CRYSTAL-GROWTH 1-5 (growth route and composition: referred to Ref. [31] and SI, not argued in the paper); T-MAGNETOMETRY 1, 3, 6, 7; T-CRYOGENICS-THERMOMETRY 3-5 (device electron temperature, excitation, RF heating); T-FIRST-PRINCIPLES-EVIDENCE 4-6; T-MODEL-FITTING 3, 5, 8; T-MONTE-CARLO-INFERENCE 2-8 (no inference from the simulation); T-SAMPLE-ENVIRONMENT 3, 5; T-REPRODUCIBILITY-ACROSS-SAMPLES 4, 5, 7.

## Part B: Reference triage

Record check: `scripts/verify_citations.py` was run once on the 59 references that carry a DOI or arXiv identifier (all except [37], a book). Result: 58 match; [17] was flagged on the first author only because the review's input spelled "Rømer" as "Romer"; the record (Rømer et al., Phys. Rev. Research 4, 033011, 2022) matches the paper's citation. [37] (Yaouanc and Dalmas de Réotier, Oxford University Press 2011) not checked (no identifier).

Notices found: [21] Benhabib et al. carries a publisher correction (doi:10.1038/s41567-020-01090-2, published 28 October 2020); [33] Riseman et al. carries an erratum (Nature 404, 629 (2000), doi:10.1038/35007118), which, as opened, concerns the 45° misinterpretation of the Laue patterns and the flux-line-lattice orientation; the paper uses [33] only for Hc2∥c(T) data, which the erratum does not concern. [30] is cited by its v1 title; a v2 with a new title ("Origin of enhanced muon-spin relaxation rate in superconducting Sr2RuO4") was posted on 10 Dec 2026, after the reviewed paper.

### References the argument leans on

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [30] Li et al., arXiv:2512.24585 | Source of Fig. 1 data and of the Tc-normalized Hc2 scaling used in the WHH fits | Fig. 1; Sec. III.A; IV.C | matches (v1) | none; newer v2 exists | high |
| [16] Grinenko et al., Nat. Commun. 12, 3920 (2021) | Source of sample D's Tc; Eq. (1) form; Fig. 1 data; pressure result discussed in IV.C | Sec. I, II, IV.C | matches | none | high |
| [22] Grinenko et al., Nat. Phys. 17, 748 (2021) | Eq. (1) form; Fig. 1 data; reported split under stress | Sec. I, IV.C | matches | none | high |
| [45] Huddart et al., PRL 127, 237002 (2021) | Muon site "confirmed" | Sec. IV.A.1 | matches | none | high |
| [50] Fittipaldi et al., Nat. Commun. 12, 5792 (2021) | LE-µSR numbers (depths, onsets) for surface magnetism | Sec. IV.B.2 | matches | none | high |
| [33] Riseman et al., Nature 396, 242 (1998) | Hc2∥c(T) comparison data in Fig. 2 | Sec. III.A | matches | erratum (not on Hc2) | medium |
| [34] Kittaka et al., PRB 80, 174514 (2009) | Hc2∥c(T) comparison data in Fig. 2 | Sec. III.A | matches | none | medium |
| [35] WHH, Phys. Rev. 147, 295 (1966) | Hc2 fit form | Sec. III.A | matches | none | medium |
| [24] Li et al., PNAS 118 (2021); [25] Li et al., Nature 607 (2022); [26] Jerzembeck et al., PRB 110 (2024) | No thermodynamic evidence for split transitions | Sec. I, IV.C | match | none | medium |
| [36] Hayano et al. (1979); [37] Yaouanc & Dalmas de Réotier (2011) | LF decoupling and ZF/TF reasoning | Sec. III.D, IV.B.1 | [36] matches; [37] not checked | none | medium |
| [46] Fiory (1981); [47] Gist & Dodds (1984) | Lorentzian Kubo-Toyabe for dilute moments (basis of ~800 ppm estimate) | Sec. IV.B.1 | match | none | medium |
| [38]-[42] Brandt; Zeldov et al.; Brandt et al. | Geometrical barrier caveat for LF below Tc | Sec. III.D | match | none | medium |
| [52] Maeno et al., PRL 81, 3765 (1998) | Ru-inclusion Tc ≈ 3 K and Hc2 ≈ 1 T | Sec. IV.B.3 | matches | none | medium |
| [6], [7], [27], [28], [29] | Literature ZF data in Fig. 1 | Fig. 1; IV.C | match | none | medium |
| [19] Willa et al., PRB 104, 024511 (2021) | Inhomogeneous TRSB model | Sec. I, IV.B.1 | matches | none | medium |
| [53]-[60] | Muon diffusion/trapping as relaxation mechanism | Sec. IV.B.4 | match | none | low |
| [43], [44] | CASTEP, MuFinder codes | Sec. IV.A.1 | match | none | medium |
| [31], [32] | Crystal growth; musrfit | Sec. II | match | none | low |

Background, low priority (record checked, no problem unless named): [1]-[5], [8]-[15], [17], [18], [20], [21] (publisher correction, background use only), [23], [48], [49], [51].

### Incomplete or placeholder citations

None found. Every bracketed number has an entry. The SI items (Figs. S3, S4, S9, S12-S15) are referred to but not supplied.

### Relevant work not cited

- Li et al., arXiv:2512.24585v2 (10 Dec 2026), the revised version of the paper's own Ref. [30], now discusses clean unstrained samples with "a surprisingly low TBTRS ∼ 1 K and a very large ∆Λ", which it attributes to a secondary magnetic contribution with T* ∼ 1 K. It postdates the reviewed paper, so its absence is not an omission by the authors, but a reader comparing the two would want it.
