# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Ravel and Newville (2005) | abstract | error | unsupported | dropped as benchmark; checklist items P-1, P-2, P-4 now this review's judgement |
| C-010 | Cococcioni and de Gironcoli (2005) | abstract | error | unsupported | dropped as benchmark for P-7; same |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009 (8 sources). The record lookup (`verify_citations.py`) matched all eight; abstracts were re-read through OpenAlex, and the saved preprint texts of C-001, C-002 and C-006 were searched. C-002 also supports the lattice parameter used in A-03; `used_for` was updated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-2 | 0.56 (0.44) of the way, about +2.4 to +2.6 | 0.55–0.56 (0.44) | pixel read at half height: 7717.8, 7719.6, 7721.1, 7721.9 eV; (7719.6 − 7717.8)/3.3 = 0.55 | yes |
| B-04 | nearer divalent side at height 0.2–0.3 | 0.24 at 0.3 | (7717.0 − 7716.2)/(7719.6 − 7716.2) | yes |
| B-04, I-2 | 0.96, ±0.25 | 0.96, ±0.25 | (2.026 − 1.919)/(2.030 − 1.919); 0.028/0.111 | yes |
| D-04 | 0.107 ± 0.032 Å, about 3 | 0.107 ± 0.032, 3.4 | √(0.028² + 0.015²) = 0.032 | yes |
| D-05, I-3 | +0.015 ± 0.037; −0.010 ± 0.054 Å | same | 3.386 − 3.371, √(0.034² + 0.014²); 3.876 − 3.886, √(0.052² + 0.014²) | yes |
| F-01, I-3 | −0.067, −0.022; +0.004, −0.029; 2.1σ | same | ideal shells 3.905·√3/2 = 3.382 and 3.905; (3.386 − 3.315)/0.034 = 2.1 | yes |
| D-06 | sums 4.4, 8.1, 12.1, 10.1 | 4.4, 8.1, 12.1, 10.2 | squares of the listed deviations | last one corrected |
| A-03 | 0.0101 ± 0.0007 Å | same | 3.9032 − 3.8931; √(0.0003² + 0.0006²) | yes |
| C-04 | 0.7 of the fit error | 0.67 | 0.010/0.015 | yes |
| E-03 | +0.06 balances −0.06 | same | 0.06 × (+1); 0.03 × (−2) | yes |

## 3. Quotations

All 35 claim texts were matched against the plain text of the paper: 32 exact. E-01 (split by table text), G-01 and G-06 (line-break hyphens) were checked by hand and are verbatim. The short quotations "close to +2", "can potentially lead to" and "within the limits of measurement error" are in the paper. The C-001 quotation is in the saved preprint.

## 4. Consistency

No differences were found between blocks, synthesis table and `claims.json` after the rebuild. `claims.json` was rebuilt with `build_claims.py --write`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-04 (Critical) | Sec. V claims only that the moment "can potentially" rise with lattice parameter; Table I has two 2Nb spin states with different Co–O | partly | answered in the block; kept Critical: no calculation varies the lattice parameter, and plausibility does not make a narrower established form | — |
| G-02 (Major) | Measured a: Co-only 3.8931, below undoped; Nb-doped higher (Sec. III A) | yes, in G-02 and F-02 | none: these do not isolate vacancies, and it is a premise of G-04 | — |
| B-04 (Major) | Sec. III B says "close to +2"; first shell matches Co2+; two Nb per Co | partly | answered in the block; kept: abstract and Sec. V state "+2" and the edge stays above the divalent position | — |
| D-05, F-01 (Major) | Third shell agrees with calculation against ideal SrTiO3; "within error" | partly | answered in the blocks; severity kept (the discussion builds on an observed contraction); verdict changed to Unsupported (correction 1) | — |
| E-04 (Major) | Two Nb per Co remove the need for vacancies; first shell excludes a nearest vacancy for most Co; vacancies would bind to Co | no | verdict lowered to Supported, severity removed | Sec. II (composition), Sec. III C (529 meV), Sec. III D and Tables I, II (2.026 against 1.929 Å), Sec. IV. Suppression is a statement of reduction, which these establish together; direct oxygen measurement would be a further test |
| F-03 (Major) | Sec. IV argues from the charges of the Co and Nb regions | yes: no control calculation separates them | none | — |
| F-06 (Major) | Table I: the second shell depends on the compensator | yes, in F-06 | none: supports a contribution, not a decisive one | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Contradicted" used where the errors still allow the stated decrease | Unsupported | group_D, group_F, synthesis, claims.json | D-05, F-01 | yes |
| 2 | E-04 treated charge balance as an alternative, though it supports the claim | Supported, severity none; I-4 removed and later problem renumbered | group_E, synthesis, claims.json | E-04 | yes |
| 3 | Two papers named as benchmarks do not state them in what was read | citations removed | checklist, synthesis, citations.json | checklist, methods | no |
| 4 | Sum of squares rounded wrongly | 10.2 | group_D | D-06 | no |
| 5 | Edge maximum described as near the divalent side although the references differ by about 1 eV | reworded | group_B | B-04 | no |
| 6 | Synthesis said other references were record-checked; some lookups had failed | reworded | synthesis | references | no |
| 7 | C-001 and C-002 `used_for` incomplete | updated | citations.json | A-03, C-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error, apart from the entries that record its removal.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. E-02 remains Cannot Evaluate because only the abstract of C-003 was reached. C-008 and C-010 are removed.
