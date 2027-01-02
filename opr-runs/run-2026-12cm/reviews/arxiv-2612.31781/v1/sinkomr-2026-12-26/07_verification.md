# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Kumar et al. 2013, [28] | metadata | could not open | none | stays unverified; no finding rests on it |
| C-007 | Annaorazov et al. 1996, [3] | metadata | could not open | none | stays unverified; values checked against C-001 |
| C-008 | Maat et al. 2005, [8] | metadata | could not open | none | stays unverified; slope range checked against C-001 |

Valid: C-001, C-002, C-003, C-004 (4 sources). Record lookup: six of seven matched; C-001 was flagged for a missing year, and year and venue were added. The quotations of C-001 (slopes, 12–14 J kg⁻¹ K⁻¹), C-002 and C-003 were found in the saved texts. The saved copy for C-004 was a CAPTCHA page, so the article was fetched again.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, A-06: S500 (110) position | 42.93° | 42.93–42.95° | inset ticks at 112 px per degree; maximum at pixel 618.5, half-height midpoint 621 | yes |
| I-1: lattice parameter from it | 2.977 Å | 2.977 (Kα1), 2.979 (Kα mean) | a = √2 λ / (2 sin 21.465°) | yes; Kα-mean value added |
| A-06: main-panel readings | 2.975–2.980 Å | 2.979–2.983 | (100), (111), (220) pixel centroids, 0.076° per pixel | range widened to 2.976–2.983 |
| I-1: difference | 0.21 ± 0.19%, 1.1σ | 0.20 ± 0.19%, 1.06σ | 0.006/2.983; √2 × 0.004/2.983 | yes |
| I-2: Kα separation | 0.11° | 0.112° | 2 tan 21.37° × 0.00249 rad | yes |
| A-03: predicted two-phase positions | 42.76°, 42.62° | 42.76°, 42.62° | Bragg, Kα1 | yes |
| A-05 | 0.33 ± 0.30% | 0.34 ± 0.30% | 0.010/2.983; √(0.008² + 0.004²)/2.983 | yes |
| C-03 slopes | −1.82, −1.64 | same | 20/10.975; 18/10.975 | yes |
| C-04 entropies | 2.4 from loops, 4.8 from fit only | 2.25 (41), 2.36 (43), 4.82 (79), 4.76 (78) | Δσ / (10 × slope) | 4.8 follows from either Δσ; corrected |
| I-5 with literature slopes | 4.1–5.4; 7.9–9.9 | same | 41/10, 43/8; 79/10, 79/8 | yes |
| D-02 ratios | 2.6–3.5%; 1.6–1.9% at 200 K | same; mean 3.1, s.d. 0.2 | 3.1% × Δm / grey curve, Fig. 4b | yes; ±0.2 matches the scatter |
| D-04 shortfall | 9/13, 15/22 K; 7 ± 4 K | same; T1 4 ± 4 K | Table 6 | yes |
| D-09 tilt | 380 Oe; 1.8° | 384 Oe; 1.78° | 11000 sin 2°; arcsin 0.031 | yes |
| B-01 | 27%, 4% | 26.8%, 4.4% | 15.8/59; 3.6/82 | yes |
| B-08 angle | 22° | 21.6° | atan(2.1/5.3) | yes |

## 3. Quotations

All 35 claim texts were matched against the paper text: 34 exact. B-05 was not found by the program (the sentence breaks across a hyphenated "out-of-plane" at lines 18–19); checked by hand against the Abstract, verbatim. The quotations from Secs. 4.1, 4.2 and 5 added in this phase were checked by eye against the text.

## 4. Consistency

`claims.json` was rebuilt from the blocks after the corrections; the synthesis table was updated to match, and the validator run. No mismatch was found in the draft before the corrections.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 (Critical) | Table values come from a multi-reflection refinement; the 600 °C pair differs in the same sense | yes (Al lines, other reflections); Kα-mean case added | none | — |
| A-03 | The stronger maximum is at higher angle, so it is not a Kα pair | in the block, not in the synthesis | answered with evidence: Table 2 needs 0.15° | — |
| A-04 | The abstract claims coexistence only for the 600 °C protocol, and Fig. 5a shows some FM | partly | answered with evidence: Sec. 4.1 draws the contrast | — |
| A-05 | The central values do match | yes | none | — |
| A-07 | 0.00 ± 0.13% allows expansion | no | verdict lowered (Contradicted to Unsupported); severity kept | Table 2: the interval includes a small expansion, so the table does not contradict the sentence; it does not show it |
| B-06 | The paper says the control was not measured | yes: Abstract and Sec. 5 ignore it | none | — |
| B-08 | The in-plane projection is measured directly, and wires along the normal cannot cancel it | no | verdict lowered; severity lowered | Sec. 3.3, Table 4: the small net in-plane moment (B-07) stands; attribution to wires is carried by B-06 |
| C-03 | Both maxima are the same narrow feature | no (the block said otherwise) | reason corrected; verdict and severity kept on other features and the width change | — |
| C-04 | The ratio follows from Δσ | yes | none | — |
| C-05 | γ-FeRh is visible and the residual fraction is measured | partly | verdict lowered; severity lowered | Fig. 1f, Sec. 3.2; neither the Abstract nor Sec. 5 repeats the attribution, so no conclusion changes |
| D-02 | ±0.2 is the scatter about a mean of 3.1% | no | reason corrected, confidence lowered; severity kept on the reference curve | — |
| D-03 | Δm precedes the transition and is absent at 4% residual FM | yes (no-Ni film, ratio at 200 K) | none | — |
| D-04 | "Within about 2 K" is for the broad component; the rest is within the uncertainty | no | reason added, confidence lowered; severity kept: a headline claim that holds only as "most of" is Major by the rubric | — |
| D-09 | The same sentence leaves preparation geometry open | no | verdict lowered; severity lowered; confidence lowered | Sec. 5, second half of the sentence, and Sec. 4.2: the paper states the limitation and its conclusions keep it |

Severity changes: B-08, C-05 and D-09 from Major to Minor, for the reasons in the table. Verdict changes: A-07 Contradicted to Unsupported; B-08, C-05 and D-09 Unsupported to Partially Supported.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Contradicted rested on a value whose uncertainty allows the claim | Unsupported | group_A, synthesis | A-07 | yes |
| 2 | C-03 said the two S500 maxima were different features | both are the narrow one; argument now rests on other features and width | group_C, synthesis, methods | C-03, C-04 | no |
| 3 | Said the printed 4.8 needs the fit Δσ and so the pair mixes methods | 4.8 follows from either | group_C, synthesis, methods | C-04 | no |
| 4 | Literature-slope entropies not marked as conditional | marked; broad-feature alternative added | group_C, synthesis | C-04 | no |
| 5 | ±0.2% described as exceeded without noting it equals the scatter | corrected | group_D, synthesis | D-02 | no |
| 6 | Synthesis applied "within about 2 K" to T10 | it is for the broad component | group_D, synthesis | D-04 | no |
| 7 | Defence pass | see section 5 | group_B, group_C, group_D, synthesis | B-08, C-05, D-04, D-09 | B-08, C-05, D-09 |
| 8 | Coexistence contrast and doublet intensity order missing | added | group_A, synthesis | A-03, A-04 | no |
| 9 | XRD reading range and wavelength choice | widened; Kα mean added | group_A, synthesis | A-06 | no |
| 10 | C-001 lacked year and venue; C-004 saved copy unreadable | completed; re-fetched | citations, synthesis, ref_15 | C-03, D-03 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [28] (the paper's α′/α″ assignment, A-03, A-04), [3] and [8] (the paper's bulk and epitaxial values, C-03 to C-05, checked instead against C-001). No Critical finding rests on them.
