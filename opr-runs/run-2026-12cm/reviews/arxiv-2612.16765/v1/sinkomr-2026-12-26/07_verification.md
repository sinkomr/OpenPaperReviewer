# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error or could not be opened at the level recorded. Records: `verify_citations.py` gave 8 matches for C-001 to C-009; JCGM 100 (C-010) was found by identifier. Quotations of C-002, C-003, C-005, C-006 and C-008 were found in the Phase 4 copies; C-001, C-004 and C-009 were re-read as abstracts from api.crossref.org.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009, C-010 (9 sources). C-010 was cited in Phase 5 without an entry and was added. C-001 supports only what its abstract says; the review states that it does not settle which preconditioning voltage [4] used.

## 2. Numbers

Read again from the PDF's vector objects with pdfplumber (a route separate from the SVG extraction), after viewing pages 4, 6, 7, 14 and 15 rendered at 300 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, I-3, offset sweep | V_IF 0.98-0.66; V50% 0.89, 0.93, 0.95, 0.87, 0.76 V | 0.98, 0.93, 0.85, 0.76, 0.66; 0.89, 0.93, 0.95, 0.87, 0.76 | marker centres against axis ticks, Fig. 2b | yes |
| C-11, I-3, V_BI sweep | 0.95 to 0.96 V for 1.1-1.4 V | 0.949 to 0.963 V | Fig. 2c markers | yes |
| B-08 | MAE 77, bias -40, RMSE 103 mV, 70 % | 76.8, -40.4, 103.4, 70.3 % | 182 points of Fig. S1b | yes |
| C-02, I-1 | 0.070, 0.180, 0.069, 0.033 mA/cm^2 | same | Fig. S2c | yes |
| D-02, I-1 | J/J0 0.36 at 5 ms; charge 0.55 | 0.35; 0.55 | Fig. S2b curve, integrated to its end at 31 ms | yes, within reading error |
| D-01, I-1 | ±0.09 V: no BCP +1.5 to +0.3; no SAM -4.3 to -7.0 % | same; reference +1.1 to +0.1 % | P_max of the pulsed curves two steps either side of the red one, Fig. 4 | yes |
| C-07 to C-10, I-4 | 836±72, 769±53, 698±43, 337±39 mV; differences 67±38, 138±34, 71±29 mV; p 0.13, 0.006, 0.04 | 835.6±71.9, 768.7±52.5, 697.8±42.9, 337.3±38.9; same differences; p 0.126, 0.0065, 0.037 | Fig. 3e points; Welch error; all label permutations | yes |
| C-08, global-peak rule | 1.14 and 1.29 V; no-BCP 707 mV | 1.14, 1.29 V; 706 mV | half height from the highest σ_app, Fig. S4 curves | yes |
| C-08, I-4, stack mean under that rule | 0.97 V | 0.96 V | (0.854+0.783+0.745+1.136+1.285)/5 = 0.961 | no; corrected |
| D-03, D-07, D-12 | +0.12±0.18, -5.74±1.26, +1.17±0.24, -0.35±0.81 % | same | Fig. 4e points | yes |
| D-08 (Contradicted) | V_oc 1.032/1.012 V, FF 0.80/0.76, ln-ratio V 0.020, J -0.030, FF 0.058 | 1.032/1.012, 0.803/0.758, 0.020, -0.029, 0.058 | ln(19.65/18.73) = 0.048 = sum of the three | yes |
| D-06 | J_sc 43 %, FF 34 %, V_oc 23 % | same | ln-ratios 0.274, 0.222, 0.149 of 0.645 | yes |
| Methods, topic 4 | 1.28e-9 S/cm | 1.28e-9 | 1.602e-19×2×4e-8×1e17 | yes |

## 3. Quotations

All 44 claim texts were matched against the paper text by `build_claims.py --paper`: 44 exact. Quotations in the blocks of Major claims are the registry texts. The scan-order and "first observed peak" wordings were checked against the text.

## 4. Consistency

Before the changes below, scrutiny blocks, synthesis table and `claims.json` agreed; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | The sentence says only that V50% stays relatively close; errors are at most 0.11 V, and no order is claimed. | no | verdict raised to Supported, severity removed; order limit kept under E-02 and I-3 | p. 4 and Figs. 2b, 2c: all markers within about 0.11 V; p. 5 states the 100 mV scale. The claim as written survives. |
| C-02 | The maximum marks full equilibration of fast ions; the transient ends in about 30 ms; the later fall is a slower process. | no | answered with evidence; confidence to Medium | — |
| C-05 | Simulations predict the knee, and it moves with the contacts as expected. | in part | answered; a wrong statement about the simulations corrected | — |
| C-08 | The claim says only "slight"; the first-peak rule is stated. | in part | answered (p = 0.13 under the paper's own rule); confidence to Medium | — |
| C-09 | The drop against the reference holds under either rule; no conclusion uses the order against no-SAM. | in part | severity lowered to Minor | Fig. 3e, p. 6: no-BCP is 138 mV below the reference; abstract and p. 7 draw nothing from the order of the single-layer stacks, and the opposite PCE trends rest on Fig. 4e. |
| C-11 | A 0.5 V drop exceeds what offsets gave in simulation, and V_IF follows V_BI at low V_BI. | in part | answered with evidence; V_BI itself is still unmeasured | — |
| C-12 | The sentence is hedged, agrees with [18] on a small electrode difference, and feeds no conclusion beyond C-11. | no | severity lowered to Minor | p. 5 "This suggests", with [18]; p. 7 does not use it, and the abstract's V_BI statement is judged under C-11 and E-03, so no conclusion changes through C-12. |
| D-01 | The protocol is an established one and the effects without SAM are far larger than the sensitivity. | yes (strongest reading) | none | — |
| D-02 | The pulsed curves depend strongly on V_pre, so the ions are largely held. | no | verdict raised to Partially Supported; severity unchanged (D-01 still lacks a pulse-width test) | Fig. 4b, p. 7: V_oc spans about 0.5 V with V_pre, so the narrower statement holds; full freezing is not shown. |
| E-01 | Simulation accuracy, small within-stack spread and agreement with the intersection method show reliability. | in part | answered with evidence | — |
| E-02 | The dark measurement uses no recombination signal. | yes | none | — |
| E-03 | The layers' influence is evaluated, with a large resolved effect. | yes | none | — |

Severity changes: B-06 Major to none (verdict now Supported; p. 4, Fig. 2b); C-09 Major to Minor (Fig. 3e; no conclusion uses the order); C-12 Major to Minor (p. 5 hedge; not used on p. 7).

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06 charged the claim with rank preservation it does not assert | Supported; limit moved to the contact comparison | group_B, synthesis, claims.json | B-06 | yes |
| 2 | D-02 marked Unsupported although its own strongest reading stated a narrower form that holds | Partially Supported | group_D, synthesis, claims.json | D-02 | yes |
| 3 | C-09 and C-12 rated Major although no conclusion changes through them | Minor | group_C, synthesis, claims.json | C-09, C-12 | severity only |
| 4 | Stack mean under the global-peak rule given as 0.97 V | 0.96 V | group_C, synthesis | C-08 | no |
| 5 | Stated that simulations do not show σ_app peaks and declines; Fig. 2b's S-shaped curves imply them | Limited to renewed rises, repeated peaks and negative values | group_C, synthesis | C-05 | no |
| 6 | Statement attributed to [10] slightly stronger than its wording on injection | Reworded | group_C | C-05 | no |
| 7 | JCGM 100 cited without a citations entry | Entry C-010 added | 05_methods, citations.json, synthesis | none | no |
| 8 | Summary said single-layer shifts are within estimator uncertainty; the no-BCP shift is not | Limited to the SAM shift | synthesis | C-08, C-09 | no |
| 9 | Verification line said partial although every listed source is confirmed | all | synthesis, run.json | none | no |
| 10 | Replies for C-02, C-08, C-11, E-01 not addressed; confidence of C-02 and C-08 overstated | Answered; Medium | group_C, group_E, synthesis | C-02, C-08, C-11, E-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none is so marked).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. [4], [9] and [17] were read as abstracts only; [8] and [10] as preprints. The paper's other references were checked as records in Phase 1 and nothing in the review rests on their content.
