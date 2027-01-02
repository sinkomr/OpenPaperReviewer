# Phase 1: checklist and reference triage

## Part A: Checklist

Techniques: ARPES, spin-resolved ARPES, in-situ sputter/anneal preparation, AFM, core-level photoemission. Ad hoc items written for ARPES, spin-ARPES and sputter preparation.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (velocity extraction, peak positions) described well enough to repeat? | C-AVAILABILITY | p. 3 |
| P-3 | Do quoted quantities carry uncertainties with a stated basis? | C-UNCERTAINTY | vF, energies |
| P-4 | Are instrument calibrations (EF, k, resolution, Sherman function) described? | C-UNCERTAINTY | methods |
| P-5 | Is there a control in which the ALS is absent (same sample before treatment)? | C-CONTROLS | Figs. 1, 2 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. IV |
| P-7 | Are processing steps described and raw data shown? | C-PROCESSING | figures |
| P-8 | Is each exceptional claim backed by evidence excluding ordinary explanations? | C-EVIDENCE | abstract |
| P-9 | Is each headline claim supported by independent evidence and matched to results? | C-EVIDENCE | abstract, Sec. V |
| P-10 | Are samples and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-11 | Do figures show what the text says, and are separate panels separate data? | C-CONSISTENCY | Figs. 1–3 |
| P-12 | Is the number of independent samples stated, including any without the effect? | C-STATISTICS | methods |
| P-13 | Is the scatter consistent with stated uncertainty, with error bars shown? | C-STATISTICS | Fig. 2d |
| P-14 | Are band dispersions obtained from MDC/EDC fits with residuals, over the range claimed? | ad hoc (ARPES) [B1] | B-05, C-03, C-04 |
| P-15 | Are two coexisting cones separated from spatial inhomogeneity (spot position, spot size)? | ad hoc (ARPES); unverified judgement, informed by [15] | B-02, C-04 |
| P-16 | Is spin polarization given with Sherman function, error bars, and read against the bands present at the measured (E, k)? | ad hoc (spin-ARPES) [B2] | C-01, C-02 |
| P-17 | Is the post-sputter surface order and composition characterized (LEED, core levels shown)? | ad hoc (preparation); unverified judgement | A-03, D-04 |

Benchmarks: [B1] Eschbach et al., Nat. Commun. 8, 14976 (2017), which extracts vF from Voigt fits to MDCs (C-008). [B2] Jozwiak et al., Nat. Commun. 7, 13143 (2016), spin-ARPES of TSS and surface resonances (C-004). No core-card item was dropped.

## Part B: Reference triage

Record checks by DOI lookup (`verify_citations.py`). "Not checked": no DOI.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 6 | number: bulk gap 250–300 meV | I | matches | none | high |
| 14 | Rashba helicity opposite to TSS | IV.A | matches | none | high |
| 15 | TSS relocation by sputtering | IV.B | matches | none | high |
| 17 | surface etching, Bi bilayer | IV.B | matches | none | high |
| 20 | Bi2Te2Se exclusion | IV.B | matches | none | high |
| 21 | Bi bilayer Rashba states and helicity | IV.B | matches | none | high |
| 22 | high-index Bi(441) | IV.C | matches | none | high |
| 26 | larger gap at high-index facets | IV.C | matches | none | high |
| 27 | Bi1Te1 bands | IV.D | matches | none | high |
| 13 | Rashba 2DEG coexisting with TSS | IV.A | matches | none | medium |
| 8 | heterostructure design | II | matches | Crossref lists a "correction" entry dated 2021-02-05 that points to the article's own DOI; content not established | medium |
| 18, 19 | preferential chalcogen removal | IV.B | 18 matches (10.1007/bf00902988); 19 not checked | none | medium |

Background, low priority: 1, 2, 3, 4, 5, 7, 9, 10, 11, 12, 16, 23, 24, 25, 28, 29, 30, 31, 32, 33 (all records with a DOI match).

- Incomplete or placeholder citations: none found.
- Relevant uncited work: none named.
