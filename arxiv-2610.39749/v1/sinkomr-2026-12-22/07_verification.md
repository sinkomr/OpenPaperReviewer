# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Cham et al. (2021), arXiv 2110.01720 | full_text | error | unsupported | patch: the source reports that the AHE/AMR and AHE/PHE routes agree (one PHE root unphysical), not that the PHE route failed. C-05, D-02, ref_42 and synthesis 3.2 and 6 rewritten |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008 (7 sources).

Record lookup (`verify_citations.py`): 8 of 8 records match. C-001, C-002, C-003 and C-007 statements behind findings were compared with the source text in this phase (C-001 Eqs. 13 and 14, the root rule, the route-agreement test and the remark on CoFeB); C-004, C-005, C-006 and C-008 were accepted on the Phase 4 quotations, with C-004 and C-008 also spot-checked by text search.

## 2. Numbers

The Figure 2 markers were extracted again from the arXiv vector figure with a separate script, and Eqs. 3 to 6 refitted. As a second check, the same equations were fitted to the fit curves drawn in the figure.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| 00_extraction, coefficient table | 12 coefficients | same to the precision given | linear least squares, 73 or 61 points | yes |
| 05 Topic 2; C-04 | AMR and PHE lines, signs as printed | AMR complex (0.6 ± 31i; −9.1 ± 11i); PHE complex at 5 nm (−11.4 ± 7.5i), 0.48 or 0.29 at 15 nm | roots of V² + (S + s)V + (S s + a A) = 0, with a = A^AHE, s = S^AHE, and S, A the AMR or PHE pair; ξ = 0.0335 × t_Pt × (S + V)/A | yes |
| 05 Topic 2; C-04 | AMR, Hall sign reversed: V = 13.3, 10.1 µV (other root −73, −19.2) | ξ = 0.086, 0.091 agree; Vnt = −13.3, −10.1 µV (other root +73, +19.2) | reversing Hall coefficients gives a/(V − s) = (S + V)/A; Vnt/A^AMR = −13.3/−85.1 = 0.156, the sign Fig. 3b plots | no: sign of V, corrected |
| C-05 | +10 µV (AMR) against −9 or −6 µV (PHE), same Hall sign | −10 against +9 or +6 µV | as above | no: signs corrected; still opposite |
| 05 Topic 2; C-04 | PHE at 5 nm: no real root for 0.2 % of draws, none for ±6° phase | 0.2 % (both fits resampled); none | 20 000 draws; φ shifted in 2° steps | yes |
| 05 Topic 2; D-01 | geometry ratio 0.5 to 4: 0.078 to 0.105 and 0.069 to 0.129 | same | roots with Vnt(XX) = r × Vnt(XY) | yes |
| D-02; synthesis 3.2 | ratios 1.5 to 1.9; 3.6 to 5.4 error bars | ratios 1.69, 1.53, 1.53, 1.85; 4.8, 4.8, 3.6, 5.7 | difference / quadrature sum of the plotted error bars | partly: corrected to 3.6 to 5.7 |
| D-04 | 0.0325 to 0.0344 nm⁻¹ | 0.0332 to 0.0344 | (ξ_corr − ξ_conv)/(Fig. 3b × t_Pt) | range corrected |
| B-01 | zero crossings near 10.3 and 9.8 nm | 10.3, 9.85 | 9 + 4 × 0.019/0.058; 9 + 4 × 0.0192/0.0902 | yes |
| E-03 | factor 2.4 | 2.35 | 0.080/0.034 | yes |
| F-02 | up to about four | 3.8 | 0.130/0.034 | yes |

Fig. 3a values and error bars were re-read from the vector figure because D-02 and F-02 rest on them; they agree. Fig. 4c values agree with a render of the figure.

## 3. Quotations

All 29 claim texts were matched mechanically against a plain `pdftotext` extraction: 25 exact, 1 as words only (C-02), 3 not found (C-03, D-04, F-03). The four were compared with the PDF text by hand. All are verbatim; the mismatches come from a subscripted symbol (C-03), a hyphenated "ST-FMR" across a line break (D-04) and page breaks (C-02, F-03). Locations corrected: C-02 to pp. 8-9, F-03 to pp. 11-12. Eq. 7 was checked on a render of p. 6.

## 4. Consistency

No verdict or severity differed between blocks, synthesis table and `claims.json`. The headline list in 00_extraction has 8 items, 2 of which (D-02, F-03) the registry does not mark as headline; a note was added there.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 | Eq. 7 is the source's; the Hall sign is a wiring or plotting convention, L = W, and a PHE-only artifact sign change would give values near the plotted ones | partly | answered in the block and synthesis 3.2; confidence High to Medium, since it turns on conventions the paper does not state. Verdict and severity kept: at 5 nm the printed PHE line has no real root under either Hall sign | — |
| C-05 | The abstract includes DC modulation; the AMR route works and DC confirms the sign | yes, in the block | none; Major (headline claim stands only in a narrower form) | — |
| D-02 | "Similar" means both positive and of the same order; CoFeB has a weak planar Hall signal | yes, in the block | none; Major, since the stated consistency check of the method does not hold | — |
| F-02 | The claim is about the procedure and the sign; DC (ξ_DL) and corrected ξ_FMR can differ through a field-like torque (Sec. II.A condition) | sign yes; field-like torque no | field-like point added to the block; it is untested and does not explain the AMR-PHE gap. Major kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-002 said to report an unphysical PHE route | It reports route agreement; one root unphysical | group_C, group_D, ref_42, 06, citations.json | C-05, D-02 | no |
| 2 | Sign of Vnt in the reversed-Hall solutions; PHE row described as unaffected by Hall sign | V signs corrected; added reversed-Hall PHE row | 05, group_C, 06 | C-04, C-05 | no |
| 3 | "3.6 to 5.4" error bars | 3.6 to 5.7 | group_D, 06 | D-02 | no |
| 4 | D-04 constant range | 0.0332 to 0.0344 | group_D | D-04 | no |
| 5 | Defence pass C-04 | Alternative sign convention disclosed; confidence Medium | group_C, 06 | C-04 | confidence only |
| 6 | Defence pass F-02 | Field-like torque alternative added | group_F | F-02 | no |
| 7 | Two claim locations; doubled "et al."; headline-list note; wording on the inferred prefactor | fixed | 02, group_F, 06, 00, 05 | C-02, F-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-002 is still cited, only for statements it supports.

## 7. Outcome

Citation verification: all (arXiv versions of the sources were read, not journal versions).
Sources still unverified and the statements that rest on them: none.
