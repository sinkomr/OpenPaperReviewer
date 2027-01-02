# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the paper, not the reasoning that produced them)
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-014 (14 sources).

Record lookup: 11 matched; C-009, C-010 and C-013 were flagged only because the reference text had no year, which was added. Quotations of C-001 to C-003, C-005 to C-007, C-009, C-010 and C-013 were found again in the downloaded texts (C-001 across a line break, checked by hand). C-004, C-008, C-011, C-012 and C-014 rest on the abstracts recorded in Phase 4; they were not re-opened, and no Critical or Major finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, C_ox/q | 1.80e13 cm-2 V-1 | 1.80e13 | 3.9 × 8.854e-12 / 1.2e-9 / 1.602e-19 | yes |
| E-03, 7 K plotted integral | (6.5 ± 0.5)e12 | 6.52e12 (envelopes 5.5-7.9e12) | own digitization of Fig. 5d | yes |
| E-03, ΔV_G between matched peaks | 0.65 V | 0.66 V | Fig. 5b, -0.28 V at 1.2e-12 A, 0.375 V at 5e-8 A | yes |
| E-03, balance between peaks | 9.2e12 | 9.3e12 | 1.80e13 × (0.66 - 0.144) | yes |
| E-03, balance, whole window | 1.07e13 (stated as the result) | 1.0-1.07e13 | depends on where the window starts; holds as an upper value | partly: restated |
| E-03, Δn_s | 4e10 cm-2 | 4e10 to 4e11 | I = q n_s μ V_ds W/L, μ = 10 to 1 | yes, small |
| E-03, 300 K balance | 9e12 | 6-9e12 | 1.80e13 × (0.58 to 0.70 - 0.232) | partly: restated |
| E-03, 300 K plotted integral | 3.6e12 | 3.61e12 | own digitization | yes |
| E-02, thermal bound | 298 meV for five decades | 298 (238 for four) | 59.5 meV × decades | yes; conditional on coverage |
| C-04, apparent D_T | 7.1e12, 4.6e14 | 7.1e12, 4.6e14 | (C_ox/q)(SS/SS_th - 1) | yes |
| D-04, thermal widths | 91 and 2.1 meV | 91 and 2.1 | 3.53 kT | yes |
| B-03, 2 k_F t | 2.5/5 and 6/12 | 2.5/5.0 and 6.1/12.3 | k_F = sqrt(π n_s) | yes |
| D-03, tail width from 45 mV/dec | about 20 meV | 19.5 meV | 45 / ln 10 | yes |
| B-03, mobility ratio at high density | several times | 1.5 to 2.7 at 1.2e13 cm-2 | Fig. 2d,e | no: corrected |

## 3. Quotations

All 30 claim texts were compared with the paper's text by build_claims.py: 28 exact. A-02 and D-04 were not matched because a hyphenated word is split across lines ("well-behaved", "thermal-window"); checked by hand, both verbatim and correctly located.

## 4. Consistency

No difference between blocks, synthesis table and claims.json after the corrections. claims.json was rebuilt from the registry and the blocks (15 Supported, 12 Partially Supported, 2 Cannot Evaluate, 1 Contradicted; 6 Major, 8 Minor, 1 Cosmetic, no Critical); build_claims.py reports no problems and validate_review.py passes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 | The label is the integral of the plotted spectrum, "approximately"; the EOT is nominal, so the capacitance of this device may be lower | partly | verdict lowered (Contradicted to Partially Supported), severity lowered (Critical to Major) | Fig. 5d label and caption (the number is the integral of the spectrum, confirmed at 6.5e12) and p. 2 ("approximately 1.2 nm", no C-V). The inconsistency is not answered, but it does not show which input is wrong, and an order-of-magnitude density (about 1e13) stands, as do the features (Fig. 5c). |
| E-02 | The model is calibrated; the 300 K spectrum need not cover the noisy low-current end | partly | answered with evidence; thermal argument made conditional | p. 10 implies full coverage, but the calibration is still not given; verdict unchanged |
| C-07 | A 5 µm wide channel averages out mesoscopic effects; a localized-state model reproduces a feature (Fig. 4f) | no | answered with evidence | — |
| F-02 | Fig. 4f shows model and data agree | no | answered with evidence | — |
| A-03 | TEM and film thickness are given (Fig. 1e) | yes, in the A-03 block | none | — |
| B-03 | The claim says only "a consistent explanation" | partly | none; densities and ratio corrected | — |
| D-03 | The sentence says the model attributes saturation to tails, and the model follows the data | no | severity lowered (Major to Minor) | conclusion p. 10 (model-based wording) and Fig. 4f; the sentence stands with the tail width stated and alternatives noted |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-03 rated as contradicting the number itself, though the capacitance is unmeasured and the order of magnitude survives | Partially Supported, Major | group_E, synthesis, claims.json | E-03 | yes |
| 2 | 1.07e13 assumed the spectrum reaches the noise floor | Lead with the matched-peak value; state 0.9-1.1e13 | group_E, 05_methods, synthesis | E-03 | — |
| 3 | 300 K balance given as one value; an unneeded plateau check overstated a bound on SS_ref | Range 6-9e12; check removed | group_E, 05_methods, synthesis | E-03 | — |
| 4 | Thermal bound said the paper does not state current coverage (p. 10 implies it) and did not note possible trimming | Restated as an indication | group_E, 05_methods, synthesis | E-02 | no |
| 5 | Mobility of the two stacks compared at different densities; "several times" | Same density, 1.5 to 2.7 times | group_B, synthesis | B-02, B-03 | no |
| 6 | Wide-channel reply not addressed | Added | group_C, synthesis | C-07 | no |
| 7 | D-03 severity | Minor | group_D, synthesis, claims.json | D-03 | severity only |
| 8 | Citation verification is all (every cited source confirmed); abstract-only access was not stated beside it | Stated in the limits | synthesis, run.json | — | — |
| 9 | Years missing from three references | Added | citations.json, synthesis | — | — |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all (five sources at abstract level).
Sources still unverified and the statements that rest on them: none. The HfO2/MoS2 band offset in E-06 is recalled, is not an opened source, and is marked so.
