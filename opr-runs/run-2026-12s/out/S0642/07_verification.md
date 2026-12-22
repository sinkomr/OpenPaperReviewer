# Verification log

Done in a fresh context: yes
Web access: yes (opg.optica.org was refused by the network settings and was not worked around)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Zhang et al., Phys. Rev. B 94, 174509 (2016) | full_text | error | other | patched: the review said no resistivity was located; Table I gives 5 nm sheet resistances |

Valid: C-001 to C-013 (13 sources). C-011 was raised from metadata to full text (arXiv 1209.5774) and C-013 from metadata to abstract. Records were looked up by identifier: 13 matched at the first pass, and C-013, rate-limited then, was found on a repeat. C-012's abstract does not name the detector material; C-004 (full text) cites the same paper for MoSi.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 | rho 553-596 at 1.54 nm, about 1800 at 1 nm | 553, 596; 1852, 1778 | R x d from Table II | yes |
| C-13 | 273-478, factor 1.7 | about 259-547 for d >= 2.4 nm, factor 2.1 | 432 x 6.0 nm; 2281 x 2.4 nm | paper no; review text extended |
| F-03, I-2 | 42-79 and 66-104 pH/sq | 42.3, 79.4; 66.0, 104.5 | hbar R/(pi Delta), Delta 0.95-0.99 meV | yes |
| B-04, I-3 | 82-95, 111-137 nm (2 theta); 41-44, 56-61 nm (theta) | about 85-90, 104-128; 43-45, 56-59 | refit of the recorded maxima, fringe order free | yes, within the fit ambiguity |
| E-01 | agree within 11% | 0.93-1.11 | SiO2/Si3N4 per row | yes |
| E-02 | higher by 10-40% from 1.54 to 2.9 nm | 9-40% | Al2O3 over mean of Si | yes |
| E-06 | Al2O3 rho 408-714 | 408-714 | R x d | yes |
| C-05 | exponential would lie about 40 ohm/sq below mid-line | 41 | geometric against arithmetic mean of 249 and 616 | yes |
| C-07 (new) | 163-209 uOhm cm for 5 nm WSi | 163-209 | 326-417 ohm/sq x 5 nm | yes |

Fig. 1 and Fig. 4 readings behind C-01, C-13 and F-02 were checked against the images.

## 3. Quotations

The mechanical match found 48 of 51 claim texts exactly. A-06, B-05 and E-03 were checked by hand against the two-column layout (Sec. II B, III C, III E) and agree. Source quotations in `citations.json` were matched against the downloaded texts or re-fetched abstracts.

## 4. Consistency

No difference was found before correction between blocks and synthesis table. `claims.json` was built from the registry and blocks after correction.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Sec. III A reports no Bragg peaks for any film and states the x = 0.143 caveat | yes; abstract and Sec. IV drop the caveat | none | — |
| B-04 | XRR was fitted (Sec. II B); the axis may be the incidence angle, and then the 41 nm film agrees | partly | answered with evidence (edge position); severity kept, no XRR value is given and no thin film shown | — |
| C-01 | the range belongs to the 2-6.1 nm set of Sec. IV | yes: 2269-2281 at 2.4 nm lies in that set | none | — |
| C-02 | values refer to d >= 2.4 nm films (Sec. III E) | yes: Sec. III B says all films, and 547 is still reached | none | — |
| C-13 | the series is the d >= 2.4 nm set, where rho stays small beside R | no | severity lowered Major to Minor | Sec. III E, last sentence: with that set rho is 259-547 (factor 2.1, not 1.7); the roughly inverse dependence and the comparison with the change in R stand after correcting the numbers |
| D-02 | Sec. III C puts the 0.24 K step within uncertainty | yes, D-02, D-03; no uncertainty is given and the abstract says monotonically | none | — |
| F-02 | the 200 value is the low-x film | yes: that film is at x = 0.23, outside 0.27-0.32 | none | — |
| F-03 | a rough lower bound; order of magnitude unchanged | yes, F-04, I-2 | none: the headline numbers still need replacing | — |
| F-06 | the abstract claims only a basis, and states the composition-thickness coupling | yes | none: ranges wrong and no thin-film Tc or composition measurement | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-13 rated Major without weighing Sec. III E | severity Minor; block, synthesis (I-1, Sec. 4, appendix A) updated | group_C.md, 06_synthesis.md, claims.json | C-13 | no |
| 2 | C-07 block said no resistivity was located in the WSi paper | values from its Table I added; C-014 corrected | group_C.md, citations.json | C-07 | no |
| 3 | G-01 and G-02 rested partly on recollection | sources opened or a second source added; G-01 confidence Low to High | group_G.md, citations.json, 06_synthesis.md | G-01, G-02 | no |
| 4 | A-06 confidence High although "primary series" is undefined | Medium | group_A.md, 06_synthesis.md | A-06 | no |
| 5 | B-04 and I-3 did not weigh which axis reading is more plausible | edge-position note added | group_B.md, 06_synthesis.md | B-04 | no |
| 6 | verification line said partial | all | 06_synthesis.md, run.json | — | no |

Headline flags are unchanged. Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several sources were read only as abstracts (C-005, C-006, C-007, C-009, C-010, C-012, C-013). Statements from background knowledge (critical angle, van der Pauw geometry factors, bulk Mo Tc) are not sources and are marked as unchecked where used.
