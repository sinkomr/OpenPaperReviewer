# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Joshi et al., Sci. Rep. 9 (2019) | abstract | error | unsupported | patched: the A-02 sentence on field control of domains narrowed to the reported excess moment; verdict rests on the paper's figures and is unchanged |
| C-010 | Tinkham, Proc. R. Soc. A 236 (1956) | abstract (part I) | could not open the values | — | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009 (8 sources).

The record lookup matched all 10 entries (five title notes come from markup in the registry title, a shortened reference or a typo in the source's own title). Quotations for C-001 to C-004 and C-009 were compared with the source copies in the work folder; abstracts for C-005 to C-008 and C-010 were fetched again from OpenAlex. The correction notices for [44] and [48] were confirmed on Crossref; their content was not read. No source was opened anew in full, since no Critical or Major finding or Contradicted verdict exists. An arXiv paper on dipolar magnon coupling (2505.18496) is in the work folder but is cited nowhere in the review.

## 2. Numbers

There are no Critical or Major findings, so these are spot checks.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | f = 0.629; range about +0.024/-0.027 | 0.629; +0.024/-0.028 | f = 1/2 [1 + (R-1)(1+κ²) / ((R+1) 2Pκ)], P = 0.89, κ = 0.81, at R = 1.58, 1.73, 1.43 | yes |
| C-08 | gxy = 0.0153 ± 0.018 | 0.01534 ± 0.0177 | 2(2E + 0.1178×1.64)/(-11.32), E = -0.14; (4/11.32)(0.05) | yes |
| D-09 | 16.8 ± 1.5; P = 0.887 ± 0.009 | 16.77 ± 1.46; 0.887 ± 0.0093 | inverse-variance mean of 16.94 ± 2.49 and 16.68 ± 1.81; 2σ/(FR+1)² | yes |
| D-06 | 0.28 meV against 0.087 meV, about three times | 0.280 against 0.0868; ratio 3.2 | 2×0.14; 0.70 cm⁻¹ × 0.12398 meV/cm⁻¹; Eq. (6) equals ±2E(Su² - Sv²) | yes |
| C-03 | splitting 0.140 meV; reversed width 0.135 r.l.u. | 0.1396; 0.1350 | reviewer spin-wave code (calc/lswt.py) rerun at E = -0.14 | yes |
| C-07 | width 0.125 r.l.u. without gxy | 0.1245 | same code with gxy set to zero | yes |

The reruns use the reviewer's own code, so they check the reported output, not the code.

## 3. Quotations

All 37 claim texts were matched against the plain-text extraction: 36 exactly. B-06 did not match only because of a line-break hyphenation ("spinHamiltonian"); checked by hand in Sec. III, verbatim. The quoted wording "principle axis", "Solid lins", "forms of Eq. (5)" and "consistent with altermagnetic splitting" is in the paper. Eq. (6) was compared with the text extraction. Other locations were not checked one by one.

## 4. Consistency

The tier, verdict, severity and confidence of all 37 claims agree between the scrutiny blocks, Appendix A of the synthesis and `claims.json` (compared by script).

## 5. Defence pass

No Critical or Major finding, so no defence pass was required.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| — | — | — | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-006 (abstract) was said to establish field control of rutile fluoride domains; it reports an excess moment of piezomagnetic origin | sentence narrowed; C-006 marked corrected | 03_scrutiny/group_A.md, 06_synthesis.md | A-02 | no |
| 2 | Reference [45] was counted among records that matched; it has no DOI or arXiv identifier and was not looked up, so nine references, not seven, were unchecked | counts and lists corrected | 01_checklist_and_references.md, 06_synthesis.md | none | no |
| 3 | Tinkham was described as not opened; verification read the abstract of part I, which gives no value | wording and access level updated; still unverified | 03_scrutiny/group_A.md, group_D.md, 06_synthesis.md | A-09, D-06 | no |

The reference cards in 04_references record access as it was in Phase 4 and were not changed.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Tinkham). The value gzz = 2.24 (A-09) and the sign of E (D-06, C-04) as the paper takes them from this work are unchecked; D-06's magnitude comparison rests on the later quotation in C-002. Within sources marked confirmed, the D and E values attributed to C-005 and the strain component and axis attributed to C-007 (E-04) were also not seen.
