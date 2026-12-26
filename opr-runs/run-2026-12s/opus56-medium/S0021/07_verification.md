# Verification log

Done in a fresh context: yes
Web access: yes, limited (some publisher sites are blocked by the network policy; Crossref answered 429 for C-006)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Tan et al., J. Mater. Chem. A 2, 17302 (2014) | abstract | error | unsupported | patched: the abstract says doped SnS, not polycrystals |
| C-011 | Li and Yang, Physica E 145, 115521 (2023) | metadata | could not open | — | kept as unverified; no verdict rests on it |
| C-013 | Jiang et al., Rev. Sci. Instrum. 87, 075101 (2016) | abstract | error | unsupported | patched: it concerns well-conducting films on poor conductors, and does not say TDTR is generally more sensitive to the metal |

Valid: C-001 to C-008, C-010, C-012 (10 sources). Records matched in Crossref or arXiv for all but C-006, whose lookup failed there and which was confirmed in OpenAlex and in the manuscript. C-002 to C-006 were checked in the fetched full texts, by searching for the passages the review uses; the others in the OpenAlex abstracts. Volume and article number were added to C-006 and C-008.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, I-7 | 106, 156, 546, 782 nm | 108, 159, 539, 790 nm | read again on Fig. 1 at native size, arrow/bar in px: 65/60, 97/61, 167/31, 166/21 | yes, within reading error |
| A-05, I-5 | about 2000 times | 1830 | 330 / 0.18 S/cm | yes |
| B-03 | some 4000 times | 3830 | 690 / 0.18 | yes |
| B-11, I-5 | 322, 498, 610, 596, 356 cm²/(V s) | 324, 501, 614, 600, 358 | formula of C-005 with k/e = 86.17 instead of its 86.3 µV/K | yes |
| B-11, I-3 | 3.5 times fewer carriers | 3.46 | exp(107/86.2) | yes, but see section 6, row 1 |
| D-04, I-8 | loss "well under 10%" | 7.5% for one path of 5 nm; 13-17% for a spread | 1/(1 + 4L/3d) averaged over a log-normal, median 5 nm, 90% below 30 or 60 nm | no, corrected |
| D-04 | L of about 35 nm | 35.2 nm | 0.75 x 82 x (1/0.636 - 1) | yes |
| E-01, I-4 | 16% | 15.8% | sqrt(10² + 10² + 7²) | yes |
| E-01, I-1 | 82 nm ZT 2-16% above | 1.02 to 1.16 | Fig. 8, crystal interpolated | yes |
| E-02, I-4 | 0.4-0.6 | 0.41-0.61 | 1.015 x (0.4 to 0.6) | yes |
| E-03, I-1 | 1.52 = 1.46 x 1.04 | 1.522 = 1.464 x 1.04 | Figs. 5, 7, 8 at 550 K | yes |
| F-01, I-1 | 82 nm power factor 14-26% below | 0.736 to 0.863 | Fig. 5 | yes |
| F-02, I-2 | 0.28 meV; 4.3, 9.6, 14 nm | 0.280 meV; 4.3, 9.6, 13.6 nm | h²/(8md²); h/sqrt(2πmkT) | yes |
| F-02 | "some ten times too thick" | 6 to 19 times | 82/13.6 to 82/4.3 | too precise, corrected |
| F-04 | 0-19% from conductivity | -7% to +19% | crystal/film conductivity, 616 and 813 nm | no, corrected |
| F-03, F-05 | exponents -1.1 to -1.5; 109 against 37-88 µV/K | same | Figs. 3 and 4 | yes |
| Random: A-07, B-08, C-02, D-07, E-06 | 211 nm; 23 kT; 29.8; 0.16; 1.07-1.26 | 211; 23.2; 29.8; 0.165; 1.07-1.26 | as given in the blocks | yes |

Figs. 1 and 3 to 8 were looked at again. The readings in the extraction that Major and Critical findings use agree with them.

## 3. Quotations

All 47 claim texts and every quotation from the paper of 12 characters or more were matched against the paper's text, page by page; all were found. Four locations were wrong by one page and are corrected (A-03, A-05, B-12, B-13).

## 4. Consistency

No differences between blocks, synthesis table and claims.json before the corrections, and none after the rebuild.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 | All four films beat bulk, and an intermediate thickness can be best (199 nm at 350-450 K). | in part | answered with evidence: 7% lead is within uncertainty, thick films are bulk-like by the paper's account, no matched control | — |
| F-02 | Localized states at grain boundaries confine carriers (p. 6); more carriers in thin films hide the effect (p. 8). | first yes, second no | answered with evidence | — |
| F-03 | Low barriers can filter while phonons set the temperature trend. | no | answered: argument narrowed to strong filtering; nothing measured shows any | — |
| A-01 | Arrows and labels agree with each other; only the bar is misdrawn. | yes | none; the paper does not say so | — |
| A-05 | Conductivity is equal in all films, so no shunt. | yes | none | — |
| A-07, D-04 | Eq. (3) carries input errors; thick films match bulk; values fall as 1/T. | no | answered in A-07: plausible, not shown | — |
| B-03 | A strong doped crystal is a harder test. | no | answered: true for ZT, but it undoes the reading of the Seebeck gain | — |
| B-11 | Polycrystalline films usually have lower mobility. | yes | none | — |
| C-03 | The power factor did rise above the crystal's. | no; the block wrongly called it the usual trade-off | reasoning redone, confidence lowered; still Unsupported, since the cause is not shown | — |
| D-03 | Reference [56] says so. | yes | none; [56] could not be read | — |
| E-01, E-03 | The comparison curve is named in each figure. | yes | none; the text says "bulk materials" | — |
| E-02 | The arithmetic is right and conductivity has error bars. | yes | none | — |
| E-04 | The spread at 500 K is larger than the uncertainty. | yes | none | — |
| F-04 | Conductivity is lower in all films at most temperatures. | yes | none beyond the corrected range | — |
| F-05 | The same explanation is given for bulk (p. 8). | yes | none | — |

Every Critical and Major finding was rated again on the rubric's tests. No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Doping alone was said to explain the whole gain, and the films to follow the usual trade-off. Fewer carriers would lower the power factor, and the review's own weighted mobility is higher in the films. | Doping explains the Seebeck coefficient only; other differences are named for the power factor | groups B, C, E, F; synthesis | B-11, C-03, E-03, F-01, F-03 | no; C-03 confidence High to Medium |
| 2 | Loss at 82 nm "well under 10%" | roughly 10-20% | group D; synthesis | D-04 | no |
| 3 | C-013 used outside its regime | regime stated | group A; methods; synthesis; citations | A-07 | no |
| 4 | C-009 said to concern polycrystals | "doped SnS" | groups E, G; citations | E-03, G-01 | no |
| 5 | "some ten times too thick" | about 6 to 19 times | group F; synthesis | F-02 | no |
| 6 | "0-19%" | -7% to +19% | group F | F-04 | no |
| 7 | High confidence for E-01, which uses an abstract and assumed errors | Medium | group E; synthesis | E-01 | no |
| 8 | 199 nm film's lead at 350-450 K not mentioned; one film per thickness stated as fact | both corrected | groups E, F; synthesis | F-01, E-04 | no |
| 9 | Reply on the doped comparator missing | added | group B | B-03 | no |
| 10 | Four page numbers | corrected | registry; group A; extraction | A-03, A-05, B-12, B-13 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-009 or C-013 for the statements marked as errors.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (reference [56] of the paper). The review says only that it could not be read; D-03 and D-04 rest on C-002.
