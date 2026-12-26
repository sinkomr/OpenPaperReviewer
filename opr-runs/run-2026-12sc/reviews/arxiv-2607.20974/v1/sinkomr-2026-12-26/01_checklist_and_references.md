# Phase 1: Checklist and reference triage

## Part A: Checklist

No core card was dropped. Ad hoc items were written for four techniques: TDO penetration depth, lower critical field from M(H), upper critical field, and resistivity. XRD got none (covered by core cards). No user concerns.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and, where used, code available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given, carried through and calibrations described? | C-UNCERTAINTY | Secs. III.B–D |
| P-3 | Are there controls or nulls, and are alternatives tested by measurement? | C-CONTROLS | gap symmetry |
| P-4 | Is each processing step (fits, offsets, ranges, conversions) described and robust? | C-PROCESSING | Figs. 3, 5 |
| P-5 | Is the evidence in proportion, with independent methods for headline claims? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values, figures, equations and text agree and recompute? | C-CONSISTENCY | whole paper |
| P-7 | Are sample numbers, fit comparisons and scatter adequate? | C-STATISTICS | Fig. 5b,c |
| P-8 | Is ∆λ measured well below Tc/3, where the constant-gap forms apply? | ad hoc (TDO); Prozorov and Giannetta 2006 [C-006] | Fig. 5b |
| P-9 | Is the TDO calibration factor determined for this sample and geometry? | ad hoc (TDO); [C-006] | p. 5 |
| P-10 | Do the ρs model curves match the stated equations, including clean or dirty limit? | ad hoc (TDO); [C-006] | Figs. 3, 5a |
| P-11 | Is Hc1 corrected for demagnetisation and is the Meissner slope physical? | ad hoc (M(H)); Prozorov and Kogan 2018 [C-008] | Fig. 3 |
| P-12 | Is κ obtained from the Ginzburg–Landau Hc1 relation? | ad hoc (critical fields); Brandt 2003 [C-007] | p. 4 |
| P-13 | Does the RRR follow from the measured curve? | ad hoc (resistivity); unverified judgement (definition given in the paper) | Fig. 4 |

## Part B: Reference triage

Record checks by `verify_citations.py` on DOIs the review assigned (the paper prints almost none) and by Crossref title search.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [17] Shang 2023 | comparison for the gap value and for conventional pairing; comparison for Hc2, fit parameters | pp. 2, 3, 5, 6, 7 | matches | none found | high |
| [28] Yadav 2025 | source of calibration factor G | p. 5 | matches (10.1103/v5ks-l9qs) | none found | high |
| [21] Wang 2023 | one of several supports for coexisting ferromagnetism; Hc2 comparison, WHH | pp. 1–3 | matches | none found | medium |
| [19] Zhu 2012 | Hc2 comparison, WHH; ferromagnetism | pp. 1–3 | matches | none found | medium |
| [20] Silva 2013 | Hc2 comparison; ferromagnetism | pp. 1–3 | matches | none found | medium |
| [18] Kumar 2011 | ferromagnetism absent; fit parameters | pp. 1, 5 | matches | none found | medium |
| [12] Adriano 2023 | topology; ferromagnetism absent | pp. 1, 7 | matches | none found | medium |

Background, low priority: [1]–[11], [13]–[16], [22]–[27]. [5]: mismatch in pages (cited 916; the record gives 852–854). [10], [15], [23], [27]: the review's first DOI guesses failed; a Crossref title search found matching records (10.1063/5.0158237, 10.1016/j.intermet.2018.01.005, 10.1088/1361-6668/aae4b4, 10.1016/0375-9601(85)90806-0). [22]: preprint found (arXiv:2505.11285). [25], [26] (books): not checked. No notices were reported for the records looked up.

Incomplete or placeholder citations: none.

Relevant work not cited: Brandt 2003 [C-007] (Hc1–κ relation needed for p. 4); Prozorov and Kogan 2018 [C-008] (demagnetisation); Prozorov and Giannetta 2006 [C-006] (TDO analysis); Schindler et al. 2018 [C-009] (topology of bismuth).
