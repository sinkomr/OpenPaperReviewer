# Verification log

Done in a fresh context: yes
Web access: yes

Record lookups were run on all ten citations (10 match). Source statements were checked against the arXiv copies downloaded in Phase 4 (the recorded quotations match mechanically; the passages behind Major findings, C-001 to C-005, were read in context). No new open-copy search was needed.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Agnihotri et al. 1979 | metadata | could not open | none | keep as unverified; rests only on a Cosmetic finding (A-01) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). Preprint versions were read for all but C-006, which is itself a preprint.

## 2. Numbers

Panels were rendered at 300 to 600 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, Fig. 2h fit | 0.17-0.22 ps; offset fit 0.28 ps, offset -0.18 | 0.16-0.24 ps; offset fit about 0.35 ps, offset -0.28 | digitized points, least squares over several windows | no, for the offset fit; corrected |
| D-01, I-2 terrace ΔI | 1.49 pA, 0.28 pA | same | 4.95e-3 x 300 pA; 1.9e-3 x 149 pA | yes |
| D-01, I-2 edge excess | 0.36, 0.13 pA; ratio 2.7 | same | 0.24 x 1.485; 0.46 x 0.283 | yes |
| D-05, Fig. 4b,c | maxima 1.28, 1.42, 1.51, 1.32, 1.10; plotted 1.24, 1.37, 1.46, 1.30, 0.97 | same within 0.02 | figure read | yes |
| D-04, Supp. Fig. 9c,d | odd 1.28-1.52, even 1.35-1.60; S4 1.78, 1.62 | same within 0.02 | figure read | yes |
| B-03, Supp. Fig. 4 | slopes 1.26, 1.43; ratios 8, 11 | same | log-log least squares on the plotted points | yes |
| E-02 | 60 electrons, 10 µA | 62, 10 µA | 5 pA x 2 µs / e; 1e-17 C / 1 ps | yes |
| D-02, D-03 | S1 terrace 4.5 pA, factor 6 | 3.8 pA, factor 5 | Fig. 2f; 3.8 / 0.75 | no; corrected |

## 3. Quotations

All 35 claim texts were matched against the paper's text: 32 exact; A-04, F-01 and F-02 fail only on line-break hyphens and were checked by eye.

## 4. Consistency

Blocks, synthesis table and `claims.json` agreed before the changes below; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (I-5) | Atomic resolution is kept under illumination (Supp. Fig. 1b) and the features are atomic steps | partly (B-07: topography only) | confidence High to Medium; verdict kept | none for ΔI |
| D-01 (I-2) | "Prominent" means contrast, and Fig. 4b,c plot the ratio | yes, I-2 | none: the ratio is what ties the peak to the edge state | none |
| D-02 (I-3) | Fig. 3c,d is flat at an equal-height step | yes, I-3 | none | none for other biases or steps |
| D-03 (I-3) | "Geometric" means laser-field enhancement at the step, and an equal-height trivial step shows none | partly | severity Major to Minor | p. 5 ("geometric enhancement of the laser electric field") and Fig. 3c,d: the conclusion that step shape alone does not produce the contrast survives with a caveat; the single-step limitation is counted in D-02 |
| D-04 (I-1) | Supp. Fig. 9 caption: even steps also have (dispersive) edge states, so the signal still follows edge states | yes, I-1 and A-04 | none: the reply supports step states, not the topological mode that the abstract and introduction invoke | none |
| E-02 (I-4) | The wording is only "suggests" | yes | none | none |
| E-05 (I-4) | Offered only as a "possible mechanism" | partly | none: pp. 6-7 go on to say the data support it and are consistent with it | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Contradicted" for FL^2 although a quadratic plus a small constant floor fits the points | Unsupported, confidence Medium; offset stated | group_B, synthesis, methods | B-03 | yes |
| 2 | Offset-fit values for Fig. 2h wrong; an offset fit does reproduce about 0.33 ps | numbers restated; confidence High to Medium | group_C, synthesis, methods | C-05 | no |
| 3 | Claim text joined a statistic and a near-Dirac-point maximum, which get different verdicts | claim narrowed to the statistic; "hides" reworded | registry, group_D | D-05 | no |
| 4 | S1 terrace level and S1/S2 factor misread | 3.8 pA, factor 5 | group_D, synthesis | D-02, D-03 | no |
| 5 | "As much contrast or more" overstated S4, where the even step is lower | "comparable or larger" | synthesis | D-04 | no |
| 6 | Difference between Fig. 2f and 2g at 0.7 ps not noted | added | group_C, synthesis | C-06 | no |
| 7 | Severity of D-03 and confidence of C-01 (see section 5) | changed | group_C, group_D, synthesis | D-03, C-01 | severity only |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. 22), on which rests only the remark in A-01 that the cited work, by its title, is about the telluride.
