# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's output, not its reasoning or scripts)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-014 (14 sources). The record lookup matched all 14. Quotations of the full-text sources were matched against the saved copies; the abstracts of C-007, C-008 and C-009 were reopened through OpenAlex. The quotation for C-011 was about pockets and did not show the "Dirac points" the synthesis attributes to it; the source does report them, and the quotation was replaced.

## 2. Numbers

Points were re-extracted from the vector drawing of Figs. 5, 6(b) and 7 with new code.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, I-2: SdH global fit | α 0.219, 0.208, 0.197; β 0.134 me | 0.219, 0.208, 0.198; β 0.133 | shared F, m, TD, phase, amplitude; quadratic background per temperature; 5–14 T | yes |
| E-01, independent of a global fit | α about 0.2 me | 0.213–0.225, 0.203–0.206, 0.192–0.193 | amplitude at each T in three narrow 1/B windows, fitted with x/sinh x at the window field | yes |
| Topic 1: other backgrounds and windows | α changes ≤ 0.002; 5–9 T gives 0.235, 0.216, 0.203 | ≤ 0.002; 0.233, 0.216, 0.203 | orders 0, 2, 4; 8–14 and 5–9 T | yes |
| E-01: field needed for Table II | 12.3–12.6 T | 12.32–12.63 T | Fig. 6(b) points fitted with m fixed, B free | yes |
| E-01: FFT of Fig. 5 against Fig. 6(b), rms | x = 0.64: 0.007; 0.01 and 0.30: 0.061, 0.056 (5–14), 0.010, 0.016 (8–14) | 0.007; 0.062, 0.057; 0.016, 0.018 | peak heights, one scale factor | yes, within implementation differences |
| I-2: weighted field for x = 0.64 | 9.8 T | 9.9 T (x = 0.01: 9.2; x = 0.30: 9.5) | Eq. 1 simulated over 5–14 T | yes |
| I-2: refit below Table II | 12–23 % | 12, 12, 23 % (α); 12 % (β) | (Table II − refit)/Table II | yes |
| E-03: all α below Fig. 9(b) by | 6–26 % | 6–23 % | 0.219/0.249, 0.208/0.237, 0.197/0.257, 0.237/0.298, 0.306/0.327, 0.320/0.385, 0.338/0.413 | no, corrected |
| E-02, I-2: dHvA α | 0.237, 0.306, 0.320, 0.338 me | 0.237, 0.31–0.32, 0.315–0.32, 0.34 | three-orbit global fit, backgrounds of order 2–6 | yes (with second order my y = 0 value is 0.328, not 0.302; inside ±0.04) |
| F-03: vF, plotted masses | (2.45 ± 0.44)×10⁵ m/s, intercept −0.02 ± 0.5 | same | line through 1/m against 1/kF, kF = √(2eF/ħ) | yes |
| F-03: vF, refitted masses | (3.4 ± 0.6)×10⁵ m/s, −0.6 ± 0.7 | same with refitted F (126, 172, 217, 223 T); 3.25 ± 0.57 with Fig. 9(a) F | same | yes; wording now says refitted frequencies |
| B-02, I-5: refitted TD | 2.0, 2.9, 4.85 K | 2.0, 3.0, 5.2 K | same global fit | approximately; now "about 2, 3 and 5 K" |
| B-03, I-5: ρ(300 K)/ρ(2 K) | 7, 2.4, 1.4, 3.8, 1.5, 7.7 | same | inverse of Fig. 3(a) readings | yes |
| A-01: density of the Y compound | 8.29 g/cm³ | 8.288 | 1364.4/(273.359 × 0.60221) | yes |
| D-03: Ta slopes | 69 T, 69 T | 69.3, 69.3 | 20.11/0.29, 23.57/0.34 | yes |
| D-04: rise of Fα | 38 % | 37.6 % | 172/125 − 1 | yes |

## 3. Quotations

All 36 claim texts were matched against the plain text: 35 exact. F-03 did not match because of the ħ glyph; it was compared by hand and the glyph was made the same. The plain-text extraction splits the Conclusion across pages; its last sentence (Sec. V, p. 11) does restate the change to "non-relativistic massive particles at smaller Fermi surface volumes", so F-04's location and headline flag stand.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks after the changes. The synthesis table and headline table were updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-04 (Critical) | Sec. III says only that m is mostly constant below 125 T; in the review's own refit the method offset is small and m(F) is shallower at low F | partly | answered with evidence; verdict and severity kept. Refit has no saturation, only three Ta-series points, one below 100 T, from different compounds | — |
| E-01 | Another field window would give the tabulated masses | yes, for x = 0.64; the gap for x = 0.01 is smaller (12 %) | block now says so; verdict and severity kept, since a fit needing no field and narrow-window fits agree | — |
| E-03 | The paper itself states the flat part and the β and γ exceptions; the α correlation holds, even better after refit | partly | kept Major (headline; masses and range of validity change); Ta-series behaviour in the refit added | — |
| F-01 | The abstract says only "suggests"; ARPES shows Dirac points | yes | none | — |
| F-02 | Mass varies with F, which a single parabolic band forbids | yes | none | — |
| B-02 | Oscillations survive to x = 0.64; "minimal" is relative | yes | none; a headline claim narrowed is Major | — |
| D-05 | Fig. 9(a) shows the step and the CDW samples have spectra | yes | none | — |
| B-03 | The paper already says quality varies | no | severity lowered to Minor, headline no | Sec. III and Fig. 4 caption (y = 0, x = 0.08 lower quality); the abstract's quality claims are A-03 and B-02 |
| C-05 | "First-order" refers to the parent instability, and the text hedges the y boundary | no | severity lowered to Minor, headline no | Sec. III ("broadened and/or becomes first order"), Fig. 10 caption ("suggests"); the abstract's claim is suppression (C-01), which stands |
| E-05 | The wording is "consistent with", and deviations are discussed | no | severity lowered to Minor | Sec. III ("could be present", causes listed, second technique asked for); abstract and conclusion do not rest on the phases |
| F-03 | The fit is offered conditionally | no | severity lowered to Minor | Sec. III ("If this is indeed from a linear dispersing Dirac point"); vF is in neither abstract nor conclusion, and the Dirac reading is judged in F-01 |
| D-04 (Contradicted) | "Minimal" is meant per unit y, compared with the CDW end | partly | verdict lowered to Partially Supported, Minor, confidence Medium | Sec. III, the sentences that follow (changes concentrate between y = 0.25 and 0); the comparison holds per unit y |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Range "6–26 %" | 6–23 % | group_E | E-03 | no |
| 2 | Refitted TD quoted to more precision than it reproduces | about 2, 3 and 5 K | group_B, synthesis | B-02 | no |
| 3 | E-03 said no correlation along the Ta series, though the refit rises | limited to tabulated values | group_E | E-03 | no |
| 4 | F-04 did not state what the refit does to the authors' case | added | group_F | F-04 | no |
| 5 | Severity and headline ratings (Section 5) | B-03, C-05, E-05, F-03 to Minor | registry, groups, synthesis | B-03, C-05, E-05, F-03 | severity only |
| 6 | D-04 rated Contradicted | Partially Supported | group_D, synthesis | D-04 | yes |
| 7 | C-011 quotation did not show Dirac points; synthesis omitted that they are massive and below the Fermi level | quotation and sentence changed | citations.json, synthesis | F-01 | no |
| 8 | E-01 did not separate the gap for x = 0.01 from that for x = 0.64 | added | group_E | E-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-007, C-008 and C-009 were read as abstracts only; the findings that use them are Minor.
