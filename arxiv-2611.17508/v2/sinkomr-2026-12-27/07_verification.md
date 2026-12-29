# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of all 12 sources were looked up with `verify_citations.py`. The first pass gave one mismatch (C-012, no year in the reference text); the year of the arXiv record was added and the second pass gave 12 matches. Recorded quotations were matched mechanically against the downloaded texts for C-001, C-003, C-004, C-005, C-006, C-011 and C-012; C-002 was checked by eye (the sentence is broken by a column). Passages behind the Major and Contradicted findings (C-005, C-006, C-011, C-012) and behind E-06 (C-001, C-002) were read again. The abstract-only sources (C-007 to C-010) carry no Critical, Major or Contradicted finding; their records were confirmed and their recorded quotations judged against the statements, without reopening the abstracts.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-012 (12 sources). One note: the C-008 abstract supports separation-dependent relative diffusivity, not the ordering D⊥ > D∥; the reference file now says "Supports in part". B-02 rests on the paper's Table 1, so no verdict changes.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | D0 = 0.239 µm²/s | 0.238 | kT/(3πησ), 296.15 K, 0.933 mPa s, 1.95 µm | yes |
| C-03, I-1 | isolated values 0.43-0.58 of water | 0.427, 0.464, 0.577 | 0.102, 0.111, 0.138 over 0.239 | yes |
| C-05 | factor 1.92; 0.213±0.023, 0.265±0.019; 68 nm | same | 0.239/0.1245; errors scaled; 49×√1.92 = 67.9 | yes |
| C-05 | laboratory Dy about 2.4 times too large | 2.37 | 0.242×(0.239/0.102)/0.239 | yes |
| C-05 (added) | h becomes 1.39h + 0.75 µm | 1.386h + 0.752 | √1.92×(h + 1.95) − 1.95 | yes |
| C-03 block | Faxén D/D0 ≈ 0.43 at 0.9 | 0.433 | 1 − 9x/16 + x³/8 − 45x⁴/256 − x⁵/16 | yes (series itself recalled) |
| D-02, I-2 | −9 %, +9 %, +17 %, +3 % | same | model/data from Table S1 and p. 4 | yes |
| E-07 | about 70 ms window | 69 ms | 41 × 1.675 ms | yes |
| I-2 | slow motion about 400 nm | 412 nm | √(2×0.085×1 s) | yes |
| E-05, I-3 | 90, 22, 360 nm/s at h = 100 nm | 89.8, 22, 359 | σ²·∂ln p/∂h/Δt, Gaussian 250/200 nm | yes pointwise |
| E-05, I-3 (added) | about −46 nm/s averaged over 100-900 nm | −46 | same, occupancy-weighted; −22 and −6 for broader assumed p | incomplete before: sign of the average differs from the point value |
| E-06 | 4.4 standard errors; 0.22±0.06; χ² = 5.1; 12 errors | 4.43; 0.223±0.063; 5.08; 12.3 | inverse-variance weighting of five values | yes |
| E-08 (added) | drifts differ by about 1.4 errors | 1.43 | 64/√(42² + 16²) | yes |
| F-01, I-4 | height difference 0.86 µm | 0.860 | √(1.95² − 1.75²) | yes |
| F-01 (added) | axial spread 0.4-0.6 µm in 0.89 s | 0.42-0.58 | √(2×(0.1 to 0.19)×0.89) | yes |
| F-03 | about elevenfold from 3 ms; 18 from 1.7 ms | 11.2-11.4; 18 | Fig. S2 read at 300 dpi: 2.8, 4.4, 0.247 | yes |
| D-10 (Fig. S4) | 0.08 vs 0.15; 0.095 vs 0.13 | same within reading error | figure at page resolution | yes |
| Synthesis summary | "two- to four-fold" deficit | 1.35 to 3.7 | D0/D from Table 1 at 2 and 40 °C | no, corrected |

Fig. 3 (projected gap to about −400 nm, 40 °C mean) and Fig. S1 (maximum near 8 ms) were looked at again and agree.

## 3. Quotations

All 47 claim texts were matched against the paper's text: 46 exact. B-04 was not matched because it spans pages 2 and 3; read by hand, the words are verbatim. F-03's text was shortened to the sentence the verdict is about, because the first sentence of the earlier quotation (about x) holds.

## 4. Consistency

Appendix A of the synthesis, the blocks and `claims.json` agree after the changes below; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The images show the deficit on both axes; the laboratory Dy that matches water is not reproduced, and we say so | partly | verdict raised to Supported, severity Major removed, confidence Medium | p. 3 and Fig. 5b with caption: raw-video Dx 0.111 and Dy 0.138 are both below 0.239; Discussion pp. 6-7 calls the deficit anisotropic. The conclusion that the pair is not needed stands. Caveats (size along y, one temperature) kept in the block |
| C-03 | "Measurement" means anything but the pair; viscosity and temperature are flagged in the Discussion | partly | none (Major kept); reply added | — |
| C-05 | Table 1: D/D0 runs from 0.74 to 0.27, which no single pixel scale removes | no | answered with evidence (holds only if set points are fluid temperatures, p. 7); Major kept | — |
| D-02 | The 8-13 % overestimate and 12 °C are stated; the pair D agrees between records | yes (D-02, D-03) | none; the abstract states neither limit | — |
| E-05 | Forces are flagged and salt proposed; α is left open | partly | reply added; Major kept, because noise bias and selection are not mentioned | — |
| E-06 | The quoted α is "a ratio of two averages"; α "remains undetermined"; systematics are listed | no | severity lowered to Minor | p. 5 (both quotations) and Discussion pp. 6-7: the divergence inherits the diffusivity ambiguity and centroids must agree before any α is quoted. No conclusion rests on the quoted error bar |
| E-07 | The mismatch is reported openly and pair D agrees | partly | reply added; Major kept, because the caveat is not carried to the widths | — |
| E-08 | The sentence is about the 23 °C pair, where D agrees; the isolated discrepancy is reported | no | severity lowered to Minor | Table 1 (0.089 against 0.082) answers it for the pair; p. 3 and Fig. 5 caption state the isolated-sphere exception. No conclusion rests on the generality |
| F-01 | The planar restriction is stated; S7 argues from ring radii that overlap is not height | no (S7 argument omitted) | answered with evidence (same uncalibrated cue; expected axial spread); Major kept | — |
| A-06 (Contradicted, Minor) | Blinking is established by [11] | yes | none | — |
| F-03 (Contradicted, Minor) | 18 is the fall over the measured range from the first lag | yes | none | — |

C-05 and F-01 are the closest calls: each could be read as a stated limitation that leaves the headline conclusions standing.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 judged against a limitation the paper states, while C-02 was Supported on the same images | Supported, Medium, caveats recorded | group_C, synthesis, claims.json | C-01 | yes: Partially Supported/Major to Supported |
| 2 | E-06 rated Major although the paper states the doubts and leaves α open | Minor | group_E, synthesis, claims.json | E-06 | severity only |
| 3 | E-08 rated Major on a discrepancy outside the sentence's context and stated by the paper | Minor | group_E, synthesis, claims.json | E-08 | severity only |
| 4 | Noise-bias estimate given only at one gap, where its sign is opposite to the window average | Both values given; E-03 basis reworded (a bias shifts, it does not widen) | group_E, synthesis | E-05, E-03 | no |
| 5 | "Two- to four-fold" deficit | 1.35-fold to 3.7-fold | synthesis | C-03 | no |
| 6 | F-01 did not answer the S7 argument | Added and answered | group_F, synthesis | F-01 | no |
| 7 | Authors' replies missing on C-03, C-05, E-07 | Added | group_C, group_E, synthesis | C-03, C-05, E-07 | no |
| 8 | F-03 quotation included a sentence that holds | Trimmed | registry, group_F, claims.json | F-03 | no |
| 9 | [8] marked "Supports" on an abstract that does not state the ordering | "Supports in part" | ref_8 | B-02 | no |
| 10 | C-012 reference lacked a year | Added | citations.json | none | no |

Final sweep: no source was marked as an error, so there was nothing to remove.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. The paper's other references ([1], [7], [12]-[15], [17], [18]) are not relied on; [12], the only support for G-07, was not opened, and G-07 is Cannot Evaluate. The wall-drag series in C-03 is recalled and labelled so; no severity rests on it.
