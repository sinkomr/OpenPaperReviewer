# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; source texts downloaded earlier in the run were re-read)

## 1. Sources

No source was found to be misattributed, unsupported or nonexistent. Record lookup: all 20 entries match.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | S. Xu et al., LaCo5 (2023) | metadata | could not open | — | stays unverified; statements marked |
| C-009 | Velge and Buschow (1968) | abstract | could not open (840 K not in abstract) | — | stays unverified |
| C-010 | Yang et al. (2004) | metadata | could not open | — | stays unverified |
| C-011 | Noguchi et al. (2024) | metadata | could not open | — | stays unverified |
| C-015 to C-020 | reference-list remarks and background | metadata | record only | — | added in this phase as unverified |

Valid: C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-012, C-013, C-014 (10 sources). C-002 and C-003, behind the Critical and Major findings, were re-read at the passages used; for the others the recorded quotation or passage was matched in the downloaded text (C-012: recorded abstract quotation).

C-003: the review's use holds, with a qualification now added. The source puts the intrinsic plateau at about 10⁴-10⁶ Ω⁻¹cm⁻¹ and faster-than-linear decrease below about 10⁴; the crystals (1.0-2.4×10⁴) are at the lower edge. C-002: the quoted sentence supports "obeying the Mott relation does not select the intrinsic mechanism"; the same paper also validates the relation for an intrinsic AHE, now stated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, I-1 | AHC factors 5.8, 3.7, 2.6 | 5.77, 3.69, 2.59 | 635/110; 535/145; 375/145 | yes |
| C-05, I-1 | exponents 2.2-2.5 | 2.27, 2.51, 2.23 | ln(AHC ratio)/ln(ρxx 300 K/10 K), ρ = 92/42.5, 74/44, 98/64 | yes |
| C-05 | σxx 1.0-2.4×10⁴ | 1.02-2.35×10⁴ | 1/(98 µΩ cm); 1/(42.5 µΩ cm) | yes |
| I-1, E-03 | intercepts 2.25, 1.8, 2.95 | 2.23, 1.8, 2.95 | read from Fig. 4(g-i) | yes (±0.15) |
| E-03 | intercept 60-80 % of 40 K value | 87, 66, 82 % | 2.23/2.57; 1.8/2.74; 2.95/3.60 | no; now 65-90 % |
| I-1, E-03 | α/T 0.090 and 0.034 | 0.0900, 0.0341 | 3.60/40; 5.45/160 | yes |
| E-06, A-05 | V = 89.49, 89.71, 89.65, 89.52 Å³ | same | (√3/2)a²c, Table I | yes |
| A-01, I-3 | nominal Pr 0.038, 0.095, 0.208 | same | 1.5/39.5; 4/42; 10/48 | yes |
| D-03 | 40 % | 41 % | 6.5/4.6 | yes |
| B-01 | spread about 9 % | 8.5 % | (7.35−6.75)/7.1 | yes |
| C-03 | 142, 137; 652, 528, 369 | 142, 137; 637-652, 517-528, 369 | ρA/ρxx² | yes within reading |
| C-01 | 0.8-1.4 % at 300 K | 1.0-1.35 % | 0.95/92; 0.78/74; 1.32/98 | no; now 1.0-1.4 % |

## 3. Quotations

All 40 claim texts were compared with the paper. The script matches 23 exactly. The other 17 (C-02, C-03, D-01, D-02, D-04, D-05, E-01 to E-05, F-01 to F-04, F-07, F-08) were compared token by token: the differences are superscripts and subscripts, hyphenation, column and page breaks, and, in E-03, a marked ellipsis. No wording or location error found.

## 4. Consistency

Verdicts, severities and confidences agree between blocks, synthesis table and `claims.json` after rebuilding.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 (Critical) | Conclusion only says "suggested to stem"; AHC differs between crystals; LaCo5 has Weyl points near the Fermi level, so a small shift could matter | yes, in I-1 | none; Critical stands: the abstract says "predominantly", and no narrower causal statement is supported by data on the doped crystals | — |
| A-01 (Major) | Labels are measured values; EDS was used | partly, in I-3 | none: no composition number or method is reported | — |
| B-01 (Major) | p.2 says the saturation behaviour aligns with LaCo5 | yes, B-04 and I-4 | none: no parent value is given | — |
| C-05 (Major) | Hedged ("could be attributed"); crystals are near the bad-metal crossover, so temperature dependence proves little | now answered | qualification added; verdict and severity unchanged, since no Fermi shift is measured or calculated | — |
| D-01 (Major) | "Doped systems" means the optimized one, named in the next sentence | yes, in I-2 | confidence lowered High to Medium: the comparison uses the unread parent value | — |
| E-03 (Major) | The relation holds at low temperature; α may reach zero below 40 K, or ∂σ/∂E depends on T | partly | answered in I-1: no data below 40 K, and a T-dependent derivative predicts no straight line | — |
| E-04 (Major) | Linear α(T) matches the parent and Berry-curvature expectations | yes | none | — |
| F-09 (Major) | One strongly enhanced composition is a proof of principle | yes, in I-2 | none: strategy rests on one crystal and an unshown mechanism | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Intercept fraction "60-80 %" | 65-90 % | group_E | E-03 | no |
| 2 | Anomalous Hall angle "0.8-1.4 %" | 1.0-1.4 % | group_C | C-01 | no |
| 3 | Bad-metal boundary not related to the crystals' σxx | qualification added | group_C, ref_30, synthesis | C-05, E-06 | no |
| 4 | Pu et al. use incomplete | added that the relation holds with intrinsic AHE too | group_E, synthesis | E-04 | no |
| 5 | D-01 confidence High with an unread source | Medium | group_D, synthesis | D-01 | no (confidence) |
| 6 | D-03 "established" without the caveat in the headline table | caveat added | synthesis | D-03 | no |
| 7 | 160 K mismatch mixed SAyx and α panels | reworded | group_E, synthesis | E-01 | no |
| 8 | Sources named in the review missing from the table | C-013 to C-020 added | citations.json, synthesis | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-001 (the 4.6 µV/K parent value behind D-01, D-03, F-02 context; D-06, D-08, C-04, B-04); C-009 (TC = 840 K, F-08); C-010 (B-06 reference remark); C-011 (D-07); C-015 to C-020 (reference-list remarks). The Critical finding (E-06) rests on the paper itself.
