# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Corrigendum to Zwettler et al. 2024 | metadata | could not open | none | stays unverified; no verdict or severity rests on it; authors added to the reference text |

Valid: C-001, C-003, C-004, C-005, C-006, C-007 (6 sources). Records were looked up with `verify_citations.py` (C-002 flagged only for the missing authors, now added). The quotations of C-001, C-005, C-006 and C-007 matched the fetched texts mechanically, C-004 by eye (line breaks), C-003 against the abstract served by OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, C-02, C-03: drawn fit FWHM | E-: 25.9, 15.7, 14.5; E+: 21.0, 17.8, 16.4 meV | E-: 25.8, 15.7, 14.4; E+: 21.0, 17.8, 16.4 | PDF vector curves, Lorentzian plus constant; axis 1.222 pt/meV from ticks | yes |
| C-01, C-02: unweighted marker refits | E-: 25.7, 12.2, 11.5; E+: 18.4, 14.3, 12.1 meV | same | markers from PDF vectors, Lorentzian plus constant | yes |
| C-01: dropping centre or a neighbour | several 30 and 70 K fits unconstrained | all 30 and 70 K E- fits unconstrained; 8.5 K gives 27-38 | refit with one point removed | yes |
| C-03: Fig. 4(f) | 23.1±2.0, 16.2±2.2, 13.7±1.2 meV | 23.1, 16.2 from vectors; 13.7 from the image | tick spacing 5.12 pt/meV | yes |
| A-06, B-01: noise floor | 0.75 | 0.75 | Var(I - Iacc) = B + B/2; denominator 2B | yes |
| B-01: significance | z about 3.0 | 2.98; bootstrap band allows about 4 | z² = (7.4 - 0.75)/0.75; P = 0.75(z±1)² gives 3-13 for z = 3, band read as 4-11 | yes, range widened to 3-4 |
| C-01: width noise simulation | 16-84% from about 2 to 24 meV for true widths 15-30 | about 0 to 22 meV, medians 2-11 meV | rerun of the stated model, 1500 trials | no: removed. The model collapses to one-point spikes, unlike the smooth measured cuts, so it says little about them |
| A-02: Fig. S1a edge fit | sigma 15-16 meV (13-18) | 16.0±0.7 pooled over 8 curves; 14.1-17.4 per curve; 18-24 error-weighted | vector markers, inset markers excluded, ±100 meV, 33 K | yes; wording narrowed |
| B-02: direction of elongation | across E1 = E2 | major axis 124° from the E1 axis, axis ratio 1.6 (diagonal 45°, anti-diagonal 135°) | second moments of bright pixels of Fig. 3a; Fig. 4a by eye | yes |
| A-03: kinetic energies | about 6.9 and 18.3 eV | same | 11.4 - 4.5; 22.8 - 4.5 | yes |
| C-02: E+ growth | 4.6 meV, 28% | same | 21.0 - 16.4; /16.4 | yes |
| D-04: Eq. (40) | FWHM 1.29 Γ | same | 2 sqrt(sqrt2 - 1) = 1.287 | yes |

Scripts were kept in the work folder, outside the repository.

## 3. Quotations

All 29 claim texts were matched against the paper's text with `build_claims.py --paper`: 27 exact. D-08 matched as words only and C-03 was not matched (hyphenation in "relative-energy"); both were checked by hand and are verbatim. The other quotations used by Critical and Major findings ("better than 15-meV", "points to", "beyond the scope of our work") were read in the paper's text.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was found before the corrections. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (Critical) | Fig. 4(f) separates 8.5 from 70 K by about four combined errors; all six 8.5 K points within ±45 meV lie higher | partly | answered with evidence, kept Unsupported, Critical: fit-parameter errors omit counting noise, the Fig. 3c band is large, the points share one normalization; no narrower temperature trend is established | — |
| D-02 (Critical) | p.5 calls the mechanism beyond the scope and offers scenarios; SI V gives an E- kernel | yes (D-02); the abstract still says "points to" | none | — |
| E-02 (Critical) | the conclusion only speaks of a "broader opportunity" (p.5) | yes: the abstract says "establish" | none | — |
| A-02 | [29] is cited and the setup has since changed | yes | answered with evidence; edge-fit statement narrowed | — |
| A-03 | the Fermi level was calibrated on both detectors (p.3) | yes: the two-electron zero also needs a work function | none | — |
| A-06 | Eq. (2) defines the statistic openly | yes: the definition does not make it a linear intensity | none | — |
| A-07 | Methods states the excess is positive | yes: stated, not shown | none | — |
| B-01, B-06, E-01 | the 8.5 K lower band (about 4) is far above the floor and the 200 K band | partly | added to B-01; z range now 3-4; verdicts and Major kept (counts, repeat and energy zero still absent) | — |
| B-03 | P(2) is normalized by total counts in each bin | yes (B-03) | none | — |
| B-05 | same plot, same statistic at 200 K | yes: exposure not reported | none | — |
| C-02 | the three E+ profiles nearly coincide | partly | kept Partially Supported, Major; established narrower statement restated as "no change resolved", to match the standard applied to C-01 | — |
| D-01 | static disorder is temperature independent too, so the p.4-5 argument covers it | no | added to D-01; Major kept (the trend and statistical alternatives remain) | — |
| D-03 (Major) | offered only as one of two scenarios; mechanism stated to be beyond scope | no | severity lowered to Minor | p.5, "While determining the microscopic mechanism responsible for this enhanced anti-diagonal broadening is beyond the scope of our work, we discuss two complementary scenarios." No conclusion rests on D-03 itself; the stronger abstract wording is judged under D-02 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Width noise simulation not reproduced in detail and unrepresentative of the data | removed | group_C, synthesis | C-01 | no |
| 2 | C-01 "strongest reading" said only the two points next to the centre are higher | all points within ±45 meV are higher; authors' reply added | group_C, synthesis | C-01 | no |
| 3 | Edge fit at 18 eV was presented as bearing on the 2e resolution | stated as no test of it; values updated | group_A, synthesis | A-02 | no |
| 4 | Work function for measured energies not distinguished | note added | group_A | A-03 | no |
| 5 | Significance given as a single value | range 3-4 | group_B, synthesis | B-01, B-06 | no |
| 6 | C-02 narrower statement rested on point estimates | restated | group_C, synthesis | C-02 | no |
| 7 | D-01 omitted the obvious reply on disorder | added | group_D, synthesis | D-01 | no |
| 8 | D-03 rated Major for a hedged scenario | Minor; issue I-8 moved to the minor list | group_D, synthesis | D-03 | severity only |
| 9 | C-002 reference lacked authors | added | citations.json | A-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002, the corrigendum to reference 29. It could change what A-02 reports about that paper; the A-02 verdict also rests on the absence of any measurement in the reviewed paper.
