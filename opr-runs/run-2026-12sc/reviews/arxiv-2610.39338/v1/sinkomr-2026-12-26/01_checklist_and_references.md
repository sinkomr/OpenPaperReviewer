# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) cryogenic optical scanning with KID pulse readout, (ii) G4CMP phonon Monte Carlo, (iii) resonator fits and heat-capacity modelling. Ad hoc items were written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code available or fully specified? | C-AVAILABILITY | III, IV, App. A, C, F |
| P-3 | Does each headline quantity carry an uncertainty with its origin? | C-UNCERTAINTY | ε_off, C0, E_abs, p_loss |
| P-4 | Are estimator, calibration and model uncertainties carried through? | C-UNCERTAINTY | ε_off, p_loss, E_abs |
| P-5 | Are calibrations (position, LED energy, temperature) described? | C-UNCERTAINTY | App. A |
| P-6 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | clamp/no clamp, feedline/bare Si |
| P-7 | Are ordinary alternatives tested by measurement or simulation? | C-CONTROLS | III.C, V |
| P-8 | Was ordering randomised and analysis fixed in advance? | C-CONTROLS | scans |
| P-9 | Is each processing step described? | C-PROCESSING | App. A, F |
| P-10 | Are raw data shown alongside processed data? | C-PROCESSING | Figs. 5, 16–18 |
| P-11 | Do features survive changes in processing choices? | C-PROCESSING | estimator, fit windows |
| P-12 | Is evidence proportionate to tier-3 claims? | C-EVIDENCE | thermal-response claim |
| P-13 | Are headline claims supported by independent lines of evidence? | C-EVIDENCE | loss mechanism, heat capacity |
| P-14 | Do conclusions match results in scope and strength? | C-EVIDENCE | Abstract, I, VI |
| P-15 | Are quoted values within established limits or physics? | C-EVIDENCE | C0, TLS numbers |
| P-16 | Are conditions and values the same everywhere? | C-CONSISTENCY | text, Table I, II, figures |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY | units, App. B |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 6, 7, 21 |
| P-19 | Do separately presented data differ? | C-CONSISTENCY | Figs. 2, 17, 18 |
| P-20 | Is the number of independent units stated? | C-STATISTICS | one device, two runs |
| P-21 | Are effect sizes given with uncertainties? | C-STATISTICS | ε_off |
| P-22 | Are exclusion rules disclosed? | C-STATISTICS | App. A cuts |
| P-23 | Is the scatter consistent with the error bars? | C-STATISTICS | Figs. 2, 6 |
| P-24 | Is response linearity in deposited energy shown (several LED amplitudes or photon statistics)? | ad hoc (KID calibration practice: Temples et al. 2024, doi:10.1103/physrevapplied.22.044045) | IV, V |
| P-25 | Does the phonon model include pair-breaking efficiency and re-emission, or show they do not matter? | ad hoc (Temples et al., arXiv:2509.25544) | III.C |
| P-26 | Is the sink-versus-uniform-loss comparison made over the sink strengths, not only at default values? | ad hoc (Yelton et al. 2024, doi:10.1103/PhysRevB.110.024519, fits wall absorption and trapping parameters to data) | III.C, App. C |
| P-27 | Is a proposed TLS heat capacity compared with the standard tunnelling model? | ad hoc (Yu and Carruzzo, arXiv:2101.02787) | V.A, App. G |

No core item was dropped.

## Part B: Reference triage

Record check by `verify_citations.py` (arXiv and DOI lookups). No correction or retraction was reported for any record checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [9] Temples et al. 2025 | same device and data, prior analysis; main hypothesis on dead metal | I, IV.B, VI | matches | high |
| [11] Temples et al. 2024 | prior device; efficiency numbers; dead metal; pulse model | I, II, IV | matches | high |
| [15] Tabassum et al. 2025 | basis of scanning method, spot size | II.B, App. A | matches | medium |
| [22] Gao et al. 2008 | theoretical basis of thermal/quasiparticle equivalence | V, App. G | matches | high |
| [28] Moore et al. 2012 | two-component pulse model; prior position dependence | IV.B, App. F | matches | medium |
| [34] Yelton et al. 2024 | basis of G4CMP modelling choices | III.C, App. B, C | matches | high |
| [43] Faoro and Ioffe 2015 | support for broad TLS distribution | App. G | matches | medium |
| [31] Tamura 1985 | basis for temperature-independent phonon efficiency | IV/App. F | matches | medium |
| [27] Florang et al. 2026 | precedent for constant off-KID component | App. F | not checked (no identifier; arXiv author search found no matching preprint) | medium |

Background, low priority: [1]–[8], [10], [12]–[14], [16]–[21], [23]–[26], [29], [30], [32], [33], [35]–[42]. Records with identifiers that were looked up match, except [18], whose arXiv record is dated 2023 against the cited 2024 journal year. [2] has a garbled author entry ("T. N. collaboration ... and ."). References without identifiers in the list were not checked.

Incomplete or placeholder citations: none found beyond the [2] author string.

Relevant work not cited: none that a specific claim depends on.
