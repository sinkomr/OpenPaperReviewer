# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | JCGM 100:2008 | none (record only; bipm.org refused by the proxy) | could not open | - | kept as unverified; marked in the synthesis (Appendix C) |

Valid: C-001, C-002, C-004, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (10 sources). Records: the lookup on 2026-12-22 reported 11 matches, C-013 included (C-006's title markup compared by hand). Quotations of C-001 to C-011 were matched mechanically against the downloaded arXiv texts; that of C-012 against its arXiv abstract page. Sources were read in arXiv versions. The sources behind Major findings and the Contradicted verdict (C-001, C-007, C-008, C-011) were reopened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-10, at t = 10 ms | 0.5 T: m=3 0.097/0.050, m=4 -0.105/-0.033; 2 T: m=3 0.084/0.025, m=4 -0.053/+0.001; 3.25 T: m=3 -0.0012/-0.0062 (ideal/binned) | 0.0974/0.0505, -0.105/-0.0326; 0.0842/0.0251, -0.0529/+0.0009; -0.00123/-0.00616 | series expansion of Eqs. 10 and D1 in z-1 (block matrix exponential and recursion, independent of the reviewer's contour method) | yes |
| C-10 summary and synthesis | m=3, m=4 change "by factors of 2-3" | 1.9 (0.5 T, m=3), 3.4 (2 T, m=3), 3.2 (0.5 T, m=4) | ratios of the values above | no; corrected |
| C-03 model values | 0.5 T m=3 0.050; 2 T m=3 0.025, m=4 +0.001; 3.25 T m=2 -0.050; 10 T m=2 0.0045 | 0.0505, 0.0251, 0.0009, -0.0504, 0.0045 | Eq. D1, Table I | yes |
| C-03, I-2 data values | read from Fig. 3 | checked on the 300 dpi crops of panels b, c, d, f | visual reading | yes |
| §2, D-02 toy model without blockade | no violation "at 0.5 to 6 T" | minimum of (-1)^(m-1)C_F,m/t, m=2-4, over t = 0.1-30 ms is 0 at 0.5, 2, 3.25, 6 T | four states, same rates | numbers yes; wording corrected (6 T has no violation with blockade either) |
| C-01 event count | 6e4 to 1e5 | 6.5e4, 8.6e4, 1.14e5 | stationary ejection rate × 900 s | roughly; corrected to 6.5e4 to 1.1e5 |
| D-04 | 6 T rates with Γ↑↓ = 0.115 kHz violate the rule | min m=2 -0.048 | run of the reviewer's script | yes |
| Methods, Topic 2 | g ≈ 0.80; Γ↓↑ from detailed balance | g = 0.800 at four fields; 0.046, 0.057, 0.076, 0.97 kHz | ∆ kB T/(µB B) | yes |
| B-10 | (z²-0.2z+1.01)(z+1)^20 has positive coefficients | smallest coefficient 1.0 | polynomial product | yes |

## 3. Quotations

All 38 claim texts match the paper's text exactly (mechanical check). Among quotations inside the blocks, the C-08 block and registry entry gave "by direct inspection" as the paper's words; the paper has "A direct inspection of the telegraph signal". Corrected. Other short quotations were not all matched one by one.

## 4. Consistency

No disagreement between blocks, synthesis table and `claims.json` was found before the changes below; `claims.json` was rebuilt from the blocks afterwards. The synthesis source table listed C-004 twice and repeated "et al."; corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-04 | Fits are stationary and cumulants saturate, so classical mixtures are implausible | yes for the data (I-1); not for the general "necessary" | none; Major stands, the proof wording must narrow | - |
| A-05 | The sentence concerns the proposed systems; the next claims a first only "in a tuneable manner"; no priority claim in the abstract or conclusions | partly | verdict kept (C-007); severity lowered to Minor | Sec. II, p. 2 (following sentence); Abstract and Sec. VI: every conclusion stands once the sentence is reworded |
| C-03 | Agreement is good for m=2 and m=3 at all non-excluded fields and m=4 at most | partly | verdict lowered to Partially Supported, as for C-04; Major stands | Fig. 3a-d, f: model lines follow most data; the narrower form (all but 2 T fourth order, with smaller misses) holds |
| C-04 | Curves use rates from waiting times only and capture the violations | yes (strongest reading) | none; Major stands | - |
| C-08 | The bistability is disclosed, 6 T is excluded from the agreement claim, and no violation is claimed there | partly | severity lowered to Minor; verdict kept | Sec. V, p. 5; Fig. 3b-d: the violations rest on other fields, where C/t saturates and the stationary model follows the data, so the conclusions stand. Stationarity as a premise of the interaction claim remains under I-1 |
| D-02 | Blockade model explains all violating fields; no drift signature | yes (D-02, I-1) | none; Major stands because "unambiguously proves" goes further | - |
| D-07 | The violation is a qualitative statement not visible by eye in waiting times (6 T, Ref. [20]) | yes: the cumulants are still computable from them | none; Major stands, the justification in Sec. VI must narrow | - |
| D-08 | It is stated as an aim, and the test is useful | yes (strongest reading) | none; Major stands, blocked by D-02 | - |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 block gave a 400 mK temperature as C-007's; it is from C-008, and C-007 states no temperature. The rates quoted with it were not needed | replaced by C-007's statement of the bias direction | group_A.md | A-05 | no |
| 2 | C-008 listed as basis although its super-Poissonian regime mixes bias-driven and equilibrium tunnelling | removed from basis; described as weaker | group_A.md, claims.json | A-05 | no |
| 3 | A-04 used C-007 as an example without saying its switching occurs inside an interacting dot | caveat added | group_A.md | A-04 | no |
| 4 | A-05 severity (defence pass) | Major to Minor; synthesis issue moved to minor points | group_A.md, 06, claims.json | A-05 | severity only |
| 5 | C-08 severity (defence pass) | Major to Minor; moved to minor points; issue I-5 renumbered I-3 | group_C.md, 06, claims.json | C-08 | severity only |
| 6 | C-03 rated Contradicted while the same content in C-04 was Partially Supported and a narrower form holds | Partially Supported | group_C.md, 06, claims.json | C-03 | yes |
| 7 | C-10 rated Contradicted although the sentence follows the 3.25 T comparison, where the signs hold | Partially Supported | group_C.md, 06, claims.json | C-10 | yes |
| 8 | "factors of 2-3" | "two- to over threefold" | group_C.md, 06 | C-10 | no |
| 9 | toy model said to remove violations "at 0.5 to 6 T" | at 0.5, 2, 3.25 T | group_D.md, 06 | D-02 | no |
| 10 | event count; non-verbatim "by direct inspection" | fixed | group_C.md, 02 | C-01, C-08 | no |
| 11 | duplicate source row; unverified guide not marked | fixed | 06 | - | no |
| 12 | synthesis summary listed the novelty point, now Minor, among the main statements and omitted D-07 | rewritten | 06 | A-05, D-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (JCGM 100:2008): the general statement in Methods, Topic 2, that standard practice calls for uncertainties and consistent units. No verdict of Contradicted and no Major finding depends on it.
