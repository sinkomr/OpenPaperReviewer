# Verification log

Done in a fresh context: yes
Web access: yes (record lookup by script; source texts read from the arXiv copies downloaded in this run)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Yoshizawa et al., Nat. Commun. 12, 1462 (2021) | full_text (arXiv v1) | error | unsupported | patched: the 29-43 nm range is flat against vicinal films, not scatter between like films; B-09, I-1 and methods Topic 1 re-argued. B-09 verdict and severity unchanged |

Valid: C-001, C-002, C-003, C-004, C-006, C-007 (6 sources). All 7 records matched in the lookup (for C-003 and C-004 the script could not compare titles carrying mathematics; compared by hand). The C-001 quotation is split by a column and page break in the text layer and was checked by eye.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-4 | prefactor ≈ 6×10¹³ Ω from R ≈ 200 Ω at 1/T = 0.40 | ≈ 10^12 Ω | R cannot exceed RN ≈ 170 Ω; Fig. 4b at 350 dpi and above: R ≈ 10 Ω at 1/T ≈ 0.38; 10·e^(66×0.38) ≈ 8×10^11 | no; corrected, conclusion unchanged |
| B-06 | B2 ≈ 0.07 RN at 0.16 T, ratio ≈ 14 | same | 0.07×170 = 12 Ω; 170/12 = 14; α = 2.10/0.07 = 30 | yes (170 Ω is assumed for B2) |
| B-09 | A ≈ 0.5 RN at 0.10 T | 0.53 (A1), 0.46 (A2) | Fig. 4f | yes |
| D-07 | B2 0.37 and 0.75 at 0.18 and 0.20 T | same | Fig. 4f | yes |
| D-08 | slopes 19, 10, 15 T⁻¹; free flow 3.6 T⁻¹ | 18.6, 9.8, 14.5; 3.57 | points at 0.08/0.12, 0.22/0.30, 0.16/0.22 T; 1/0.28 | yes |
| D-02, D-06 | Fig. 4c energies and fit ranges | same | 2.9/3.1 meV; 5.7, 5.8, 5.2, 6.4 meV | yes |
| D-04 | 3.97 meV; 2.0 meV one spin; 2.8 with measured gap | same | ½ρΔ²πξ²d; γTc²/Hc² = 0.168 with one-spin N(0); (0.552/0.470)² = 1.38 | yes |
| A-01 | 89 nm; 0.27° | same | 0.31/tan 0.2°; 4.65/1000 | yes |
| A-05 | 2.07 | same | 0.552/(0.08617×3.1) | yes |
| A-07 | 19 flux quanta | 19.3 | 0.04 T × 1 µm² / Φ0 | yes |
| Methods Topic 2 | ≈ 3 kΩ, about 20 times | 2.7-3.7 kΩ | ρstep/89 nm | yes |

## 3. Quotations

All 40 claim texts were matched against the paper by `build_claims.py`: 32 exact, 6 as words only (B-01, B-06, B-09, D-02, D-08, E-03), 2 not found (A-04, broken by the √ symbols; C-01, broken across pp. 4-5 by a figure). All eight were checked by eye and agree. The D-11 caption was checked against p. 5.

## 4. Consistency

No disagreement between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | the sentence is about A1/B1; the headline says intermediate fields | no | severity lowered Major → Minor | p. 4 (A1, B1) and abstract p. 1; Fig. 5 reaches about 10^3 near 0.10-0.12 T with all four films, so the headline order stands with a per-pair caveat |
| B-09 | like preparation, two films each, equal RN and zero-field Tc; like films agree | no | answered with evidence | — (B1/B2 scatter; A films at full RN at 0.14 T) |
| B-10 | Ttrans∥ lies far below Tc2 at every field (Fig. 3d) | yes, B-09 | none | — |
| D-01 | both films of each set agree; Arrhenius fits near Tc are common | yes, I-4 | answered; prefactor corrected | — |
| D-05 | the estimate is called rough; no headline rests on it | no | severity lowered Major → Minor | p. 6 ("qualitatively valid"), abstract and Sec. IV name no cause; the anisotropy (D-01) stands without it |
| D-07 | barrier vanishes along steps while finite across (Fig. 4c) | yes | none | — |
| D-08 | threshold, linear rise and saturation on all films | yes | none | — |
| D-09 | p. 6 says "strongly suggests"; saturation is common in clean films | yes, in part (the abstract states it flatly) | none | — |
| D-10 | worded as a suggestion, not listed among the findings | no | severity lowered Major → Minor | p. 6 ("can exist"); abstract and Sec. IV assert no anomalous metal; the controls are carried by D-09 |
| E-02 | the crossover markers are measured; eye guides are labelled | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-005 used to show like films can differ twofold in Bc2 | statement replaced; status corrected | group_B, 05_methods, ref_17, 06_synthesis, citations.json | B-09 | no |
| 2 | Arrhenius prefactor built on an impossible resistance | 10^12 Ω | group_D, 06_synthesis | D-01 | no |
| 3 | Severity of B-06, D-05, D-10 | Major → Minor; I-2 moved to Section 4, issues renumbered | group_B, group_D, 06_synthesis, claims.json | B-06, D-05, D-10 | no |
| 4 | D-04 did not say the corrected value stays in the compared range | added | group_D, 06_synthesis | D-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the old C-005 statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none that the review cites. The published version of the paper and its supplement were not read; the one-spin density-of-states convention (D-04) rests on textbook relations, not on an opened source.

Final counts over 40 claims: 13 Supported, 14 Partially Supported, 9 Unsupported, 1 Contradicted, 3 Cannot Evaluate; 0 Critical, 7 Major, 19 Minor, 1 Cosmetic.
