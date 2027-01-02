# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Haeni et al., Nature 430, 758 (2004) | metadata | could not open | — | kept as unverified; no verdict or Major finding rests on it. Open-copy search as logged in Phase 4, not repeated |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (10 sources).

Checks made: record lookup on all 11 entries (first run: 9 matches, 2 year mismatches on C-005 and C-006 because the reference text gave no year; years added, rerun: 11 matches). Recorded quotations of C-001, C-002, C-005 to C-009 matched against the copies opened in Phase 4. Abstracts of C-003, C-010 and C-011 re-fetched from OpenAlex and read.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-02, I-4 | 33 µC/cm² | 33.2 | 7.26 × 1.602e-19 × 1.7e-11 / (3.905e-10)³ = 0.332 C/m² | yes |
| F-02, I-3 | in-plane demagnetizing factor 0.09–0.11; 2.0–2.2 THz | 0.087–0.099; 1.98–2.11 THz | rectangular prism, 1 µm × (1 or 3 µm) × 85 nm; 6.7 × √N | no, corrected to 0.09–0.10, 2.0–2.1 THz; assumption about 6.7 THz now stated |
| F-03 | out-of-plane factor 0.83–0.89 | 0.83–0.87 | same prism | no, corrected |
| C-05 | about 80 % loss by 298 K | 80 % | 1.00 → 0.21 (Fig. 3E, read again) | yes |
| C-06 | Raman falls about 17 % | 17 % | (6.0 − 5.0)/6.0 (Fig. 3F inset) | yes |
| C-04 | inset a third lower than main panel | 32 % | (8.8 − 6.0)/8.8 | yes |
| A-03 | LP 0.88, 1.35, 1.44 THz; η 0.58 | same | ν_p² = 8.50; roots of ω⁴ − ω²(ν_TO² + f² + ν_p²) + ν_TO² f² = 0 | yes |
| A-06 | ratio 2.7 to 14 | 2.7, 13.4, 14.3 for rows checked | √(hf/2ε₀V)/E_vac | yes |

## 3. Quotations

All 29 claim texts were matched by build_claims.py: 27 exact, 1 with numbers and symbols ignored (C-02), 1 not found (C-03). Both were checked by hand: C-02 is split by a page number (pp. 28–29) and C-03 by the first-page footnotes (pp. 1–2); both are verbatim. Short quotations from the paper in the scrutiny blocks were spot-checked, not all compared.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; the synthesis table was updated for A-02, C-05 and C-06. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (was I-7) | Bare film with the same strain shows no loop and no written contrast, so strain alone is not enough | no | verdict lowered (Unsupported → Partially Supported), severity lowered (Major → Minor) | p. 5, Fig. 1C, Fig. 2A(i). The sentence says "this residual strain alone"; the control answers that. Local strain near metal remains a caveat that changes no conclusion as written |
| B-01, B-05, D-01 | Bare film null at ±80 V; 15 min to 2 h delay; AFM topography said to be supplied | in part | answered with evidence | — (the reply does not exclude charge held near metal) |
| C-02 | Topography and three lift heights were used | no | answered with evidence | — (neither is shown) |
| C-03 | "Cavities" means metal gaps as against bare film | yes | none | — (the claim says exclusively within cavities, and Fig. 4 is a non-resonant structure) |
| C-05 (was I-3) | All values above 300 K are suppressed; no contrast after poling at 373 K; nothing comparable outside cavities | no | verdict lowered (Contradicted → Partially Supported), severity lowered (Major → Minor) | Fig. 3E (every point at 298–473 K is low), p. 9. Loss of the response on heating survives; only the onset temperature and reversibility need correction or a caveat |
| C-06 (was I-3) | Both weaken on heating; the paper keeps distortions and switching apart elsewhere | no | verdict lowered (Contradicted → Partially Supported), severity lowered (Major → Minor) | p. 10 ("conditions required to stabilize polar order differ"), p. 14. No conclusion or headline claim rests on the Raman–PFM similarity |
| D-02, D-03 | Nulls at 30 min are stricter than positives at 2 h; 5 µm electrodes are also null | no | answered with evidence; delay removed as a confound. Severity kept: gap, geometry and replication remain | — |
| E-01, E-02 | Bare region analysed the same way averages near zero | no | answered with evidence | — (a self-referenced region averages near zero by construction) |
| F-02 | The model is called simplified and the mechanism plausible (p. 13) | no | answered with evidence; severity kept because the abstract says the model shows it | — |
| F-05 | Framed as distinct roles of environment and resonance | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 ignored the bare-film control for strain | verdict and severity lowered; main problem I-7 moved to section 4 | group_A, synthesis | A-02 | yes |
| 2 | C-05 rated Contradicted on the onset temperature alone; methods sentence on cooling (p. 27) missed | rewritten; main problem moved to section 4 | group_C, synthesis, methods | C-05 | yes |
| 3 | C-06 rated Contradicted although a narrower statement holds | rewritten | group_C, synthesis | C-06 | yes |
| 4 | Shorter delay of the nulls listed as a confound | removed; stated that it strengthens the nulls | group_D, synthesis, methods | D-02, D-03 | no |
| 5 | DC bias range given as 40–80 V | 25–80 V | group_B, synthesis | B-01 | no |
| 6 | Demagnetizing factors slightly off; assumption unstated | corrected | group_F, synthesis | F-02, F-03 | no |
| 7 | C-005 and C-006 references lacked a year | added | citations.json | — | no |
| 8 | Defences not addressed for C-02, D-01, E-01, F-02 | added | groups C, D; synthesis | C-02, D-01, E-01, F-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-004 (Haeni et al.), mentioned under A-02 only as not opened; its content is not used.
