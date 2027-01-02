# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001 to C-018 (18 sources). Record lookup (`verify_citations.py`): 18 of 18 match. Quotations were compared with the copies read in Phase 4; those not matched mechanically (C-001 to C-005, C-008, C-018: column breaks and symbols) were found by hand. C-016 to C-018 rest on abstract and introduction. Every outside source named in phases 1 to 6 has an entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, B-02, I-2 | σxx = 0.95 at 3.5 T | 0.93 | Fig. 1b re-rendered; the 0.95 ignored Rxy ≈ 5 kΩ | no, corrected |
| B-01, I-2 | 0.97, 0.98, 0.99, 1.00 at 6, 8, 10, 14 T | 0.97, 0.98, 0.98–0.99, 1.00 | pixel reading of Fig. 1b | yes |
| B-01, section 2 | within about 2% at ≳8 T | within about 4% | Fig. 3a at 8 T, 30–150 mK gives 0.965 | no, corrected |
| B-01 | R2T 5.7 kΩ gives 1.00 e2/h | 0.999 | ln4/(2π×5700 Ω) = 3.871e-5 S; e2/h = 3.874e-5 S | yes |
| D-02 | 0.965, 1.00 near 300 mK, 1.16 | same | Fig. 3a | yes |
| E-02, I-2 | 14 T minimum ≈0.99 | ≈1.00 | pixel reading of Fig. 4a: 1.066, 1.001, 0.999, 1.01, 1.089 at −15, 2, 5, 10, 19.5 V | no, corrected |
| E-03, F-06 | widths 11, 14, 26 V at ±1, 2, 5% | 11, 15, 27 V | same pixel reading | nearly, updated |
| D-04 | 7 µeV = 81 mK; 80 µeV = 0.93 K | 81 mK; 0.93 K | E/k_B | yes |
| I-3 | axis scales differ about 13 times | 13 | per decade: 67 px/0.079 above, about 64 px below | yes |
| F-04 | 1/300; 1/60 to 1/600 | same | 0.5/150, 0.5/30, 0.5/300 | yes |
| F-05 | 13.3; 12.7 with C = 165; 18.8 meV with g = 1 | 13.27; 12.65; 18.8 | ħv·sqrt(π n_imp/C); ħv·sqrt(4π n_imp/300) | yes |
| F-06 | 15.2 V | 15.3 V | 9.5×(12.7/10)² | yes |
| G-03 | 0.7 within ±6° | 6–10° from 90° | Fig. 2a points at 84° and 100° | no, corrected |
| G-04 | about 0.5 e2/h in C-001 | 0.47 (10 nm), 0.42 (13 nm) | offset at cosθ = 0 against the e2/h bar, Fig. 3b of C-001 | corrected to 0.4–0.5 |

## 3. Quotations

All 38 claim texts were matched against `paper_plain.txt`: 32 exact, 1 as words only (D-05), 5 not found (B-01, E-01, F-05, F-08, G-06). The six were checked by hand; the differences are line-end hyphenation and typeset symbols. None was altered or mislocated.

## 4. Consistency

Scaffolded `claims.json` from the registry and blocks. After the changes below, blocks, Appendix A and `claims.json` agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-01 | p. 7 offers the mechanism as a proposal by analogy | no | answered: abstract and conclusion state it as shown | — |
| G-04 | Thick films in the literature also give e2/h | partly | answered in G-04 and I-1; verdict kept | — |
| B-01, B-02, D-02 | Departures are a few percent, within geometry error | yes (Topic 1): no uncertainty is given | none | — |
| C-06, C-07, G-02, G-03 | σxy changes sign and σxx peaks at 90° | yes: a transition is credited, criticality is not | none | — |
| G-01 | Tuning is shown directly | yes | none | — |
| D-04 | The fitted energy falls steadily to a small value | yes | none | — |
| E-02 | The claim also says gate dependence is weak | yes | none | — |
| E-03 | Fig. 4b has a near-zero shoulder at 14 T | no | verdict lowered to Partially Supported; severity Major kept | Fig. 4b, 14 T trace, about 2–5 V: the stated feature exists, though a plateau is not established |
| E-04 | The window is almost wholly inside the marked range | partly | none: the neutrality shift is unexplained | — |
| F-03 | The zero-field state is insulating, as claimed | partly | verdict Contradicted → Partially Supported; severity Major → Minor | Fig. 1a, b and p. 4: no conduction at zero field; only the stated reason needs correcting, and F-01 does not depend on it |
| F-04 | The ratio is presented as inferred from data | yes | none | — |
| F-06 | "Aligns more closely" is comparative, and 27 V is nearer 15.2 V than 3 V is | no | verdict Contradicted → Partially Supported; severity Major kept | p. 9 sentence with Fig. 4a: the comparative statement holds, but gives no test of the model |
| F-07 | Eq. 6 ties fluctuation size to impurity density | yes: it does not fix σxx | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | σxx at 3.5 T; 2% band; 14 T minimum; width values; angle range | as in section 2 | group_B, group_E, group_F, group_G, synthesis | B-01, B-02, E-02, E-03, F-06, G-03 | no |
| 2 | E-03 said the derivative has no level region | shoulder acknowledged | group_E, synthesis | E-03 | yes |
| 3 | F-06 rated Contradicted although the comparative statement holds | re-rated | group_F, synthesis | F-06 | yes |
| 4 | F-03 rated Contradicted although the observation holds | re-rated | group_F, synthesis | F-03 | yes |
| 5 | E-04 listed as blocked by E-03, though it fails on its own grounds | link removed | group_E | E-04 | no |
| 6 | Thick-film values near h/e2 (C-002, C-003) left out of the case against universality; G-03 said they depend on temperature | added and corrected | group_G, ref_25, synthesis | G-03, G-04 | no |
| 7 | "h/e2 after capping" attributed to [7]; not found in the copy read | removed | ref_7, group_G | G-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The vF = 2.9 eV·Å of [30] was not found in the preprint read; the review says so.
