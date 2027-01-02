# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (sources: card ids):
- P-1 (C-AVAILABILITY): Are the data behind Figs. 1-5 available?
- P-2 (C-AVAILABILITY): Are the TNE extraction and ANC calculation described well enough to repeat?
- P-3 (C-CONTROLS): Is there a control in which the Nernst and topological signals should be absent?
- P-4 (C-CONTROLS): Is each ordinary alternative to the headline interpretations tested by measurement?
- P-5 (C-PROCESSING): Is every step from voltage to S, alpha, theta and S^T described?
- P-6 (C-PROCESSING): Are unprocessed data shown for the headline results?
- P-7 (C-PROCESSING): Does the topological residual survive reasonable changes of the subtraction?
- P-8 (C-EVIDENCE): Is the evidence for tier-3 claims stronger than for routine ones?
- P-9 (C-EVIDENCE): Does more than one kind of measurement support each headline claim?
- P-10 (C-EVIDENCE): Do abstract and conclusion match results in the body?
- P-11 (C-EVIDENCE): Does any value exceed established limits or benchmarks without comment?
- P-12 (C-CONSISTENCY): Is each quantity the same everywhere?
- P-13 (C-CONSISTENCY): Can derived numbers be recomputed from the paper's inputs?
- P-14 (C-CONSISTENCY): Do figures show what the text says, with correct units?
- P-15 (C-CONSISTENCY): Do panels presented as separate measurements show different data?
- P-16 (C-STATISTICS): Are the number of films and devices stated?
- P-17 (C-STATISTICS): Are analysis choices (temperatures shown, fit ranges, chemical potential) disclosed?
- P-18 (C-STATISTICS): Does the scatter fit the stated error bars?
- P-19 (C-UNCERTAINTY): Is an uncertainty given for headline values and its origin stated?
- P-20 (C-UNCERTAINTY): Are uncertainties carried into alpha and theta?
- P-21 (C-UNCERTAINTY): Is the thermometer calibration described?

Dropped: C-CONTROLS "protection against expectation" (no selection or scoring step that blinding would change in these sweeps); C-STATISTICS "effect sizes, not only thresholds" (no significance tests).

Ad hoc, for the three techniques behind the headline: thermoelectric (Nernst) transport; topological-signal extraction; first-principles ANC with its scaling tests.
- P-22 (ad hoc): Is M(H,T) measured on the same film, in the same geometry, and shown wherever S^A is scaled to M? Benchmark: Kimbell et al., doi:10.1038/s43246-022-00238-2.
- P-23 (ad hoc): Is a topological residual tested against a multi-component or inhomogeneous anomalous response before it is assigned to spin textures? Benchmark: same.
- P-24 (ad hoc): Do the computed tensor component and magnetization direction match the film orientation and measurement geometry? Unverified judgement (tensor symmetry).
- P-25 (ad hoc): Does one stated chemical potential reproduce the measured alpha(T)? Unverified judgement.
- P-26 (ad hoc): Is a -ln T law tested over a range and against alternatives that can discriminate it? Benchmark: Sakai et al. 2018, doi:10.1038/s41567-018-0225-6.
- P-27 (ad hoc): Is an "intrinsic" assignment from alpha/sigma supported by more than an upper bound? Benchmark: Xu et al. 2020, doi:10.1103/PhysRevB.101.180404.

## Part B: Reference triage

Record lookup run with verify_citations.py on all references carrying a DOI (28 matched).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 16 | source of growth, M, AHE, THE, calculated AHC; sole support for several claims | p.3, 10, 13 | no venue or identifier in the list; found as arXiv:2512.00340 | none seen | high |
| 25 | alpha/sigma bound | p.8 | matches | none | high |
| 2 | Mn3Sn value; magnetization-scaling background | p.2 | matches | none | medium |
| 5 (=21) | Co2MnGa value; ln T scaling; bipolar statement | p.2, 4, 7 | matches | none | medium |
| 12 | nodal-plane example | p.2 | matches | none | medium |
| 15 | only isostructural A5B3 comparison | p.3 | matches | none | medium |
| 10 (=13) | Fe3Ga/Fe3Al benchmark; cited among A5B3 | p.2, 3 | matches | correction (doi:10.1038/s41586-020-2584-2) | low (no claim turns on the corrected content) |
| 11 = 17 = 27 | Fe3Sn nodal plane | p.2, 3 | 17 matches | none | medium |
| 28 | peak ANC comparison | p.10 | matches | correction (doi:10.1002/adma.202312411) | low |

Background, low priority, records match: 1, 3, 4, 6, 7, 8, 14, 18, 19 (=33), 20, 22, 23, 24, 26, 29, 31, 32, 34, 35, 36.
Not checked (no identifier): 9, 30.

Incomplete or duplicate citations: ref. 9 has no venue; ref. 30 is a title only ("Topological Nernst Effect: A Review."); ref. 16 has no venue; 5=21, 10=13, 11=17=27, 19=33. The Fig. 3a, 3b benchmark values carry no references.

Relevant work not cited: Kimbell et al. (2022), on Hall humps from inhomogeneous or multi-component anomalous responses, which a reader would expect beside the topological Nernst assignment.
