# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-016 | Morée and Amadon (2018) | abstract | error | unsupported | D-08 wording narrowed: the abstract does not say the parameters are "sensitive"; verdict unchanged |
| C-008 | Murayama et al. (1989) | metadata | could not open (record only) | | stays unverified; C-01 judged on Fig. 3(b) |
| C-009 | Beille et al. (1991) | metadata | could not open (record only) | | as C-008 |
| C-015 | Schirber et al. (1989) | metadata | could not open (record only) | | as C-008 |
| C-017 | Coleman and Schofield (2005), ref. [37] | metadata | record only | | added to the table; D-11 |
| C-018 | Broun (2008), ref. [38] | metadata | record only | | added to the table; D-11 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-010, C-011, C-012 (10 sources). `verify_citations.py`: 16 of 16 DOIs match; where it could not match a title (markup in the record), first author and year agree. Rechecked by reading: C-001 (2.72 GPa; 22 to 18.5 K at about 14 GPa; change of slope between 7 and 13 GPa; decompression data for x = 0.17), C-002 (Hall sign change near 10 GPa; disappearance at about 17.6 GPa; 10 K at 15.3 GPa; 40 K against room-temperature diffraction), C-003, C-004, C-005 (13 GPa limit with 4 mm anvils; 153 K at 22 GPa), C-007 (maximum of F_SC near u = 8.5), and the abstracts of C-006, C-010, C-011, C-012, C-016.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07 | 17 GPa column about −85 to −95 µV; 18 GPa zero | −82 (6 K), −88 (5.6 K); 18 GPa −1 | pixel colours matched to the colour bar, 500 dpi render | yes |
| B-07 | about a third of full signal | 0.31 to 0.34 | 88/280, 95/280 | yes |
| B-02, B-04 | rise 2.6 K (midpoint), 2.5 K (Vx), 1.9 K (onset) | 2.6, 2.5, 1.9 | 21.7−19.1; 21.9−19.4; 24.7−22.8 (Figs. 1b, 3a re-rendered) | yes |
| B-01 | fall of 4.5 K | 4.5 | 23.6−19.1 | yes |
| B-06, C-02 | 23.6 to 7.8 K; NCCO 2.1 K | 15.8; 2.1 | 23.6−7.8; 23.2−21.1 | yes |
| D-04 | about a factor of two at 16 GPa; up to 8.6 K | 2.0; 8.6 | 7.8/3.9; Fig. 3(a) inset | yes |
| D-02 | factor near four | 3.7 to 5 | 1/0.27; 1/0.2 | yes |
| D-03 | 0.04 | 0.04 | 0.16/4 | yes |
| A-03 | 3.9 %, 7.1 % | 3.9 %, 7.1 % | (3.962−3.806)/3.962; (12.15−11.29)/12.15 | yes |

## 3. Quotations

All 35 claim texts were matched against `paper.txt` by `build_claims.py`: 25 exact, 7 as words only, 3 not found. The ten not matched exactly (A-01, A-04, A-06, A-07, B-05, C-02, D-03, D-06, E-01, E-02) were compared by hand: all are verbatim up to symbols, subscripts, line and page breaks and, for D-03, the marked ellipsis. The paper quotations used in the Major findings ("undetectable above 17 GPa", "must be of electronic origin", "recovers to ∼ 22 K") are in the text at the places given.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks and the synthesis table before this phase's changes. `claims.json` was built from the blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-08 | The paper says the diffraction is at room temperature | partly | none: the conclusion gives the qualifier, but the abstract omits it and pp. 1 and 3 conclude an electronic origin, so the stated-limitation cap does not apply | |
| B-02 | The abstract and conclusion give no size; p. 2 itself gives about 22 K at 11 GPa | no | severity lowered Major to Minor | Abstract and conclusion (p. 4) state the dome without a size, and Figs. 1(a,b), 3(a) still show a 2.6 K rise, so every conclusion stands once the number is corrected |
| B-04 | A smooth rise over several pressures, ten times the reading error | yes | none: tier 3, one specimen, no repeat; the paper has no passage that answers this | |
| B-05 | The whole 11 GPa curve and the Vx peak move up, which broadening would not do; the 14 GPa comparison is a change of pressure, not degradation alone | partly | severity lowered Major to Minor; block text corrected; verdict kept (run-specific causes) | Fig. 1(a,b) and p. 2 to 3: 11 GPa lies above 8 GPa at every signal level, so the conclusion that the change is not mere broadening survives; reproducibility is carried by B-04 |
| B-06 | Tc is defined as the midpoint, which falls 15.8 K by 16 GPa; the signal is gone by 18 GPa | no | verdict lowered Partially Supported to Supported; severity none | Fig. 3 caption (p. 5) defines Tc; Fig. 3(a) and Fig. 1(b,c) (p. 3) show the fall and disappearance. The slower onset and broad transitions are kept as caveats |
| B-07 | By the midpoint criterion there is no Tc above 5 K at 17 GPa | no | none: a diamagnetic signal of about a third of full size, growing on cooling, is not complete disappearance | |
| B-11 | The resistivity is in the supplement, which the reviewer did not have | no | severity lowered Major to Minor | p. 2 cites Figs. S9, S10; the headline trends are shown in Figs. 1 and 3 (pp. 3, 5) and stand without them |
| C-02 | Midpoints differ by 15.8 against 2.1 K to 16 GPa, and by several times already at 6 GPa | no | verdict lowered Partially Supported to Supported; severity none | Figs. 1(b,e) and 3(a,b); p. 2 states "even at 16 GPa" for NCCO. The contrast as observed stands; unmatched specimens bear on its explanation (D-05, D-08) and are kept as a caveat |
| D-03 | The paper calls it a first approximation | yes | none: the later numerical conclusions (u below about 8, extra screening) do not carry that caveat | |
| D-04 | p. 4 states the deviation of up to about 8 K and assigns it to the dome | no | severity lowered Major to Minor; verdict kept (no window or uncertainty test) | p. 4, "deviates from the curve of Eq. (1) by up to ∼ 8 K", and Fig. 3(a) inset: the claim concerns the end point, which the curve meets; dependence on Eq. (1) is charged under D-03 |
| D-05 | The sentence is conditional and offered as one scenario | yes | none; Blocked by D-03 added | |
| D-06 | "Suggests" and "natural candidate"; the paper calls the 4f account qualitative | yes | none; Blocked by D-03 added | |
| D-08 | Hedged with "may" | yes | none | |
| D-09 | No symmetry change is seen to 30 GPa | yes | none | |
| D-10 | "Unlikely" is hedged and band positions may be shown in the supplement | yes | none; the sentence on non-magnetic GGA corrected | |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06 narrowed a claim that holds under the paper's Tc definition | Supported | group_B.md, 06_synthesis.md | B-06 | yes |
| 2 | C-02 narrowed an observation on caveats | Supported | group_C.md, 06_synthesis.md | C-02 | yes |
| 3 | B-02, B-05, B-11, D-04 rated Major on the rubric's tests | Minor | group_B.md, group_D.md, 06_synthesis.md | B-02, B-05, B-11, D-04 | severity only |
| 4 | B-05 said the onset argument conflicts with the 14 GPa trace as a reason against the claim | Restated as a limit of onset as a guide | group_B.md, 06_synthesis.md | B-05 | no |
| 5 | D-05, D-06 rest on D-03 without saying so | Blocked by: D-03 | group_D.md | D-05, D-06 | no |
| 6 | Review asserted the GGA calculation was non-magnetic; the paper does not say | Reworded | group_D.md, 06_synthesis.md | D-10 | no |
| 7 | C-016 described as saying more than its abstract does | Reworded | group_D.md | D-08 | no |
| 8 | Issues I-3 and I-4 no longer held Major claims | Removed; caveats moved to Section 4; issues renumbered; summary, Sections 2, 6, 8, 9 and appendices updated | 06_synthesis.md | | no |
| 9 | Fig. 1(b) crop cut the temperature axis label | Re-cropped, caption adjusted | figures/fig1b_pcco_vy.png, 06_synthesis.md | | no |
| 10 | Refs. [37], [38] described without table entries | Added C-017, C-018 | citations.json, 06_synthesis.md | D-11 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008, C-009, C-015 (that the NCCO result agrees with earlier transport studies, C-01); C-017, C-018 (the description of refs. [37], [38] in D-11). No Critical or Major finding and no Contradicted verdict rests on them.
