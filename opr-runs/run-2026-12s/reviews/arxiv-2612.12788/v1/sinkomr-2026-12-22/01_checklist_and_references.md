# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: 75As NMR Knight shift (spin susceptibility), NMR linewidth/internal field, ac susceptibility. Ad hoc items are written for the Knight shift and linewidth; ac susceptibility is covered by core items.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis detail available (repository, normal-state fits, line-fit model)? | C-AVAILABILITY | whole paper |
| P-2 | Does each K, Delta K, H_int carry an uncertainty with a stated origin, propagated through Eq. (1) and HP? | C-UNCERTAINTY | Figs. 2-4, p. 9 |
| P-3 | Is there a control in which the reduction should be absent or present, measured in the same setup? | C-CONTROLS | 6 vs 8 T |
| P-4 | Is each step from spectra to Delta K described (fit, quadrupole correction, subtraction)? | C-PROCESSING | Eq. (1), Fig. 2 |
| P-5 | Do Delta K conclusions survive other normal-state subtractions? | C-PROCESSING | Fig. 3B |
| P-6 | Does the evidence for each tier-3 claim exclude ordinary explanations, with independent lines? | C-EVIDENCE | abstract, p. 10 |
| P-7 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, p. 10 |
| P-8 | Are samples, values and conditions consistent across text, figures, supplement and the group's earlier reports? | C-CONSISTENCY | whole paper |
| P-9 | Are differences between fields judged by size against uncertainty? | C-STATISTICS | Figs. 3, 4 |
| P-10 | Is the superconducting-state susceptibility compared with theory for the even- and odd-parity states, including residual values? Benchmark [C-001]. | ad hoc (Knight shift) | pp. 8-10 |
| P-11 | Is the sample temperature under RF pulses verified at every field used? Benchmark [C-002]. | ad hoc (Knight shift) | Fig. S3 |
| P-12 | Are magnetic-order contributions to K separated from superconducting ones, given TN relative to TSC? Benchmark [C-003]. | ad hoc (Knight shift) | p. 9 |
| P-13 | Is the multi-peak decomposition of overlapping split lines unique and physically consistent? Benchmark: none verified (reviewer judgement). | ad hoc (linewidth) | Fig. 2B |

The controls item on randomisation/blinding is not applicable to a single-crystal NMR study and is dropped.

## Part B: Reference triage

"Matches" here means the arXiv version was opened and title and authors agree; published versions were not opened.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 2 Maruyama 2012 | theoretical basis of parity test | p. 2, 8, 9 | matches (arXiv:1111.4293) | high |
| 17 Ogata 2023 | prior NMR, comparison | p. 3-4, 8-10 | matches (arXiv:2304.10032) | high |
| 19 Ogata NQR | magnetic structure, H_int | p. 3, 4, 9 | cited as "submitted"; found as arXiv:2607.18686 | high |
| 4 Khim 2021 | phase diagram, Hc, parity transition | p. 2, S4 | matches (arXiv:2101.09522) | high |
| 23 Khanenko 2025 | support for QCP | p. 6 | matches (arXiv:2409.11894) | medium |
| 31 Cavanagh 2022 | in-plane pseudo-d vector | p. 10 | matches (arXiv:2106.02698) | medium |
| 33 Minamide 2025 | coexistence theory | p. 10 | matches (arXiv:2405.13507) | medium |
| 34 Jakubczyk 2025 | coexistence theory | p. 10 | matches (arXiv:2506.08097) | medium |
| 10 Semeniuk 2023 | T0 data | p. 3 | matches (arXiv:2301.09151) | medium |

Background, low priority, not checked: 1, 3, 5-9, 11-16, 18, 20-22, 24-30, 32, 35, 36 (27, 28 support the Volovik comparison; no notices looked up).

- Placeholders: ref. 26 is "Materials and methods are available as supplementary materials", listed as a numbered reference and not a citation; ref. 19 is "submitted".
- Relevant uncited work: none named beyond the reference list.
