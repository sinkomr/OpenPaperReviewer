# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, not the reasoning behind them)
Web access: yes

## 1. Sources

No source has the result "error" or "could not open" among those a finding rests on. Two sources were confirmed by record only and stay unverified:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Park et al. 2021 (ref. [8]) | metadata | could not open | none | stays unverified; F-04 also rests on the paper's own reference list and C-008 |
| C-010 | Doiron-Leyraud et al. 2003 (ref. [33]) | metadata | could not open | none | stays unverified; no statement rests on its content |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Record lookup: all ten DOIs match (C-003 failed once with HTTP 429 and matched on retry). C-002: the recorded quotation is from the published abstract, not from the arXiv version that had been given as the URL; it was checked on the publisher page and the URL and note were updated. The source itself and its use are correct, apart from the wording in correction 4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, B-01 | ρ(300)/ρ(100) ≈ 3.6 | 3.57 | 138.5/38.8, redigitized | yes |
| E-01 | model ratio ≤ 1.69 | 1.69 | 3^0.48 | yes |
| E-01, B-01 | ρ0 = −87 µΩ cm | −88 (rms 0.15) | least squares, 98–298 K | yes |
| B-01 | pure T^0.53 rms 14; best exponent 1.11; local exponent 1.57 to 0.88 | 12.7; 1.06; 1.63 to 0.77 | same digitization | approximately; wording changed to approximate values |
| E-01 | µ_d 210–350 K, µ_V ≈ 130 K | 209–348, 128 | E/k_B for 18, 30, 11 meV | yes |
| E-01, C-05 | 3/α = 0.75, β = 0.5 at α = 4; 0.68 needs 6.25 or 4 and 14 | same | β = 1 − 2/α; 1/4 + 1/b = 0.32 | yes |
| B-04 | +160% at 2 K, +40% at 20 K | +140%, +70% | 0.57/0.24; 1.74/1.02 (Fig. 2d inset, enlarged) | no; corrected |
| B-07 | A/γ² = 1.4×10⁻⁶ from the inset | 1.1×10⁻⁶ | (1.02 − 0.24)/396 / 1764 | no; corrected |
| C-04 | E_c = 0.040 meV | 0.040 | 2×10.6²/5594 | yes |
| D-03 | m* = 8.1 m0; F ≈ 1.4 kT | 8.05; 1.39 kT | 7620/(4√55940); k_F = (10/5594)^¼ | yes |
| D-01 | R = 0.43, 0.11, 0.57 | 0.43, 0.11, 0.575 | X/sinh X at B = 20.6 T | yes |
| E-03 | Zeeman 0.5–0.9 meV | 0.52–0.93 | µ_B B for g = 2 | yes |
| E-05 | a few to tens of tesla | about 5–30 T | F = ħ(E/v)²/2e, v ≈ 1–1.5 eV Å | yes |

## 3. Quotations

All 34 claim texts were matched against the unlayouted text: 32 exact. C-01 and C-06 were not matched mechanically (symbols) and were checked by hand on pp. 5; both are verbatim. No other quotation from the paper was found wrong.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and claims.json before the changes below. claims.json was rebuilt from the registry and blocks; the F-02 change was made in the block and the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | Other channels add to the model's e–e term | partly | answered with evidence: with non-negative terms up to linear the ratio is at most 3; a steeper phonon term contradicts p. 7 and voids the 0.48–0.53 comparison. Verdict and severity kept | — |
| B-01 | The curve is plainly concave; 0.53 is the exponent of a fit with offset | yes | none | — |
| E-02 | Phonons give n ≥ 1 | yes | none | — |
| B-04, E-03 | The model and Kohler analysis are in the supplement | yes (supplement unavailable) | MR figures corrected; argument still holds | — |
| B-06, E-04 | The two-band fit in the supplement gives carrier signs; positive R_H does not exclude mobile electrons | partly | wording on the Hall sign softened; verdicts kept | — |
| C-01, E-05 | DFT shows the Dirac crossings; steep bands reach E_F | yes | none | — |
| C-03 | A HOVHS needs only one flat direction (det of Hessian zero), and the unfitted branch in Fig. 3f looks flat | no: the block said both directions were needed | that argument removed. Verdict and severity kept on the remaining gaps: one branch fitted, no range test, no E_VHS, rise comparable to resolution, for a tier 3 headline claim. This is a judgement experts could weigh differently | — |
| C-05 | The effective exponent over 1–12 meV need not equal the asymptotic one | no | answered in the block; the polynomials are still not given | — |
| D-03 | Fig. 4d shows three probes agreeing at 6–10 m0 | yes | none | — |
| E-06 | Fig. 5d summarizes results argued above | yes | none | — |
| F-01 | p. 10 notes that mobility depends on sample quality | yes | none | — |
| F-02 | The statement is hedged and nothing depends on it | no | severity lowered Major → Minor | p. 9, "appears to host"; Sec. III (p. 10) does not claim a new ground state, so the other conclusions stand unchanged |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Magnetoresistance percentages misread from the inset | +140% and +70% | group_B, synthesis | B-04 | no |
| 2 | Kadowaki–Woods recomputation did not reproduce | 1.1×10⁻⁶ from the inset against 1.4×10⁻⁶ quoted | group_B, synthesis | B-07 | no |
| 3 | "The saddle needs both directions" conflicts with the higher-order criterion in C-002 | argument and summary rewritten | group_C, synthesis | C-03 | no |
| 4 | β = 0.5 attributed to C-002, which gives −1/4 for a quadratic-by-quartic saddle | 0.5 attributed to the formula of C-001 for quartic in both directions; 0.25 to C-002 | group_C, synthesis, 05_methods | C-05 | no |
| 5 | Synthesis said the Dirac crossing is above E_F; the figure draws it below | wording corrected | synthesis | C-01 | no |
| 6 | Hole-dominated R_H presented as against "high-mobility electrons" | stated as not excluding them | group_E, synthesis | E-04 | no |
| 7 | Severity too high for a hedged, unrepeated sentence | Major → Minor | group_F, synthesis, claims.json | F-02 | severity only |
| 8 | Fit statistics given more precisely than the digitization supports | approximate values | group_B, synthesis | B-01 | no |
| 9 | C-002 URL did not contain the recorded quotation | publisher URL and note | citations.json | C-03, C-05 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the corrected statements; no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (that ref. [8] concerns trilayer graphene rests on its record title only; F-04 does not depend on it); C-010 (none).
