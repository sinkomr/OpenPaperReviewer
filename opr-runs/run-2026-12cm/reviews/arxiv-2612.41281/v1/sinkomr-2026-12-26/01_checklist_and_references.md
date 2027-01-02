# Checklist and reference triage

## Part A: Checklist

Techniques: time-resolved magneto-optical polarimetry (pump-probe, lock-in) with temperature sweeps; edge analysis of difference profiles; model comparison. Ad hoc items were written for the pump-probe and edge analysis. Dropped core items: blinding/randomization (C-CONTROLS 2; no allocation or subjective scoring), values beyond established limits (C-EVIDENCE 4; none quoted).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are raw data and code available? | C-AVAILABILITY | p. 8 |
| P-2 | Are processing steps (baseline, smoothing, normalization, fit) described well enough to repeat? | C-PROCESSING | p. 9 |
| P-3 | Do features survive reasonable changes of processing choices? | C-PROCESSING | W, p. 9 |
| P-4 | Does each value agree everywhere it appears? | C-CONSISTENCY | widths, times |
| P-5 | Can derived numbers be recomputed? | C-CONSISTENCY | pp. 3–5 |
| P-6 | Is the number of independent samples and sweeps stated? | C-STATISTICS | all |
| P-7 | Is scatter in keeping with quoted uncertainties? | C-STATISTICS | Fig. 2(e), 3(c) |
| P-8 | Does each quantity carry an uncertainty with its origin stated? | C-UNCERTAINTY | all |
| P-9 | Is temperature and fluence calibration described? | C-UNCERTAINTY | p. 9 |
| P-10 | Is there a control where the effect should be absent? | C-CONTROLS | width, −2 ps |
| P-11 | Is each ordinary alternative tested by measurement? | C-CONTROLS | domain reading |
| P-12 | Is there more than one independent line of evidence for headline claims? | C-EVIDENCE | H3, H6 |
| P-13 | Are conclusions no stronger than the results? | C-EVIDENCE | abstract, discussion |
| P-14 | Is the pre-pulse (negative-delay) signal removed from, or shown to be negligible in, the positive-delay profiles? | ad hoc; benchmark: unverified judgement (the paper's own Methods, p. 9, give the decomposition) | p. 9 |
| P-15 | Is the spread of excitation across the probed spot and depth accounted for? | ad hoc; unverified judgement | p. 9 |
| P-16 | Is the dichroism's dependence on zigzag-orientation populations and strain controlled? | ad hoc; benchmark Hwangbo et al. (ref. 31, read) | pp. 3, 6 |
| P-17 | Are fixed-temperature kinetics near TN measured at the same fluence as the sweeps and consistent with them? | ad hoc; benchmark Zhang et al. (ref. 23, read) for temperature-dependent kinetics near TN | Fig. 3(d) |

## Part B: Reference triage

Record checks: by identifier with `verify_citations.py`.

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 31 Hwangbo 2024 | basis of method (N², orientations), sharpness of onset, strain | pp. 2, 3, 6, 9 | matches | none found | high |
| 28 Chen 2024 | first-order transition, Ising anisotropy | p. 2 | matches | none found | medium |
| 9 Li 2025 | negative-delay approach; delayed metastable order | pp. 1, 3, 7 | matches (arXiv record) | none found | medium |
| 23 Zhang 2021 | slowing down of demagnetization near TN (FePS3) | pp. 1, 4 | matches (arXiv record) | none found | medium |
| 24 Zhou 2022 | critically slowed recovery (FePS3) | pp. 1, 4, 7 | matches (arXiv record) | none found | medium |

Other references (1–8, 10–22, 25–27, 29, 30, 32–48): background, low priority, not checked (no identifiers printed in the list).

- Incomplete or placeholder citations: none found. The paper cites refs. [20, 21, 41–45] for the model argument; they were not opened.
- Relevant work not cited: none that can be named with confidence.
