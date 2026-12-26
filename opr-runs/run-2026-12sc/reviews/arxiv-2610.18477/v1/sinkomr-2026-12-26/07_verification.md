# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open. Records of all seven were looked up with `verify_citations.py` (7 matches; correction notice on C-004, content not opened). All seven quotations were matched mechanically in the arXiv copies, and the statements the review attaches to them were reread there for C-003, C-004, C-005, C-006 and C-007.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources), all read as arXiv versions.

## 2. Numbers

Recomputed with code written in this phase (charge basis |n| ≤ 30 for Eq. (D1); three-mode diagonalisation for ZZ). Figure values were re-read from page 4 rendered at 700 and 900 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, A-03: α_c/2π at 0.460 | -0.23 GHz; variants -0.34 to -0.19 | -0.23; variants -0.41 to -0.10 | Eq. (D1), E_J/h = I_c/(4πe) = 58.6 GHz, f01(0.5) = 4.00 GHz; added fits with the resonance at 0.47 or α_c(0.5) = 703 MHz | central value yes; range widened |
| A-02: sign change | near 5.0 GHz, Φ/Φ0 ≈ 0.470 | α_c = -0.03 at 5.04 GHz | same | yes |
| A-02: sign at 5.55 GHz | negative | -0.07 to -0.53 GHz | scan α_J 0.40-0.49, E_J/h 10-250 GHz | yes, for all |
| A-05 | 703 MHz needs α_J = 0.450 | 0.647 (0.443), 0.703 (0.450) | same | yes |
| E-01: collision at mean frequency | 5.47-5.49 GHz, 60-80 MHz below band | 5.46-5.51 GHz, 45-90 MHz below | 2f_c + α_c = 10.764 GHz | range widened |
| E-01: top of allocation | at or inside the edge | 10-60 MHz inside | 2f_c + α_c = 10.94 GHz (mean 5.47 = 5.55 - 0.4315 + 0.3515) | yes, stronger |
| B-06: ζ^(2) | 1.03 MHz | 1.03 MHz | Eq. (C18): 2 × 7.5² × (1/352 + 1/158) | yes |
| B-06: model ζ at Φ = 0 | 0.1-0.5 MHz | 0.12-0.67 MHz | 5 levels per mode, with and without counter-rotating terms, g_ic constant or scaled | range widened |
| B-06: plotted terms | ζ^(2) 13, ζ^(3) -8.5, ζ^(4) 1.4 MHz | 13.2, -8.4, 1.34 | Fig. 2(f), 900 dpi | yes |
| B-02: g_eff at 0.460 | 9 ± 2 MHz | 9.6 ± 1.5 MHz | Fig. 2(i) inset data points at 0.4594 and 0.4610 | yes |
| B-02: g_eff at 0.464 | about 15 MHz | no data point; 16 MHz at 0.4626, curve about 19 MHz | Fig. 2(i) inset | no; corrected |
| B-02: exchange zero; g_eff(0) | 0.43; 3.8 MHz | 0.429; 3.8 MHz | Fig. 2(i) | yes |
| B-01: ζ zero; at 0.460 | 0.464; -0.8 MHz | 0.4643; -0.86 MHz | Fig. 2(f) inset | yes |
| I-1: ζ at 0.43 | +1.4 MHz | about +1.3 MHz | Fig. 2(f) | yes |
| B-04 | minimum about -1 MHz, maximum about 10 MHz | -0.9, 10.0 | Fig. 2(f) | yes |
| Random: C-03 | 13%, 15% | 13.2%, 14.9% | 20 ns/(3 T1) = 0.038%, 0.026% over 0.289%, 0.174% | yes |
| Random: D-01 | 0.77% | 0.768% | 0.75 × (1 - 0.9472/0.9570) | yes |
| Random: B-05 τ_eff | about 40 ns | 38 ns | 0.25/6.5 MHz | yes |
| Random: D-01 IRB bound | about 6% | 5.7% | first branch of Eq. (5) of C-001 | yes |
| Random: A-06 | C_Σ ≈ 76 fF | 75.7 fF | e²/(2h × 256 MHz) | yes |

## 3. Quotations

All 29 claim texts were compared with the plain-text extraction by `build_claims.py`: 22 exact, 6 as words only (A-04, A-05, B-03, B-04, B-08, E-01), 1 not found (D-02). All seven were checked by hand against the text: each is verbatim, and the differences come from line breaks and symbols.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated to match the changes below. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (Critical) | "≃ 0.46" covers 0.455; 9-19 MHz is small beside 96 MHz detuning and below the gate region; swap and Ramsey axes may be offset | partly | answered with evidence; stays Critical: at 0.455 g_eff is 4.6 MHz, above its zero-flux value, with ζ ≈ -0.8 MHz; both panels put the resonance near 0.47; detuning is not suppression by the coupler | — |
| E-01 (was Critical) | Fig. 4(b) is a design study; the cell's collision still lies below the band; no claim of the title or abstract rests on it | partly | severity lowered to Major; headline flag set to no | Abstract (no collision or scalability claim) and Sec. V (ω̄q of the representative cell): the Phase 2 headline test is title and abstract, and at the device's mean frequency the model collision stays 45-90 MHz below the band, so the conclusion survives only in that much weaker form |
| B-01 (was Major) | The idle point is the zero crossing itself (0.464 rounds to 0.46), so the -0.8 MHz read at 0.460 is not the idle value | no | verdict raised to Supported; missing residual value kept as a note | Sec. III B ("the inset resolves the zero crossing near Φext/Φ0 ≃ 0.46. This point is used as the low-crosstalk idle region") and Fig. 2(f) inset: the claim is that Ramsey data identify the zero, and they do |
| E-03 (was Major, blocked by E-01) | The sentence is about any positive coupler anharmonicity, not this device | no | verdict raised to Supported; block on E-01 removed | Sec. V, ω_col = ω̄q - α_c/2 and Fig. 4(b): the "can" statement follows for any positive α_c at the collision |
| A-02 (Major) | Table I's coupler (4.03 GHz) has positive α_c; the spectrum is positively anharmonic over part of its range | yes | answered with evidence; unchanged: idle and gate biases are not there | — |
| A-03 (Major) | The coupler idles near 4.03 GHz; a different circuit fit could give positive α_c | partly | answered with evidence: Sec. IV B and Fig. 4(c) put the idle above the qubits; sign at 5.55 GHz is negative for all fits tried | — |
| B-04 (Major) | -5.2 MHz comes from a scan not plotted, or is a typo | yes | unchanged: the text calls it the broad scan and repeats it in Sec. VI | — |
| B-06 (Major) | App. C 3: numerical diagonalisation is needed near resonance | no | answered: the mismatch is at Φ = 0, far from resonance | — |
| B-07 (Major) | App. C 3: positive α_c changes d_c and lets both conditions be optimised | no | answered: general algebra; this device's α_c at idle is negative | — |
| F-03 (Major) | CZ and single-qubit data demonstrate feasibility | yes | unchanged: the low-interaction half is narrowed by B-02 | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-01 read the idle bias as exactly 0.460 | Verdict Supported, severity none | group_B, synthesis | B-01, F-03 | yes: Partially Supported/Major to Supported |
| 2 | E-01 rated Critical and headline | Severity Major, headline no | group_E, registry, synthesis (I-2 moved to Major) | E-01 | no; severity yes |
| 3 | E-03 judged a general statement by the device value | Verdict Supported; dependency removed | group_E, registry, synthesis, methods | E-03 | yes: Partially Supported/Major to Supported |
| 4 | g_eff at 0.464 given as 15 MHz; uncertainty of the 0.460 value | 16 MHz at 0.4626, about 19 MHz on the curve at 0.464; 9.5 ± 1.5 | group_B, synthesis, extraction | B-02 | no |
| 5 | α_c, collision and model ZZ ranges too narrow | Widened; robustness scan added; "at or inside" became "inside" | group_A, group_E, group_B, methods, synthesis | A-02, A-03, E-01, B-06 | no |
| 6 | Replies from App. C 3 and Table I not addressed | Added | group_A, group_B | A-02, A-03, B-06, B-07 | no |
| 7 | 703 MHz matches α_J = 0.450, not Table II's 0.443 | Noted | group_A, synthesis | A-05 | no |
| 8 | Draft statements on verification | Statuses confirmed; line set to all | citations.json, synthesis, run.json | — | no |
| 9 | Figure crop cut the bottom of the x-axis labels | Re-cropped from a 900 dpi render | figures/fig2_f_i.png | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: all sources were read as arXiv versions; the published correction to C-004 was not opened. Reference [40] of the paper was not opened and no statement of the review rests on it.
