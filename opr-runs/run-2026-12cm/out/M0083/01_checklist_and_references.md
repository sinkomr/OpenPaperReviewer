# Phase 1: Checklist and reference triage

Techniques central to the headline: FM-AFM force spectroscopy, numerical inversion of frequency shift, digitized-literature benchmark. Ad hoc items are written for the first two.

## Part A: Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available, with an identifier? | C-AVAILABILITY | p. 11 |
| P-2 | Is code available or the analysis reproducible from the text? | C-AVAILABILITY | p. 11, SI |
| P-3 | Are the same samples, numbers and conditions given everywhere? | C-CONSISTENCY | throughout |
| P-4 | Can quoted derived numbers be recomputed? | C-CONSISTENCY | pp. 4, 42, repository |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 2 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | SI Figs. 22-26 |
| P-7 | Is there a comparison where the correction should vanish? | C-CONTROLS | exchange class, large amplitude |
| P-8 | Were protections against expectation used (pre-set selection)? | C-CONTROLS | benchmark |
| P-9 | Is each alternative to the headline interpretation tested by measurement? | C-CONTROLS | convergence = accuracy |
| P-10 | Is evidence proportionate to "one force", "orders of magnitude"? | C-EVIDENCE | abstract, conclusion |
| P-11 | Is there an independent line of evidence for force accuracy? | C-EVIDENCE | experiments |
| P-12 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, p. 7 |
| P-13 | Are values beyond established limits (ill-posedness) accounted for? | C-EVIDENCE | p. 7 |
| P-14 | Is every processing step described? | C-PROCESSING | smoothing, tail |
| P-15 | Are unprocessed data shown? | C-PROCESSING | lab curves |
| P-16 | Are features robust to processing choices? | C-PROCESSING | time step, smoothing |
| P-17 | Is the unit of replication and sample size stated? | C-STATISTICS | tips, ramps, curves |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS | medians |
| P-19 | Are exclusions disclosed and pre-set? | C-STATISTICS | 34 curves excluded |
| P-20 | Is scatter consistent with stated noise? | C-STATISTICS | closure below σ |
| P-21 | Do reported quantities carry uncertainties? | C-UNCERTAINTY | forces |
| P-22 | Are calibration uncertainties propagated into forces? | C-UNCERTAINTY | k, A |
| P-23 | Is calibration described? | C-UNCERTAINTY | amplitude, stiffness |
| P-24 | Is the amplitude constant, or its variation modelled, where forces are quoted? (benchmark: Sader and Jarvis 2004, C-009; record only, so unverified judgement) | ad hoc | triangulene, CO tip |
| P-25 | Is inversion well-posedness tested with noise? (benchmark: Sader et al. 2018, C-002) | ad hoc | SI Note 16 |
| P-26 | Are synthetic tests independent of the reconstruction model (no inverse crime)? (unverified judgement) | ad hoc | SI Notes 8, 16 |
| P-27 | Are formula errors compared with the matrix method, the best direct baseline? (benchmark: Welker et al. 2012, C-006) | ad hoc | pp. 4-7 |

No core card dropped.

## Part B: Reference triage

Record checks: DOIs were looked up (scripts/verify_citations.py); the paper gives no DOIs, so identifiers were supplied by the reviewer. 24 of 24 records match the reference list (ref. 8 included).

| Ref. | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 8 Laflamme 2025 | benchmark; source of "formulas disagree", "remained open" | pp. 1, 6 | matches | none | high |
| 9 Sader-Jarvis | basis of method | pp. 1, 8 | matches | none | medium |
| 11 Welker 2012 | basis of matrix method, error analysis | pp. 1, 8 | matches | none | medium |
| 12 Dagdeviren 2021 | basis of hybrid method, kinked force laws | pp. 1, 8, S72 | matches | none | medium |
| 13 Sader 2018 | theoretical basis of ill-posedness | pp. 1, 7 | matches | correction (doi:10.1038/s41565-019-0364-7) | high |
| 17 Gotsmann 1999 | prior iterative fitting | p. 1, S41 | matches | none | medium |
| 20 Dagdeviren & Schwarz 2019 | "bias scales with the force" | p. 4 | matches | none | medium |
| 21 Berwanger 2020 | source of -363 and -8 pN | p. 4 | matches | none | high |
| 22 Higgins 2006 | source of about 100 pN | p. 4 | matches | none | medium |
| 23 Pielmeier 2013 | source of 5.4 pN | p. 4 | matches | none | medium |

Background, low priority, all records match, no notices: refs 1-7, 10, 14-16, 18, 19, 24.

Incomplete citations: data and code availability placeholders (p. 11). Repository-document pointers "(repository document; Supplementary Note 5.7)" for the 7% and 21.8 pN statements (p. 4): Note 5.7 only says where results are tabulated.

Uncited relevant work: none that can be named with confidence after two web searches.
