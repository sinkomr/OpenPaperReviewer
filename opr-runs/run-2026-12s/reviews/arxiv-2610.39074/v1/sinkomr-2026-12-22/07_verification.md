# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | none | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). `verify_citations.py`: 6 records match. Each recorded quotation was found in the downloaded full text (C-002, C-005 and C-006 by fragments, because page columns interleave). C-001 also supports the semimetal-at-neutrality and field-induced-gap statements attached to it.

Two sentences (B-06, F-01) had attributed content to paper references that were not opened (refs. 12 to 14, 1 to 5). They were rewritten to rest on the paper alone, so no unopened source is relied on.

The authors' data deposit was not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, replay counts | 59 of 178; 2 of 122 | same | Table S1: full 36+33+24+25+40+20 = 178, minus 119 fans; ablated 122 minus 120 | yes |
| D-01, Fable 5 | 0.25 against 0.35 | 0.247 against 0.35 | 0.445 × 20/36 | yes |
| D-01, Opus 5.5 | 0.78 against 0.80 | 0.784 against 0.805 | 0.98 × 20/25; from Table S6 (+0.18) reversal holds if ablated > 0.72 | yes; argument about reading error replaced |
| D-01, pooled with zeros | 0.23; other four positive | 0.232 | full mean 0.577, ablated 0.344; Opus 5 0.74/0.56, Fable 5.1 0.57/0.225, Astra 0.26/0.085, Sol 0.855/0.043 | yes |
| C-07 | 0.130 and 0.002 | same | Table S4: 0.751 − 0.621; 0.804 − 0.802 | yes |
| C-07 | 1 of 15 pairs | 15 | C(6,2) | yes |
| Topic 3, mass table | eight values | 0.053/0.054, 0.084/0.090, 0.039/0.048, 0.049/0.067 | refit of X/sinh X, coefficient 14.69, seven even temperatures, 2.86 T | yes |
| B-04 | 18% and 55% below | 18%, 55% | 0.049/0.060, 0.049/0.11 | yes |
| E-02 | 1.5–2.1, 1.2, 2.4–3.1, 1.3; session 2 3.3–4.6 | same | reference 36–37 nA over each Table S5 Ic | yes |
| A-02 | 18 against 19 August | same | Table S2 page image; Methods | yes |
| B-03 | 0.98 periods | 0.98 | (1/1.6 − 1/5) × 2.3 | yes |
| B-06 | 13% | 12.8% | (18.0 − 15.7)/18.0 | yes |
| D-03 | p = 0.0004 | same | 0.0001 × 4 | yes |

## 3. Quotations

All 38 claim texts match the paper's text exactly (`build_claims.py`). Short quotations in the Major and Contradicted blocks were checked against the text; none was found altered.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json` before the corrections. After them `claims.json` was rebuilt from the blocks and the synthesis rows for C-07 and C-10 were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 (Contradicted, Major) | "Separation" is defined in the same sentence as every full session outscoring both ablated ones; that is true and was predicted in advance; the 0.002 margin is captioned | no | verdict lowered to Partially Supported, confidence Medium; severity kept Major, since the margin's collapse weakens the grader check behind C-09 and the text says strictness did not change the separation | Sec. IV ("because under the second expert's grades…"), Sec. S6a, Table S4 caption: the ordering stands as written |
| C-09 (Major) | Ordering holds under both experts; no claim was recognized by either grader | partly | answered with evidence; unchanged: two models, one device | — |
| C-10 (Unsupported, Major) | The preceding sentence contrasts with tools-only sessions, so the claim is about the non-tool corpus, which was ablated | no | verdict lowered to Partially Supported; severity lowered to Minor; confidence Medium | Sec. VII ("Given only the software tools of the corpus…") and Methods, Corpus × model protocol: under that reading neither ablated session was both accurate and defensible, and the remaining limits (one session per cell, two models) are already carried by C-09 |
| D-01 (Major) | Methods disclose Fable 5's cutoff dependence; the pooled gain survives zero-counting; a spot check is not a bad fan | no (disclosure was not mentioned) | answered; unchanged: abstract and Sec. V state "each" without qualification, and per-model values with all replays are not given | — |
| D-06 (Major) | Limits are stated in Methods; calibration used measured fans; ablated uniform-grid fans scored 0.97 | partly; "never tested against measured outcomes" overstated it | wording corrected; unchanged: no independent validation, and the headline wording omits the limits | — |
| E-01 (Major) | Body reports corrections; location was in a cited paper; session 6 was autonomous | partly | answered; unchanged: the abstract mentions neither correction | — |
| F-01 (Major) | "Capable" is an existence claim; the Fig. S7 variation has a stated physical cause and preceded the freeze | no | answered; unchanged: soundness was judged inside the developing group | — |
| A-02 (Contradicted, Minor) | The commit used on device 1 is recorded as the frozen one; the tag could postdate it | yes, in the block | none: the sentence as written still conflicts with Table S2 | — |
| C-03 (Contradicted, Minor) | "Zero" is a slip for "nonzero", as Sec. S3 implies | yes, in the block | none: judged as written; Minor, the grading of the session's reasoning is unaffected | — |
| E-02 (Contradicted, Minor) | "About" is loose, and session 5 was ended early | partly | none: 2.4 to 3.1 is outside the stated bound for a session the sentence covers | — |

No finding is Critical.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-07 read "separation" only as margin | verdict and confidence lowered; reply added | group_C, synthesis, claims.json | C-07 | yes |
| 2 | C-10 ignored the tools-only contrast | verdict and severity lowered; removed from I-1 heading; added to minor list | group_C, synthesis, claims.json | C-10 | yes |
| 3 | D-01 omitted that Methods disclose the Fable 5 dependence; "does not survive other cutoffs" too broad (6 h and no cutoff are positive) | stated in block and synthesis | group_D, synthesis | D-01 | no |
| 4 | D-01 rested the Opus 5.5 reversal on a 0.005 reading error that the extraction gives as 0.02 | replaced by a Table S6 argument | group_D | D-01 | no |
| 5 | D-06 said the score was never tested against measured outcomes, though it was calibrated on measured fans | "no independent test" | group_D, synthesis, claims.json | D-06 | no |
| 6 | C-08 and Topic 4 stated as fact that the grader could see the corpus; the paper says only not blind to the device | worded as probable | group_C, 05_methods, claims.json | C-08 | no |
| 7 | I-4 said evaluation and development share devices generally; trial devices differ from the development device. Fig. S7's explanation was omitted | narrowed and added | synthesis, group_F | F-01 | no |
| 8 | Replies missing in C-09, E-01, F-01 | added | group_C, group_E, group_F | C-09, E-01, F-01 | no |
| 9 | Content attributed to unopened paper references (B-06, F-01; B-01 citation of refs. 10, 11) | rewritten | group_B, group_F | B-01, B-06, F-01 | no |
| 10 | C-002 `used_for` omitted C-03; verification line said partial | fixed; "all" | citations.json, run.json, synthesis | C-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. This covers the six outside sources the review relies on, not every reference of the paper.

Final counts (38 claims): 18 Supported, 14 Partially Supported, 1 Unsupported, 3 Contradicted, 2 Cannot Evaluate. Severity: 6 Major, 12 Minor, 2 Cosmetic.
