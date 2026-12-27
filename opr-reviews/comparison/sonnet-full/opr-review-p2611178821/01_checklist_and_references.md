# Phase 1: Checklist and reference triage

No sub-agents were available in this run; Part A and Part B were done by the single agent.

## Part A: Checklist

### Cards selected

All seven core cards: `core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards whose `applies_when` line matches (paths relative to `skill/references/checklists/`):

- CL-SUPERCONDUCTIVITY: `physics/condensed-matter/superconductivity.md` (resistive Tc, critical current, field response).
- CL-PHASE-TRANSITIONS: `physics/condensed-matter/phase-transitions.md` (BKT transition, quantum critical point, scaling collapse, critical exponents).
- T-TRANSPORT: `physics/condensed-matter/transport.md` (rho_xx, Hall, dV/dI).
- T-VAN-DER-WAALS: `physics/condensed-matter/van-der-waals-materials.md` (twisted moiré trilayer device).
- CL-EXOTIC-GROUND-STATES: `physics/condensed-matter/exotic-ground-states.md` (density-wave claim).
- T-QUANTUM-TRANSPORT: `physics/condensed-matter/quantum-transport.md` (weak localisation is argued against).
- T-FIELD-EFFECT-DEVICES: `physics/condensed-matter/field-effect-devices.md` (gate-tuned density).
- `physics/methods/model-fitting.md` (FTS fits, Fig. 4c simulation).
- `physics/methods/cryogenics-thermometry.md` (60 mK data, large dc bias, field).
- `physics/methods/reproducibility-across-samples.md` (one device carries the headline).

**Dropped items** (plainly not applicable): superconductivity items 2, 3 and 6 (bulk shielding fraction, heat capacity and phase purity are not accessible for a single 2D device; phase identity is set by the stack); phase-transitions items 3 and 4 (bulk thermodynamic anomaly, order of transition: the paper claims continuous transitions in a 2D device); transport item 5 (current homogeneity is covered by P-35 and P-36); van der Waals items 1, 5, 6, 7, 8 (layer number, strain/doping, contacts, processing history, dielectric environment are not the basis of any claim); exotic-ground-states items 1-6 and 8; quantum-transport items other than 4; field-effect items 1-3, 6-8 (no transistor figures of merit); model-fitting items 3, 5, 7, 8; cryogenics items 1, 4, 7; reproducibility items 3-7 (no cross-sample or cross-lab comparison is made in the main text).

**Techniques with no card:** finite-temperature scaling of magnetic-field-tuned superconductor-insulator transitions beyond the generic scaling item in CL-PHASE-TRANSITIONS; differential-resistance (nonlinear transport) analysis of zero-bias anomalies; Bose-Hubbard model with Andreev dissipation. Ad hoc items P-55 to P-59 cover the headline-relevant parts, each with a named benchmark source.

### Items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with where and in what form? | C-AVAILABILITY 1 | Data statement; all figures |
| P-2 | Is the analysis described precisely enough to rewrite it (FTS procedure, Fig. 4c model)? | C-AVAILABILITY 2 | Figs. 2c, 4c |
| P-3 | Does each reported quantity (Bc, Rc, zνB, T*, TBKT, Ic, 6.8 kΩ) carry an uncertainty and a stated method? | C-UNCERTAINTY 1 | Secs. II.A-II.C |
| P-4 | Are uncertainties carried into derived quantities (Rc/RQ, exponents, ratios of scales)? | C-UNCERTAINTY 2 | Sec. II.B |
| P-5 | Is calibration of thermometry and of the geometric conversion to sheet resistance described? | C-UNCERTAINTY 3 | Methods; Figs. 1-3 |
| P-6 | Is there a comparison in which the claimed effect should be absent and is shown to be absent (for example a normal-state or fermionic-insulator reference)? | C-CONTROLS 1 | Secs. II.B, II.C |
| P-7 | Is every ordinary alternative to each headline interpretation tested by a measurement, not only argued against? | C-CONTROLS 3 | H1, H4, H7-H9 |
| P-8 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H1, H2, H4, H5, H7, H9, H10 |
| P-9 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | All headline claims |
| P-10 | Does each conclusion correspond to a specific result, stated no more strongly than it? | C-EVIDENCE 3 | Abstract; Conclusions |
| P-11 | Does any value lie beyond an established limit or far beyond others' values? | C-EVIDENCE 4 | Pauli limit under B_par; RQ |
| P-12 | Is each processing step between raw data and plotted result described (FTS fitting, offsets, symmetrisation, Tc criterion)? | C-PROCESSING 1 | Figs. 1c, 2, 3e |
| P-13 | Is unprocessed data shown or available alongside processed data for the headline results? | C-PROCESSING 2 | Fig. 2c, 3e |
| P-14 | Do the features claims rest on survive reasonable processing changes (FTS window, Bc, Tc criterion)? | C-PROCESSING 3 | Figs. 1c, 2c |
| P-15 | Is the number of independent samples stated and what counts as one? | C-STATISTICS 1 | One device vs "different samples" |
| P-16 | Are conclusions based on effect sizes with uncertainties, not only qualitative agreement? | C-STATISTICS 2 | Figs. 2c, 4c |
| P-17 | Are analysis choices (data shown as representative, window, curves chosen) disclosed? | C-STATISTICS 3 | Figs. 2c, 3, 4 |
| P-18 | Is the scatter consistent with the stated measurement? | C-STATISTICS 4 | Figs. 2, 3 |
| P-19 | Does each quantity have the same value everywhere (6.8 kΩ, 0.62RQ, Ic, T*, Tc vs TBKT)? | C-CONSISTENCY 1 | Text, captions, figures |
| P-20 | Can the quoted numbers be recomputed (0.62RQ, 6.8 kΩ/RQ, Pauli limit)? | C-CONSISTENCY 2 | Secs. II.A-II.C |
| P-21 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-22 | Where panels are presented as separate measurements, are the data different? | C-CONSISTENCY 4 | Fig. 3c/d vs 3e; Fig. 3a vs 4b |
| P-23 | Does resistance fall to zero within stated resolution, with the residual in ohms and as a fraction of normal-state resistance? | CL-SUPERCONDUCTIVITY 1 | Fig. 1a, 1b |
| P-24 | Which criterion defines each Tc (20%, TBKT), and do different probes agree? | CL-SUPERCONDUCTIVITY 4 | Fig. 1c-e |
| P-25 | Does the transition respond to field and current as expected and are the criteria for Ic and Bc stated? | CL-SUPERCONDUCTIVITY 5 | Figs. 2, 3 |
| P-26 | Is an order parameter or broken symmetry shown that couples to the "density wave"? | CL-PHASE-TRANSITIONS 1 | H3 (resistance peak) |
| P-27 | Is the BKT feature shown to be a transition, not a crossover, given 2D size and field? | CL-PHASE-TRANSITIONS 2 | Fig. 1e |
| P-28 | For the scaling collapse: is the fitted range, how Bc was fixed, correction terms and sensitivity of the exponent stated? | CL-PHASE-TRANSITIONS 5 | Fig. 2c |
| P-29 | For the quantum critical claim: is the transition followed to low T with a stated tuning parameter, over a wide enough range, with disorder considered? | CL-PHASE-TRANSITIONS 6 | Fig. 2 |
| P-30 | How broad is the transition and is the width intrinsic or caused by inhomogeneity? | CL-PHASE-TRANSITIONS 7 | Figs. 1, 2b |
| P-31 | Which contacts carried current and sensed voltage, and are the contacts ohmic? | T-TRANSPORT 1 | All transport |
| P-32 | How was resistance converted to sheet resistance (formula, geometry, thickness)? | T-TRANSPORT 2 | Rc, 6.8 kΩ |
| P-33 | How was the Hall signal separated from offsets, and is the raw transverse signal shown? | T-TRANSPORT 3 | Fig. 2b inset |
| P-34 | Does the Hall data permit the model used to interpret it (single carrier type, uniform sample)? | T-TRANSPORT 4 | Hall claim |
| P-35 | Does the result not depend on which contact pair is used? | T-TRANSPORT 5 | SM Note 3 (missing) |
| P-36 | What excitation was used, and does the result not depend on it (heating at 200 nA)? | T-TRANSPORT 6 | Fig. 3 |
| P-37 | How were the twist angle and homogeneity in the finished device determined? | T-VAN-DER-WAALS 2 | theta = 1.3 deg |
| P-38 | Is twist-angle and strain variation across the measured region shown (several contact pairs, local imaging)? | T-VAN-DER-WAALS 3 | "clean" claim |
| P-39 | Are images locating bubbles and wrinkles shown for the channel? | T-VAN-DER-WAALS 4 | "clean" claim |
| P-40 | For a density wave: is a static long-range modulation with its own transition shown and distinguished from other origins? | CL-EXOTIC-GROUND-STATES 7 | H3 |
| P-41 | For the weak-localisation exclusion: is the regime of the formula shown to apply and are other explanations allowed for? | T-QUANTUM-TRANSPORT 4 | Sec. II.B |
| P-42 | How was carrier density from gate capacitance checked against Hall data? | T-FIELD-EFFECT-DEVICES 5 | Filling v |
| P-43 | Is gate leakage small compared with the signal in the dual-gate device? | T-FIELD-EFFECT-DEVICES 4 | All data |
| P-44 | Is the model (G_coh + G_inc), including the number of components and free parameters, justified and matched to the data? | model-fitting 1 | Fig. 4c |
| P-45 | Are correlations between fitted parameters shown, and is each parameter determined by the data? | model-fitting 2 | Fig. 4c |
| P-46 | Are residuals shown across the fitted range, and is quality judged by more than "qualitative agreement"? | model-fitting 4 | Figs. 2c, 4c |
| P-47 | Which parameters were fixed or bounded and how do results change with those choices? | model-fitting 6 | Fig. 4c |
| P-48 | Is the electron temperature measured in the same setup, or assumed equal to the fridge temperature? | cryogenics-thermometry 3 | 60 mK data; Fig. 3 |
| P-49 | How are lines filtered and anchored, and is RF heating excluded? | cryogenics-thermometry 5 | Methods (missing) |
| P-50 | Is the thermometer's field dependence known, or is temperature measured insensitive to field? | cryogenics-thermometry 6 | Figs. 2, 3 |
| P-51 | How many devices were made and measured, and is the headline from the best device? | reproducibility 1 | One device |
| P-52 | Do replicates come from independent preparations or from one device? | reproducibility 2 | "different contact pairs", 1.26 deg sample |
| P-53 | Does the paper show a measurement that separates Cooper-pair (bosonic) from interaction-corrected fermionic insulating behaviour? | ad hoc; benchmark C-007, C-004 (unverified judgement where noted in Phase 5) | R ~ ln T, zero-bias peak, Hall |
| P-54 | Is the critical-resistance value 0.62RQ compared with the spread across materials and with the sample's normal-state resistance? | ad hoc; benchmark C-001, C-003 | H5 |
| P-55 | Is the exponent zνB = 2.3 compared with known universality classes and with the spread found in the field? | ad hoc; benchmark C-001, C-003, C-005 | H6 |
| P-56 | Is the Hall resistance at the transition compared with what the dirty-boson theory predicts? | ad hoc; benchmark C-006 | H8 |
| P-57 | Is the result compared with prior magnetic-field-tuned SIT in the same family of devices (twisted trilayer graphene)? | ad hoc; benchmark C-002 | H4, H5, H6, H11 |

## Part B: Reference triage

The reference list was checked against Crossref (and arXiv for [64]) with `scripts/verify_citations.py`. Records were found by searching each entry on first author, title, venue and year, then confirmed with the script: 70 identifiers checked, all 70 records match first author, year and title (for [65] and [60] the title field in the record carries markup and the script could not compare it; compared by hand: matches). Entries [47] (Supplement, URL not inserted) and [70] (Tinkham, textbook) have no identifier and were not checked. Notices found on records: a correction on [7] (Andrei and MacDonald, doi:10.1038/s41563-020-00917-w) and on [50] (Xie et al., Phys. Rev. B 104, 115167); neither is a source of any claim in the paper (both are background).

### Reference table (references the argument leans on)

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [34] Fisher, Weichman, Grinstein, Fisher 1989 | Theoretical basis for bosonic SIT and RQ | Intro; Sec. II.B (Rc "expected for a bosonic transition [34]") | matches | none | high (theory basis, not opened beyond record) |
| [62] M. P. A. Fisher 1990 | Basis of FTS and the dirty-boson picture | Sec. II.B | matches | none | high |
| [68] Steiner, Breznay, Kapitulnik 2008 | Comparison: Rc and zν values; quantum percolation | Sec. II.B | matches | none | high |
| [69] Lee, Wang, Kivelson 1993 | Basis for "quantum percolation" reading of zν | Sec. II.B | matches | none | high |
| [64] Mahapatra et al. (arXiv 2507.10687) | Prior magnetic-field-tuned SIT in twisted trilayer graphene | Sec. II.B | matches | none (arXiv v2) | high |
| [67] Efetov and Tschersich 2003 | Basis for ln T, zero-bias anomaly and Coulomb-blockade channel G_inc | Secs. II.B-II.D | matches | none | high |
| [71] Feigel'man, Larkin, Skvortsov 2000 | Theoretical basis of Andreev conductance channel | Sec. II.D | matches | none | high (theory basis of Fig. 4) |
| [72] Feigel'man, Larkin 1998 | Theoretical basis for E_C* = E_C exp(-pi G_A/4) | Sec. II.D | matches | none | high (no full text reachable; see Phase 4) |
| [40] Sacépé, Feigel'man, Klapwijk 2020 | Review: non-universality of Rc and the dissipation/granularity caveats | Intro; Sec. II.B | matches | none | medium (read anyway as benchmark) |
| [66] Lee and Ramakrishnan 1985 | Weak localisation suppressed by field | Sec. II.B | matches | none | medium |
| [2] Emery and Kivelson 1995; [1] Doniach 1981 | Phase-fluctuation concept | Intro; Sec. II.A | matches | none | medium |
| [52] Kosterlitz and Thouless 1973; [53] Hebard and Fiory 1983 | BKT identification, V ~ I^3 | Sec. II.A | matches | none | medium |
| [28] Banerjee et al.; [29] Tanaka et al.; [27] Liu et al. | Superfluid stiffness and quantum metric context | Intro | match | none | medium |
| [44] Ma and Lee; [45] Fazio; [46] Greiner | Bose-Hubbard framework | Intro | match | none | medium |
| [54] Isobe et al.; [55] Jiang et al. | Density-wave context for resistance peak | Sec. II.A | match | none | medium |
| [59]-[61] Timusk and Statt; Wang, Li, Ong; Kang et al. | Pseudogap and preformed-pair analogy | Sec. II.A | match | none | medium |
| [35] Hebard and Paalanen; [36] Kim and Lee; [37] Han et al.; [38] Yang et al.; [33] Bollinger et al.; [39] Kapitulnik et al.; [41] Wang et al. | SIT background and comparison | Intro; Sec. II.B, II.C | match | none | low |
| [30] Arora et al. | Cited for "symmetry breaking at half filling" | Sec. II.A | matches | none | medium (topic fit not checked) |
| [63] Cao et al. 2021 | Cited for SIT in moiré graphene "obscured by Mott-like gap" | Sec. II.B | matches | none | medium (topic fit not checked) |

**Background, low priority, record matches:** [3]-[6], [8]-[26], [31], [32], [42], [43], [48]-[51], [56]-[58], [65]. Only [7] and [50] carry a notice (a correction each); neither supports any claim. [47] and [70] not checked (no identifier). Record of [32] needed a second search: the first Crossref hit was a different paper (a 2018 PRB); the correct record is doi:10.1038/s41586-024-08227-w and it matches.

### Incomplete or placeholder citations

- [47] (Supplemental Material) reads "[URL will be inserted by publisher]": the Supplement is cited for eight Notes that carry key evidence (see 00_extraction.md, section 6) and is not available.
- "Data Availability: openly available" has no repository or link.
- Form of citation: [35] and [36] are cited together for "conventional thin films and oxide interfaces"; neither concerns an oxide interface (Hebard and Paalanen: amorphous films; Kim and Lee: granular In/InOx films).
- No citation without an entry in the list was found.

### Relevant work not cited

None named with a specific source that I opened and can show a reader would expect. Prior work in the same family of devices that the paper does cite ([64]) is treated in Phase 4; the review does not add uncited sources.

### Reading list for Phase 4

[64], [68], [67], [62], [69], [71], [72], and the benchmark review [40]. [34] and [66] are recorded by their abstracts only (see Phase 4).
