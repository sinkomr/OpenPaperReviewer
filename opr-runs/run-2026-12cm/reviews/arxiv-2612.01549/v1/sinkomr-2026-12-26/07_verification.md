# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Dimitriev et al. 2024 | full_text | error | unsupported | quantum-yield statement kept with a new quotation; the lifetime statement in B-16 marked as textbook photophysics |
| C-006 | Essner et al. 2018 | abstract | error | unsupported | statements about ascorbic acid, surface states and FTIR bands reworded in B-05, B-11, B-16, C-01, methods, synthesis; open copy searched, none found |
| C-012 | Qin et al. 2025 | metadata | could not open | none | stays unverified |
| C-013 | Olmos-Moya et al. 2022 | metadata | could not open | none | stays unverified |
| C-014 | Lee et al. 2021 | metadata | could not open | none | stays unverified |

Valid: C-002, C-003, C-004, C-005, C-007, C-008, C-009, C-010, C-011 (9 sources). C-002 and C-003 were reopened and given quotations seen in this phase; C-011's quotation was matched in the arXiv PDF; C-004, C-005, C-008, C-009, C-010 quotations were matched against the stored abstracts. The record check matched all 14 journal records; for arXiv:2612.01579 it reports only a year difference (preprint 2026, article 2025).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | D/G areas 1.50, 1.84, 1.53 (from a raster trace) | 1.49, 1.84, 1.52 | fits to the vector paths of Fig. 6; window only 1.57, 1.95, 1.60; D/(G+D') 1.31, 1.71, 1.46; heights 1.16, 1.15, 0.98 | yes, replaced by vector values |
| D-02 | CDs-AA D*, D'', D near 1178, 1544, 1358 cm-1 | 1181, 1547, 1360 | same fits | yes |
| B-06 | AA/CDs about 1.47 | about 1.46-1.47 | peak heights in Fig. 2d | yes |
| B-12 | 43.6 % vs 50.3 % vs 27.6 % | same | labels of Fig. 3 | yes |
| A-03 | CDs histogram about 15 particles | 14.95 | 1+2+4+4.9+2.05+1 | yes |
| E-02, E-03 | Table 2 arithmetic; radicle down up to 21 % | reproduced to rounding; 21.3 % | RSG=n/19.5, RRG=length/113, GI=RSG*RRG/100 | yes |
| E-04 | SD about 2.1 per dish, 6 % on a mean | 2.07; 6.1 % | sqrt(25*0.78*0.22); /sqrt(3)/19.5 | yes |
| I-7 | values above 100 mostly one or two seeds | one exception of 5.5 seeds | 25.0-19.5 | corrected |

## 3. Quotations

All 48 claim texts were matched against the paper's text by script: 45 exact, D-01 as words only (math symbols), B-07 and E-05 not found (a line break inside "CDs-CA"; a table row). B-07 and E-05 were checked by eye and are verbatim.

## 4. Consistency

No differences between blocks and synthesis table before the changes below; claims.json was rebuilt from the registry and blocks afterwards. B-16 listed B-05 as a blocker although it fails on its own; removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 (Critical) | Table 1 comes from the fit software, and the drawing is only illustrative | yes: the drawn fits are the only ones shown, and the same reading reproduces the CDs-CA value | answered with evidence (vector paths) | — |
| B-16 (Critical) | "indicating" is hedged; FTIR, ORB and Raman add support | yes (C-05, C-07, D-01) | none | — |
| B-05 | the claim is about intensity, and Fig. 2d shows it | no | verdict raised to Supported; Major removed | Fig. 2d, Abstract, Sec. 4: the sentence claims intensity only; inference from it is judged in B-16 and G-01 |
| B-06 | the ranking does not depend on the factor | partly | severity lowered, Major to Minor | Abstract and Sec. 4 state "highest" with no factor |
| B-08 | only Fig. 2b is out of line; ranking and fits use Fig. 2d and 3 | no | severity lowered, Major to Minor | Sec. 3.1, Figs. 2d and 3 agree; nothing is drawn from Fig. 2b |
| B-12 | the comparison is with CDs-CA, discussed just before | no | verdict Contradicted to Partially Supported; Major to Minor | Sec. 3.1, Band 1 bullet (CDs-CA); Abstract and Sec. 4 do not use the fraction |
| C-04 | CDs-CA's fit does lack both components, as written | no | verdict Contradicted to Unsupported; Major to Minor | Fig. 5d; the Abstract and Sec. 4 do not rest on the sentence |
| B-15 | CDs-AA is narrower than CDs-CA | yes (equal to the control) | none | — |
| C-05 | the groups seen only in CDs-AA explain it | yes | none | — |
| C-07 | Sec. 3.2 explains why CDs-CA has a lower ratio yet emits less | no | answered with evidence | — |
| D-05 | the wording is hedged ("may help") | yes: its premise is contradicted | none | — |
| A-03 | means come from the analysis; circles are only highlights | yes | none | — |
| C-01 | Fig. 5 shows different bands | yes: not shown to be surface groups | none | — |
| E-02 | the .5 values could be a reporting choice | yes: no such choice is described | none | — |
| E-03 | criterion, radicle losses and need for longer studies are stated | yes: T11 sits on the threshold with no spread | none | — |
| E-04 | values above 100 are stated as the criterion for stimulation | yes: no test | none | — |
| G-01 | the conclusion already names reduced radicle growth | yes: optics rest on raw intensity | none | — |
| G-02 | "potential" is hedged | yes: no sensing test at all | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-006 cited for more than its abstract says | reworded | group_B, group_C, 05_methods, 06, citations | B-05, B-11, B-16, C-01 | no |
| 2 | C-001 cited for a lifetime statement it does not make | marked as textbook photophysics; new quotation | group_B, ref_1, citations | B-16 | no |
| 3 | quotations for C-002, C-003 not reconfirmed (stored XML files are error pages) | replaced with quotations seen in this phase | ref_13, ref_27, citations | F-01, E-08 | no |
| 4 | claim about intensity judged on efficiency | Supported | group_B, 06 | B-05 | yes |
| 5 | severity above the rubric's test | Minor | group_B, 06 | B-06, B-08 | no |
| 6 | comparator read only as the control | Partially Supported, Minor | group_B, 06 | B-12 | yes |
| 7 | claim read as "only CDs-AA has N-H", which it does not say | Unsupported, Minor | group_C, 06 | C-04 | yes |
| 8 | Raman values from a raster trace; CDs mismatch not noted; Fig. 6c legend swap | vector values | group_D, 06 | D-01 | no |
| 9 | "one or two seeds" had an unstated exception | stated | 06 | E-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the unsupported statements. No source is marked removed.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (E-08 mentions its title only), C-013 (F-03, its title only), C-014 (D-04, listed as not judged). No Contradicted verdict or Critical severity rests on them.
