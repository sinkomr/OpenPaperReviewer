# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources).

All 11 records matched the registry lookup (`verify_citations.py`); for C-005 the script could not compare the title because the registry record carries markup, and it was compared by hand. Each source was checked against the downloaded arXiv text of the version named in `citations.json`. Ten quotations matched mechanically; the C-002 quotation did not match mechanically because of a symbol and was confirmed by eye.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, Fig. 3B | condensate fraction 0.61 shallow, 0.50 at 2.5 Er | 0.61, 0.50 | read from a 400 dpi crop | yes |
| C-02, Fig. S8A (added here) | superfluid fraction at 2.5 Er about 0.5 or less | 0.505 at n = 7.2, lower for other n | read from a 300 dpi crop | yes |
| C-03, Fig. 3B | 0.10 at 3.6, 0.055 at 3.7, 0.015-0.035 from 3.8 | same | 400 dpi crop | yes |
| C-05 | N would have to fall about 6.6 times; a 25% loss changes size by 7% | 6.6; 6.9% | (10.5/6.55)^4 = 6.61; 1 - 0.75^(1/4) = 0.069 | yes (the scaling itself is a stated hypothesis) |
| D-05, Fig. 4B | outer ring 0.165 vs 0.173 at 1.5 Er; narrows from 1.2 Er | same | 400 dpi crop | yes |
| D-06, D-08, Fig. 4B | plateaus from 2.6-2.8 (outer) and 3.1-3.3 Er (inner); 0.113 vs 0.101 at 4 Er | same | 400 dpi crop | yes |
| I-1, D-12, Fig. 3B | size 6.4-6.8 lambda from 2.5 to 4 Er; simulation to about 10.5 | same | 400 dpi crop | yes |
| D-10, Figs. 4B, S8B | n = 7.2 about 0.118, 0.112, 0.104 at 3.25, 3.5, 4.0 Er | 0.118, 0.112, 0.104 | 300 dpi crop | yes; the outer ring is above this curve at 4 Er, the block says "near" and the summary was narrowed to the inner and middle rings |
| D-01 | uniform-octagon RMS radius 0.182 lambda | 0.1818 | R = 0.25/cos(22.5 deg); <r^2> = R^2 (1 + 2 cos^2(22.5 deg))/6 | yes |
| A-02 | M = 54.7 | 54.7 | 2 pi x 967 Hz x 9 ms = 54.68 | yes |
| A-05 | 0.005 lambda | 0.0053 | 0.033/(2 pi) | yes |
| Methods Topic 1 | focusing time 261.5 us, quarter period 258.5 us | same | (pi - arctan 54.68)/6076 s^-1; (pi/2)/6076 | yes |
| Methods Topic 6 | rows of M_AB have norm sqrt(2) | same | (2 + 1 + 1)/2 = 2 | yes |

## 3. Quotations

All 37 claim texts were matched against the paper's text: 31 exactly. B-01, B-02, C-02, D-07, D-08 and E-03 were not found mechanically (symbols and line-break hyphens) and were checked by eye; all six are verbatim. Source quotations in `citations.json` are within 40 words and were found in the source texts (section 1).

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` before the corrections below. `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The earlier study established this transition in the same system, and size, widths and condensate fraction change together | yes, C-01 and I-1 | none | — |
| C-05 | The sentence concerns growth, where loss only strengthens it; loss is placed at the deepest lattices; loss alone would need to be very large to explain the plateau | partly | reply added to the block; severity kept, because reading the plateau as blocked transport needs N per depth | — |
| C-09 | Loading above 30 ms made no difference in the earlier experiment; the plateau coincides with the fall in condensate fraction | yes, C-09 and I-1 | none | — |
| D-05 | The order does not rest on early narrowing: the outer ring freezes out at 2.5 Er, where the size saturates, and leaves the simulation first | yes, D-06, but D-05 was still rated Major | severity lowered to Minor | p. 5, "For the outermost ring, this freezing-out happens around 2.5 Er" and the two following sentences; the ring order survives on the plateaus, whose own limits are rated under D-06 and C-09 |
| D-06 | Theory predicts edge-first; plateau order and size saturation agree | partly | narrower statement made explicit; severity kept, because the plateaus are not shown to be localization and the outer-ring floor is untested | — |
| D-11 | The cited earlier work showed non-adiabaticity, and the widths leave the ground state | yes, D-11 | none | — |
| D-12 | All three rings saturate, at different depths, away from the ground state | yes, D-12 and I-1 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 was judged Contradicted although the fraction does fall to about 0.02 by 4 Er, so the claim holds in a weaker form | Partially Supported, with the narrower statement written out | 03_scrutiny/group_C.md, 06_synthesis.md, claims.json | C-03 | yes: Contradicted to Partially Supported |
| 2 | D-05 rated Major although the paper's plateau passage gives the same ring order | severity Minor; main problem I-2 rewritten around D-06; D-05 listed with the minor points | 03_scrutiny/group_D.md, 06_synthesis.md, claims.json | D-05, D-06 | severity: Major to Minor |
| 3 | C-02 did not use the paper's simulated superfluid fraction, which answers the reply that condensate fraction is not superfluid fraction | added Fig. S8A reading | 03_scrutiny/group_C.md, 06_synthesis.md, claims.json | C-02 | no |
| 4 | D-10 summary said the densest curve lies at or above "the data"; the outer ring is above it at 4 Er | summary limited to inner and middle rings | 03_scrutiny/group_D.md, claims.json | D-10 | no |
| 5 | Summary wording "disagree with Fig. 3B" no longer fit both statements | "go beyond Fig. 3B" | 06_synthesis.md | C-02, C-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions were not opened where an arXiv version was read, as the citations table notes. The record check of the paper's full reference list reported in Phase 1 was not repeated.
