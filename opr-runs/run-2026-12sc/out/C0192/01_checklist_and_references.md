# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; dropped items: blinding and randomization, C-CONTROLS 2, which has no practical meaning for these transport sweeps; calibration of instruments is folded into P-2).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis/simulation code available? | C-AVAILABILITY | p. 7 |
| P-2 | Do Isw, ΔIsw, η, W and Hc/HP carry uncertainties and stated criteria? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Is there a control in which the zero-field diode should be absent, and is it shown? | C-CONTROLS | Fig. 4b |
| P-4 | Is each alternative to TRS-breaking pairing tested by a measurement? | C-CONTROLS | p. 5 |
| P-5 | Is the number of devices per configuration stated and adequate? | C-STATISTICS | Figs. 3, 4, ED 4 |
| P-6 | Are processing steps (switching criterion, peak values, model parameters) described? | C-PROCESSING | Methods |
| P-7 | Are tier-3 claims supported by more than one independent measurement? | C-EVIDENCE | abstract, title |
| P-8 | Do conclusions match the results in scope? | C-EVIDENCE | abstract, p. 6 |
| P-9 | Do values and descriptions agree between text, captions, figures and equations? | C-CONSISTENCY | all |
| P-10 | Do separate panels show separate data, and is replotting stated? | C-CONSISTENCY | Figs. 2f, 3a, 3d |
| P-11 | Zero-field diode: is residual or trapped flux excluded by shielding, field compensation or a field-offset calibration? Benchmark: Hou et al., C-005 (vortex and screening-current diodes in ordinary films). | ad hoc: Josephson diode | Fig. 3 |
| P-12 | Zero-field diode: are histogram shifts compared with their widths, at stated temperature, with heating excluded? Benchmark: C-001 (same group's protocol). | ad hoc: switching statistics | Fig. 3f |
| P-13 | In-plane critical field: is the Tc criterion stated, the measured field range shown and the extrapolation law justified? Benchmark: Yang et al., C-003 (HP ≈ 1.86 Tc; 2D Tinkham square-root law). | ad hoc: Ising | Fig. 2a,b |
| P-14 | Fraunhofer: is the effective magnetic thickness and junction size justified? Benchmark: unverified judgement (textbook d_eff = t + λ tanh(d/2λ) per electrode; not opened in this run). | ad hoc: Fraunhofer | p. 3 |

Ad hoc items were written for: Josephson diode measurement, switching-current statistics, Ising critical fields and Fraunhofer interferometry.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs or arXiv ids. Where the reference list gives no identifier, the identifier was assigned by the reviewer and checked against the record.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [6] Margineda et al., arXiv:2605.00477 | theoretical basis (s+is′); same authors' zero-field diode work | p. 2, 6 | matches | none | high |
| [46] Yerin et al. 2024 | theoretical basis | p. 6 | matches | none | high |
| [33] Yang et al. 2018 | source of comparison data | Fig. 2b, p. 3 | matches | none | high |
| [9] Margineda et al. 2026 | basis of method; in-plane transport | p. 2, 3, 5 | matches | none | high |
| [45] Ma et al. 2025 | support for E-07 | p. 5 | matches (10.1038/s42005-025-02054-9) | none | medium |
| [44] Wang et al. 2017 | comparison value (Tc of monolayer NbSe2) | p. 5 | matches | none | medium |
| [47] Simon et al. 2026 | support for interband scattering | p. 6 | not checked (no DOI in list; APS pages refused) | not checked | medium |
| [20] Hou et al. 2023 | basis of low-field model | p. 4 | matches | none | medium |
| [12] Wan et al. 2024 | context for unconventional pairing | p. 1, 6 | matches | none | medium |
| [40] Kvashnin et al. 2020, [2] Majumdar et al. 2020 | lower critical field comparison | p. 4 | matches | none | medium |
| [37] Krasnov 2020, [38] Clem 2011, [39] Margineda et al. 2017 | inhomogeneous-field explanation | p. 3 | [37], [38] match; [39] not checked (no identifier found) | none | medium |

Background, low priority, records matching: [1], [3], [4], [5], [7], [11], [13], [14], [16], [28], [41], [42], [43] (its record carries a correction, doi:10.1126/sciadv.adk3281; cited only for the general requirement of a diode effect), [48] (10.1038/s41467-024-51631-z, confirmed by title search). Not checked: [8], [10], [15], [17], [18], [19], [21]–[27], [29]–[32], [34]–[36] (background).

**Incomplete citations:** none seen. Two author lists in [8], [10] are abbreviated or garbled ("P. Král, ,").

**Relevant work not cited:** de la Barrera et al., Nat. Commun. 9, 1427 (2018) (C-013), which measures high in-plane critical fields of monolayer 2H-TaS2 and is a natural source for the "1L-TaS2" comparison in Fig. 2b.
