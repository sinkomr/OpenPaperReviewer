# Phase 1: checklist and reference triage

## Part A: checklist

Techniques behind the headline: energy ringdown; VNA reflectometry to get κe; loss subtraction κi = κ − κe; surface treatment and shadow-mask fabrication. Ad hoc items are written for all four. No core-card item was dropped; C-STATISTICS "protection against expectation" (in C-CONTROLS) is kept as a minor check.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is analysis code or an equivalent description given? | C-AVAILABILITY | Apps. B, C |
| P-3 | Does each quantity carry an uncertainty with its origin stated? | C-UNCERTAINTY | Tables II–IV |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | κi, T1,in, Qi, M |
| P-5 | Is calibration described (input power, κe, C0)? | C-UNCERTAINTY | Apps. C, E |
| P-6 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | App. H |
| P-7 | Were selection and analysis protected against expectation? | C-CONTROLS | App. H |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | whole paper |
| P-9 | Is every processing step described? | C-PROCESSING | ringdown, S11 fits |
| P-10 | Is unprocessed data shown? | C-PROCESSING | Figs. 1b, 5 |
| P-11 | Do results survive other processing choices? | C-PROCESSING | S11 model |
| P-12 | Is the evidence strong enough for tier-3 claims? | C-EVIDENCE | abstract |
| P-13 | Is there more than one independent line of evidence? | C-EVIDENCE | Qi |
| P-14 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. V |
| P-15 | Are values beyond established limits acknowledged? | C-EVIDENCE | Qi vs bulk LN |
| P-16 | Are samples and values consistent everywhere? | C-CONSISTENCY | whole paper |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY | Tables II, III |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 6 |
| P-19 | Do panels presented as separate show separate data? | C-CONSISTENCY | Figs. 1, 11 |
| P-20 | Is the number of independent samples stated? | C-STATISTICS | Table IV |
| P-21 | Are effect sizes with uncertainties used? | C-STATISTICS | App. H |
| P-22 | Are selection and exclusion rules disclosed? | C-STATISTICS | device choice |
| P-23 | Does the scatter fit the measurement? | C-STATISTICS | Figs. 1b, 1c |
| P-24 | Is energy decay measured against phonon number down to n ~ 1 to separate TLS saturation? Benchmark: resonant TLS loss falls with phonon number, Wollack et al., arXiv:2010.01025, Eq. 2 [C-004] | ad hoc: ringdown | Fig. 1 |
| P-25 | Is κe at κe ≪ κtot obtained by a fit shown to be robust, with the data and fit for the weakest-coupled device? Benchmark: Probst et al., arXiv:1410.3365 [C-008] | ad hoc: reflectometry | App. B |
| P-26 | Where κi is a small difference of two rates, is its confidence level stated and the result robust? Benchmark: unverified judgement | ad hoc: loss subtraction | Table II |
| P-27 | Is the effect of surface treatment checked by microscopy or a like-for-like control? Benchmark: Gruenke-Freudenstein et al., arXiv:2501.08291, TEM of treated surfaces [C-003] | ad hoc: fabrication | Sec. III, App. H |
| P-28 | Is coherence (dephasing) reported beside energy lifetime where quantum use is claimed? Benchmark: MacCabe et al., arXiv:1901.04129, reports both [C-001] | ad hoc: ringdown | Sec. IV |

## Part B: reference triage

Record check by `verify_citations.py` on 2026-12-22 (Crossref, arXiv). All references with a DOI or arXiv id match. No notices were reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 1 MacCabe 2020 | benchmark: Si lifetimes | p. 1 | matches | high |
| 2 Bozkurt 2025 | benchmark for "best silicon" | pp. 1, 3, Table III | matches | high |
| 9 Gruenke-Freudenstein 2025 | basis of the surface-damage argument and of the SC1 step | pp. 1, 3 | matches | high |
| 12 Wollack 2021 | source of chemical restoration; earlier electrode-spacing result | pp. 1, 3 | matches | high |
| 24 Hu 2025 | comparison (longest piezoelectric entry) | Table III | matches | medium |
| 10 Maksymowych 2025 | TLS layer; VNA response under frequency noise | pp. 1, 9 | matches | medium |
| 5 Wollack 2022 | previous LN lifetimes and M | p. 1, Table III | matches | medium |
| 4 Arrangoiz-Arriola 2019 | previous LN lifetimes | p. 1, Table III | matches | medium |
| 18 Volk & Wöhlecke | antisite density | p. 5 | not checked (book, no identifier) | medium |

Background or table entries, low priority; records match unless named: 3, 6, 7, 8, 11, 13, 14, 15, 16, 17 (record lists no author or year), 19, 20, 21 (no identifier in the list, not checked), 22, 23, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34.

Incomplete citations: ref. 21 has no DOI link.

Relevant work: no uncited work is put forward here. The paper's own ref. 1 is relevant to the comparison claims but is left out of Table III.
