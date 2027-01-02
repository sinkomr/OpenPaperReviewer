# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Chen et al., Inorg. Chem. 2019, [29] | abstract | error | misattributed | first author corrected from "C. Xu" to "X. Chen" (Crossref record) |
| C-010 | McCusker et al. 1999 | abstract | error | unsupported | the abstract lists the guidelines' topics only; specific requirements are now labelled review judgement or rest on C-011. Publisher PDF returned HTTP 403 and was not requested again; OpenAlex lists no other open copy |

Valid: C-001, C-003, C-005, C-006, C-007, C-008, C-009, C-011, C-012, C-013, C-014 (11 sources).

C-011 was opened in full in this phase. C-013 (Li et al. 2019, previously relied on only through its mention in [17]) and C-014 (record of [7]) were added. The record lookup on the draft table gave 10 matches and the one first-author mismatch above. Titles it could not compare (C-006, C-007, C-009) agree by eye. Paper references that the triage only looked up as records, with no statement resting on them, have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01 | 2.202, 2.415, 2.611 Å | same | Immm orbits of the listed coordinates, a, b, c of p.6 | yes |
| D-02 | Sb-Sb 2.793 Å | 2.793 | 0.1186 × 23.5516 | yes |
| C-07, D-04 | Cu(1)-Cu(2) 2.27 Å | 2.265 | Cmma orbits of the listed coordinates | yes |
| D-03 | 2.69, 2.53, 2.63, 2.55, 2.50 Å | 2.685, 2.528, 2.630, 2.551, 2.501 | P4/nmm orbits | yes |
| C-06, I-1 | Ni/La 1.30, Cu/La 1.89, Sb/La 1.84; Cu/La 1.99 | same | 19.74, 28.66, 27.84 over 15.17; 38.85/19.50 (table of Fig. 3c,d re-read) | yes |
| B-05 | differences "30 to 70 times" the errors | 28 to 164 | 0.0164/0.0001; 0.0056/0.0002; 0.069/0.0009 | **no**, corrected to about 30 to 160 |
| B-06 | a − b 0.0078 ± 0.004 Å; spread 0.010 Å | same | 4.1847 − 4.1769; √(0.002² + 0.0035²); 0.0291 − 0.0184 | yes |
| E-06, panel a | μ 0.49, θ −104 K | 0.49, −107 K | slope of fit line 6.7 mol/emu/K, per 5 Ni | yes |
| E-06, panel b | 0.36 (2 Ni), 0.45 (1.3 Ni), θ −90 K | 0.36, 0.45, −92 K | C = 0.033 | yes |
| E-06, panel c | 0.19 μB, −81 K, "within about 15 %" | 0.19, −87 K | C = 0.0092 per formula unit | θ partly; now "−81 to −87 K", "about 20 %" |
| I-4 | 1/χ 3.0 × 10³ plotted against 5.3 × 10³ at 300 K | about 3.05 × 10³ and 5 × 10³ | χ(300 K) ≈ 0.19-0.20 × 10⁻³ | yes |
| B-04 | 2θ 43.06°, 43.38° | same | Bragg, Cu Kα1 | yes |
| F-01 | +1.40, +1.67 | same | 7/5; 5/3 | yes |
| D-04 | BaCu2Sb2 Cu-Sb about 2.67-2.74 Å | about 2.67-2.75 | listed z, a ≈ 4.64, c ≈ 32.68 | yes |
| 05, Topic 6 | "seven claims rest wholly" on missing material | five wholly, two in part | B-03, C-08, E-03, E-04, F-02; D-03, D-04 | **no**, corrected |

## 3. Quotations

All 35 claim texts were matched against the paper's text by `build_claims.py`: 32 exact, 3 as words only (A-04, B-03, F-01, checked by eye and verbatim), 0 not found. Quotations of source text for C-001, C-009 and C-012 were matched in the local copies and those for the abstract-only records against the abstracts; C-008 was checked by eye.

## 4. Consistency

The draft blocks and `claims.json` agreed. After the changes below, `claims.json` was rebuilt from the blocks and the synthesis table updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | The quoted values are the Rietveld ones; Fig. 1c comes from preliminary indexing and serves for the trend. Fig. 2b agrees with the Rietveld values | no | severity lowered, Major to Minor | p.6, "we performed preliminary indexing of all the XRD patterns and extracted the lattice parameters a, b, and c in Fig. 1c"; Fig. 2b. Both sets give an orthorhombic cell, so the conclusions stand once the offset is explained. Positions and bond lengths are judged under D-01 |
| B-06 | The wording is hedged, and a − b falls smoothly | yes: about 2 error bars at 825 K | none | — |
| C-05 | Fig. 3b discloses Cu2Sb; the compound's synthesis does not need a pure sample | no | severity lowered, Major to Minor | Fig. 3b legend and tick row; Conclusion p.13 makes no purity statement. Synthesis is judged under C-07. The text's "pure phases" stays Contradicted; a stated fraction and reworded sentence leave the conclusions standing |
| C-06 | The δ in the name admits vacancies, Fig. 4b draws them, Table S1 gives them | partly | answered with evidence (Table S1 caveat added) | — |
| C-07 | EDS gives 1 : 1.99 : 1.01 and the Cmma fit indexes the pattern | yes: Fig. 4c draws Cu(2) about half filled, against δ ≈ 0 from EDS; 2.27 Å contact unexplained | none; Fig. 4c detail added | — |
| D-01 | 2.42 and 2.61 Å are enough for covalent Ni-Sb bonding; the refined positions are in Table S1 | yes: all three distances come from coordinates called the initial model | confidence High to Medium, since the verdict turns on judging the distances and the supplement is unseen | — |
| E-06 | The numbers follow from the plotted fits | yes: window dependence and panel a | wording corrected | — |
| E-07 | Negative θ and small moments are the usual indication, and the wording is "indicate" | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-002 first author | X. Chen | citations.json | A-04 | no |
| 2 | C-010 cited for more than its abstract says | requirements labelled as judgement; C-011 (full text) used for chemical plausibility | 03, 05, citations.json | B-05, C-05, D-01 | no |
| 3 | B-05 ratio of difference to error | about 30 to 160 | group_B, synthesis | B-05 | no |
| 4 | B-05, C-05 severity | Minor; moved to section 4 of the synthesis, major issues renumbered | group_B, group_C, synthesis, claims.json | B-05, C-05 | severity only |
| 5 | D-01 confidence | Medium | group_D, synthesis, claims.json | D-01 | confidence only |
| 6 | C-03 said the paper made single-phase LaOCu2-δSb "at this Cu-only composition"; its nominal composition is not stated and differs from x = 1 | sentence replaced | group_C | C-03 | no |
| 7 | E-06 "strongly curved in all panels", "within about 15 %" | narrowed; 20 % | group_E | E-06 | no |
| 8 | Count of claims resting on the supplement | five wholly, two in part | 05 | — | no |
| 9 | Li et al. not opened | C-013 added; limit line removed | group_A, synthesis, citations.json | A-02 | no |
| 10 | "δ is never given" without noting the unseen Table S1; unstated occupancy in Fig. 4c | caveat and detail added | group_C, synthesis | C-06, C-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error for the statement that was in error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read as abstracts or preprints only (see `citations.json`).
