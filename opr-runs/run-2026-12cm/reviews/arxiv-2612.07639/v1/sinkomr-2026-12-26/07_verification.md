# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found to be an error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001 to C-013 (13 sources). The record lookup gave 13 matches. The quotations of C-001 to C-006 and C-008 to C-013 were found in the saved arXiv copies (C-001 by eye, across a two-column break); that of C-007 in the abstract returned by OpenAlex in this phase. Statements checked in the source text: C-002 (chirality set by a bias, 10° window, single-particle G(t), directional persistence, random phase, added noise, flower boundary), C-003 (MSD exponents and plateau), C-004 (rigid rotation of the jammed phase), C-008 (MSD saturation). Published versions of [15] and [23] were not opened in full; the preprints were used and the review says so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1 | |G| ends at 5.2 h, 1.9 periods | 5.2 h, 1.9 | 600 dpi: 362 px per decade; end pixel gives 10^0.72; 5.2/2.77 = 1.88 | yes |
| D-04, I-2 | lag 0.079 rad, 1.3% of a turn, about 2 min | same | R = sqrt((750×2.1+1075)/0.835)/2 = 28.2; sqrt(5)/28.2 = 0.079; /2π = 0.0126; ×168 min = 2.1 | yes |
| D-05 | crossings 0.72, 2.56, 4.92 h; 30% | 0.72, 2.55, 4.93 | trace extracted at 600 dpi; 2.38/1.83 = 1.30 | yes |
| D-05 block | f_s = 0 intervals 0.75–0.93 h over four periods | 0.74–0.91 h over three | crossings 0.53 to 5.47 h | no, corrected |
| C-10 | intervals 1.5, 1.1, 1.4 h | 1.50, 1.17, 1.31 | same extraction, f_s = 0.41 | no, corrected |
| B-04, I-3 | MSD 0.85 at 1 h, exponent 0.65 | 0.89, 0.66 | pixel reading of Fig. 1b | yes, within reading error |
| E-01 | 65 and 83 rad/h at 5.8 and 7.0 | same | Fig. 4b at 600 dpi | yes |
| E-02 | exponents 2.42, 2.98 | 2.41, 3.00 | ln(170/3.7)/ln(20.3/4.15); ln(240/0.75)/ln(28.3/4.15) | yes |
| E-03 | Δφ = 0.032 | 0.032 | 0.784×2/49 | yes |
| C-05 | G(0) below 3×10⁻⁴ | 2.7×10⁻⁴ | (1/sqrt(1825))²/2 | yes |
| D-02 | 0.45° gives 0.015; 10° gives 0.33 | same | 6 l_W/π | yes |
| D-11 | 1.63, 2.78, 3.91 h | same | 1/f_p | yes |

Figure readings behind Major findings: the Fig. 1c inset trajectories were re-read and both run clockwise from light to dark.

## 3. Quotations

All 40 claim texts were matched against the paper's text: 34 exact, 1 as words only (E-01), 5 not found by the match (B-03, C-07, E-02, E-04, F-03). The five were compared by eye and differ only in symbols, superscripts or line breaks. Short quoted phrases in the Major blocks ("good accuracy", "time defects", "exceeds 7 hours") are in the paper.

## 4. Consistency

After the corrections, claims.json was rebuilt from the registry and blocks, and the synthesis table was edited to match (C-04, C-05, C-08, D-05).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | MSD below one particle area for an hour means neighbours cage each particle | yes, in B-04 | none | — |
| B-05 | Fig. 1c arcs at constant radius sweep equal angles, so the circular-run packing is solid | no | answered with evidence (B-05 block): effective rigidity, not arrest | — |
| C-04 | The record is 7 h; lags are plotted only to 5.2 h | partly | verdict lowered (Contradicted to Partially Supported), severity lowered (Major to Minor) | p. 2 ("persists for up to 7 hours") and Fig. 2b (trace still oscillating at 6 h): the plot does not conflict with the statement; the short window is carried by C-07 |
| C-07 | Period agrees across G(t), spectrum and trajectories; the same apparatus passed phase and noise tests in [15] | yes, in C-07 | none | — |
| C-08 | A steady drive cannot set the phase, so a periodic state breaks time translation | partly | severity lowered (Major to Minor) | p. 3 ("steady, time-independent energy input"): the conclusion follows; repeats are a caveat |
| C-09 | The body co-rotates and keeps its period under its own noise | yes, in C-09 | none | — |
| C-10 | "Exact" is loose wording; the text says "good accuracy" | yes, in C-10 | none (the abstract does not carry the caveat) | — |
| D-04 | t* may be defined from the co-rotating MSD, giving a long lag | no | answered with evidence (D-04 block): "total" MSD, and a crystal would hardly reach 2.5 D_s² in that frame | — |
| D-05 | No conclusion needs a constant period at f_s = 1 | no | severity lowered (Major to Minor) | Fig. 2a and p. 3 (P, Eq. (3)) and the f_s = 0.41 data of Figs. 1c and 2b carry the conclusions, none of which uses the constancy of the f_s = 1 period |
| F-01 | Spatial order vanishes while rotation and P persist at all compositions | yes, in F-01 | none | — |
| F-02 | The paper lists open questions on origin and defects | yes, in F-02 (size dependence is not among them) | none | — |

C-05 (Minor, previously Contradicted) was also re-read: an all-pair average divided by its value at t = 0 reproduces the curve, so the verdict is now Partially Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-04 verdict and severity too strong | Partially Supported, Minor | group_C, synthesis, claims.json | C-04 | yes |
| 2 | C-05 Contradicted although a normalisation reconciles equation and figure | Partially Supported; wording fixed | group_C, 05_methods, synthesis, claims.json | C-05 | yes |
| 3 | C-08 severity | Minor; removed from I-1 | group_C, synthesis, claims.json | C-08 | severity only |
| 4 | D-05 severity | Minor; issue I-5 moved to section 4 | group_D, synthesis, claims.json | D-05 | severity only |
| 5 | "Seven replicas" showed random phase; only five began rotating | Wording fixed | group_C, ref_15 | C-07, C-08 | no |
| 6 | Crossing intervals in C-10 and D-05 | Values fixed | group_C, group_D | C-10, D-05 | no |
| 7 | Reference deep-dive files did not follow the template: source summary and source quotes in the wrong fields, claim ids given as citation ids | Rewritten; content unchanged otherwise | ref_5, ref_8, ref_12, ref_15, ref_23 | — | no |
| 8 | Group C counts; citations used_for and one note | Updated | group_C, citations.json | — | no |
| 9 | Citation verification "partial" although every listed source is confirmed | "all" | run.json, synthesis | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Ref. [16] and several of the paper's background references were checked by record only or not at all; the review rests no statement on them. Whether the published versions of [15] and [23] give γ ≈ 0.7 is not settled (E-05).
