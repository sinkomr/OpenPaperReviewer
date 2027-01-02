# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Hyatt et al. 2017, Phys. Rev. E 95, 012608 | full text (repository manuscript) | error | other (the review misdescribed it) | patched; F-02 re-judged; status corrected |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (8 sources).

How checked: all nine DOI records match (`verify_citations.py`). C-001 and C-002 were read in the repository copies saved for this run; C-008 quotation found in the saved arXiv text; the C-003, C-004, C-005, C-006, C-007 and C-009 abstracts were fetched again from OpenAlex. The C-007 quotation was replaced by the passage that carries the 6.2 coefficient the review cites it for.

Refs. 61 and 63 of the paper are named as record checks only; no statement of the review rests on their content.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-06, difference at 34, 37, 40 °C | 7%: 0.48, 0.42, 0.19; 1%: 0.28, 0.23, 0.15 | 0.48, 0.42, 0.19; 0.28, 0.23, 0.15 | marker positions re-read from the Fig. 6b vectors | yes |
| E-06, quotient | 7%: 3.1, 5.5, 3.5; 1%: 3.5, 8.5, 6.6 | 3.1, 5.5, 3.5; 3.5, 8.5, 6.6 | 0.716/0.234, 0.509/0.092, 0.269/0.077; 0.386/0.11, 0.256/0.030, 0.178/0.027 | yes |
| E-06, dilute-only quotient, 1%, 40 °C | 3.7 | 3.7 | k40 = 0.087 (c ≤ 0.31), k25 = 0.153/0.177 = 0.864; 0.101/0.027 | yes |
| D-05, k at 40 °C | 0.079-0.087 low, 0.157 high | 0.079 at 0.3 wt%, 0.158 at 0.8 wt% | solve 5.9z² + 2.5z = ηr − 1, k = z/c | yes |
| B-13, F-01 basis | t < −1.93 and −1.89 | −1.93, −1.89 | s − 2 with s = 0.073, 0.109; the sign follows from the zero of the denominator of Ref. 29, Eq. 7 | yes |
| F-01 | 1% at 33 °C: k/DLS 1.5, Rg/Rh 0.76 | 1.5, 0.76 | 0.475/0.314; Fig. 4 inset | yes |
| D-03 | free intercept 1.05-1.06 | 1.05-1.06 | refit of points read from the rendered Fig. 5a (25 and 40 °C) | yes |
| B-05 | midpoint 32.6 °C | fit steepest at 33.0 °C | dashed-curve vertices from Fig. 3b vectors | yes; inflection added |
| B-09 | midpoint 32.4 °C, so 34.2 °C contradicted | fit steepest at 34-34.5 °C | same method; slopes 12, 16, 17, 13 nm/K from 33 to 35 °C | half-way value yes, conclusion no |
| B-10 | 98%, 46%; 83%, 18% | 98%, 46%; 83%, 18% | exact run probability, n = 91, 22 and 45, 11 | yes |
| A-01, A-02 | 0.90%, 6.0% | 0.89%, 5.99% | 0.045/5.039; 0.318/5.312 | yes |
| Methods, Topic 3 | 9-15% in Kc/R | 10-17% | (qRg)²/3, q = 0.0255 nm⁻¹, Rg = 21-28 nm | no; corrected |

## 3. Quotations

All 46 claim texts were matched by program: 36 exact, 6 as words only, 4 not found (B-10, C-03, E-01, E-07). The four differ through symbols or a line-break hyphen and agree with the paper on reading. The quotations from Refs. 28 and 29 used by F-02, B-13 and B-14 were checked in the saved texts.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` after it was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-02 (was Contradicted, Major) | Ref. 29 does say SANS confirmed a dense core with a diffuse periphery | no | verdict changed to Partially Supported; severity lowered to Minor | Ref. 29, abstract (outside source), and the paper's Sec. III.B, which already cites Ref. 28 for the low-pH rise in Rg/Rh. Only the pH and direction of one supporting citation need correcting, so no conclusion changes |
| E-01 (was Major) | On the linear scale of Fig. 6a the two volumes differ by at most about 0.07; the copolymer gap is several times larger | partly | severity lowered to Minor; confidence Medium | Fig. 6a against Fig. 6b: the control's quotient (at most 1.8) stays far below the copolymer's (3.5-8.5 at 37-40 °C), so the decoupling and the control's role stand |
| B-09 (was Contradicted, Minor) | 34.2 °C is the inflection of the fitted sigmoid, not the half-way point | no | verdict changed to Supported | Fig. 3b, dashed curve |
| E-06 | "Disagreement" means the vertical gap in Fig. 6b, which is larger for 7% MBA | now stated | kept Partially Supported, Major; confidence lowered to Medium | — |
| F-01 | The wording is "suggesting" and "we speculate"; pH 8, with more charge, shows no gap | now answered in the block | kept | — |
| F-06 | "Suggest ... may be used" is only a prospect | yes: the narrower statement is given | kept | — |
| B-12 | It is offered as a suggestion, and B-15 does not need it | partly: Sec. III.D restates the local swelling as fact and Sec. V repeats it | kept Major | — |
| B-13 | Ref. 29 itself writes "expected for t < 1 and s < 1" and also could not estimate t | yes: the same source then gives the spinodal | kept Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said Ref. 29 used SANS only for a network length and did not report what the paper attributes to it | Ref. 29 reports a SANS-supported core-shell at pH 5 | group_F, ref_29, synthesis, citations | F-02 | yes: Contradicted/Major to Partially Supported/Minor |
| 2 | 34.2 °C judged against the half-way point only | checked against the authors' fit curve | group_B, methods, synthesis | B-09 (B-05, B-06, B-08 text) | yes: B-09 to Supported |
| 3 | pNIPAm control gap rated Major | rated Minor | group_E, synthesis | E-01 | severity only |
| 4 | E-06 confidence High on a choice of metric | Medium; authors' reading added | group_E, synthesis | E-06 | confidence only |
| 5 | F-01 did not meet the pH 8 reply | added | group_F | F-01 | no |
| 6 | Kc/R variation 9-15% | 10-17% | methods | — | no |
| 7 | Missed: Sec. III.C attributes a poorer high-temperature fit to Ref. 29, not found in the version read | added as a minor point | ref_29, synthesis, citations | D-05 (claim text does not include it) | no |
| 8 | C-007 quotation did not show the coefficient | quotation replaced | citations | — | no |

Final sweep: after corrections, a search of the phase files found no remaining statement that Ref. 29 lacks the SANS core-shell result.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read as abstracts or repository versions only, as listed in the synthesis limits.
