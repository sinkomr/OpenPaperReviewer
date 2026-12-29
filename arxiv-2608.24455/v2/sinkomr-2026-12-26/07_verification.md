# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Ref. [13], arXiv:2608.17125 | full_text | error | other (author field: team name only; record lists Young and 34 co-authors) | patched in place; statement unaffected |

Valid: C-001 to C-008, C-010 (9 sources). Records: `verify_citations.py` gave 9 matches and the one mismatch above. All ten recorded quotations were found in the downloaded arXiv texts. For the sources behind Major findings and behind B-05, C-04 and E-01, the passages were read: C-001 (subgap states cause heating), C-002 (20 nm Al superconducting below 1.38 K; supercurrent-like thermometer response).

## 2. Numbers

Heat-current values were recomputed with independent code (uniform energy grid, own integration). Figure data came from the review's extraction script, whose outputs were checked against the values printed in the paper (217 mK, the bath temperatures, R_T = 1239 Ω as the calibration floor).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | cooling first positive 2.4–2.5 K | −0.006 nW at 2.4 K, +0.016 nW at 2.5 K | Eq. S4, Table S1 | yes |
| D-03 | V_Opt 0.92 / 1.33 / 1.38 mV at 2.5 / 3.0 / 3.44 K | 0.92 / 1.33 / 1.37 | same | yes, last value edited |
| I-1, D-05 | 0.9 nW heating at 1.26 mV, 1.5 K | 0.92 nW (1.04 nW with T_N = 1.38 K, T_S = 1.5 K) | same | yes |
| D-03 | common γ factor: 1.8 mV (0.5), 2.1 mV (0.2), threshold 0.083 at 0.7 K | 1.82, 2.09, 0.08–0.083 | same | yes |
| D-03, I-1, synthesis summary | broadening small enough to cool gives about 2 mV | false in general | γ_L, γ_R varied separately: (0.075, 0.013) cools at 1.5 K with 1.06 mV; (0.006, 0.157) with 1.21 mV; (0.075, 0.006) with 1.27 mV | **no** |
| D-07 | −0.023 nW at best bias, 1.5 K | grid-dependent; heating at every finite bias | same | no, removed |
| I-2, C-04 | ΔR = 1.45, 1.44, 1.57, 1.52, 1.37 kΩ | same | R(T_min) − R(T_bath) from Fig. 1b points | yes |
| C-04 | δT dip comes from the 28 kΩ/K step | not for 1.3 K | the 1.3 K curve spans 1.17–1.30 K, below the step | **partly** |
| B-05 | refits: δT(2.0 K) 147–159, δT(1.6 K) 205–251 mK | same | polynomial in ln R, degrees 3–5 | yes |
| C-02, C-03 | 217 mK; 27.9 % | 217.1 mK; 27.9 % | Figs. 2b, 2c vectors | yes |
| D-01 | 2.41 and 2.09 mV | 2.41, 2.09 | 2(Δ − 0.66 k_B T)/e | yes |
| B-03 | 1.11 pW | 1.11 pW | (7 nA)² × 22.7 kΩ | yes |

## 3. Quotations

Claim texts were matched by `build_claims.py` against the paper text; the pages holding the Major findings (pp. 3–7, 14–15) were also read as images. D-06 is quoted up to the comma; the rest of the sentence ("but it does not establish a complete temperature-dependent description of the cooling power") is now taken into account in its block.

## 4. Consistency

No differences found between blocks, synthesis table and `claims.json` before the changes; `claims.json` was rebuilt from the blocks afterwards. B-01's block read as narrower than its Supported verdict (island temperature changes only to 3.5 K); the wording was corrected and the verdict kept.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | We say the match holds only where the model cools and that low-temperature cooling is missed. | partly; the "no parameters give both" argument was wrong | argument replaced; confidence High to Medium; verdict and severity kept (the abstract states no limit) | — |
| D-05 | We only say "consistent with", state the model's failure next to it, and unequal broadening does lower the optimum. | no | verdict Unsupported to Partially Supported; severity Major to Minor | p. 6 ("The agreement is nevertheless incomplete"; no positive cooling below about 2.5 K) and Fig. 3 caption; the gap statement stands on the IV fits |
| D-06 | The same sentence disclaims the cooling power; we claim only the voltage scale. | yes, with a corrected argument | kept | — |
| B-05 | It is a description of the conversion; all headline cooling values survive; we note the calibration jump. | no | severity Major to Minor | p. 4 (calibration limit stated) and pp. 7–8 (discontinuity discussed); C-01 to C-03 are Supported, so only uncertainties and a caveat are needed |
| C-04 | We report the dip, flag the calibration jump, assign no origin and build nothing on it. | partly | severity Major to Minor; verdict kept | p. 5 (paragraph after Fig. 2), pp. 7–8 ("the present data do not establish a direct connection"), p. 8 summary omits the dip; removing it leaves every conclusion standing |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Broadening small enough to cool moves V_Opt to about 2 mV" holds only for a common γ factor | restated; separate-junction result added | group_D, 05_methods, 06_synthesis | D-03, D-05, D-06 | D-05 yes |
| 2 | 1.3 K dip attributed to the step | attributed to the steeper slope below it; "arises from the step" and "probably" softened | group_C, 06_synthesis | C-04 | no |
| 3 | I-2 rated Major although no conclusion depends on it | B-05 and C-04 to Minor; moved to section 4 | group_B, group_C, 06_synthesis | B-05, C-04 | no |
| 4 | Grid-dependent heating value | removed | group_D | D-07 | no |
| 5 | B-01 block wording against its verdict | reworded | group_B | B-01 | no |
| 6 | Ref. [13] author field | patched | citations.json, 06_synthesis | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error in its old form. `01_checklist_and_references.md` records the author-field difference as a finding about the paper's own entry, which stands.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All were read as arXiv versions.
