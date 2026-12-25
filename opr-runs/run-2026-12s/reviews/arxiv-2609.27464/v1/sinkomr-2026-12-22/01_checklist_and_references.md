# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is data availability stated? | C-AVAILABILITY 1 | paper |
| P-2 | Is the analysis described well enough to reimplement? | C-AVAILABILITY 2 | MR and Hall fits |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | DOS, MR, n |
| P-4 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | DOS ratios, eq. 6, eq. S6 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2-5 |
| P-6 | Do panels presented as the same or separate measurements agree or differ as they should? | C-CONSISTENCY 4 | Fig. 4 vs 5 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | region III, device pair |
| P-8 | Are alternatives to headline interpretations tested? | C-CONTROLS 3 | hopping, VTR |
| P-9 | Independent lines of evidence for headline claims? | C-EVIDENCE 2 | DOS, hopping |
| P-10 | Conclusions matched to results? | C-EVIDENCE 3 | abstract, summary |
| P-11 | Values beyond established limits? | C-EVIDENCE 4 | a up to 120 nm, DOS 7.5e13 |
| P-12 | Processing steps described? | C-PROCESSING 1 | MR, DOS |
| P-13 | Unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 4, Fig. 5 |
| P-14 | Robustness of fitted results to choices? | C-PROCESSING 3 | a, DOS, V0 |
| P-15 | Number of devices stated? | C-STATISTICS 1 | all |
| P-16 | Scatter consistent with measurement? | C-STATISTICS 4 | Figs. 3-5 |
| P-17 | Uncertainties stated and propagated? | C-UNCERTAINTY 1-2 | all quantities |
| P-18 | Calibration described? | C-UNCERTAINTY 3 | low-current MR |
| P-19 | Is VRH identified by a temperature dependence of resistance (Mott or Efros-Shklovskii law)? | ad hoc; benchmark: arXiv:1801.08932 | MR, hopping |
| P-20 | Does the orbital MR use the dimensionality-consistent form (2D: B^2 (T0/T)), and is the fitted regime weak-field (a below magnetic length)? | ad hoc; benchmark: arXiv:1801.08932 | eq. 6 |
| P-21 | Is MR measured free of contact and series resistance, with VDS in the ohmic range? | ad hoc (unverified judgement) | Fig. 4 |
| P-22 | Is a DOS extracted from gate sweeps self-consistent with gate charge balance? | ad hoc (unverified judgement) | Fig. 5, eq. S6 |

Techniques: transistor transfer characteristics, gated Hall, magnetotransport with hopping-model fits, GIXRD/STEM. Ad hoc items were written for the MR hopping analysis and the DOS extraction. Dropped: C-CONTROLS 2 (blinding), C-STATISTICS 2-3 (no significance testing), C-EVIDENCE 1 (no tier-3 claim).

## Part B: Reference triage

Record check by `verify_citations.py` (DOI lookup); ref 16 checked by a separate lookup.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 2 | one of several supports (OS applications) | p. 2 | matches (Ga2O3 power MOSFET) | none found | low |
| 8 | support for SS saturation and Si MOSFET contrast | p. 2, 4 | matches (TFET comparison) | none found | medium |
| 11 | basis of band-tail SS statement | p. 4 | matches | none found | medium |
| 19 | theoretical basis of VRH | p. 3 | mismatch: DOI resolves to a chapter of Messenger and Ash, The Effects of Radiation on Electronic Systems (1986) | none found | high |
| 20 | theoretical basis of eqs. 2-6 | p. 3, 9 | matches | none found | high |
| 21 | two-carrier model | p. 7-8 | matches | correction (doi:10.1063/5.0329983) | medium |
| 22 | weak localization | p. 9 | matches | none found | medium |
| 23 | extended states in amorphous oxide | p. 11 | matches | none found | high |
| 24 | VTR metric | p. 12 | matches | none found | high |

Background, low priority, records match: 1, 3-7, 9, 10, 12-18.

Incomplete citations: none. Uncited but expected: none named.
