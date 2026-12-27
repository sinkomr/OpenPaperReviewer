# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, ran in one agent (SKILL.md allows this). To reduce the risk of checking what was expected, quotations and record checks were done by script against the paper text and the Crossref records rather than by rereading the review's own prose.
Web access: yes
Run: fresh (not resumed); the output folder did not exist at the start.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Cheaito et al., PRB 91, 035432 (2015) | metadata | could not open | — | kept as unverified; only Cannot Evaluate (F-05) and a pointer in F-04 rest on it |
| C-013 | Agne et al., EES 11, 609 (2018) | metadata | could not open | — | kept as unverified; D-04 verdict rests on the paper's internal consistency, not on it |
| C-014 | Cahill, Watson and Pohl, PRB 46, 6131 (1992) | metadata | could not open | — | kept as unverified; D-01 rests on recomputation from the printed formula |
| C-015 | Huang et al., JAP 94, 7341 (2003) | metadata | could not open | — | kept as unverified; D-01/D-03 do not depend on its values |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012 (11 sources). All 15 records were re-checked with `scripts/verify_citations.py citations.json`: 15 matches, no corrections or retractions on the records used (C-001's record carries a publisher's note, recorded). For C-006, C-007, C-010 and C-012 the review attaches only what the abstract states; the specific numbers the paper takes from them are marked as not checked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05 | κ(a) ≈0.265 W m−1 K−1 | 0.265 | 1/Geff: 1000/70.0 = 14.29, 1000/45.8 = 21.83 m2 K GW−1; κ = 2 nm / 7.55 = 0.265 | yes |
| C-05 | ±0.036 from Geff error bars | 0.036 | δR = 1000·2/G²: 0.41 and 0.95; quadrature 1.04; δκ = 2/7.55² × 1.04 | yes |
| C-05 | 0.20–0.33 for ±0.5 nm | 0.199, 0.331 | 1.5/7.55, 2.5/7.55 | yes |
| C-05 | 0.31, 0.36, 0.53 for 1, 2, 3.75 m2 K GW−1 | 0.305, 0.360, 0.527 | 2/(7.55 − ΔR) | yes |
| C-05, C-06 | 1/Gd=0(a) ≈6.8, Gd=0 ≈147 | 6.75, 148 | 14.29 − 7.55 | yes |
| C-02, C-06 | κ(c) ≈1.9–2.0; Gd=0(c) ≈71 | 2.01; 70.7 | least squares on (2,14.9), (4,16.5), (8,18.0): slope 0.497, intercept 14.15 | yes |
| C-02 | ≈ ±0.4 W m−1 K−1 | 0.43 | σR ≈ 0.46; σslope = 0.46/√18.67 = 0.106; δκ = 0.106/0.497² | yes |
| C-09, A-02 | 8 nm extrapolated ≈36.9 | 36.9 | 14.29 + 3.775 × 6 | yes |
| D-05 | ΔR to reach κdiff ≈4.1; κmin ≈5.4 | 4.16; 5.42 | 7.55 − 2/0.59; 7.55 − 2/0.94 | yes |
| D-05 | 60–80% of 1/Gd=0 | 61%, 80% | 4.16/6.8, 5.42/6.8 | yes |
| D-05 | κmin would need ≈7 nm thickness difference | 7.1 nm | 0.94 × 7.55 | yes |
| D-05 | 3.6× below κmin; 2.3× below κdiff | 3.6; 2.3 | 0.94/0.26; 0.59/0.26 | yes |
| C-06, Summary | intercept difference c vs a ≈7 | 7.4 | 14.15 − 6.75 | yes |
| D-01 | n ≈6.31×10^28 m−3; vL 5.2–5.8, vT 3.2–3.4 km s−1 | 6.31×10^28; 5.18–5.77; 3.17–3.37 | 0.75 × 5130/0.18349 × 6.022×10^23 × 5; root-solve κmin(vL, r·vL) = 0.94 for r = 0.55–0.65 (scripts in the run's scratch folder) | yes |
| D-04 | κdiff ≈0.59; θD ≈470–480 K | 0.586–0.593; 471–479 K | truncated Debye with 0.76 coefficient (recollection of ref. 3, labelled) | yes |
| D-03 | κmin = 0.26 needs ≈¼ of assumed velocity | 0.25 | root-solve κmin = 0.26 | yes |
| D-02 | 0.72 and 0.75 | 0.721, 0.750 | 3.70/5.13, 3.85/5.13 | yes |
| B-04 | depths ≈138–206 nm (c), ≈58–86 nm (a); implied 95 and 140 MHz | 138–206; 58–86; 96, 138 MHz | √(κ/πfC), C = 2.77 and 2.08 MJ m−3 K−1 (assumed); f = κ/(πCL²) | yes |
| F-01 | ≈30–34% drop | 31–34% | (128 − 85…89)/128 from Fig. 4b | yes |
| F-02 | a 8 nm average ≈104; c 2 nm ≈113 | 103.6; 113.4 | means of five values read from Fig. 4a–b | yes |
| Synthesis header | 11 of 15 sources opened (6 full text, 5 abstract) | 6 + 5 | citations.json | yes |

## 3. Quotations

All 41 claim texts in `claims.json` were compared by script with the whitespace-normalized `paper.txt` (each ellipsis-separated part searched separately): all found. One normalization: in E-04 and D-05 "Cahill–Watson–Pohl" is printed across a line break in the PDF; the line-break space was removed. Quotations from sources in `citations.json` were compared with the opened texts (C-001 to C-004, C-008, C-009) or abstracts (C-005, C-006, C-007, C-010, C-012); the C-008 quotation normalizes the spacing of subscripts ("SiO 2" → "SiO2", "Λ A" → "ΛA").

## 4. Consistency

Registry, scrutiny blocks, `claims.json` and the synthesis Appendix A table are generated from one claim list, so verdict, severity and confidence agree across them; checked after the last regeneration. The one finding text changed in Phase 7 (F-02, below) was changed in the claim list and regenerated, and the synthesis prose was edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-05, D-05 | The 2 and 4 nm a-films were grown by the same recipe, so their interfaces should be the same; error bars on Geff are small; linearity is established for other amorphous films (ref. 23). | yes, in C-05 and D-05: the paper's own result is that interface terms depend on growth conditions (Gd=0 doubles between phases), the interlayer is quoted as 1–2 nm, thicknesses are nominal, and a two-point line cannot test linearity. The review also credits that random error and thickness error cannot bring κ up to κmin, which is why the verdict is Partially Supported, not Unsupported. | none |
| C-06 | Gd=0 is the standard series-model intercept, and the a-SrTiO3 value matches ALD oxides (ref. 16). | yes, in C-06: the measured 2 nm Geff are equal, and the intercept is anti-correlated with the contested slope; C-07 is Cannot Evaluate. | none |
| F-02 | The plotted values are five-frequency averages whose ranges do not overlap between some samples (e.g. c 2 nm vs c 4/8 nm), so the differences are real. | partly; the first draft said the differences were "within the error bars" | answered with evidence: F-02 now states that the c 2 nm difference exceeds frequency-to-frequency scatter while between-sample systematic error is unassessed; verdict unchanged (Partially Supported, Major) because the narrower statement still differs from the claim as written |
| A-01 | SI S1 shows TEM of all six samples. | yes: the SI was not supplied; verdict depends only on what is available, and the block names what would settle it. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 described all non-8 nm differences as within error bars, overlooking the non-overlapping frequency ranges of the c 2 nm film | reworded to "near the error bars" with the c 2 nm exception and the systematic-error caveat | 02 registry (regenerated), 03_scrutiny/group_F.md, group_G.md, 05_methods.md, 06_synthesis.md, claims.json | F-02, F-03, F-06, G-02 | no |
| 2 | 05_methods Topic 7 listed C-07 as depending on the SI | corrected list of SI-dependent claims | 05_methods.md | none | no |

Final sweep: no source was found in error, so no source marked as an error remains in use. A search of all phase files for "within error bars" found no remaining instance after correction 1.

No verdict, tier or severity was changed to satisfy the validator.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (ref. 29; F-05 Cannot Evaluate, and the literature points in Fig. 4c behind F-04); C-013 (ref. 3; D-04's context and the 0.76 coefficient, labelled as recollection); C-014 (ref. 12; D-01 formula, which was instead checked against C-002); C-015 (ref. 25; crystal sound velocities behind D-01, D-03). No Contradicted verdict or Critical severity exists, and none rests on an unverified source.
