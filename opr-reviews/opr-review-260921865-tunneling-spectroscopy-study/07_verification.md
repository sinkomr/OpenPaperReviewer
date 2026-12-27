# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, was run by one agent, as SKILL.md allows. The checks below were done by re-opening the sources and the paper text, not from memory, but the checker is the author of the earlier phases.
Web access: yes

This was a fresh run, not a resumed one (the output folder did not exist at the start).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Gurevich, SUST 30, 034004 (2017) [30] | metadata | could not open | — | keep as unverified; no verdict rests on it (E-07 to E-10 judged against C-001) |
| C-011 | Bonin & Röth, Part. Accel. 40 (1992) [31] | none | could not open | — | keep as unverified; E-09 states that the paper's fit depends on it |
| C-012 | Romanenko thesis (2009) [3] | none | could not open | — | keep as unverified; D-02 rests on C-004, D-03 on the paper's own data |
| C-014 | Trenikhina et al., JAP 117, 154507 (2015) | metadata | could not open | — | keep as unverified; cited only as relevant uncited work |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-013 (10 sources). For each, the record was confirmed (DOI or arXiv record via `scripts/verify_citations.py`, Crossref or INSPIRE) and the quotation was re-located in the opened text. C-004, C-008 and C-009 are abstract-level; each is used only for a statement its abstract makes. C-009's abstract does not settle the paper's own use of ref. [14] (spectra fitted by neither model), which is recorded as "Could not access" in 04_references/ref_14.md; the review uses C-009 only for the metallic-suboxide alternative, which the abstract states.

## 2. Numbers

Calculations were run in a script (`checks.py` in the session scratchpad); constants µ0 = 4π × 10⁻⁷ H/m, kB = 0.08617 meV/K, Φ0 = 2.0678 × 10⁻¹⁵ Wb.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 | 2ΔD/kBTc = 3.70 | 3.70 | 2 × 1.5 / (0.08617 × 9.4) | yes |
| C-02 | minigap 2Δ/kBTc = 2.12 | 2.12 | 2 × 0.86 / (0.08617 × 9.4) | yes |
| C-02 | Fig. 7c ratio 4.0 | 4.02 | 2 × 1.61 / (0.08617 × 9.3) | yes |
| C-04 | d = 6 nm (ξS = 40) or 3 nm (ξS = 20) | 6.0, 3.0 | 0.15 × 40; 0.15 × 20 | yes |
| E-03 | d = 9.4 nm from scaling | 9.43 | 1000 mT nm / 106 mT | yes |
| E-03 | Bpk = 106 mT | 106.5 | 4.26 × 25 | yes |
| E-03 | HB × d = 8600 mT nm with λ = 40 nm | 8616 | Φ0 / (6 × 40 nm), in mT nm | yes |
| E-03, Q-13 | d ≈ 81 nm for 106 mT | 81.3 | Φ0 / (6 × 40 nm × 0.106 T) | yes |
| Q-13 | HB ≈ 86 mT for d = 100 nm | 86.2 | Φ0 / (6 × 40 nm × 100 nm) | yes |
| E-07 | prefactor 3.37 µΩ | 3.371 µΩ | µ0² (2π · 1.3 GHz)² (40 nm)³ / (2 × 1 nΩ m) | yes |
| E-07 | Γ/Δ = 4.1–4.8% | 4.09%, 4.85% | solve x²/(1+x)² = R/3.371 µΩ for 5.2, 7.2 nΩ | yes |
| E-07 | 3.9–4.6% with GK form | 3.93%, 4.63% | solve x²/(1+x²) = R/3.371 µΩ | yes |
| E-08 | Rres 7.6 and 18.5 nΩ for 5% and 8% | 7.65, 18.50 | 3.371 µΩ × x²/(1+x)² | yes |
| E-08 | factor ~2.6 | 2.57 | 18.5 / 7.2 | yes |
| E-09 | λ³/2ρN = 3.2 × 10⁻¹⁴ m²/Ω | 3.2 × 10⁻¹⁴ | (40 × 10⁻⁹)³ / (2 × 10⁻⁹) | yes |
| E-09 | ratio fit/clean ≈ 0.63 | 0.625 | 2 / 3.2 | yes |
| A-02, E-01 | Δ bias ≈ 0.8 kBT, 0.15–0.25 meV | slope shift T(1 − 1/ln(C1kBT/ħω)); ln ≈ 5 at 2 K, 1.3 GHz | d ln Rs/d(1/T) for Rs ∝ T⁻¹ ln(C1kBT/ħω) e^(−Δ/kBT); kBT = 0.17–0.37 meV at 2–4.3 K; a simulated fit without the log term over 1.47–4.35 K gave Δ' = 1.30 for Δ = 1.5 | yes (order of magnitude; the exact bias depends on the fit range) |
| B-05, F-01, Topic 3 | Fisher p ≈ 3 × 10⁻⁴ (1/100 vs 14/100); ≈ 7 × 10⁻⁶ (2/200 vs 14/100) | 3.2 × 10⁻⁴; 6.8 × 10⁻⁶ | one-sided hypergeometric tail | yes |
| B-04 | p ≈ 0.05 (6/100 vs 14/100) | 0.049 | as above | yes |
| D-05 | p ≈ 0.06 (6/100 vs 1/100); ≈ 0.02 (6/100 vs 2/200) | 0.059; 0.018 | as above | yes |
| B-06 | p ≈ 0.008 (22/70 vs 12/85); ≈ 0.4 (7/30 vs 6/33) | 0.008; 0.42 | as above | yes |
| B (intro) | pooled 29% and 15% | 29.3%, 15.1% | (0.32·70 + 0.23·30)/100; (0.14·85 + 0.18·33)/118 | yes |
| E-05 | r ≈ −0.998 for four points | −0.998 | Pearson r of (1, 50), (6, 39.5), (14, 25), (29, 2) | yes |
| B-03 | binomial ±3.5% at 14%, ±4.5% at 29% | 3.47%, 4.54% | √(p(1−p)/100) | yes |

The junction counts behind the Fisher tests and the pooled fractions are read from the map grids in Figs. 3, 4, 8, 10 and 12 and are estimates; the review says so where they are used.

## 3. Quotations

All 42 claim texts were compared by script with the pdftotext output of the paper, then checked by eye where the script failed. Three quotations had lost a line-end hyphen in text extraction ("normalregion", "twostep", "highfield"); they were corrected to "normal-region", "two-step" and "high-field" after checking the raw text layout. The abstract in 00_extraction.md had the same problem ("cavitygrade") and was corrected. The remaining script mismatches (A-03, B-03, C-02, C-05, E-09) come only from line breaks inside ranges and from equation and math-italic characters, and are verbatim. Quotations from sources C-001 to C-013 were re-located in the opened texts; differences were only due to two-column layout in the extracted text.

## 4. Consistency

claims.json was generated by script from the registry and the Phase 3 blocks, so verdict, severity and confidence agree there by construction. The synthesis Appendix A table and Section 9 were compared with claims.json line by line; no differences. Verdict counts: 14 Supported, 22 Partially Supported, 4 Unsupported, 2 Contradicted, 0 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-05 (1% omits a 15% two-step coupon) | The EP 200 µm coupon was cooled before baking, which the text explains (p. 8). | yes, B-05 and D-03 | none; the abstract still states 1% unconditionally |
| C-01 (Usadel fits) | Fig. 6a shows the improvement is large, not marginal; 75% is a count from all minigap spectra. | yes, C-01 credits Fig. 6a | none; counts and fit statistics are still not shown |
| C-03 (proximity) | The minigap keeps a constant ratio to ΔD up to 8.5 K, which few mechanisms other than a proximity effect produce. | yes, C-02 credits this | none; it rests on one junction |
| D-01 (hydrides) | Samples are held 2–3 h at 85 K, in the hydride range, and the bake dependence matches known hydride suppression [12]; a uniform suboxide would not give isolated ~10 µm spots. | partly; the lateral-scale point was added to D-01 Alternatives | answered with evidence: the ~10 µm scale favours precipitates but does not exclude local oxide variations; verdict unchanged |
| D-03 (irreversible cooling) | The relative reduction on the cooled EP 200 µm coupon (29% to 15%) is much weaker than for EP 100 µm (14% to 1%). | yes, D-03 internal evidence | none; different coupons and EP removal |
| D-04, F-03 | As D-01. | yes | none |
| D-05 (two-step vs 120 °C) | The direction agrees with RF results and with the paper's own cavities (40 vs 50 MV/m). | yes, D-05 Literature | none; the RF comparison is not a minigap comparison |
| E-04 (thickness agreement) | Two independent routes give the same nm scale. | yes, E-04 | none; the routes are not independent of [29] and each is loose |
| E-05, E-06, F-04 (linear relation) | The paper says the comparison involves coupons and different cavities, and Fig. 13 is presented as a trend. | yes, E-05 quotes the caveat | none; the conclusion still states a "linear relationship" |
| F-02 | The abstract says "supports a link", not "proves". | yes, F-02 strongest reading | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [8] DOI guessed wrongly in the Phase 1 lookup (not found) | Found by bibliographic search: doi:10.1016/0375-9601(67)90412-4; record matches | 01_checklist_and_references.md | none | no |
| 2 | Three claim quotes and the abstract lost line-end hyphens | Restored hyphens | 00_extraction.md, 02_claims_registry.md, 03_scrutiny/group_C.md, group_E.md, claims.json | C-04, B-09, E-05 | no |
| 3 | Ad hoc checklist items cited benchmarks that were not opened | P-43 re-sourced to C-001, P-45 to C-013, P-46 to C-006; P-44 marked unverified judgement | 01_checklist_and_references.md | none | no |
| 4 | Blocked-by entries on C-03 and E-06, which have their own grounds | Removed | 03_scrutiny/group_C.md, group_E.md | C-03, E-06 | no |

Final sweep: no source was marked as an error; the four unverified sources (C-010, C-011, C-012, C-014) are referred to only as unverified.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-010 (ref. [30]): the source of the paper's Eq. (6); the review judges Eq. (6) against C-001 instead (E-07 to E-10).
- C-011 (ref. [31]): the Q-disease Rres point in Fig. 14; E-09 notes the fit depends on it, without judging the value itself.
- C-012 (ref. [3]): no verdict rests on it.
- C-014 (Trenikhina et al.): named as relevant uncited work only.

No verdict of Contradicted and no Critical severity rests on an unverified source: C-05 rests on C-001 (full text) and F-06 on C-005 (full text).
