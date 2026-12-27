# Verification log

Done in a fresh context: yes (a separate agent with the phase files but not the reasoning that produced them)
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 20 records match, 1 not found. Quotations were matched against the downloaded texts, and abstract-only quotations against abstracts re-fetched from OpenAlex; all were found (C-007 by hand, its text being in two columns). The statements attached to C-001, C-002, C-006 and C-007 were also read against the source text.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Paper ref. 18 as printed (Phys. Rev. B 92, 054520) | none | could not open | — | stays unverified; cited only to report that it was not found |

Valid: C-001 to C-008, C-010 to C-019, C-022, C-023 (20 sources). One statement attached to a valid source was made more precise (C-001, correction 6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, neutron cell at 5.5 and 7.7 GPa | 468.3, 447.8 Å3 | 468.34, 447.83 Å3 | a·b·c from Table S2 | yes |
| C-01, excess over x-ray cell | 17.3 Å3, 3.8 %, 4.8 × uncertainty | 17.35 Å3, 3.8 %, 4.7 × 3.67 Å3 | 468.34 − 450.99; errors in quadrature | 4.8 corrected to 4.7 |
| C-01, equivalent x-ray pressure | 3.9 and 6.2 GPa | 3.93 and 6.22 GPa | linear interpolation of Table S1 | yes |
| D-02 to D-05, S/S0 relative to ambient | 0.58, 0.32, 0.47, 0.26 to 0.15 | the same within reading error | Fig. 3b at 300 dpi; ambient point 0.93, 1.8 GPa 1.00 | yes |
| D-04, spin bound at S0 = 2 | 1.2 ± 0.24 µB from 0.30 | 1.28 ± 0.24 µB from 0.32 | 2 × 2 × 0.32 | no: used the unnormalized value; corrected |
| E-03, drop at 7.5 GPa | about 3 % | 3.5 % | (2.28 − 2.20)/2.28, Fig. 4b | yes |
| E-04, drop at 8.2 GPa | 55-60 % | 58 % | (1.59 − 0.67)/1.59, Fig. 4b | yes |
| E-05, start of 5.5 GPa curve | 87 ± 3 K | about 87 K | Fig. 4a | yes |
| E-09, exponent at 12 GPa | about 1.5 | 1.48 (5-40 K), 1.44 (5-25 K), 1.63 (15-40 K) | free-exponent fit to digitized Fig. S3b | yes |
| E-08, curvature at 9.8 GPa | close to T² from 5 to 40 K | n = 2.1 (5-25 K), 2.5 (5-40 K) | free-exponent fit to digitized Fig. S3a | only at the low end; corrected |

## 3. Quotations

All 44 claim texts were matched mechanically against the paper's plain text: 44 exact, none missing.

## 4. Consistency

`build_claims.py` reported no problem before or after the changes. `claims.json` was rebuilt from the registry and the blocks. The synthesis table was updated for the four severity changes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 (Critical) | Mössbauer keeps order to 9.1 GPa and this paper sees a large downturn at 8.2 GPa | partly | answered in the block; rating kept | — |
| A-06 (Major) | the sentence is about diffraction, and no conclusion or priority claim rests on it | no | severity lowered to Minor | Results, Persistence of long-range magnetic order (the following sentences concern magnetic Bragg peaks); Abstract and Discussion claim no priority, so all conclusions stand once the work is cited |
| C-01 (Major) | the Pb gauge is in situ and the end points agree | yes, in the block and Topic 5 | none | — |
| D-04 (Major) | Results give 30 % at 8 GPa and a 20 % plateau only above 10 GPa | yes; the Abstract's "nearly 80 %" still has to be narrowed | rating kept; spin-bound argument corrected | — |
| E-03 (Major) | anvil cells with a solid medium often give no zero resistance | yes, in part | none: this downturn carries the overlap below 7.7 GPa | — |
| E-04 (Major) | "approximately 22 K", a 58 % fall, and known sensitivity to non-hydrostatic stress | partly | severity lowered to Minor | Fig. 4b and Methods, Electrical resistivity: a downturn consistent with superconductivity at 8.2 GPa stands; the onset criterion is a caveat |
| E-05 (Major) | the 5.5 GPa sample is far from metallic and the overlap does not use this bound | no | severity lowered to Minor | Fig. 4a and Results p. 5: the overlap rests on the 7.5 and 8.2 GPa curves; the window is judged under E-07 |
| E-07 (Major) | the midpoint construction is stated openly | yes | none | — |
| F-02 (Major) | the Discussion calls it an interpretation, not a measurement | yes; Abstract and closing paragraph state it more firmly | none | — |
| F-03 (Major) | the sentence opens "Our results support a scenario" and is qualified later | partly | severity lowered to Minor | Discussion, first sentence and fourth paragraph: only the words "revealed by our measurements" overreach; substance is under F-02 |
| F-06 (Major) | the sentence says the framework "can" reconcile the two | yes | none: no volume fraction, and phase separation was seen by others | — |
| F-09 (Major) | a concluding outlook | yes | none | — |
| A-06 (Contradicted) | see above | — | verdict kept: the sentence is unqualified and Mössbauer data reach 9.9 GPa | — |
| D-06, E-09, F-07 (Contradicted) | S0 may be a fitted value; low-temperature effects; the value is a slip | yes | verdicts kept after checking the figure or source | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-04 spin bound used 0.30 while the review's normalized value is 0.32, overstating the tension | recomputed; S0 = 2 gives agreement | group_D, 05_methods, 06_synthesis | D-04, F-02 | no |
| 2 | A-06 rated Major | Minor; main-problem I-6 moved to the minor list | group_A, 06_synthesis, ref_U1 | A-06 | no (severity) |
| 3 | E-04 rated Major | Minor | group_E, 06_synthesis, citations.json | E-04 | no (severity) |
| 4 | E-05 rated Major | Minor | group_E, 06_synthesis | E-05 | no (severity) |
| 5 | F-03 rated Major | Minor | group_F, 06_synthesis | F-03 | no (severity) |
| 6 | Phase separation at 9.9 GPa given without saying it was one of two runs | stated | group_F, 06_synthesis | F-01, F-06 | no |
| 7 | E-08 said T² holds from 5 to 40 K | holds at the low end; upward curvature above | group_E | E-08 | no |
| 8 | C-01 uncertainty multiple 4.8 | 4.7 | group_C | C-01 | no |

`claims.json` was rebuilt after the corrections. Final sweep: after corrections, a search of the phase files found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (paper ref. 18): only the statement in A-03 and the reference check that it could not be found. No Critical or Major finding and no Contradicted verdict rests on it.
