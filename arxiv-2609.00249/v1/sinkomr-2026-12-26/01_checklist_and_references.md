# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: TES/SQUID flux-locked-loop readout; change-point detection; regression-tree segmentation; gap filling by constrained realization. Ad hoc items cover the first two and the last.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available, with where and in what form? | C-AVAILABILITY 1 | paper |
| P-2 | Is the code available, or the analysis fully described? | C-AVAILABILITY 2 | Sec. 3, p24 |
| P-3 | Same datasets and values everywhere? | C-CONSISTENCY 1 | Secs. 4, 5, App. C |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Eq. 2, Table 2, App. C |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 4, 7, 8, 12 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 4, 5, 9, 10 |
| P-7 | Is there a comparison where the effect should be absent (jump-free or injected data)? | C-CONTROLS 1 | validation |
| P-8 | Are ordinary alternatives tested (false detections, sky or drift steps)? | C-CONTROLS 3 | Sec. 4 |
| P-9 | Does evidence match the size of each claim; more than one line of evidence? | C-EVIDENCE 1–3 | abstract, conclusions |
| P-10 | Any value beyond an established limit? | C-EVIDENCE 4 | amplitudes |
| P-11 | Is each processing step described well enough to repeat? | C-PROCESSING 1 | Sec. 3, 4.2 |
| P-12 | Are raw data shown beside processed data? | C-PROCESSING 2 | Figs. 9–11 |
| P-13 | Do results survive changes of processing parameters? | C-PROCESSING 3 | thresholds, window |
| P-14 | Sample size and unit stated; exclusion rules and choice of examples disclosed? | C-STATISTICS 1, 3 | Sec. 4, Table 2 |
| P-15 | Effect sizes with uncertainties; scatter consistent with the measurement? | C-STATISTICS 2, 4 | Figs. 7, 8 |
| P-16 | Uncertainty on the expected and measured jump amplitude, carried through? | C-UNCERTAINTY 1–2 | Sec. 4.1 |
| P-17 | Calibration of flux to ADU described? | C-UNCERTAINTY 3 | Eq. 2 |
| P-18 | Is detection performance measured (hit and false-alarm rates on injected or labelled jumps)? | ad hoc; benchmark Truong, Oudre, Vayatis, Selective review of offline change point detection methods, arXiv:1801.00718 | Sec. 3 |
| P-19 | Is the segmentation method compared with standard change-point algorithms? | ad hoc; same benchmark | Secs. 1, 3.3 |
| P-20 | Is the amplitude estimate consistent with the loop physics (integer multiples of a per-channel value)? | ad hoc; unverified judgement from Eq. 1 | Sec. 4.1 |
| P-21 | Is the gap filling tested on the power spectrum? | ad hoc; unverified judgement | Sec. 4.2 |

Dropped: C-CONTROLS 2 (blinding) as not applicable.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [4], [5] | source of the number r < 0.036 | Sec. 1 | matches | medium |
| [12] | support for σ(r) goals | Sec. 1 | matches | medium |
| [25], [26] | comparison: existing change-point libraries | Sec. 1 | matches | medium |
| [27] | theory of operating points | Sec. 2.3 | matches | medium |
| [29] | EBEX real-time correction | Sec. 2.3 | matches | medium |
| [33] | noise confused with jumps | Sec. 3.2 | not checked (no identifier) | low |
| [36] | constrained realizations | Sec. 4.2 | matches | medium |

The record check (scripts/verify_citations.py on the references with an identifier) returned 31 matches and no notices. Background, low priority: [1]–[3], [6]–[11], [13]–[24], [28], [31] match; [30], [32], [34], [35] have no DOI or arXiv identifier and were not checked.

Incomplete citations: none found.

Relevant work not cited by the paper: the BICEP/Keck 2021 result (arXiv:2110.00483), which is the source of r < 0.036; the change-point review arXiv:1801.00718, which describes binary segmentation, the family to which a one-dimensional regression tree belongs.
