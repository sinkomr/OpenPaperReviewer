# Verification log

Done in a fresh context: yes
Web access: yes

Method of the numerical check: the markers of Figs. 2b, 2c, 3 and S3 were extracted again from `pdftocairo -svg` output with new code, calibrated on the axis ticks, and matched by gate and by the moments of each set. Spectra were recomputed by diagonalizing Eq. 1 (charge basis -30 to 30, EC/h = 200 MHz, Δ/h = 43 GHz). The reviewer's digitised files and scripts were not reused.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Beenakker 1991 | metadata | could not open (record only) | none | kept as unverified; no finding rests on it |
| C-011 | Krantz et al. 2019 | metadata | could not open (record only) | none | kept as unverified; no finding rests on it |

Valid: C-001 to C-009 (9 sources). The record lookup matched all but the year of C-006, where the arXiv preprint is dated 2024 and the journal reference 2025. C-008 carries a publisher correction, as recorded. C-009 to C-011 were named in the reference triage but missing from the table and have been added. C-005 and C-008 lacked quotations; both were added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-1 | 9 four-, 84 five-, 17 six-channel gates | 9, 84, 17 | marker count, legend removed | yes |
| B-05 | six-channel gates: five frequencies at 13, four at 1, three at 3 | 12, 1, 3, and 1 gate with no anharmonicity matched | marker match by gate | yes, wording adjusted |
| B-06, I-1 | "N-1 equal plus one" within 0.01 at 89 of 93 gates, median 0.001 | 89 of 93, 0.0009; six-channel 10 of 17 | a = [S1 + √(((k+1)S2 − S1²)/k)]/(k+1), b = S1 − ka | yes |
| B-06 | singular values 5400, 75, 0.02 MHz per unit τ | 5400, 75, 0.019; third value 0.6 to 2 at unequal points | numerical Jacobian, SVD | yes; the symmetry caveat was missing and was added |
| B-06 item 3, I-1, figure | very different sets fit "equally well", "same residual" | they fit within 1.5 MHz, not equally: RMSE 0.54 vs 0.52, 0.44 vs 0.33, 0.66 vs 0.44 MHz; several sets as quoted are not the minimum of their own fit | constrained refits with chosen values fixed | **no, corrected** |
| B-07 (new) | S1 − S2 between 0.19 and 0.47; S1 about 3.5 to 5.0 | same | from Fig. 2c markers | added |
| B-02, I-2 (old) | plotted low set misses f01 by median 45 MHz (−84 to +18); inset gate 4.276 vs 4.31 | median 49 (45 with a tighter match; −86 to +46, 23 gates); 4.275 vs 4.309 | forward model | yes; range adjusted |
| B-02 | 10 of 30 gates above 1.5 MHz | 10 | Fig. S3b | yes |
| B-02 | third channel does not lower residual at −3.64, −3.56 V | same | refit | yes |
| B-03 | at −3.46 V: 0.215 (two), 0.174 + 0.038 (three) | 0.216; 0.172 + 0.040 | refit | yes |
| B-03 | ng shift 16 MHz (f04/4), 79 MHz (f05/5) | 15, 76 | τ = (0.52, 0.25), ng 0 vs 0.5 | yes |
| C-05, I-3 (old) | S2² > S1·S3 at 107 of 110 (57 by >10%); 18 of 27 low | 107 of 110 (57); 17 of 25 | Fig. 3 diamonds | yes |
| C-05 | five negative low S3, down to −0.11 | five, −0.11 (below the plotted axis) | vector data | yes; note added |
| C-05 | pert − fit −0.42 (up to 0.89); truncation 0.14; α123−α012 off by 1.4 MHz | −0.42 (0.89); 0.13; 1.44 | Eqs. 7-9 on data and model | yes |
| C-03 | errors +0.00, −0.06, −0.14 and +0.00, −0.10, −0.25 | +0.00, −0.06, −0.13 and +0.00, −0.11, −0.26 | Eqs. 7-9 on model spectra | yes |
| C-06 | 7 of 30 low diamonds below S1²/2, 3.47 to 3.83 GHz | same | Fig. 3b | yes |
| C-07 | 61 of 112 nearer the equal curve; medians 0.21 and 0.16; curves differ by 0.01 at 8.0-8.2 GHz | 61 of 112; same medians; 0.001 to 0.03 | curve distances | yes; wording adjusted |
| B-08 | N−1 largest spread 0.001 to 0.002 for all pairs | 0.001 to 0.002 | Fig. S3a markers | yes |
| F-02 | model − data α012 +2.6 MHz, α345 −2 MHz | +2.1, −2.9 | median over matched gates | **no, corrected** |
| A-04 | 1.00, 0.69, 0.55, 0.46, 0.39 | 1.00, 0.69, 0.55, 0.46, 0.39 | one-channel Jacobian | yes |
| C-02 | EJ/EC = 48, λ = 0.051 | same | (3.93)²/(8·0.2) = 9.65 GHz | yes |
| E-01 | 5.4 µm, 1.46e6 m/s, 5.3 to 7.7 µm, 11% | same | 270/0.05; 2π·43 GHz·5.4 µm; 47.64/43 | yes |
| D-02 | Q3 S2 ≈ 5.4 | about 5.45 (figure image) | Fig. S5k | yes |

## 3. Quotations

All 29 claim texts were matched against the plain-text extraction: 19 exactly, 5 ignoring numbers and symbols (B-01, C-02, C-03, E-01, E-02), 5 not found by the script (B-03, B-06, C-06, C-08, F-02). The last five were checked by a letters-only search: B-06, C-06, C-08 and F-02 are verbatim, and B-03 is verbatim but broken by the column and page layout at "rapidly ap-proaches". Numbers in the five symbol-affected claims agree with the paper's text.

## 4. Consistency

Before the corrections no difference between blocks and synthesis table was found; `claims.json` did not yet exist and was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-07 (Critical) | S1 and S2 alone, with S1 − S2 ≤ 0.47, forbid two channels near half transmission together, so the opening is successive | no | verdict lowered (Unsupported → Partially Supported), severity lowered to Major | p. 4 and Fig. 3a-b (S1, S2, "dominated by highly transmitting channels"); a narrower form of the headline stands |
| B-06 (Major) | Fit gives the best solution; smooth trajectories | yes | none; evidence corrected | — |
| B-02 (Major) | Two channels do reproduce the data | partly | severity lowered to Minor | p. 2; supp. Fig. S3b left: refits reach the plotted residuals with the same pattern, so only numbers or inputs need correcting |
| B-03 (Major, headline) | The pattern is stated within a two-channel model and is stable | partly | verdict raised to Supported | p. 2; Fig. S3a left; Fig. 4 left; p. 5 (values model dependent) |
| B-05 (Major) | The paper says it takes the minimum passing number, and that the count is model dependent | no | severity lowered to Minor | p. 3; p. 5 |
| B-08 (Major) | The pairs are described as compensated, representative | partly | severity lowered to Minor | supp. p. 8, Fig. S3; identifiability is counted under B-06 |
| C-04 (Major) | The paper calls the moments complementary and urges caution on higher ones | yes | none | — |
| C-05 (Major, Contradicted) | Only "overall evolution" is claimed, and S3 errors are stated | no | verdict lowered to Partially Supported; Major kept | p. 4; supp. p. 6, Fig. S1: covers the trend and low frequencies, not the high-frequency violation |
| C-07 (Major) | Highly transmitting channels do dominate | partly | severity lowered to Minor | p. 4, Fig. 3b; opening pattern is judged under B-07 |
| C-08 (Major) | The collective scenarios have fixed channel number, and none follows S2 across the range | no | severity lowered to Minor | p. 4, Fig. 3b (C2-C5); p. 5 conclusions |
| D-01 (Major) | A side result, not in abstract or conclusions | no | severity lowered to Minor | p. 4; supp. pp. 11-12: inputs, error bars and count need stating |
| E-03 (Major, headline) | The paper states that the models differ in channel count and values and share the sequential evolution | partly | verdict raised to Supported | p. 5 and conclusions |
| F-02 (Major) | Higher levels test the model and the finite-length form | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Alternative channel sets said to fit "equally well"; figure panel labelled "same residual" with values that did not reproduce | Restated with RMSE values from new fits; panel (b) and caption redrawn | group_B, synthesis, figure | B-06 | no |
| 2 | Singular-value argument omitted that equal channels force degeneracy by symmetry | Caveat and values at unequal points added | group_B, synthesis | B-06 | no |
| 3 | B-07 and the other findings in section 5 | As in section 5 | scrutiny files, synthesis | B-02, B-03, B-05, B-07, B-08, C-05, C-07, C-08, D-01, E-03 | B-03, B-07, C-05, E-03 |
| 4 | α012 and α345 model-data differences misstated | +2 and −3 MHz | group_F | F-02 | no |
| 5 | Citation table incomplete, two quotations empty | Entries C-009 to C-011 and quotations added | citations.json, synthesis | none | no |

The result has no Critical finding (previously one). Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 and C-011, record matches in the reference triage only; no finding rests on them.
