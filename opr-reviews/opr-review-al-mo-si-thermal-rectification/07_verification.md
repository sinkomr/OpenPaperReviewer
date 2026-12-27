# Verification log

Done in a fresh context: no. This agent had no tool for spawning sub-agents, so the whole review, including this phase, was run by a single agent. The checks below were done by re-opening the sources and the paper rather than from memory, but a checker who had not written the review was not available.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Martin, Tritt, Uher, JAP 108, 121101 (2010) [17] | metadata | could not open | none | kept as unverified; no verdict rests on it (E-02 rests on Fig. 7 and C-006) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009 (8 sources). Each was re-opened in this phase and its quotation found in the downloaded text (C-001 to C-006) or in the Semantic Scholar abstract record (C-008, C-009). C-008 and C-009 are abstract-level and are used only for what their abstracts state.

Record checks of the paper's own references (Phase 1) were done with Crossref and `scripts/verify_citations.py` (25 matches on first author, year and title); the full-author and number mismatches for [8], [21], [22], [25] were found by manual comparison with the Crossref records and are reported as citation-form points.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 | ρ_f ≈ 99 Ω m, ρ_r ≈ 392 Ω m | 99.1, 391.6 | 2000 Ω × 22.8e-6 m² / 0.46e-3 m; 7900 × 22.8e-6 / 0.46e-3 | yes |
| B-02 | n-Si ρ at 7e18 cm⁻³ ≈ 7 × 10⁻⁵ Ω m; six orders below 95 Ω m | 7.1e-5 Ω m; ratio 1.3e6 | 1/(1.4e2 S/cm) = 7.1e-3 Ω cm; 95/7.1e-5 | yes |
| B-02 | undoped Si ρ ≈ 180 Ω m; 2.3e14 cm⁻³ ≈ 0.2 Ω m | 179; 0.19 | 1/5.6e-5 S/cm = 1.79e4 Ω cm; 1/(1.6e-19 × 2.3e14 × 1460) = 18.6 Ω cm | yes |
| B-03 | t ≈ 2.4 | 2.39 (Welch df ≈ 3.9) | (7.9 - 2.0)/√(0.9² + 2.3²) | yes |
| B-04 | 4.1 and 4.0 | 4.11, 3.95 | 390/95; 7.9/2.0 | yes |
| C-02 | D_Si ≈ 6-8 × 10⁻⁵ m²/s | 6.1e-5 to 7.9e-5 | κ/(ρC): 101 or 132 / (2330 × 714); ρ = 5.0e22 × 28.09 / 6.022e23 = 2.33 g/cm³ | yes |
| C-02 | specimen diffusion time ≈ 3 ms; τ 2-3 × 10⁴ times longer | 2.7-3.5 ms; 77 s / 3 ms ≈ 2.6e4 | (4.6e-4 m)² / D | yes |
| C-02 | Al, Mo resistance ~10⁻⁸ vs Si 3.5 × 10⁻⁶ m² K/W | Al 1.3e-8, Mo 2.2e-9; Si 3.5e-6 to 4.6e-6 | 3e-6/237; 0.3e-6/138; 4.6e-4/(132 or 101) | yes |
| C-03, F-01 | specimen resistance 0.15-0.20 K/W; Q for 36-43 K ≈ 180-290 W | 0.153-0.200 K/W; 180-281 W | (3.5-4.6e-6 m² K/W)/22.8e-6 m²; 36/0.200 = 180, 43/0.153 = 281 | yes |
| C-03 | hot side 100.6 vs 86.4 °C, cold side 65.7 vs 48.0 °C at 200 s | 100.6, 86.4, 65.7, 48.0 | rear from Eq. (1) with printed parameters + ΔT from Eq. (3) | yes |
| C-04 | sigmoids give 22.5 and 25.3 °C at t = 0; asymptote 70.3 °C | 22.5, 25.3, 70.3 | 12.3 + 58/(1+e^{1.54}); 11.1 + 49.2/(1+e^{0.901}); 12.3 + 58 | yes |
| C-05 | 0.855 | 0.8546 | 77.0/90.1 | yes |
| C-06 | 35.1 °C at 210 s | 35.0 | 36.3 - 36.2 e^{-210/62.4} | yes (rounding) |
| C-07 | 0.852 | 0.8521 | 36.3/42.6 | yes |
| C-08 | ≈ 0.79 | 0.79 | 15.5/19.5 (read from Fig. S2) | yes |
| D-02 | biased vs unbiased rear: 42.5 vs 47.9 °C (100 s), 56.0 vs 65.7 °C (200 s); asymptotes 59.3 vs 70.3 °C | as stated | Eq. (1) with each set of printed parameters | yes |
| D-02, F-03 | interface change < 0.2% of specimen resistance | 0.18% | 0.4 × (1/50e6) / (4.6e-4/101) | yes |
| D-03 | 0.796; bias-only 0.93 (7%) | 0.7958; 0.9312 | 71.7/90.1; 71.7/77.0 | yes |
| E-01 | slope -12.4, intercept 538, R² 0.938, SE 1.6 | -12.38, 537.7, 0.9376, 1.60 | least squares on six points read from Fig. 7 | yes |
| E-04 | -12 μV/K is 15-100 times smaller than n-Si values | 200/12 ≈ 17; 1250/12 ≈ 104 | values read from C-001 Fig. 4 | yes |
| A-02 | Mo areal mass ≈ 3 × 10⁻⁴ g/cm², Al ≈ 8 × 10⁻⁴ g/cm² (A-08) | 3.1e-4, 8.1e-4 | 3e-5 cm × 10.2; 3e-4 cm × 2.70 | yes |

## 3. Quotations

All 40 claim texts were compared programmatically with the whitespace-normalized `paper.txt`. 31 match exactly; the other 9 differ only by PDF artefacts (page numbers and line-break hyphens inside the sentence, the abstract footnote, superscripts such as R², and equations typeset as math: C-02 "L²/τ", C-10 "D = κ/(ρm Cp)"). Each was checked against the page image. Locations were checked against the page numbers printed on the PDF. Quotations from the paper inside blocks (e.g., p. 7 grease sentence, p. 19 caveat, p. 23 sign sentence) were checked in the same way.

## 4. Consistency

Verdict, severity and confidence of every claim were generated for `claims.json` and Appendix A of the synthesis from one table and compared with the Phase 3 blocks: no differences. Verdict counts: 20 Supported, 7 Partially Supported, 11 Unsupported, 1 Contradicted, 1 Cannot Evaluate (40).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-02 (Contradicted, Critical) | "We call it an *apparent* diffusivity and state that Eq. (2) assumes comparable boundary conditions; we never claim τ is the specimen's diffusion time." | yes, in C-02 and Topic 2: the paper's own justification is "the characteristic diffusion-time scaling" with L the specimen thickness, which is what the 10⁴ mismatch contradicts; "apparent" does not rescue the L²/τ scaling, and the abstract and conclusions present the result as a property of the heterostructure | none |
| F-01 (Critical) | "We acknowledge contact resistance (p. 19); we remounted the specimen repeatedly and the asymmetry persisted, so it is not random contact variation." | yes, in F-01 and C-07: remounting rules out random variation but not a systematic contact asymmetry that flips with the specimen (Cu/Al vs Cu/Si faces at different temperatures) or a hot/cold plate asymmetry; and the specimen's own resistance is ~1% of the measured one | none |
| F-01 | "The 15% agreement of transient and steady-state ratios is two independent confirmations." | yes, in C-10: both come from the same temperature histories (p. 8) | none |
| F-02 (Critical) | "We show the bias changed τ; 'tunable' means modifiable." | yes, in D-02 and F-02: one current, a 7% change without uncertainty between separate run-sets with different plateaus; the rectification itself was never measured under bias | none |
| F-04 (Critical) | "Each of the three effects was measured on the same device, so the device couples them." | yes: co-occurrence is not coupling; no measurement varies one and shows the other change | none |
| C-03 (Major) | "Same heater power and geometry guarantee the same heat input." | yes: the printed fits give hot-side temperatures differing by ~14 °C at 200 s, so heat losses differ | none |
| E-04 (Major) | "'Effective' Seebeck of a multilayer with contacts is expected to be smaller than bulk Si; the negative sign is what n-Si gives." | yes: a small plate-referenced value is expected if Si carries only a few per cent of ΔT, so the claim is not Contradicted; the sign part stands if the convention is as assumed, the 'heavily doped' magnitude part does not | verdict changed to Partially Supported (correction 6) |
| D-02, D-03, C-05, C-07, E-02, E-03, F-03, F-05 (Major) | the replies above | yes | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 literature paragraph contained a garbled resistivity for undoped Si | rewritten with recomputed values (180 and 0.2 Ω m) | 03_scrutiny/group_B.md | B-02 | no |
| 2 | E-04 first stated Seebeck magnitudes partly from calculated curves as if measured | separated measured (≈ 400-1250 μV/K) from calculated (≈ 200 μV/K at 10²⁰ cm⁻³) values | 03_scrutiny/group_E.md, 06_synthesis.md | E-04 | no |
| 3 | Q estimate first given as ~250-300 W using one κ value | range recomputed for κ = 101-132 W/(m K): ~180-290 W | 03_scrutiny/group_C.md, group_F.md, 05_methods.md, 06_synthesis.md | C-03, F-01 | no |
| 4 | A-02 marked headline in the first registry draft | re-marked non-headline (sample description; severity follows the consequence) | 02_claims_registry.md, 00_extraction.md | A-02 | no |
| 5 | Phase 2 regeneration had dropped the coverage table | restored | 02_claims_registry.md | none | no |
| 6 | E-04 was judged Unsupported with severity Major although it is a headline claim; the validator flagged the combination. On the merits, the block's own strongest reading names a narrower statement that stands (the negative sign is consistent with electron thermopower if the voltmeter convention is as assumed), while the magnitude/'heavily doped' part fails. That is the rubric's Partially Supported, for which Major is the headline severity. The change follows the merits stated in the block, not the validator alone. | Unsupported → Partially Supported, severity Major unchanged | 03_scrutiny/group_E.md, claims.json, 06_synthesis.md | E-04 | yes |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 ([17], Martin, Tritt & Uher) — only the statement that the paper cites it for the slope method (ref_17.md); no verdict rests on it.
