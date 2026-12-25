# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Guo et al., Physica B 617, 413153 (2021), Ref. [22] | metadata | could not open (publisher refusal in Phase 4; not retried) | none | stays unverified; D-03, D-05 remain Cannot Evaluate; named as an unchecked reply in C-10 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011 (10 sources). Record lookup (`verify_citations.py`): 11 of 11 match on first author and year; titles the script could not match were compared by eye; one word ("the") was restored in the C-001 title. Quotations were matched mechanically in the downloaded texts for C-002, C-004 to C-008; C-001 was read on the page image (two columns defeat the text match); the abstracts behind C-003, C-010 and C-011 were fetched again. C-002 Fig. S4 (features at 6.8, 9.3, 11.1 K at 5 T; 11.5 K in zero-field specific heat) and C-001 Fig. 7e were looked at again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-09: B0 (Fig. 4c inset) vs Fig. 4b, B along a | (8.6 K, 1.09 T) near (8.7 K, 1.0 T); (10.0 K, 2.32 T) near (10.0 K, 2.25 T) | 600 dpi pixel readings | 4b temperature at the B0 field minus B0 temperature: +0.24, -0.13, -0.09, +0.02 K at 1.09, 1.26, 1.57, 2.32 T | yes |
| C-09: B along c vs Fig. 2c arrows | 2.06 T at 8.2 K; 2.40 T at 9.1 K | 2.05, 2.41 T | arrows: 8.05 K at 2.0 T; 9.05 K at 2.5 T | yes |
| C-07 | ratio 1.9 to 2.0 | 1.93, 1.92, about 2.0 | 1.79/0.93; 1.82/0.95; 2.41/1.22 | yes |
| C-08 | 62 deg | 62.2 deg | atan(1.90) | yes |
| C-05 critical angle | 6.0 T called saturation field; HA 0.11 T; angle about 1 deg | 6.0 T is the exchange field; HA about 0.06 T; angle under 1 deg | HE = 3×1.489×12/(2×4.5) = 5.95 T; HA = 0.83²/(2×6) = 0.057 T; HA/(2HE) = 0.005 rad | no; corrected, conclusion unchanged |
| C-03 | up to about 1.8 K at 2 T | 1.8 K | 9.85 - 8.05 | yes |
| C-02: dR/dT inset peaks | 12.7 K to about 11.0 K | 12.7, 12.5, 12.2, 11.8, 11.0 K (0-1.25, 1.5, 1.75, 2.0, 2.25 T, colors of panel f) | pixel readings; Fig. 4b stays 12.92-12.86 K over 1-2.5 T | yes (color mapping is inferred) |
| A-03 | ratios about 95 and 160 | 95 and 157 | 1.75/0.0185; 0.933/0.0059 | yes |
| D-02 | upper boundary about 1 K above [C-001] | 0.8-1.2 K | Fig. 4a against Fig. 7e | yes |
| F-03 | 0.22, not 0.31 | 0.22 | 0.5 - 0.28 | yes |

## 3. Quotations

All 42 claim texts were matched against the plain-text extraction: 39 exact (after correction 8), 1 as words only (A-02), 2 not found (A-04, C-02), both found by hand in the layout extraction (column and page breaks). E-07 had carried a line-break hyphen ("anti-ferromagnetic").

## 4. Consistency

After rebuilding `claims.json` from the registry and blocks, the 42 rows of the synthesis table were compared with it by script: no differences in tier, verdict, severity or confidence.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-10 (Critical) | The claim is hedged; the paper says its measurements are too macroscopic to be precise; [22] reports lines merging at 2-3 T | only the hedge | answered in the block and I-1; confidence High to Medium; severity kept | — |
| C-09 | "crosses" is in quotation marks and may mean "meets" | yes: the data give one line, not two that meet | none | — |
| C-12 | The same anomaly is T1 for B along b and follows from it | partly | wording changed to "no data connect it"; severity kept | — |
| C-05 | A hysteretic, anisotropic transition with a magnetization precedent is what a spin flop looks like | yes | estimate corrected | — |
| C-08 | The field ratio is constant with temperature, as projection predicts | no | answered in the block | — |
| D-01 | Sec. IV states that TN2 is not seen | yes: the abstract still announces three | none | — |
| E-07 | "emphasize the specific part" only marks a region for study | yes: interaction is stated, not proposed | none | — |
| F-07 | The paper calls it a development of an existing method and notes the missing theory | yes | none | — |
| F-08 | New in-plane data are a contribution | yes | none | — |
| C-02 | The monotonic fall is seen without the inset; the inset has no legend, so the mismatch depends on an inferred mapping | partly | severity Major to Minor | Fig. 4b upper points, Fig. 2c arrows and Sec. III (B along c): the stated behavior stands; only the intercept and traceability need correction |
| C-03 | The paper itself shows the in-plane anisotropy and labels Fig. 4b "B//a" | no | severity Major to Minor | Fig. 4c inset and Sec. IV (B0 ratio 1.9); re-entrance is seen for both directions, so conclusions stand |
| D-02 | Agreement refers to zero-field values; missing TN2 is stated next | partly | severity Major to Minor | Sec. IV, sentences following the claim: the middle line is declared undetected; the offset needs a qualification only |
| D-04 | A passing "probably", after stating the non-detection | no | severity Major to Minor | Sec. IV, preceding sentence; no conclusion rests on the explanation |
| E-05 | Offered as "may be ... possibly" | partly | severity Major to Minor | Abstract wording; the re-entrance (Figs. 2c-e, 4b) does not depend on the explanation |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-05 judged without its paragraph, which concerns the two upper orders | Contradicted to Supported; reference note updated | group_F, ref_23, synthesis | F-05 | yes |
| 2 | E-03 read "T1" as 7 K, though the paper uses it for the field-dependent lower transition | Contradicted to Partially Supported, blocked by C-12 | group_E, 05_methods, synthesis | E-03 | yes |
| 3 | E-01 carried a doubtful remark on "second AFM transition" and ignored the paper's two competing effects | Remark and summary replaced | group_E, synthesis | E-01 | no |
| 4 | Saturation/exchange field confused in the critical-angle estimate | Estimate redone | group_C | C-05, C-08 | no |
| 5 | Severities that did not survive the defence pass | See section 5; old issue I-4 moved to Minor points, issues renumbered | group_C, group_D, group_E, synthesis | C-02, C-03, D-02, D-04, E-05 | no |
| 6 | C-12 stated that the boundary does not connect to T1 | "no data connect it" | group_C, synthesis | C-12 | no |
| 7 | Missed: Sec. IV swaps the labels of the two data sets in Fig. 4c; qIC arithmetic in the CeTe3/DyTe3 passage | Noted | group_C, group_F, synthesis | C-07, F-02 | no |
| 8 | Line-break hyphen in the E-07 quotation; missing word in a title | Fixed | registry, group_E, citations.json | E-07 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Ref. [22]): D-03 and D-05 (both Cannot Evaluate); the authors' possible reply to C-10.
