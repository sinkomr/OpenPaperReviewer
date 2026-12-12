# Phase 1: Checklist and reference triage

This run had no tool for spawning sub-agents, so Part A was written by the main agent (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): magnetic order claimed; disorder quantified.
- `references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): TC and FOMT.
- `references/checklists/physics/condensed-matter/neutron-scattering.md` (T-NEUTRON-SCATTERING): SCND structure and moment.
- `references/checklists/physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): VSM M(B), χ(T).
- `references/checklists/physics/condensed-matter/specific-heat.md` (T-SPECIFIC-HEAT): Cp, Schottky, entropy.
- `references/checklists/physics/condensed-matter/x-ray-absorption.md` (T-X-RAY-ABSORPTION): XANES/EXAFS.
- `references/checklists/physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): flux-grown crystals, disorder.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): structure relied on from XRD (mostly in [46]).
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): CEF fit, EXAFS fit, magnetic refinement.
- `references/checklists/physics/methods/large-facilities.md` (T-LARGE-FACILITIES): ISIS, PETRA III.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): Sample 1 / Sample 2.

Techniques with no card: crystal-electric-field (CEF) analysis of bulk data (Stevens-operator fits, ground-state composition) — ad hoc items below; magnetic representational analysis is partly covered by T-NEUTRON-SCATTERING item 2.

Dropped as not applicable: CL-EXOTIC-GROUND-STATES items 3, 5–8 (no spin liquid, ferroelectric, density wave or nematic claim); T-NEUTRON-SCATTERING items 6–8 (no inelastic or SANS data); T-X-RAY-ABSORPTION items 3, 6–8 (transmission, no dichroism); T-SPECIFIC-HEAT items 5–6 (no ac/DSC); CL-PHASE-TRANSITIONS items 5–6; T-CRYSTAL-GROWTH item 2; T-XRD items 3–5, 7–8; T-LARGE-FACILITIES item 1; T-REPRODUCIBILITY items 5–7; T-MAGNETOMETRY items 2–3 (bulk crystal, moment large).

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY 1 | All |
| P-2 | Is the CEF fitting code available or described well enough to re-implement (cost function, weights, ranges, χ0 handling)? | C-AVAILABILITY 2 | Sec. IV.A |
| P-3 | Do reported quantities carry uncertainties (CEF parameters, mc, TC, EXAFS R-factor)? | C-UNCERTAINTY 1–2 | Tables II–IV |
| P-4 | Is magnetometer calibration / mass normalisation described? | C-UNCERTAINTY 3, T-MAGNETOMETRY 1, 5 | Fig. 1a, 4b,d |
| P-5 | Is there a comparison in which the effect should be absent (e.g. ordered vs disordered model; NdAlSi measured under same conditions)? | C-CONTROLS 1 | Sec. III.B–C |
| P-6 | Are ordinary alternatives to the headline interpretation (exchange differences, band structure, local disorder) tested? | C-CONTROLS 3 | Sec. IV.B |
| P-7 | Is tier-3 evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract sentences 5–6 |
| P-8 | Do several independent measurements support each headline claim? | C-EVIDENCE 2 | All headline claims |
| P-9 | Do conclusions match body results without overstatement? | C-EVIDENCE 3 | Abstract, Sec. V |
| P-10 | Does any value exceed a limit set by theory (e.g. moment beyond what the fitted GS allows)? | C-EVIDENCE 4 | Table II vs Sec. IV.B |
| P-11 | Is every processing step described (χ0, phonon subtraction, EXAFS background)? | C-PROCESSING 1 | Figs. 3, 4 |
| P-12 | Do features survive reasonable processing changes? | C-PROCESSING 3 | Fig. 4c entropy, EXAFS |
| P-13 | Is the number of samples stated, and which sample each measurement used? | C-STATISTICS 1, T-CRYSTAL-GROWTH 8 | Methods |
| P-14 | Are analysis choices disclosed (fixed parameters, fit range)? | C-STATISTICS 3 | Sec. IV.A |
| P-15 | Is each quantity consistent across text, tables and figures? | C-CONSISTENCY 1 | moments, levels, g-ratios |
| P-16 | Can derived numbers be recomputed from given values (eigenvectors, moments, χ curves)? | C-CONSISTENCY 2 | Tables IV–V, Figs. 4–6 |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2, 4 |
| P-18 | Is long-range, bulk order shown (not short-range)? | CL-EXOTIC-GROUND-STATES 1, CL-PHASE-TRANSITIONS 3 | Sec. III.B, Fig. 4a |
| P-19 | Is order shown to belong to the main phase (no Ga inclusions, impurity phases)? | CL-EXOTIC-GROUND-STATES 2, T-CRYSTAL-GROWTH 4 | Sec. II |
| P-20 | Is structural disorder quantified and is its effect on the property tested? | CL-EXOTIC-GROUND-STATES 4 | Sec. III.B–C, IV |
| P-21 | Is the order parameter measured, and the transition order (FOMT) shown with hysteresis? | CL-PHASE-TRANSITIONS 1, 4 | Fig. 1a, 2b |
| P-22 | Is the magnetic origin of the extra Bragg intensity shown? | T-NEUTRON-SCATTERING 1 | Fig. 2a,b |
| P-23 | Were other symmetry-allowed magnetic models refined against the same data, with reported agreement? | T-NEUTRON-SCATTERING 2 | Table I–II |
| P-24 | How was the ordered moment normalised (form factor, extinction, absorption)? | T-NEUTRON-SCATTERING 3 | Table II |
| P-25 | Absorption / Al-holder background in SCND considered? | T-NEUTRON-SCATTERING 4–5 | Sec. II |
| P-26 | Demagnetising correction and sample shape for M(B), Bc? | T-MAGNETOMETRY 6 | Fig. 1a |
| P-27 | Range and terms of χ(T) fits stated (Curie–Weiss, χ0)? | T-MAGNETOMETRY 7 | Fig. 4b |
| P-28 | Lattice background (LaGaSi) subtraction and its uncertainty; entropy balance? | T-SPECIFIC-HEAT 7–8 | Fig. 4a,c |
| P-29 | Sample mass, addenda, and relaxation fit quality reported? | T-SPECIFIC-HEAT 1–3 | Fig. 4a |
| P-30 | Transmission sample thickness, edge step, uniformity? | T-X-RAY-ABSORPTION 1–2 | Sec. II |
| P-31 | Edge energy calibration and reference compounds for valence? | T-X-RAY-ABSORPTION 4 | Fig. 3a |
| P-32 | EXAFS fit: k and R ranges, k weight, number of variables vs independent points, S0², uncertainties? | T-X-RAY-ABSORPTION 5 | Table III |
| P-33 | Composition measured (EDS results reported)? | T-CRYSTAL-GROWTH 5–6 | Sec. II |
| P-34 | Single crystal / single grain shown for anisotropy measurements? | T-CRYSTAL-GROWTH 7 | Figs. 1a, 4b |
| P-35 | Structure refinement: fit and plausibility shown, not just indices? | T-XRD 6 | Sec. III.B (300 K), [46] |
| P-36 | Number of free parameters matched to data; justification of model form (B6m fixed)? | T-MODEL-FITTING 1, 6 | Sec. IV.A |
| P-37 | Correlations and uniqueness of CEF parameters reported? | T-MODEL-FITTING 2 | Table IV |
| P-38 | Residuals and goodness of fit shown? | T-MODEL-FITTING 4 | Fig. 4b,c,d; Fig. 3d |
| P-39 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | Tables II–IV |
| P-40 | Instrument configuration, reduction software and resolution reported for SXD and P64? | T-LARGE-FACILITIES 3, 6, 7 | Sec. II |
| P-41 | Are replicate CEF fits from independent preparations (Sample 2 from same batch)? | T-REPRODUCIBILITY 1–2 | Sec. IV.A |
| P-42 | Comparison NdGaSi vs NdAlSi: are differences larger than method differences (bulk-fit vs INS)? | T-REPRODUCIBILITY 6 | Table VI |
| P-43 | Does the fitted CEF ground state reproduce the measured ordered and saturated moments? | ad hoc (CEF) | Table II, Fig. 1a, Sec. IV.B |
| P-44 | Is the CEF scheme determined by spectroscopy (INS) or only by bulk fits; are bulk-fit parameter sets unique? | ad hoc (CEF); benchmark: Yang et al. [50] (INS-based determination) | Sec. IV.A |
| P-45 | Does the fitted Hamiltonian respect the site symmetry, and is the effect of truncating sixth-order terms tested? | ad hoc (CEF); benchmark: Walter [86] | Sec. IV.A |
| P-46 | For a site with random ligand occupation, is the average symmetry the appropriate one for the single-ion CEF, or is a distribution of local CEFs considered? | ad hoc (CEF); benchmark: Darone et al. [36] (Ga/Si mixing) — unverified judgement unless [36] is opened | Sec. III.A, IV |

## Part B: Reference triage

`scripts/verify_citations.py` was run on 21 references with identifiers looked up through Crossref/OpenAlex (`refs.json` in the scratch work directory). All 21 matched their records.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [50] Yang et al., PRB 112, 054439 (2025), doi:10.1103/zxc4-6xvk (arXiv:2508.10675) | Source of NdAlSi CEF parameters, GS wavefunction (76% \|±9/2⟩), comparison benchmark for the headline contrast | Intro, Sec. IV.A–B, Table VI, Fig. 5–7 | matches (title has inline math; compared by hand) | none | high |
| [20] Gaudet et al., Nat. Mater. 20, 1650 (2021), doi:10.1038/s41563-021-01062-8 | NdAlSi magnetic structure (INC, FIM), I41md structure via SCND+SHG; comparison | Intro, Sec. III.A–B, IV.B | matches | none | high |
| [46] Saraswati et al., PRM 10, L031202 (2026), doi:10.1103/djlm-1y1h | Source of the crystals; single-crystal XRD establishing I41/amd with Ga/Si mixing; FM below 11 K, AHC | Sec. I, II, III.A, IV.A | matches | none | high |
| [36] Darone et al., JSSC 201, 191 (2013), doi:10.1016/j.jssc.2013.02.029 | Complete Ga/Si mixing, α-ThSi2 type, D2d site in RE(Ga,Si)2 | Sec. I, III.A, IV.B | matches | none | high |
| [15] Bouaziz et al., PRB 109, L201108 (2024), doi:10.1103/physrevb.109.l201108 | Theoretical basis: frustrated SX drives INC order in RAlSi; DMI small; CEF anisotropy decides | Sec. I, IV.B | matches; citation in paper lacks the article number L201108 | none | high |
| [47] Zhong et al., JMMM 617, 172855 (2025) | NdGaSi FM below 11 K, easy axis c | Sec. I | matches | none | medium |
| [88] Wang, PLA 35, 383 (1971) | Formula for starting B20 (Eq. 5) | Sec. IV.A | matches | none | medium |
| [86] Walter, JPCS 45, 401 (1984) | D2d CEF Hamiltonian form | Sec. IV.A | matches | none | medium |
| [37] Ram et al., PRB 108, 024428 (2023) | CEF formalism; cited for "point-charge model" limitation | Sec. IV.A–B | matches | none | medium |
| [33] Kurumaji, arXiv:2506.04000 | Alternative fan-type interpretation of NdAlSi | Sec. I | matches | none | medium |
| [32] Wang et al., PRB 105, 144435 (2022) | NdAlSi phases | Sec. I | matches | none | low |
| [62] Hubbell et al., JPCRD 4, 471 (1975) | X-ray form factors Al vs Si | Sec. III.A | matches | correction (erratum doi:10.1063/1.555554) | low |

Background, low priority (record check of those with identifiers above all matched; others not checked as they carry no identifier in the paper): [1]–[14], [16]–[19], [21]–[31], [34], [35], [38]–[45], [48], [49], [51]–[61], [63]–[85], [87], [89]–[91]. Of these, [31], [43], [51], [53], [59], [69], [78], [90], [91] were checked and match. [62] carries an erratum (does not affect its use here).

### Incomplete or placeholder citations

- [15] gives "Physical Review B 109 (2024)" with no article number (record: L201108).
- [24], [29] (APL Materials) and [39] (APL 127 (2025)) give no article number.
- [30] "Nature Communications (2026)" gives no volume or article number.
- [58] is the Supplementary Information, which is not included and not on arXiv.
- [45] title lower-case "gdgasi" (cosmetic).

### Relevant work not cited

- No specific source named with confidence beyond what is cited; the paper's NdAlSi comparison relies on [50], and an INS study of NdGaSi itself (which would be the direct test) does not appear to exist in the reference list. Not added as a citation.
