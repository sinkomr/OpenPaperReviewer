# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Every source cited in phases 1 to 6 has an entry in `citations.json`. The record check matched all 14 entries. The abstracts of C-001 to C-010 and C-012 were reopened (OpenAlex) and each recorded quotation and the statement attached to it agree. No paywalled full text was opened in this check.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Foley 1946 | metadata | could not open | — | kept as unverified; no Critical or Major finding rests on it |
| C-014 | Weisskopf 1932 | metadata | could not open | — | volume 75 rechecked in the Crossref record; unverified |
| C-015 | Schenk 1992 | metadata | could not open | — | kept as unverified; used only for D-03 (Minor) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012 (11 sources).

## 2. Numbers

Figure values were re-extracted with the reviewer's script, whose axis conversions and thermal model were read and compared with page images of Figs. 4 to 7.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04 prefactor | 8×10^13 T^1.5 cm^-3 | 8.05×10^13 | 4.83×10^15 m^1.5 (m = 0.56, 0.37) product over 32 × 2.41×10^15 × 0.5^1.5 | yes |
| D-04 best Ex at N = 10^12, 3×10^12, 10^13, 10^14 | 4.0, 3.3, 2.6, 1.2 meV | 3.97, 3.31, 2.59, 1.21 | scan of Ex with best scale factor, χ² ≤ 1.6 | yes |
| D-04 N at Ex = 3.4 | about 3×10^12 | 2.6×10^12 | scan of N | yes |
| D-04 at N = 10^15 | fraction 0.07 to 0.83; Ex near 0, χ² 6; 1.2 with 10× prefactor | 0.065 to 0.825; 0.05, 6.2; 1.21 | Saha quadratic | yes |
| D-04 with a floor | Ex 0.6 to 5 meV | 0.63 to 4.85 | fit with constant added | yes |
| D-04, new: drawn curve of Fig. 7 | not stated before | Ex 3.43 meV, N 2.5×10^12, rms 0.0017 meV | two-parameter fit to the vector path | added |
| D-04, new: plateau density | not stated before | about 3×10^15 at 0.82 meV | paper's Eqs. (4), (7) at 20 K; best Ex at this N is 0.05, or 0.58 with 10× prefactor | added |
| C-04 exponents | 2.0 above 0.8 mW, about 5 below | 2.03, 5.2 (4.1 if the cut is at 0.9 meV) | log-log fit, 24 matched powers | yes |
| C-05 exponents | 1.70; 1.87; 1.33; 2.25 | same | log-log fit | yes |
| C-05 other weightings, new | "all plotted points give 1.7" | 1.70 log-log, 1.99 weighted 1/I, 2.16 linear units | least squares on I = aΓ^β | no; corrected |
| C-05 omitted points | 12 of 49 | 12 | 37 intensities matched to Fig. 5 within 1.3% | yes |
| C-02, C-01 | 0.534; 1.05, 2.4 | 0.534; 1.053, 2.37 | log-log fit | yes |
| E-02 smallest widths | 0.438 meV, 3.0 ps | 0.438, 3.0 | 2ℏ/Γ | yes |
| A-04 ratio | 1.3 to 1.7 | 1.29 to 1.71 | formula in the block; rests on the reviewer's C6 assumption | yes |
| B-11 (random) | 0.7σ, 1.3σ, 2.6σ | same | difference over quadrature error | yes |
| B-01 (random) | about 220 Ω cm | 223 | 1/(e p μ) | yes |
| E-05 (random) | 1.7×10^15, 4.8×10^16 | same | Eqs. (4), (7) | yes |
| B-02 (random) | factor 2.2 | 2.15 | 1.5^(1/0.53) | yes |
| A-03 (random) | 1.6, 2.5 | 1.59, 2.52 | 2^(2/3), 4^(2/3) | yes |

## 3. Quotations

All 41 claim texts were matched against `paper.txt`: 35 exactly, 2 ignoring numbers and symbols (C-03, D-05), 4 not found by the program (A-05, C-06, E-01, E-06). All six were read by hand against the text; the differences come from line breaks, superscripts and interleaved columns.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes. Appendix A of the synthesis was updated for the four changed severities.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | The series used a low power, so N is small; or the prefactor differs | partly | answered with evidence (drawn curve, plateau density); stays Critical | — |
| D-04 | The rise and plateau are still consistent with dissociation | yes, D-01 | none: the claim is a value, and no narrower value is determined | — |
| D-02 | Total density is assumed constant, so it is fixed | no | answered: no value is given and it does not fold into the scale factor | — |
| C-01 | Linearity departs only at the lowest powers; the lens and objective test covers volume | yes | none: the area data are not shown and do not test volume against power | — |
| C-03 | The exponent is 0.52 above 0.8 mW alone | yes | removed a wrong step: with PL proportional to power, mass action gives 1/2 whichever species is the majority | — |
| C-04 | Low-power points have a different yield | no | answered in block; stays Contradicted | — |
| C-05 | A different weighting gives 1.9, and every fit is far above 1 | partly | number and summary corrected; stays Major because a headline claim judged Partially Supported is Major | — |
| C-09 | Order of magnitude follows from Eq. (4) | yes | none | — |
| E-01, E-07, E-08 | Two measurements support carriers; wording says "should" | yes | none; E-08 blocked-by removed, since it also lacks its own evidence | — |
| E-02, E-03 | An unplotted spectrum gives 0.35 meV | partly | answered with the Fig. 5 power range; stays Major | — |
| A-04 | The sentence cites GaAs correctly and the identification uses the exponent | no | severity lowered to Minor | Sec. V, Fig. 4 argument: it uses no cross-section ratio, so the conclusions stand or fall on C-03 |
| B-07 | A side comparison that no conclusion needs | no | severity lowered to Minor | Sec. IV B, "Irrespective of its origin"; abstract and Sec. VIII do not use the disagreement |
| D-06 | The paper does not reject the earlier interpretation | no | severity lowered to Minor | Sec. VI, "Our results do not rule out their interpretation"; Sec. VIII accepts the 3-5 K regime |
| E-09 | A closing extrapolation; the study is of free excitons | no | severity lowered to Minor | Abstract, "for free excitons in high-purity Ge"; Introduction gives free excitons as the reference system |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 6 refit presented as showing 1.9 to be wrong; it depends on weighting | 1.7 to 2.2 over all points stated | 03 group C, 05, 06 | C-05 | no |
| 2 | C-03 said a majority of free carriers would give exponent 1 | step removed | 03 group C | C-03 | no |
| 3 | D-04 did not answer the unstated-power reply | drawn-curve and plateau-density evidence added | 03 group D, 06 | D-04 | no |
| 4 | Severity too high for four non-headline findings | A-04, B-07, D-06, E-09 Major to Minor; main-problem list and points updated | 03 groups A, B, D, E; 06 | A-04, B-07, D-06, E-09 | no (severity only) |
| 5 | E-08 listed as blocked by E-01 although it also fails on its own | blocked-by removed | 03 group E | E-08 | no |
| 6 | "Misses the plateau entirely"; "about a thousand times" | "does not saturate"; "several hundred to a thousand times" | 06 | D-04 | no |
| 7 | C-04, D-02, E-02 did not answer an obvious reply | answer added | 03 groups C, D, E; 06 | C-04, D-02, E-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (impact-theory benchmark in the checklist and methods), C-014 (volume number of Ref. [12], from the registry record only), C-015 (what Ref. [34] models, D-03). Read as abstracts only: all confirmed sources.
