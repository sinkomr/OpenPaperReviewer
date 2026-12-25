# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 16 of 17 records matched; C-015 returned HTTP 429 and was confirmed by an OpenAlex lookup of its DOI (first author, year, title). Quotations from C-001 to C-003, C-005 to C-008 and C-011 were matched against the fetched texts, and those from C-004, C-009, C-010 and C-012 to C-017 against abstracts read through OpenAlex.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Wölfle and Abrahams 2009 | abstract | error | unsupported | patched: C-01 and E-05 no longer say the abstract states the T^2 and constant-g laws; verdicts rest on other grounds |

Valid: C-001, C-002, C-003, C-005 to C-017 (16 sources). The quotations of C-008, C-010 and C-017 were replaced by ones that bear more directly on the statements; this is not counted as an error.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, D-11 | 1.679 GHz | 1.679 GHz | 27.992 GHz/T x 0.060 T | yes |
| I-1, E-01 | g = 2 near 0.1 mK | 0.13 mK | (2.86 - 2)/0.34 = 2.5 decades below 43 mK | yes |
| I-1, E-01 | about 2.4 | 2.37 | 2/3 x 3.56 | yes |
| I-2, D-09 | rms 0.029; 0.013 at 1.16 GHz, 0.8 | same | refit of the 49 and 17 vector points | yes |
| D-11 | no shift needed only if scale is free | rms 0.026 at origin 0, scale 0.65 | same refit, origin fixed at 0 | added; the review had not tried it |
| I-3, D-07 | 0.065, 0.008 mT; 3.5, 5-6 mT; about 30 | 0.065, 0.008; 3.5, 5.4; 27-36 | a x 0.053^2; 71.45/(g tau) | yes |
| C-06 | residuals of a T^(3/4) fit up to 0.38 mT | 0.22 mT on four quoted values | least squares on 3.35, 3.9, 4.35, 4.7 mT | consistent (all points not refitted); below the 0.4 mT error bar |
| B-07 block | delta about -0.05 K | -0.055 K | 4 x (-0.01) - 0.5 x 0.03 x 1.01^2 | yes |
| B-07, SM | 3.72 | 3.72 | Eq. 9 with g_s = 3.42 | yes |
| D-02 | 1.55 decades | 1.54 | log10(1.5/0.043) | yes |
| D-01 | field about 59 to 66 mT | 57 to 66 mT | 71.448 x 2.65/g for g = 3.3, 2.86 | no; corrected |
| A-05, B-02 | raw dip 37.0 mT at 59 and 90 mK, 34.6 at 53 mK | same | vector paths of Fig. 2(a) | yes |

## 3. Quotations

All 44 claim texts were compared with `paper_raw.txt` by `build_claims.py`: 37 matched exactly, 4 as words only (B-02, B-04, B-08, E-01) and 3 were not found (B-05, B-06, C-04), because of symbols and subscripts. All seven (B-02, B-04, B-05, B-06, B-08, C-04, E-01) were compared by eye with the text and page images and are as printed.

## 4. Consistency

The scrutiny blocks, synthesis table and `claims.json` agreed on entry. After the changes `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Critical) | Worded as "can be regarded"; lower temperatures are said to be needed | yes, I-1 | none: the conclusion goes on to claim verification | — |
| E-01 | "This could imply", with the caveat stated | yes: E-02 builds on it | none | — |
| D-11 | With h nu = kB T the data need a shift of this order | partly | answered with evidence (free-scale fit) | — |
| D-09 | The overlay is visually very good | yes, I-2 | none | — |
| D-10 | Only "suggests", and a test is proposed | yes, I-2 | none | — |
| D-07 | "Signature" means a shared mass enhancement; Ref. [44] found tau_eff to follow A | no | verdict lowered (Contradicted to Unsupported); severity kept | p. 5 and Fig. 3(d), 4(b): both are larger at low field, so the data do not contradict a loose link, but they do not establish it |
| E-03 | The sentence only says the numbers differ | yes, I-5: the SM equates g with b/B | none | — |
| B-07 | Fitted mainly in the paramagnetic range; a mixed phase explains the missing jump | yes, I-4 | none | — |
| A-05 | SM states that fits deviate near the boundaries; the AF conclusion rests on raw broadening | no | severity lowered (Major to Minor) | SM Fig. S5 caption; Fig. 2(a). The paramagnetic lines are narrow and no abstract or closing conclusion uses AF fit values |
| B-02 | The raw dip also moves down at 53 mK | partly | severity lowered (Major to Minor) | Fig. 2(a): 37.0 to 34.6 mT. Direction holds; only the size needs a caveat |
| B-05 | 3.4 is an approximate value that the 1.5 GHz data pass through | no | verdict lowered (Contradicted to Partially Supported), severity lowered (Major to Minor) | Fig. 2(d). The model comparison it feeds (B-06) is a separate Minor claim; abstract and closing paragraphs do not use it |
| C-02 | Fig. 3(a) shows g flat to higher T at higher frequency, about as the drawn region | partly | verdict changed (Unsupported to Partially Supported), severity lowered (Major to Minor) | Fig. 3(a). The distinct Fermi-liquid behaviour rests on C-01, which is Supported |
| C-06 | The data agree with T^(3/4) within the error bar; "consistent with" is all that is said | partly | verdict changed (Unsupported to Partially Supported), severity lowered (Major to Minor) | Fig. 3(c) and p. 4: a one-line comparison that no conclusion in the abstract or on p. 5 uses |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Contradicted" for g about 3.4, and "neither is 3.4" although the data pass through it | Partially Supported, Minor; description of Fig. S6(b) fixed | group_B, synthesis | B-05, B-06 | yes (B-05) |
| 2 | B-06 listed as blocked by B-05 although it also fails on its own | blocked-by removed | group_B | B-06 | no |
| 3 | "Contradicted" rested on reading "signature" as aT^2 only | Unsupported; the looser reading answered | group_D, synthesis, ref_44 | D-07, D-08 | yes (D-07) |
| 4 | T_PFL and T^(3/4) findings rated above what the evidence and conclusions support | verdicts and severities changed | group_C, synthesis, ref_10 | C-02, C-06 | yes |
| 5 | AF-phase fit findings rated Major although every conclusion stands | Minor | group_A, group_B, synthesis | A-05, B-02 | no |
| 6 | Overlay analysis omitted that no shift is needed if the scale is free | added | group_D, synthesis | D-09, D-11 | no |
| 7 | C-004 credited with laws its abstract does not state | reworded; status corrected | group_C, group_E, citations, synthesis | C-01, E-05 | no |
| 8 | [35] described as showing something although not opened | reworded as what the paper cites it for | group_B | B-09 | no |
| 9 | Ref. [44] criticism ignored that it compares tau_eff with A | reworded | synthesis, ref_44 | D-07 | no |
| 10 | Field range in D-01 | 57 to 66 mT | group_D | D-01 | no |
| 11 | Citation verification marked partial although no relied-on source is unverified | all | synthesis, run.json | — | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the statement marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Nine sources were read as abstracts only; the journal version of the paper and of Ref. [10] were not compared.
