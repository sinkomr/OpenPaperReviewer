# Phase 1: Checklist and reference triage

## Part A: Checklist
Core cards C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Dropped: blinding/randomization (C-CONTROLS 2) and code availability (C-AVAILABILITY 2), which do not apply to a materials synthesis and device study with no custom analysis code. No user concerns. Ad hoc items written for: phase identification (PL/XRD/EDS), optical analysis (Tauc, TRPL), and photodetector metrics.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Do headline quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY 1-2 | Eg, lifetimes, responsivity, D* |
| P-3 | Are instrument calibrations (lamp power, XRD, EDS) described? | C-UNCERTAINTY 3 | pp17-19 |
| P-4 | Is there a control in which the claimed effect should be absent? | C-CONTROLS 1 | cooling, mixing |
| P-5 | Is every ordinary alternative to each headline interpretation tested? | C-CONTROLS 3 | purity, photoresponse |
| P-6 | Is every processing step (normalization, phase classification, fits) described? | C-PROCESSING 1-3 | Figs 2, S13-S14, S4 |
| P-7 | Is more than one independent measurement behind each headline claim? | C-EVIDENCE 2 | all |
| P-8 | Are conclusions worded no more strongly than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-9 | Do any values exceed established limits without comment? | C-EVIDENCE 4 | D*, Eg |
| P-10 | Same samples and values everywhere? | C-CONSISTENCY 1 | pellet size, excitation, figure numbers |
| P-11 | Can quoted derived numbers be recomputed? | C-CONSISTENCY 2 | Table S1, D*, EDS |
| P-12 | Do figures show what the text says, readably? | C-CONSISTENCY 3 | Figs 4, 5 |
| P-13 | Do separate measurements show separate data? | C-CONSISTENCY 4 | S11/S12 vs Fig 2 |
| P-14 | Number of independent syntheses and devices stated? | C-STATISTICS 1 | all |
| P-15 | Effect sizes with uncertainty? | C-STATISTICS 2 | response times |
| P-16 | Are selection choices for shown data disclosed, and is scatter consistent? | C-STATISTICS 3-4 | representative spectra, traces |
| P-17 | Is n-phase purity shown by a method that can see minority phases despite energy funnelling and peak overlap, with a stated detection limit? | ad hoc; benchmark: Blancon et al. 2018 [C-002] on n-dependent excitons; detection-limit requirement is unverified judgement | Figs 1, S5, S7 |
| P-18 | Do measured compositions match the stoichiometry of each n within the method's error? | ad hoc; benchmark: Chen et al. 2020 [C-001] EDX of the same compounds | Figs S7, S18, S20 |
| P-19 | Is a Tauc intercept of an excitonic edge distinguished from the electronic gap? | ad hoc; benchmark: Blancon et al. 2018 [C-002] | Fig S3 |
| P-20 | Is the responsivity spectrum interpreted with charge-collection effects in mind (penetration depth vs thickness and contacts)? | ad hoc; benchmark: Li et al. 2019 [C-003] | Figs 4d, 5d |
| P-21 | Is detectivity from measured noise, or are the assumptions of a shot-noise estimate stated, and are response times measured with resolution adequate to the value quoted? | ad hoc; benchmark: Fang et al. 2019 [C-004] (not opened: unverified judgement) | SI p18, p10 |

## Part B: Reference triage
| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [39] Chen et al., Sci. Adv. 2020, 6, eaay4045 | precursor ratios; simulated XRD; prior lifetimes | pp6, 16 | matches (doi:10.1126/sciadv.aay4045) | none found | high |
| [32] Hou et al., Nat. Synth. 2023 | prior kinetic mechanism | p3 | matches (doi:10.1038/s44160-023-00422-3) | none found | medium (background to novelty) |
| [40] Park et al., Matter 2024, 7, 1817 | halide migration larger at higher n | p11 | matches (doi:10.1016/j.matt.2024.03.005, found by bibliographic query) | none found | medium |
| [41] Dhanabalan et al., Nanoscale 2019 | n=1 synthesis | p16 | matches (doi:10.1039/c9nr00638a) | none found | low |

Remaining references [1]-[31], [33]-[38] are background (low priority). They were listed without DOIs and were not checked.

- Incomplete citations: "Received/Revised/Published" placeholders (p19); no placeholder references. "Figure 3" is cited (p10) but there is no Figure 3.
- Uncited relevant work: charge-collection narrowing in layered perovskite detectors, Li et al., Nat. Commun. 2019, 10, 806 [C-003], relevant to the n=1 responsivity shape.
