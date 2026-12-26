# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 11 of 11 match. The DOIs were supplied by the reviewer and are not printed in the paper. Quotations from the nine sources held as text were found in them mechanically; the C-007 abstract quotation was not rechecked (no local copy; it supports a Minor finding only).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Stengel and Spaldin, Nature 443, 679 (2006) | metadata | could not open | none | stays unverified; no finding rests on it |
| C-009 | Bern and Ziese, EPJ Web Conf. 40, 15013 (2013) | abstract | could not open | none | stays unverified; A-05 remains Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-010, C-011 (9 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-04, I-1: squared mismatch | ratio 9.1 (7 to 12) | 6.6 (4 to 9) | rise (Fig. 4c: 0.45, 1.13) x (2 S_0 + rise), S_0 (Fig. 4a: 0.41, 1.10): 0.57, 3.8. The 15/8 rise read from Fig. 4a end points is 1.42, but Fig. 4a uses 3.2 Mx fields only and Fig. 4c also 2.25 Mx (supplement p. 10) | no |
| E-04, I-1: proportional fit | chi2 about 28, p below 1e-5 | about 13, p about 0.002 (ratio 6.6); about 5, p about 0.1 (ratio 4) | minimise sum (y - kx)^2 / (s_y^2 + k^2 s_x^2). The old value ignored the errors on S | no |
| E-04: fit against rise of S | about 1.1 | 0.8 (paper: 0.58) | same, three points | yes, to reading error |
| D-02, I-3: DFT Ru values | 4.23, 2.20, 0.28; 0.54, 0.92, 0.38 | same | text p. 4, supplement p. 9, Fig. 3a | yes |
| D-02: measured Ru planes 1-3 | 0.39, 0.66, 0.36 | 0.38, 0.66, 0.36 | Figs. S8b, S9b | yes |
| D-02: first Ti plane, cells | 1.9, 3.7 pm | 1.8, 3.6 pm | Fig. 3a, ±0.3 | yes |
| D-02: Ti sign | towards SrRuO3 | towards SrRuO3 | Fig. 2a arrows against Fig. S8b convention | yes |
| C-09 | 0.47-1.9 pm | 0.47-1.9 pm | 0.10 x 3.5^2/2 x (1-0.49^2) = 0.47; 0.17 x 5.0^2/2 x (1-0.34^2) = 1.88 | yes |
| C-05 | p about 0.02, 0.002 | 0.019, 0.0023 | chi2 16.7 and 22.2, 7 degrees of freedom (assumed) | yes |
| D-02 defence | 0.76 pm | 0.76 pm | -0.54 + 0.92 + 0.38 | yes |
| Methods, field counts | counts do not add up | not shown | the main 11/6 count is absent, so no sum can be tested | no |

## 3. Quotations

All 44 claim texts were matched against the paper's flow text: 42 exact, C-01 as words only and C-08 not found. Both were checked by hand and are verbatim (C-08 runs across the Fig. 3 caption).

## 4. Consistency

No difference between scrutiny blocks, synthesis table and `claims.json` after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-02 | The claim is about direction; size and spread are acknowledged | no | severity lowered (Major to Minor) | Fig. S11 caption ("smaller and spread over more planes"); supplement p. 9 ("Size of the calculated shift", "Profile fits": untilted term fitted at 0.05 and 0.43). Tilts do reverse plane 1, so the directional conclusion stands with a caveat |
| D-03 | "Support an interfacial structural origin" claims neither size nor mechanism | no | verdict lowered to none (Partially Supported to Supported) | Figs. 3a, S11a: both cells, without vacancies or fields, give inward Ru shifts at planes 2-3, and tilts add plane 1 |
| E-01 | Step regions excluded by a rule fixed in advance; disclosed on p. 10 | yes | none. The main text's thickness claims ignore the disclosed dependence | — |
| E-04 | The sentence concerns tilt recovery, which is linear in S if phi is proportional to S | partly | answered in the block; numbers corrected; confidence to Medium | — |
| E-05 | S is stated to be a lower bound (p. 6; supplement p. 9) | yes | none. The conclusions on p. 6 use the scaling without the limitation | — |
| F-01 | Hedged wording; the supplement says the calculations exclude broadened flexoelectricity | no | answered in the block | — |
| F-02 | Magnetism is retained and the null holds over all lines | yes | none: the cause (thickness) stays confounded with growth pressure | — |
| F-03 | The shift differs between samples | yes | none | — |
| F-04 | Fig. S16 predicts thickness control of the overlap | no | answered in the block: a prediction, not a demonstration | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | chi2 about 28 ignored errors on S and used Fig. 4a rises that differ from Fig. 4c | recomputed (about 5 to 13); I-1 and E-04 rewritten; both S-to-tilt limits credited to the supplement | group_E, 06 | E-04, E-05 | no; confidence of E-04 High to Medium |
| 2 | D-02 rated Major | lowered after defence pass; Ti sign made explicit | group_D, 06 | D-02 | severity Major to Minor |
| 3 | D-03 rated Partially Supported, Major | the claim as written is established | group_D, 06 | D-03 | yes, to Supported |
| 4 | I-3 combined D-02, D-03, F-01 | retitled for F-01 alone, with the DFT facts kept | 06 | F-01 | no |
| 5 | C-09: measured value described as above the range without its error bar | states that 1.9 pm is the lower error bound | group_C, 06 | C-09 | no |
| 6 | Field counts called inconsistent | they cannot be reconciled from what is given | 05, 06 | none | no |
| 7 | 11/6 sample "grown and cooled" at 50 mTorr | SrTiO3 growth and cooling only | 06 | F-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (ref. [14], background only); C-009 (ref. [34], the Curie temperature in A-05, held as Cannot Evaluate). The published text of ref. [9] was also not read (F-07).
