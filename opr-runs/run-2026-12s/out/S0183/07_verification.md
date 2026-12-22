# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper and the fetched sources, not the writer's reasoning)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | beta-Ta, Appl. Phys. Lett. 106 (2015), doi:10.1063/1.4907862 | abstract | error | misattributed | first author Kovaleva (not Chvostova) and article 051907 (not 051905); patched; the quotation holds |
| C-016 | Schauer and Roschy 1972 (ref. 37) | none | could not open | — | stays unverified; no finding rests on it |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-011, C-012, C-013, C-017 (12 sources). C-001, C-002, C-003 and C-005 were checked in full text, the others against abstracts (Crossref, OpenAlex). One word of the C-009 quotation was corrected ("provide" to "provided"). The numbers C-010, C-014, C-015 and C-018 are unused. The record lookup matched all entries after the C-004 fix; C-007 returned HTTP 429 on the repeat run and had matched on the first. The lookup was run with a generic User-Agent.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-15 | 45% of estimate, 31% of k_m | 44%, 31% | (13.0-9.0)/9.0; /13.0 | yes |
| D-15 | L_app 46% above L0 | 46% | 3.56/2.44 | yes |
| D-02 | 35% of k_m, 54% of k_WF | 35%, 54% | 2.8/8.0; 2.8/5.2 | yes |
| D-04, D-10 | bulk L at 300 K: Al 2.16, Ti 3.43, Ta 2.60 (1e-8) | same | 237x2.73e-8/300; 21.9x47.0e-8/300; 57.7x13.49e-8/300 | yes |
| D-10, D-13 | bulk Ti at 150 K 3.53 | 3.53 | 27.0x19.6e-8/150 | yes; the film (2.82) is below it, which D-13 had missed |
| C-01, C-02, C-04 | slope ratios 1.39, 1.94, 1.85 | 1.4, 1.93, 1.82 | end points, e.g. (7.18-3.96)/145/0.0115 | yes |
| C-01 (added) | model above data near 150 K: 30%, 38%, 13% | same | 3.1/2.4; 5.45/3.96; 11.5/10.2 | yes |
| C-07 | +0.40 µΩ cm/K, 2900 ppm/K | 0.38 from end points | (139-81.7)/150; 0.40/139 | yes (fit) |
| C-08 | Eq. (8) slope ratio 1.00, 1.03, 1.06 | same | numerical derivative at α = 0.1, 1, 10 | yes |
| D-05 | 22% below; 8% above | 20-22%; 9% | 74 against L0T/3.96e-8 = 92; against 68 | wording adjusted |

The Ti, Ta and Al values were compared with the 300 dpi images of Figs. 4-6.

## 3. Quotations

All 44 claim texts were matched against the paper's text: 40 exactly. B-08, B-09, D-03 and D-10 did not match because of line-end hyphenation or a page break; each was compared by hand and is verbatim.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for the claims changed below. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-15 | "At 300 K" governs only Ta; Ti is within 20% from about 100 to 215 K | partly | answered with evidence (Sec. III.E and conclusions compare at 300 K; the paper's own 3.5e-8 is 43% above L0); Critical kept | — |
| D-04 | Ta does show the limitation whatever Ti does | partly | block reframed; Major kept, because the contrast with "smaller deviations" fails for Ti | — |
| D-13 | the wording is "can modify" and "possible"; films differ from bulk | partly | error corrected (Ti film is below bulk at 150 K); Major kept, the named causes are not isolated | — |
| D-14 | L_app does vary across the films | yes | none | — |
| C-01, C-02 | offset roughly constant by eye | yes | answered with evidence (model errors at 150 K) | — |
| C-04 | "markedly different" is relative to bulk, as the next sentence says | no | verdict lowered to Partially Supported; severity Minor | Sec. III.C, p.17, "distinctly non-parallel to the bulk reference"; Fig. 4(c) slope 1.85 times bulk. The false likeness among the other films is kept under C-01 and C-02 |
| C-07 | the claim concerns magnitude, and disorder is offered for the slope | yes (strong disorder would be expected to flatten ρ(T)) | none; Major kept, a judgement experts might weigh differently | — |
| D-05 | non-parallel curves add error at low T | yes | none | — |
| D-07, D-08 | the text also allows non-electronic carriers | yes | none | — |
| A-06 | thickness was fixed independently | no | severity lowered to Minor; block revised | Sec. III.A, p.11, C_sub, h_m and r0 fixed at independently measured values: the check stands on that statement, and no number depends on it |
| D-10 | a hedged "can"; Ti differs intrinsically from Al; WF underestimates k | partly | severity lowered to Minor | Sec. III.D, p.19, "Unlike Al, Ti is a transition metal..." and "can raise": the conclusion that L0 underestimates this film's k stands; the disorder attribution is carried by D-13 |
| E-01 | hedged guidance, borne out by the three Al films, also with measured ρ | partly | verdict changed from Partially Supported to Supported; severity none | Sec. IV, p.21 ("relatively", "first approximation", "on the order of"); Fig. 4(a), 4(d). One metal and film-specific ρ are caveats that leave the sentence standing |

Severity of D-15: the rubric's test is whether a narrower form of the headline statement stands. No narrower form of "5-20% for Ti" at 300 K does, so it stays Critical. It rests on the review splitting one abstract sentence into Al, Ti and Ta parts; the paper's wider message about resistive films survives.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-004 author and article number | patched | citations.json, sources_brought_in.md, 06 | C-07 | no |
| 2 | "Ti shows no film effect" although the film lies 20% below bulk at 150 K | restated | group_D.md, 06 | D-13, D-04 | no |
| 3 | C-04 read without its comparator | Contradicted/Major to Partially Supported/Minor | group_C.md, 06 | C-04 | yes |
| 4 | A-06 overlooked the statement that h is fixed | Major to Minor | group_A.md, 06 | A-06 | no |
| 5 | D-10 over-rated | Major to Minor | group_D.md, 06 | D-10 | no |
| 6 | E-01 caveats treated as a narrowing | Partially Supported/Major to Supported | group_E.md, 06 | E-01 | yes |
| 7 | D-04 reasoning said more than the claim asserts | reframed | group_D.md, 06 | D-04 | no |
| 8 | A-05 cited the tutorial for intervals in terms of sensitivity analysis | sentence reworded to input-uncertainty propagation | group_A.md | A-05 | no |
| 9 | C-009 quotation not verbatim | patched | ref_45.md | B-09 | no |
| 10 | Relative model errors at 150 K not reported | added | group_C.md, 06 | C-01 | no |
| 11 | Main issues renumbered (old I-7 and I-9 moved to minor points) | renumbered | 06 | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error other than this log and the note in citations.json.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-016 (ref. 37), cited in A-08 only as not read; no finding rests on it. Supplementary material was not obtained.
