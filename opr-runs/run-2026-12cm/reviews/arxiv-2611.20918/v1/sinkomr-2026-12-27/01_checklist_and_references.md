# Phase 1: Checklist and reference triage

## A. Checklist
Techniques: AFM lateral/normal force microscopy (ad hoc items), tracer-based surface displacement fitting (ad hoc), bulk rheology (no items beyond the core cards), JKR indentation (ad hoc).
No core card dropped. No user concerns.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | p. 10 |
| P-2 | Is code or analysis detail sufficient to redo the fit? | C-AVAILABILITY | Eq. 5 |
| P-3 | Same samples, values and units everywhere? | C-CONSISTENCY | p. 5, 9 |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | Figs 1, 4, 5 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Fig 4 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs 1-5 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | slip analysis |
| P-8 | Blinding or fixed analysis? | C-CONTROLS | fits |
| P-9 | Are alternatives to headline interpretations tested? | C-CONTROLS | p. 6 |
| P-10 | Is evidence in proportion to tier-3 claims? (no tier-3 claim) | C-EVIDENCE | all |
| P-11 | More than one independent line per headline claim? | C-EVIDENCE | E, slip |
| P-12 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, p. 6-7 |
| P-13 | Any value beyond established limits? | C-EVIDENCE | E values |
| P-14 | Every processing step described? | C-PROCESSING | p. 10 |
| P-15 | Raw data shown or available? | C-PROCESSING | Figs 2-3 |
| P-16 | Robust to processing choices (Rex, drift, averaging)? | C-PROCESSING | Figs S7 |
| P-17 | Sample size and unit of replication stated? | C-STATISTICS | Figs 1, 5 |
| P-18 | Effect sizes with uncertainty? | C-STATISTICS | Figs 1, 5 |
| P-19 | Analysis choices disclosed? | C-STATISTICS | p. 10 |
| P-20 | Is scatter consistent with the measurement noise? | C-STATISTICS | Fig 4 |
| P-21 | Uncertainty on each quantity, with origin? | C-UNCERTAINTY | p. 5-6 |
| P-22 | Uncertainty propagated, including calibration? | C-UNCERTAINTY | E |
| P-23 | Calibrations described? | C-UNCERTAINTY | p. 8-9 |
| P-24 | Lateral force: is the calibration checked against an independent reference and its uncertainty carried into E? Benchmark: Chung, Pratt, Reitsma, Langmuir 26, 1386 (2010), C-001 | ad hoc | p. 8-9 |
| P-25 | Lateral sensitivity by thermal noise: in-plane bending and signal scaling accounted for? Benchmark: Mullin and Hobbs, Rev. Sci. Instrum. 85, 113703 (2014), C-002 | ad hoc | p. 8-9 |
| P-26 | Is partial slip before gross sliding separated from other causes of a moving traction centre? Benchmark: Prevost et al., Eur. Phys. J. E 36, 17 (2013), C-003; Sahli et al., PNAS 115, 471 (2018), C-004 | ad hoc | Fig 4E,F |
| P-27 | Is the depth that the displacement fit samples established (layered or surface-modified substrates)? Benchmark: Bain et al., Phys. Rev. X 16, 021063 (2026), C-005 (shows depth-dependent modulus in a silicone gel) | ad hoc | p. 7 |
| P-28 | Is JKR validity checked against surface-stress (elastocapillary) effects? Benchmark: Style et al., Nat. Commun. 4, 2728 (2013), C-006 | ad hoc | p. 2-3 |

## B. References
Record lookups by DOI (verify_citations.py) matched for every entry below that was looked up; no retraction or correction was reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [16] Norman 2021 | sole support for stiffness-scatter numbers | p. 7 | matches | high |
| [22] Rubinstein 2007 | support, stiff-contact force signature | p. 2, 6 | matches | high |
| [23] Katano 2014 | same | p. 2, 6 | matches | high |
| [24] Maegawa 2010 | same | p. 2, 6 | matches | high |
| [50] Bain 2026 | surface layer differing from bulk | p. 7 | matches | high |
| [59] Mullin 2014 | basis of lateral calibration | p. 9 | matches | high |
| [57] Sader 1999, [58] Green 2004 | basis of spring constants | p. 8 | matches | medium |
| [18] Style 2013 | JKR breakdown | p. 2-3 | matches | medium |
| [56] Glover 2020 | basis of extraction | p. 8 | matches | medium |
| [60] Kim 2021 | tracking code | p. 10 | matches | medium |
| [28], [37], [40], [27], [30], [31] | Poisson ratio, TFM, simulations, W changes, JKR fitting, AFM errors | p. 2-7 | matches | medium |
| [41], [42] Chateauminois 2008, Prevost 2013 | imaging inside millimetre contacts | p. 6 | matches | medium |

All other references ([1]-[15], [17], [19]-[21], [25], [26], [29], [32]-[36], [38], [39], [43]-[49], [51]-[55]): background, low priority, records not checked (no identifier given in the list).

No placeholder citations. Relevant uncited work: measurement of thin soft-gel moduli by applying a known shear stress and tracking surface beads (Gutierrez and Groisman, PLoS ONE 6, e25534 (2011), C-007), a contact-model-free precedent a reader would expect next to the novelty statement.
