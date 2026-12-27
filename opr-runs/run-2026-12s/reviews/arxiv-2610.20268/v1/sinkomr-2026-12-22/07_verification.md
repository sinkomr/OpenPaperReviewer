# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | [61] Miao et al. 2014 | full text | error | unsupported (the review said the source has no such statement; it does) | A-06 redone, Supported; ref_61, synthesis Sec. 6 corrected |
| C-001 | [34] | full text | error | other (Ic(H) behaviour loosely described as a displaced or missing pattern) | B-02, E-01, ref_34 reworded; no verdict change |
| C-006 | [62] | none | could not open | — | B-04 changed to Cannot Evaluate |
| C-015 | correction notice for [25] | metadata | could not open | — | kept as a record-only note |
| C-016 | correction notice for [30] | metadata | could not open | — | kept as a record-only note |

Valid: C-002, C-003, C-004, C-005, C-007, C-008, C-010, C-011, C-012, C-013, C-014 (11 sources). C-008, C-011, C-012 and C-014 by abstract only. Quotations from full texts (C-001 to C-005, C-007, C-009, C-010, C-013) were matched mechanically against the downloaded texts. C-014, C-015 and C-016 were added in this phase (cited in Phase 1 and the synthesis without an entry). The record lookup for the correction DOI of C-015 failed (HTTP 429); its existence comes from the Crossref record of [25].

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, thickness swap with C set at ds/ξ = 2.80, 0.5 K | 6 µV | 1435 µV | same solver, start from the bulk pair potential; the 6-9 µV value is a second, nearly normal solution reached from a small negative start | **no** |
| D-03, B set 2.80 to 0.935, 0.5 K | 1554 to 1333 µV | 1553 to 1333 | re-run | yes |
| D-03, C set at 0.935, 0.5 K | -79 µV | -79 | re-run, both starts | yes |
| B-03, fit with Tc,s = 8 K, RMSE | 7.2 µV | 7.2 (unrounded parameters); 12.2 (as listed) | run again on 14 points | yes, sensitive to rounding |
| B-03, "published 15 µV" as comparison | 15 | 26 (ζI = 0.73), 14 (ζI = 0.71) in the same solver | like-for-like comparison | comparison restated |
| C-08, 0-branch RMSE | 1.2 µV, ζI = 0.32 | 1.20, ζI = 0.31; both starts | re-run | yes |
| C-07, Δs of alternative fits | 55, 72 µeV | 56, 72 | re-run | corrected |
| C-04, switching current at 0.01 K | 66-70 nA, 28 µV | 66-71 nA, 27-29 µV | 900 dpi crop, 3.48 px/nA; × 414 Ω | yes |
| C-04, Table I current | 105-110 nA | 104.6; 110 | 43.3 µV / 414 Ω; 3.5 A/cm² × π µm² | yes |
| C-09, EJ/kB | 1.6, 0.8, 0.16 K | 1.60, 0.81, 0.157 | 2.4e7 K/A × IcRN / 414 Ω | yes |
| C-01, ratios | 8.6, 46, 22, 32 | same | Table I | yes |
| A-04 | 0.31 mV, 23 % | 0.306, 23 % | πΔ/2e with Δ = 0.195 meV | yes |
| A-05 | 200 vs 182-183 µeV | 200, 183, 182 | 180 + 600/d | yes |
| B-08, log slopes | 0.8, 1.4, 2.3, 5 /K | 0.83, 1.45, 2.31, 5.3 | Fig. S1 points | yes |

## 3. Quotations

All 34 claim texts were matched mechanically against the paper's text (34 exact). Quotations from the paper in the scrutiny blocks were not checked separately.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks; the synthesis table was updated to the same values. build_claims.py reports no problem.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | With Sample C's parameters, thinning alone does produce the suppression | no; the test behind the verdict was wrong | verdict lowered (Contradicted to Partially Supported), severity lowered (Critical to Major) | Table S1 with Eqs. (2)-(8), re-solved; Sec. IV states that Py and interface parameters are sample-dependent. The attribution survives for one set only |
| B-03 | 6 K is a published value [62]; the model reproduces the tail; parameters are stated to be non-unique | partly | verdict Unsupported to Partially Supported, severity lowered (Critical to Major) | Sec. III (citation of [62]), Sec. IV and Table S1: the tail and its model description survive conditional on Tc,s = 6 K; only the absence of an own condensate is unshown |
| B-04 | The value comes from [62] | no, [62] unread | verdict Unsupported to Cannot Evaluate | — |
| A-01 | Sec. II states same-wafer references | yes | none | — |
| A-05 | The paper says two mechanisms "may contribute" and concludes "consistent with" | no | severity lowered (Major to Minor) | Sec. III, "Two mechanisms may contribute"; A-03 stands without this mechanism; the design rule that leans on it is rated under E-04 |
| A-06 | [61] states that a native Al oxide eliminates exchange coupling | no; the review misreported [61] | verdict raised to Supported | Sec. III and [61] |
| B-02, B-09 | [34] shows a similar reduction in the same stack | yes | none | — |
| B-07 | Vswitch is secondary; the conclusions rest on IcRN(T) | no | severity lowered (Major to Minor) | Sec. V names only the 30 % reduction and the tail for Sample B, so it stands without Vswitch |
| C-04 | From 0.5 to 3 K the figures agree; the factor over Sample B holds with either value | partly | severity lowered (Major to Minor) | Sec. IV (reduced model over 0.5-4 K) and Sec. V ("more than an order of magnitude": 1.1/0.028 = 39) |
| C-05 | The sentence concerns the outer Nb electrodes, not the 10 nm layer | no; the objection missed this | verdict Unsupported to Partially Supported, severity lowered (Major to Minor) | Sec. III, the sentence itself ("the 8-K transition of the Nb electrodes"); Sec. V does not use the gap value |
| C-08 | The 0-branch fit needs ζI = 0.31, outside the allowed small variation | no | verdict Unsupported to Partially Supported (severity stays Minor) | Sec. IV, "A small sample-dependent variation of the overall tunnel normalization is allowed", and the sign is called a prediction |
| C-09, D-04 | Fig. 3b is described by the model without fluctuations | yes (EJ < kBT) | none | — |
| D-01 | Sec. IV states the parameters differ | yes | none | — |
| E-01, E-02 | Offered as candidates, citing earlier work | yes | none (headline claims, narrowed) | — |
| E-03 | Framed as a risk, not a sharp limit | yes | none; "Blocked by D-03" removed, since it fails on its own (two thicknesses) | — |
| E-04, E-05 | Guidance from the data at hand | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Thickness-swap result for the C set was an unstable, nearly normal solution (6 µV instead of 1435 µV); the Critical finding and the summary rested on it | D-03, synthesis, methods table rewritten | group_D, group_E, 05, 06 | D-03, E-03 | yes |
| 2 | [61] reported as not saying that an Al oxide blocks exchange | corrected | group_A, ref_60, ref_61, 06 | A-06 | yes |
| 3 | RMSE of the alternative B fit compared with the paper's figure, not with the same solver | like-for-like values given | group_B, 05, 06 | B-03 | yes (with the defence pass) |
| 4 | Citation claim judged Unsupported with its source unread | Cannot Evaluate | group_B, 06 | B-04 | yes |
| 5 | [34] Ic(H) description | reworded | group_B, group_E, ref_34 | B-02, E-01 | no |
| 6 | [38] article number left unconfirmed; errata and [38] had no citation entry | verified and added | 01, 06, citations.json | — | no |
| 7 | Severity and verdict changes from the defence pass | see Sec. 5 | 03, 06 | A-05, B-07, C-04, C-05, C-08 | C-05, C-08 |

Final sweep: after corrections, a search of the phase files found no remaining use of the statements marked as errors (this log records them).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 ([62]; B-04 is Cannot Evaluate, B-03 is rated Medium confidence); C-015 and C-016 (the note that [25] and [30] have corrections, from record entries only).

Not verified in this phase: the reduced-model RMSE and the one-parameter sensitivity values were taken from the earlier run's scripts and not re-run; no exhaustive search for a common parameter set for Samples B and C was made.
