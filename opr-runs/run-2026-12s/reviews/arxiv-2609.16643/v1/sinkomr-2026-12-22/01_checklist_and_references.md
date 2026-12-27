# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: XY8 dynamical-decoupling noise spectroscopy, NV-NMR depth calibration, and model fitting of ensemble decay. Ad hoc items were written for all three. No core card was dropped. No user concerns.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available and the analysis reproducible? | C-AVAILABILITY | whole paper |
| P-2 | Do fitted parameters and depths carry uncertainties, with systematics propagated? | C-UNCERTAINTY | Fig. 5, S9-S11 |
| P-3 | Is the field and frequency axis calibrated and consistent? | C-UNCERTAINTY | Methods, Fig. 5 |
| P-4 | Is there a control where the ensemble correction should change nothing, or a ground truth for the experiment? | C-CONTROLS | Sec. II, Fig. 5 |
| P-5 | Were analysis choices made independently of the hoped-for agreement? | C-CONTROLS | Sec. III D (SI) |
| P-6 | Is every processing step between raw counts and Sbar described and also applied to the model? | C-PROCESSING | SI III B |
| P-7 | Do results survive reasonable changes of processing and model choices? | C-PROCESSING | Figs. S10, S11 |
| P-8 | Do conclusions follow results in scope and strength? | C-EVIDENCE | abstract, Sec. III |
| P-9 | Do text, figures and SI agree on values, labels and figure numbers? | C-CONSISTENCY | whole paper |
| P-10 | Is the number of spots and repeats stated, and does scatter fit the noise? | C-STATISTICS | Fig. 5 |
| P-11 | Is the dynamical-decoupling inversion used within its validity (harmonics, finite pulses)? Benchmark: Szankowski et al. 2017 [C-005] | ad hoc | Eq. 1 |
| P-12 | Is the depth scaling of the coupling appropriate for surface spin noise? Benchmark: Myers et al. 2014 [C-002], Romach et al. 2015 [C-001] | ad hoc | Eq. 2 |
| P-13 | Does the NMR depth fit follow the established single-NV model and weight the ensemble correctly, including background decoherence? Benchmark: Pham et al. 2016 [C-003] | ad hoc | SI III A |
| P-14 | Are accuracy metrics defined so that they reflect error in the physical quantity? (unverified judgement) | ad hoc | Figs. 3, S1-S5 |

## Part B: Reference triage

Record checks by `verify_citations.py` (2026-12-22). No correction or retraction was reported.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [16] Romach 2015 | comparison for spectral shape; surface noise origin | pp. 1, 4, 6 | matches | none found | high |
| [18] Szankowski 2017 | basis of Eq. 1 | p. 2 | matches | none found | high |
| [24] Pham 2016 | basis of depth calibration | p. 5, SI III A | matches | none found | high |
| [10] Potts 2025 | source for significance of exponent error | pp. 1, 3, 4 | matches | none found | medium |
| [19] Healey 2021 | realistic depth profile; NMR spectra | pp. 3, 5 | matches | none found | medium |
| [32] Shehata 2023 | support for 1/f from Lorentzians | p. 6 | matches | none found | medium |
| [9] Ziffer 2024 | prior ensemble sensing | p. 1 | matches | none found | medium |
| [23] Healey 2026 | sample preparation | pp. 5, 6 | matches | none found | medium |

Background, low priority: [1]-[8], [11]-[15], [17], [20]-[22], [25]-[31], [33]-[37]. Records of those with an identifier were checked ([1], [4], [8], [15], [20], [31], [34], [36] match); [35] shows a year difference between the arXiv record (2019) and the journal year cited (2020), which is not an error. The rest were not checked. [1] is printed with "Lutchum" for Lutchyn (from the reviewer's knowledge; not checked).

Placeholder or incomplete citations: none found.

Relevant uncited work: B. A. Myers et al., "Probing surface noise with depth-calibrated spins in diamond", Phys. Rev. Lett. 113, 027602 (2014) [C-002], which measures the depth dependence of diamond surface noise that the paper's model assumes.
