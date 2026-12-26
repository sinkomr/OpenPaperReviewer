# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. Records of all 14 entries were looked up (`verify_citations.py`): 14 match. The quotations of C-001–C-010 and C-012–C-014 were matched mechanically against the text read in Phase 4.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Merchant et al., PRB 63, 134508 | metadata | could not open (no new search in this phase) | — | stays unverified; no finding rests on it |

Valid: C-001–C-010, C-012–C-014 (13 sources). C-001: the shared maps and traces (its Fig. 1f,g and Fig. 2a–d; here Fig. 1e,f and Fig. 2a–d) were compared again on page images and agree by eye; the paper's reference list does not contain it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | ν ≈ 7.0–7.2 | 7.03–7.17 | n·(h/e)/B, n = 1.02–1.04×10¹⁶ m⁻², B = 6 T | yes |
| F-07 | 1.5 kΩ ≈ h/17e²; ν = 18; 4.2 kΩ ≈ h/6e² | 17.2; 17.99; 6.1 | 25 813 Ω / R; 0.87×10¹⁶×4.136×10⁻¹⁵/2 | yes |
| D-03 | slope 0.12 kΩ/K | 0.12 | (0.68 − 0.20 kΩ)/4 K, Fig. S10 left | yes |
| E-05 | ν ≈ 11–17 at 2–3 T | 11.0–16.5 | n = 0.8×10¹⁶ m⁻² | yes |
| Section 4 | ξ ≤ 10 nm at 3 T | 10.5 nm | √(Φ₀/2πB), Φ₀ = h/2e | yes |
| Section 4 | period ≈ 16 nm | 15.8 nm | √(2/(√3·n_CDW)), n_CDW = 0.46×10¹⁶ m⁻² | yes |

## 3. Quotations

All 49 claim texts were matched by `build_claims.py`: 47 exact, 2 not found by the plain match (B-09, Methods; F-03, Main text pp. 6–7). Both were checked by hand: the difference is page and line breaks in the text layer. Other quotations in the synthesis were not all matched one by one.

## 4. Consistency

Verdicts, severities and confidences were carried from the blocks into Appendix A and `claims.json`; `validate_review.py` passes.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-01 | The earlier preprint is the same group's own report; "first" is about priority over others | partly | none; a reader may rate this Minor, but the sharing of data with an uncited preprint leaves the paper's novelty statement needing change | — |
| B-04, B-10 | Re-entrance to a distant integer with no moiré is explained by a crystal | yes (alignment not stated) | none | — |
| D-02 | Fig. S4c adds a point followed in field | no | point added; severity kept, "throughout" still not shown | — |
| D-03, F-04 | Fig. S10 shows no loop; a 0.4 K lag would be visible there | no | answered: S10 does not probe below 1 K, and shows at most a small same-sense offset | — |
| E-05 | Fixed points are resistive at 0 T and superconduct at finite field, up to about 3 T, beside quantized states | no | verdict raised to Supported; continuity with a zero-field phase kept as a note (a missing control) | Figs. M7c,d, S4b, 3b: these show what the sentence states; it does not say the phase is disconnected from every zero-field superconductor |
| E-06 | Same | no | verdict raised to Supported | Figs. 1d, M7c, S4b: no zero-field zero resistance inside the outline; S2b shows it only at finite field |
| F-01, G-04 | Shared resistive precursor, S5 dips, hysteresis | yes | none | — |
| F-03 | Edge cuts in Fig. S5 show negative values; Fig. 4b axis stops at zero | partly | wording corrected; severity kept, since the coexistence argument uses these dips | — |
| F-07 | Zero dV∥/dI at this density (Fig. 4a,c) and quantized plateaus (Fig. 2a–d) identify the state; the mismatch may lie in Fig. 3b | no | severity lowered to Minor | Fig. 4a,c and Fig. 2a–d: the current-driven transition and the existence of re-entrant states stand; only the Hall scale of Figs. 3b/4c needs explaining |
| C-05 | Re-entrant states appear only above 2n_CDW (Fig. 2e) | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-05, E-06 lowered for a claim of disconnection the paper does not make | Supported; issue I-5 removed, others renumbered | group_E, synthesis, methods, claims.json | E-05, E-06 | yes (Partially Supported, Major → Supported) |
| 2 | F-07 rated Major; Fig. 3b's offset from h/νe² elsewhere not mentioned | Minor; moved to section 4 with its figure | group_F, synthesis, methods, claims.json | F-07 | severity only |
| 3 | "dV∥/dI never below zero" in Fig. 4b,c, whose axis stops at zero | restricted to currents above the critical current | group_D, group_F, synthesis | D-02, F-03 | no |
| 4 | Fig. S10 described as unable to reveal a small lag, without saying it would reveal a 0.4 K one | both stated, with the temperature range | group_D, synthesis | D-03 | no |
| 5 | Superconductivity "to 3 T"; the 3 T trace does not reach zero | "to 2.5 T, partial downturn at 3 T" | group_E, synthesis | E-05, E-07 | no |
| 6 | D-02 omitted Fig. S4c | added | group_D, synthesis | D-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (reference [86], BKT); background and reference check only.
