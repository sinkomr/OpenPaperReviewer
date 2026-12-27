# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | McClure et al. 2009 | full_text | error | unsupported | patch E-09 and ref_44: the source does attribute the decay, tentatively, to an interaction-type mechanism |

Valid: C-001, C-002, C-004, C-005, C-006, C-008 (6 sources). The record lookup flags six year differences: each identifier is the preprint of a journal article, so title and authors match and the year is the preprint year. The two-scatterer transmission formula used for A-05 and D-06 was confirmed in Eq. 12 of C-005. Quotations were matched against the downloaded full texts; the C-003 quotation, split by the two-column layout, and the C-008 abstract were checked by eye.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-09, I-1 | about 147 fringes, 0.6–2.15 V | 147 | new peak count on Fig. 2A rendered at 400 dpi, three thresholds; window periods 7.7, 11.6, 12.6 mV | yes |
| B-09, I-1 | 40 fringes predicted | 40 | 12/0.0857 − 12/0.120 | yes |
| B-09 | ΔA = 0.051 µm² against 0.014 | 0.051; 0.014 | 147 × h/(e·12 T); 0.048 − 0.034 | yes |
| A-05, I-2 | 0.43–0.87 e²/h, incoherent 0.61 | same | T1T2/(1+R1R2 ∓ 2√(R1R2)); T1T2/(1−R1R2) | yes |
| A-05 | measured about 0.19 e²/h | 0.188 | 25.813/137 | yes |
| D-06, I-3 | two-path visibility 0.34; Eq. S4 0.63 | 0.344 (first harmonic over mean 0.355); 0.634 | 0.355/1.0315; 0.355/0.56 | yes |
| D-06 | L_φ 355, 354, 418 nm | about 357, 356, 420 | 2L/ln(0.344/V), V = 2.95, 3.45, 5.8 % | yes |
| D-02 | joint 4.9; separate 5.5, 5.9, 4.3 (10⁴ m/s) | 4.90; 5.47, 5.84, 4.32 | new refit of points re-read from Fig. 3D | yes |
| D-04 | L_T = 1.19 µm, paper's 2.4 µm wrong | 2.38 µm; paper is right | hv/(2π²k_BT), the definition on p.6 (the review had used ħv/(2πk_BT)) | **no** |
| E-05 | 5.88, 5.80, 5.30 (10⁴ m/s) | same | 2eΔV·L/h | yes |
| A-04 | ν ≈ 3.1 | 3.10 | n h/(eB), n = 0.90×10¹² cm⁻² read again from Fig. 1D | yes |

Fig. 4 was re-read at 300 dpi. The phase is plotted on −π/2 to +π/2 and ramps through the marked minima. The visibility has a deep positive-side minimum in the large and small cavities, a very shallow one in the medium cavity, and a very shallow negative-side one in the large cavity; the review had said the medium cavity had none.

## 3. Quotations

All 35 claim texts were compared mechanically: 18 exact, 6 matching as words only, 11 not found. The 11 (A-03, A-04, A-05, B-03, B-04, B-05, B-09, D-04, D-05, D-06, E-07) were checked by hand against the PDF text; they differ only in symbol encoding and line breaks. The six word-only matches agree in their numbers.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. Appendix A was updated for the four changed claims; no other differences were seen.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | The values are a single-QPC calibration | yes, in the block | none | — |
| B-07, B-09 | p.4–5 already says the area discrepancy is not understood | yes: that passage concerns the lithographic area, not the gate-fringe count | blocked-by B-09 added to B-07 | — |
| D-02 | p.6 says only "reasonable fits" | yes: the claim says "quantitatively described" | none | — |
| D-06 | p.6–7 concedes errors in V0 | partly: the conclusion quotes ≈300 nm without the caveat | answered with evidence | — |
| D-07 | S7: range too narrow to resolve size dependence; values agree within 280–311 nm | no | verdict lowered to Partially Supported; Major kept | S7, p.23: the narrower statement (one length is compatible) holds; p.6–7 still calls size independence robust |
| E-03 | Widths are fit values (Table S1); positive-side minima move outward with decreasing size | no | verdict and severity lowered (Unsupported/Major → Partially Supported/Minor) | S5 and Table S1, p.21–22; Eq. 5, p.11; Fig. 4: the ≈0.3 mV scale stands, so a relabelling is enough |
| E-04 | The x = 0.25 model has no true nodes and predicts a continuous phase | no | verdict Contradicted → Unsupported (a π step is invisible modulo π, so the data do not exclude it); severity Major → Minor | Eqs. 4–5, p.11, and Fig. S4: no velocity, energy or conclusion rests on a phase slip |
| E-05 | p.8: reasonable agreement with temperature | yes | none | — |
| E-06 | Conclusion says ≈5×10⁴ m/s | yes: the abstract states 4.9 ± 0.2 for both methods | none | — |
| E-07 | p.8 says only "supports"; agreement does not depend on L | partly | answered with evidence; Major kept, since the conclusion calls the energy ballistic and 1/L is not resolved | — |
| F-01 | "Platform" is a prospect | yes: the abstract says "establish … clean" | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The thermal-length definition was taken from a garbled text layer | D-04 is correct in the paper | group_D, 00, 05, 06, claims.json | D-04 | yes: Contradicted/Minor → Supported |
| 2 | D-07 judged more strictly than its narrower form allows | lowered | group_D, 06, claims.json | D-07 | yes |
| 3 | Medium-cavity and large-cavity minima misreported; E-03 reply not addressed | rewritten | group_E, 05, 06 | E-02, E-03, E-07 | E-03 yes |
| 4 | E-04 called Contradicted by data that cannot show either outcome | lowered | group_E, 06 | E-04 | yes |
| 5 | McClure's attribution misdescribed | patched | group_E, ref_44, citations.json | E-09 | no |
| 6 | "Loss beyond thermal averaging is established" relied on the transmissions A-05 rejects | made conditional | group_D, 06 | D-06 | no |
| 7 | Summary said the Thouless energy value uses the area (2eΔV does not) | only its ballistic identification does | 06 | E-07 | no |
| 8 | B-07 lacked blocked-by | added | group_B | B-07 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the misdescribed statement of C-003 or of the 1.19 µm value.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-008 was read at abstract level; it supports only A-01 and F-01's note on level non-degeneracy, neither a Contradicted verdict nor a Critical finding.
