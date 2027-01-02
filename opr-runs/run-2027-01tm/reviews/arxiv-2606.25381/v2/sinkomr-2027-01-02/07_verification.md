# Verification log

Done in a fresh context: yes
Web access: yes

Source texts were read from the copies opened for the review in this run. Records were looked up with `verify_citations.py` (7 of 7 match), and each recorded quotation was matched mechanically against its source text (7 of 7 found). Figure values were re-extracted from the vector graphics of Figs. 4 and 7 with new code, and refitted.

## 1. Sources

No source had a result of error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-007 (7 sources). C-007 was read at abstract level, which covers the statement it is cited for.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, Topic 3: 1/q^2, constant baseline, 40-125 K | 0.95, 0.89, 0.97, 0.93 | same | least squares, Eq. (1) + constant, amplitude >= 0 | yes |
| Topic 3: no baseline, 40-135 K | 2.66, 2.29, 1.94, 1.47, 1.30 | 2.66, 2.29, 1.94, 1.46, 1.31 | as above, no constant | yes; differs from the paper at 125 and 135 K |
| Topic 3: linear baseline, 40 K | 1.05 | 0.95 | 1.05 is the reciprocal, negative-amplitude solution | no, corrected |
| D-03: agreement with paper at 40-110 K; rms | "reproduces" | yes at 40-110 K, not at 125 K (1.46 vs 1.02) | Fig. 4b markers | narrowed |
| D-04: trough/peak | 1.2, 1.4, 1.6, 1.7 | 1.18, 1.40, 1.59, 1.74 | minimum over maximum from the offset zeros | yes |
| E-02: constant-width chi-square | 5.1 for 13 | 5.08 | weighted mean 1.63; error half-bars 0.125-0.38 | yes |
| E-02: Eq. (2) refit at 40 K | 0.84 +/- 0.1 | 0.76-0.84 +/- 0.45-0.64 | weighted fit, errors taken as absolute; paper's dashed curve reads 0.99 | uncertainty corrected |
| E-04, Topic 4: continuation of solid fit | 1.41 THz | 1.41 | Eq. (4), three terms, hf/k = 48 K | yes |
| E-04: refits above 120 K | 1.08-1.2 THz | 1.09 (two terms), 1.25 +/- 0.21 (three), 1.49 +/- 0.38 (three, >= 130 K) | least squares on Fig. 4d points | range widened |
| E-05: deviation | 0.53, 0.31, 0.1-0.2 | 0.53, 0.31, 0.10-0.35 | 1 - 0.977/f_anh | range corrected |
| E-06: feature at 120 K | none in f0 or width | f0 break 70-105 K; width break 115-130 K | two-line fit with free breakpoint | no for the width, corrected |
| E-03: e-ph factor | 0.29, 0.10, 0.07 | 0.29, 0.10, 0.07 | tanh(hf/4kT) | yes |
| C-02: Hagen-Rubens R at 0.1 THz | about 0.9 or more | 0.98-0.99 | 1 - (8 eps0 omega/sigma)^0.5, sigma 10^5 to 5 x 10^5 S/m from Fig. 8 of C-003 | yes (conservative) |
| B-05: penetration depth | order micrometres | 0.7-3 um | c/omega_p, unscreened and screened | yes |
| D-07: width units | 2 pi g = gamma | 1.82 vs 1.75 at 40 K | 2 pi x 0.290 | yes |
| A-02: gap at 4.2 and 120 K | -40, +2 meV | -40.0, +1.7 | formula as restated in C-002 | yes |
| A-02: effect of x +/- 0.005 | several tens of kelvin | about 6 K | dEg/dx = -0.68 eV, dEg/dT = 0.55 meV/K | no, corrected |
| Topic 2: Im sigma dip widths, 40-150 K | 0.13-0.33 THz | 0.12-0.24 THz | half-depth width, Fig. 7 points; baseline-dependent | roughly; factor near 2 at 40 K holds |

## 3. Quotations

All 36 claim texts were compared with the `pdftotext` output by `build_claims.py`: 31 exact, 1 as words only (D-05), 4 not found (C-02, F-02, F-03, G-02). Checked by hand: all five are verbatim; the differences are line-break hyphenation, "1THz", or an equation falling inside the sentence.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis appendix and headline table were edited to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01 | [23] is another composition and temperature; [27] puts a branch assigned to SV modes near 1 THz | partly | verdict lowered: Contradicted to Unsupported | Sec. I and App. E cite [23] (x = 0.30) and [27]; neither measures this composition, so the factor of two casts doubt without contradicting |
| D-02 | the sentence refers to 220 K, which is single-peaked; the up-down feature grows on cooling | no | verdict and severity lowered: Contradicted/Critical to Partially Supported/Major | Sec. III ("i.e., 220 K"), Figs. 3c, 6, 4a: the narrower statement holds |
| D-04 | Fig. 4b shows the step, and the fits follow the data | yes (refits) | confidence High to Medium | — |
| E-02 | widths above Tp rise smoothly; below about 125 K they flatten; the paper's extrapolation reads 0.99 | partly | answered with evidence; confidence High to Medium | — |
| E-04 | softening is defined against the anharmonic baseline, and every extrapolation lies above f0 at 40 K | partly | verdict lowered: Contradicted to Unsupported | Sec. III and Fig. 4d inset define softening relative to f_anh, so rising f0 alone does not contradict it |
| E-05 | any baseline gives a shortfall | yes (size) | range corrected | — |
| E-06 | the widths turn near 120 K | no | verdict lowered: Contradicted to Unsupported | Fig. 4c: central values turn near 125 K, within errors |
| E-07 | softening plus width anomaly plus surface mode | yes, D-01, E-02, E-04 | none | — |
| E-08 | the frequency stays finite, so no instability | partly | verdict and severity lowered: Unsupported/Critical to Partially Supported/Major | Fig. 4d: frequency finite and rising at all temperatures, so that part of the sentence holds |
| E-09 | a Fano shape needs a continuum | yes: continuum and mode unidentified | confidence High to Medium | — |
| F-01 | several observables change near 120 K | yes | none | — |
| B-04 | Fig. 2d and its inset show the slope change clearly | yes: visible, but one run, no errors | none; Major kept for the caption's use of it to identify the transition | — |
| B-05 | Hall density rises on cooling in [18] | no | answered with evidence: those carriers are bulk | — |
| C-02 | "Hagen-Rubens-like" is qualitative and the reflectance is relative (App. B) | partly | verdict lowered: Contradicted to Unsupported; Major kept | App. B: relative to 240 K, so the level cannot be tested against the law |
| C-04 | carriers and reflectance change on cooling | yes: bulk transport | none | — |
| D-03 | the fits follow the shape | yes | text narrowed | — |
| D-06 | the feature grows on cooling only in x = 0.23 | partly | answered: presence does not follow the phase; growth noted | — |
| E-03 | the combined curve follows the flattening | yes: so does a constant within errors | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "No change at 120 K" in widths | central values turn near 125 K, unresolved | group_E, group_F, synthesis | E-02, E-06, F-01 | E-06 yes |
| 2 | Softening called contradicted | unsupported; extrapolation range widened to 1.1-1.5 THz | group_E, synthesis, methods | E-04, E-05 | E-04 yes |
| 3 | Eq. (2) refit uncertainty too small | 0.8 +/- 0.4 to 0.6; paper's own 0.99 added | group_E, synthesis | E-02 | no |
| 4 | D-01, D-02, C-02, E-08 rated more strongly than the paper allows | see section 5 | groups C, D, E, synthesis, ref_23, ref_27 | D-01, D-02, C-02, E-08 | yes |
| 5 | No-baseline refit said to reproduce the paper generally | only at 40-110 K | group_D, synthesis, methods | D-03, D-04 | no |
| 6 | Linear-baseline value at 40 K | 0.95; figure redrawn, and the unreliable no-baseline point at 150 K removed from panel (b) | methods, figures | D-04 | no |
| 7 | Composition sensitivity of the model Tp | about 6 K | group_A | A-02 | no |
| 8 | Carrier density rise on cooling not mentioned | added | group_B | B-05 | no |
| 9 | Citation verification recorded as partial with every cited source confirmed | all; the unopened [39] is no longer used as support | synthesis, run.json, group_E | E-01 | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources the review relies on. The paper's other references were checked for record only. Benchmarks marked as judgement or textbook knowledge in the methods file rest on no opened source.
