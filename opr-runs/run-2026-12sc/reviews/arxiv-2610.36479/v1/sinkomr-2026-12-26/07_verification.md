# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result "error". `verify_citations.py`: 13 of 13 records match, after the identifiers of C-002, C-005 and C-008 were changed from arXiv ids to the DOIs of the published versions (the arXiv years differ from the publication years). URLs still point to the versions read.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Perkins and Padgett 1977 | metadata | could not open | — | kept as unverified; no Contradicted or Critical rests on it |

Valid: C-001 to C-012 (12 sources). C-001, C-002, C-005 passages re-read in the copies held from Phase 4; C-003, C-004, C-011, C-012, C-009, C-010 abstracts re-read through OpenAlex; C-006, C-007, C-008 quotations checked in the held copies.

## 2. Numbers

Figure values were re-read from the embedded images of Figs. 5 and 6.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-12, I-1: Fig. 5(e) end values | 367, 379, 350 kOe | 367, 380, 351 | pixel positions, 2.25 px per kOe | yes |
| C-12: gain of 2.6 over 0 at.% | 13% table, 3% figure | 12.7%, 3.3% | 302.5/268.4; 379/367 | yes |
| C-11: figure against table | 37% above | 36.7% | 367/268.4 | yes |
| C-12: 80% fields in Fig. 5(c) | 70, 57.5, 44, 31, 16 kOe | 70.0, 57.5, 44.3, 30.8, 16.3 | colour trace at 26 µΩ·cm | yes |
| C-12: points against extrapolation | about a quarter | about a fifth | 71/367, 69/379, 75/350 | no; corrected |
| C-12: figure ends above binary literature | all three | 36.7 and 37.9 T exceed 35.7 T; 35.0 T does not | unit conversion | in part; corrected |
| C-02: 2.6 at.% zero resistance | 16.85 K | between 16.84 and 17.55 K | no plotted point in between | no; corrected |
| C-02: half-values | 17.35, 17.23 K | 17.34 K | 16.84 + 0.71 × 14/19.6 | yes |
| C-06: Sn content of the two steps | 24.0, 24.5 at.% | 24.01, 24.53 | 18 + 7(Tc − 6)/12 | yes |
| A-08: (111) of the Pbc21 cell | 30.1° | 30.14° | d = 2.963 Å, λ = 1.541 Å | yes |
| A-07: lattice parameter | 5.296 Å | 5.296 Å | 4π/2.373 | yes |
| D-01, D-03 ratios | 0.29, 0.155, 2.9, 2.7 | same | 20.7/71.6; 12.8/82.8; 12.8/4.4; 20.7/7.7 | yes |
| D-06: SIMS times | about 55 and 28 s | about 55 and 29 s | read from Fig. 6(g), (h) | yes |

## 3. Quotations

All 47 claim texts were matched with `build_claims.py --paper`: 25 exact, 18 as words only, 4 not found (B-01, C-04, C-10, D-03). The four were checked by hand and are verbatim; a page break, an intervening table or a hyphenation defeats the match. Page numbers of claim locations were checked against the PDF page by page: many were one page too high (claims in Secs. III.C, III.D, IV, E-02 and A-05) and were corrected.

## 4. Consistency

`claims.json` is built from the registry and the scrutiny blocks. The synthesis table agrees with it after the severity changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-12 (Critical) | Table I, not the drawn curves, carries the result: every doped film exceeds the undoped 268 kOe, and the blue curve lies above the magenta one at all T | in part | answered: the table cannot be reproduced from the figures, the undoped points cannot be identified as undoped data, and the figure's gain is 3%; kept | — |
| C-02 | Table I shows both Tc values higher | no | answered with evidence; verdict kept, narrower statement and zero-resistance wording corrected | — |
| C-03, C-13 | Tc(m), a bulk measure, rises by 0.7 K | yes (one film; 0.6 at.% differs by 0.5 K the other way) | none | — |
| A-01 | Sec. II states that Nb and Sn settings were fixed | yes | none | — |
| A-08, A-09 | The conclusions claim only ZrO2 precipitates, identified by EDS | no | severity lowered to Minor | Sec. IV, p. 9 names "ZrO2 precipitates" with no polymorph or strain; Sec. III.A, p. 3 identifies them by EDS, so every conclusion stands |
| A-13 | The epitaxy remark is an aside; no conclusion uses it | no | severity lowered to Minor | Sec. IV, p. 9 draws no conclusion on epitaxy; voids, Tc, Hc2 and oxide conclusions do not use it |
| B-06 | The authors mean fewer voids by better morphology, and report the particles themselves | yes in part | none | — |
| C-06, C-07 | No known second phase has these Tc values | yes (Sn-content variation) | none | — |
| C-10 | The equation is printed, so the reader knows what was used, and MDG approximates WHH | no | severity lowered to Minor | Sec. III.C, p. 7 prints the formula; the value problems are carried by C-11 and C-12, so no conclusion changes with the name (C-002 calls MDG a good approximation) |
| C-11 | Text and table agree on 268 kOe; only the drawing differs | yes | none | — |
| C-14 | Six of six doped films exceed the undoped table value | yes (no replicates, conflicting figure) | none | — |
| C-16 | A caption typing error | yes for (d); (c) remains in conflict | none | — |
| D-06 | The panel label is a typing error; caption and text say 0 at.%, and XPS shows the difference independently | in part | severity lowered to Minor | Sec. III.D, p. 8 and Fig. 6(a)–(c): the XPS compares 0 at.% with Zr films, so the oxide conclusion stands once the panel's film is confirmed |
| D-07 | XPS metal-to-oxide ratio doubles, which implies a thinner oxide | yes (no thickness; porosity of the undoped film) | none | — |
| D-08, D-09 | The text says "possibly" | yes (the conclusion states it as fact) | none | — |
| E-01 | "Promising" claims only that further testing is warranted | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 2.6 at.% zero resistance stated as 16.85 K, below undoped | not resolved (16.84–17.55 K) | 00, group_C, 06 | C-02 | no |
| 2 | Page numbers one too high | corrected | 00, 02, group_A, C, D, E | A-05, C-, D-, E-02 | no |
| 3 | All figure end values said to exceed the binary literature | only 0 and 2.6 at.% exceed 35.7 T | group_C, 06 | C-12 | no |
| 4 | "About a quarter" of the extrapolated field | about a fifth | group_C, 05 | C-12 | no |
| 5 | Sixth undoped point (15.5 K) and the 15.5 K mismatch in Fig. 5(d) not mentioned | stated | group_C, 06 | C-12, C-16 | no |
| 6 | WHH described as "implicit", which the abstract cited does not say; MDG-approximates-WHH statement of C-002 omitted | rewritten | group_C | C-10 | no |
| 7 | C-009 given as showing that cavity limits involve surface defects and not Hc2 | reworded to "may contribute"; the Hc2 remark marked as the reviewer's judgement | group_E | E-01 | no |
| 8 | C-005 said to attribute the cubic structure to the matrix | it names matrix and alloying as possible influences | group_A | A-09 | no |
| 9 | 2.6 at.% low-temperature resistivity 21.5 µΩ·cm used without noting Fig. 5(a) shows about 28.5 | noted | group_C, 06 | C-15 | no |
| 10 | Severity of A-08, A-09, A-13, C-10, D-06: Major | Minor (section 5) | group_A, C, D, 06 | five claims | no (severity only) |
| 11 | No citations.json | written | citations.json | — | no |

Final sweep: no source was marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Perkins and Padgett 1977), the oxygen-diffusivity values the paper quotes for Nb-Zr; D-08 and D-09 note that it could not be read, and neither verdict depends on its content.
Not verified: supplementary Figs. S1, S2 and S4 (not supplied); refs. [31], [39], [43] and most background references (not opened).
