# Verification log

Done in a fresh context: yes
Web access: yes

Model and effort of this pass: the run record lists Claude Sonnet 5.6 (claude-sonnet-5-6) at medium. The verifying agent's tool showed the same model id; it did not show an effort label comparable with "medium" (only a numeric setting, 1.5), so the record was left as it is.

## 1. Sources

No source has the result error or could not open. C-009 (Wang and Burke) was reached only as an abstract that is silent on the point; it is marked unverified and A-07 rests on the paper's own spectra. The record lookup flagged C-009 on the first-author string ("Wang, Y. Y." against "Yu Wang"), a formatting difference.

Valid: C-001 to C-008 and C-010 (9 sources). The quotations of C-001, C-003 to C-008 and C-010 were matched against the downloaded texts; those of C-002 and C-009 against the abstracts fetched again from OpenAlex. For C-007, the definition of skewness and its sample range were re-read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, D-02 | 28.9%, 34.4% | 29.1%, 34.5% | 41/141; 51/148 from rounded values | yes, within rounding |
| E-02 | 15.5%, 9.4% | 15.0%, 9.3% | 15/100; 9/97 from rounded values | yes, within rounding |
| E-03, I-2 | 1.15, 1.21 | 1.149, 1.205 | 0.0085/0.0074; 0.0088/0.0073 | yes |
| D-02 | 10.0× | 10.04 | 50 s / 4.98 s | yes |
| Methods Topic 4 table | MAE, r, cell counts | same | `maps.py` re-run | yes |
| Methods Topic 4, independent decode | stack MAE 0.0085/0.0076/0.0117/0.0078, constant 0.0079 | 0.0086/0.0078/0.0119/0.0079, 0.0081 | decoded from a 600 dpi page render instead of the embedded images | yes |
| Methods Topic 4, independent decode | bare MAE 0.0089/0.0078/0.0128/0.0102, constant 0.0176 | 0.0094/0.0083/0.0138/0.0105, 0.0182 | same; rounded image positions shift cells slightly | yes, to about 0.001 |
| D-03 | r 0.68→0.80, 0.41→0.72, 0.36→0.50 | same | `maps.py` | yes |
| D-04, I-2 | top-fifth overlap 0.18, 0.23 | 0.20, 0.23 (render, ties randomised) | chance 0.20 | yes |
| E-02, synthesis §4 | 3×3 Direct 0.0100 against C3 0.0078 | 0.0101 against 0.0079 | first pair came from different pixel sets (Fig. 3 and Fig. 4 masks) | corrected |

Checks of the reanalysis itself: the embedded images were matched to their positions on pp. 12 and 14, confirming the map-to-label assignment; the periodicity of the grid lines gives 29×28 (bare) and 24×21 (stack); the reference maps of Figs. 3a and 4a agree cell by cell (mean difference below 0.0001); colour matching stays within the script's tolerance. Colour scales start at zero, so values below zero would be clipped. Interior-pixel and 3×3-averaged scores were added (Methods, Topic 4).

## 3. Quotations

All 32 claim texts were compared with the paper's text: 28 matched mechanically. A-03, A-06, B-01 and F-04 did not match only because of line-end hyphenation or a page break; checked by hand, they are verbatim and correctly located.

## 4. Consistency

Before corrections, the blocks and the synthesis table agreed on verdict, severity and confidence. `claims.json` was built from the registry and the blocks after the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-05 | [25] calls its statistic 2D-band skewness, a measure of asymmetry, and separates AB from ABC with it, on flakes down to three layers | partly | answered with evidence: the definition is of the intensity values, not of Eq. 1; "other material" narrowed to "mostly thicker samples" | — |
| B-01 | Lui and Cong show the line shapes differ; Fig. 5b shows low- and high-skewness mean spectra differ; the bare flake has domains | yes | none | — |
| D-04 | The wording is hedged; "approximate" locations tolerate pixel scatter; the reference is noisy; the stack's high corner is retained | no | severity lowered Major → Minor, block narrowed | p. 11 "may still provide useful spatial information"; p. 17 "representative maps retained broad spatial features, suggesting potential utility for preliminary screening". The conclusion stands with a caveat that the stacks are weaker: after 3×3 averaging the displayed stack keeps a large-scale trend |
| E-03 | The claim is only that mean MAEs are close to repeatability MAEs, and they are | partly | verdict changed Partially Supported → Supported, severity removed; the constant-map caveat is kept and judged under G-02 | p. 13 "the mean MAEs of C3 are close in magnitude to the respective mean high-S/N repeatability MAEs"; p. 5 sets this as the criterion. The missing null model is a missing control, not a fault in the stated comparison |
| G-02 | "Potential route", not a demonstration; integration per point is ten times shorter; errors are near repeatability | yes | none: no passage scores any ABA/ABC decision; block now states the constant-map result | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 judged a wider claim ("good enough") than the one quoted | Supported, no severity, High | group_E, synthesis | E-03 | Partially Supported → Supported |
| 2 | D-04 rested on an exact-pixel overlap and was rated Major | added averaged overlap, noise caveat, hedged wording; Minor | group_D, synthesis | D-04 | no (severity Major → Minor) |
| 3 | I-2 was headed by the MAE claim | re-anchored on G-02; interior-pixel and averaged results and the low-contrast reading added | synthesis, group_G | G-02 | no |
| 4 | "All displayed values are positive" is forced by colour scales starting at zero | reworded | group_B | B-01 | no |
| 5 | [25]'s samples described as other material; value range "1.6–2.6" | 3–22 layers and graphite, mostly thicker; about 1.6–2.4 | group_A, ref_25 | A-05 | no |
| 6 | Filtering baseline and C3 compared on different pixel sets | common pixels: 0.0101 against 0.0079 | group_E, methods, synthesis | E-02 | no |
| 7 | "Nearly uniform apart from the upper-right corner" | a few left-edge pixels also stand out | synthesis caption | D-04 | no |
| 8 | Quotation for [25] dropped an exponent | replaced by an exact fragment | ref_25, citations | A-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Wang and Burke), cited for the PDMS background in A-07; the claim rests on the raw spectra of Fig. 3c. Sources of the core checklist cards are cited by card only and no finding rests on them.
