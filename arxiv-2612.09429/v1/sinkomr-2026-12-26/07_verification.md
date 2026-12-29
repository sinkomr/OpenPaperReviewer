# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Terada et al. 1934 (two papers) | none | could not open | none | kept as unverified; no verdict or severity rests on it |

Valid: C-001, C-002, C-003, C-004 (4 sources). Records of C-001 to C-004 match (`verify_citations.py`). C-001 to C-003 abstracts were reopened through OpenAlex and the quotations match; their URLs in `citations.json` now name the record actually read. C-004 was checked against the downloaded arXiv:2512.24830v1 text.

## 2. Numbers

Recomputed independently from the PDF's vector paths (`pdftocairo -svg`), with axes calibrated on the plotted ticks. Exponents are least-squares slopes of log R on log t; intercepts are where a least-squares line in (x, y²) crosses zero.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Drawn lines, Figs. 9b, 9c, 13a, 13b, y² = 0 | 0.71, 1.11, 0.99, 0.68 mm | 0.71, 1.11, 0.99, 0.68 mm | from the red path end points; e.g. 9b: (108.12 − 100.57)/10.606 pt per mm | yes |
| 13b refit, 0-6 mm | 0.19 mm | 0.21 mm | 28 markers | no; corrected |
| Refit table, 9b-13b | see group C | 0-6 mm: 0.14, 0.42, 0.54, 0.21; all: 0.09, 0.79, 0.98, 0.71; beyond 4 mm: 1.3, 1.2, 2.1, 2.3 | all markers, origin included | in part; table replaced, 0-3 mm column added |
| Local exponent of y², 4 mm to end (9c, 13a, 13b) | 1.2, 1.5, 1.5 | 1.19, 1.51, 1.48 | log-log slope | yes |
| Fig. 7b, 0.2-5 s | 0.395 ± 0.005 | 0.387 ± 0.005 | 14 markers; y decade 101.0 pt (3 at 408.36, 10 at 355.54) | no; corrected |
| Fig. 7b drawn line | about 0.40 | 0.387 | (79.79/101.0)/(150.30/73.70) | no; corrected |
| Fig. 7b, 1-20 s; all | 0.33; 0.37 | 0.328; 0.358 | same | yes; no |
| Fig. 7a, 0.2-2, 0.2-5, 1-20 s, all | 0.41, 0.34, 0.24, 0.28 | 0.39, 0.33, 0.22, 0.28 | same | in part; corrected |
| Fig. 12a, 0.2-5; after 1 s | 0.347; 0.318 | 0.354; 0.317 | same | in part; corrected |
| Fig. 12b, 0.2-5; after 1 s | 0.38; 0.317 | 0.39; 0.315 | same | in part; corrected |
| Fig. 16 exponents, 0.2-5 s | 0.32, 0.29, 0.32, 0.34 | 0.319, 0.287, 0.322, 0.339 | same | yes |
| Fig. 16 R(1 s), R(5 s) | 20.6, 9.7, 10.2, 8.0; 33.5, 14.3, 15.9, 12.8 mm | the same | marker positions | yes |
| A-03 | 0.45 g/L | 0.453 g/L | 0.068 g / 0.150 L | yes |
| E-01 exponents | 1/4; 3/8 | 1/4; 3/8 | ηU/H ~ αM/R³ gives R⁴ ~ t; ηU/√(νt) ~ αM/R³ gives R⁴ ~ t^(3/2) | yes |
| E-01 radius range | 3-35 mm | 3-20 mm in the circular runs | Figs. 7b, 12a | no; corrected |

## 3. Quotations

All 29 claim texts were matched against the paper's text by `build_claims.py`: 25 exact. C-03, C-04, D-04 and E-03 were not matched (ellipsis, the square-root sign, column or page breaks) and were checked by hand: verbatim. Locations of B-05 and D-03 (p.3, not p.4) and D-04 (pp.4-5) were corrected.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis appendix was updated for C-01, C-04, D-01, D-04 and E-02; no other differences were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (was Contradicted, Major) | The sentence says the data of Figs. 9(b), (c) agree with the shifted form; 9c's line matches its marker and 9b's marker follows from the points | no | verdict lowered to Partially Supported; severity Major kept (window-dependent δ underlies C-02) | Fig. 9(c), line and marker 1.10 mm; Fig. 9(b), a fit to its points over 0-10 mm gives the marked 0.05 mm. The mismatch of drawn lines and markers remains. |
| C-02 | δ rises from 0 to 20 % and falls with T as stated; the paper says δ does not identify an origin | yes | none; near-tip fits added as further evidence | — |
| C-04 (was Partially Supported, Major) | Linear-elastic scaling is a near-tip law; near the tip the long-T profile is parabolic, and Sec. 4 says "approximately" | no | verdict raised to Supported, severity removed, confidence Medium; consistent with how C-03 was judged | Fig. 13(b), points to 6 mm give the marked δ = 0.21 mm; Sec. 4, "approximately follows y ∝ √x". The departure is far from the tip. |
| C-05 | The paper says "suggests", calls the origin unclear and proposes rheology | yes | none; the abstract and conclusions still state the crossover from elastic fracture | — |
| D-01 | From 1 to 20 s the exponent is 0.33, and the paper says "approximately" | no | answered in the block; confidence High to Medium; severity Major kept (window unstated, guide line has slope 0.39) | — |
| D-03 | Fig. 7a is visibly more curved than 7b | yes | none | — |
| D-04 | Over the whole record 12b is not a power law while 12a stays at 0.32-0.39 | in part | answered in the block; confidence High to Medium | — |
| E-01 | Sec. 4 says the geometry assumption is unverified and the exponent depends on geometry | no | answered in the block and synthesis: the assumed length conflicts with the stated depth, and the argument is still offered as accounting for the exponent | — |
| E-02 (was Major) | The sentence is accurate and carries the geometry caveat | no | severity lowered to Minor; the effect on the argument is counted in E-01 | Sec. 4, p.6: "although the predicted exponent depends on the liquid-layer geometry" and "we restrict the comparison to the observed scaling behavior". The citation then stands with a clarification. |
| E-05 | Worded "suggest"; origin said to be unclear | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. 7b y-axis calibration (99 pt per decade) | 101.0 pt; exponents and line slope updated | 00, group_D, 06 | D-01 | no |
| 2 | Several exponents and refit intercepts off in the second figure | recomputed values | group_C, group_D, 06 | C-01, C-02, D-01 to D-04 | no |
| 3 | C-01 verdict too strong | Partially Supported | group_C, 06, claims.json | C-01 | yes |
| 4 | C-04 narrowed although the departure is away from the tip | Supported | group_C, group_E, 06, claims.json | C-04, E-05 | yes |
| 5 | E-02 severity duplicated E-01 | Minor | group_E, 06, claims.json | E-02 | no (severity) |
| 6 | Radius range in E-01 included the spiked run | 3-20 mm | group_E, 06 | E-01 | no |
| 7 | Page numbers of B-05, D-03, D-04 | corrected | 02, claims.json | B-05, D-03, D-04 | no |
| 8 | Source URLs named pages not opened | OpenAlex record URLs | citations.json, 04 | E-01, E-02 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Terada et al. 1934), mentioned as earlier work on setting time and spike number (A-04, B-02, B-07); A-04 rests on C-004, and B-07 is marked Low confidence.
