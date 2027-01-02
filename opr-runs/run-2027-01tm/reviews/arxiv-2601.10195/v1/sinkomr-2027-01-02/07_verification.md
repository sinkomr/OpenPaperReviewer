# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | [14] Li et al. (preprint) | full text | error | other | Redo B-08: the review said no carrier density was found, but Fig. 2(e) plots RH(T) |
| C-012 | [16] Feig et al. | abstract | could not open | — | Keep marked unverified; no finding rests on it |
| C-013 | [17] Eppinga and Wiegers | metadata | could not open | — | Keep marked unverified; A-03 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-009, C-010, C-011 (10 sources). Their quotations were matched mechanically against the downloaded texts (all verbatim). Statements attached to C-002, C-005, C-006, C-009, C-010, C-004 were checked against the source text. The record lookup gave year mismatches for C-001 and C-003 (preprint year against journal year); both now carry the journal DOI, and 13 of 13 records match. The published abstract of [15] (OpenAlex) also says superconductivity emerges below 0.69 K.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-08 | κ 7.67 / 4.50 | 7.67 / 4.50 | 231/4 = 57.75 = 2(7.67)²/ln 7.67; 404/15 = 26.9 = 2(4.50)²/ln 4.50 | yes |
| C-08 | about 5.5 with quadratic Hc1 | 5.5–5.6 | Hc1ab = 8.2/(1-(0.4/0.805)²) = 10.9 Oe; 404/10.9 = 37 | yes |
| C-03 | 4πχ ≈ -68 for H//c | -67.9 | ρ = 2×1153.2/(6.022e23×496.0e-24) = 7.72 g/cm³; 4π×(-0.7)×7.72 | yes |
| C-09 | 119 and 68 nm | 119.4, 68.2 | √(2.068e-15/(2π×0.0231)); 2.068e-15/(2π×119.4e-9×0.0404) | yes |
| C-09 | 37.7, 21.6 from 0.231, 0.404 T | 37.7, 21.6 | same formulas | yes |
| C-10 | 40 Oe; 915 nm | 40.1 Oe; 915 nm | Φ0 ln 7.67/(4π(289.2 nm)²) = 4.01 mT | yes |
| C-10 | λc/λab should be 1.75 | 1.75 | 37.7/21.6 | yes |
| D-03 | 46-fold | 45.9 | 1.06/0.0231 | yes |
| D-01 | 3.42/0.84; ρ(300 K) 0.225 vs 1.73 | 4.07; ratio 7.7 | Fig. 5(a), 2(a) | yes |
| D-02 | 1.06 → 0.45 T | as read | Fig. 5(b), (c) | yes |
| B-06 | 1.8e-8 m³/C | 1.76e-8 | 8.8e-8 Ω m / 5 T; 1/(3.54e26 e) | yes |
| B-07 | 320 and 6 cm²/Vs | 324, 5.6 | 1/(n e ρ) with ρ = 54.5 and 1730 µΩ cm | yes |
| B-03 | RRR 31.7 | 31.7 | 1.73/0.0545 | yes |
| C-07 | 1.75 | 1.749 | 404/231 | yes |
| B-08 (new) | n of [14] 3.6e20 (1.5 K), 5e21 (high T) | 3.6e20, 4.8e21 | 1/(e RH), RH ≈ 1.72e-8 and 1.3e-9 m³/C; cross-check 5.2 µΩ cm / 3 T | yes |

Figure values checked again: Figs. 2, 3, 4 (axis in kOe, so 231 Oe is confirmed) and 5, and Fig. 2(e) of [14].

## 3. Quotations

All 38 claim texts were matched against the paper's text: 37 exact; B-05 matches only as words (the symbol ρxy) and was checked by eye. Quoted phrases in the C-08 and D-02 findings are verbatim.

## 4. Consistency

No disagreement found between scrutiny blocks and the synthesis appendix before the changes below. `claims.json` was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-08 | Label swap is notation; the H//ab Hc1 has little demagnetization; type-II holds regardless | partly | verdict lowered (Unsupported → Partially Supported) and severity lowered (Critical → Major) | p. 4 (plate 6×4×0.05 mm) with Fig. 3(c) and p. 7: in-plane field needs little correction, so κ ≈ 4.5 and type-II stand in narrower form |
| C-03 | Same: the 15 Oe in-plane value needs little correction | no | verdict lowered (Unsupported → Partially Supported); Major kept | p. 4 and Fig. 3(c): the in-plane value survives as an estimate of 11–15 Oe; H//c does not |
| C-09 | No conclusion uses ξ | no | severity lowered (Major → Minor); verdict kept | Abstract and Conclusion contain no ξ; their statements stand after recalculation |
| C-10 | No conclusion uses λ | no | severity lowered (Major → Minor); verdict kept | Abstract and Conclusion contain no λ; as above |
| C-11 | A side remark on p. 9, repeated nowhere | no | severity lowered (Major → Minor); verdict kept | p. 9 only; Abstract and Conclusion stand without it (the Conclusion compares Tc with 2H-TaS2 only) |
| D-01 | A fourfold rise is larger than sample variation; #S2 is labelled | yes | none; Major kept (no point between 0 and 3 GPa, different specimen) | — |
| D-02 | p. 9 and Fig. 5(c) give the numbers openly | partly | none; Major kept, since the abstract's "slight" must be reworded | — |
| D-03 | Arithmetic slip; the rise is even larger | yes | none; Major kept: the Introduction's summary factor changes tenfold | — |
| C-06 | "suggests"; Hc2 is far below the Pauli limit | yes | none | — |
| B-08 | [14] plots RH, and "seems" hedges the Conclusion | no | answered with evidence; verdict and Major kept: at 2 K the [14] density equals the paper's | — |
| B-02 (Contradicted, Minor) | "close to 2" and "suggesting" are loose; the mechanism point rests on unchecked textbook knowledge | no | verdict lowered (Contradicted → Unsupported), confidence Medium | p. 6 with Fig. 2(a): the paper's α = 2.55 fails to show the reading but does not by itself exclude it; nothing else uses it |
| B-06 | Typographical exponent; n is consistent | yes | none | — |
| B-07 (Contradicted) | The Hall specimen may have a lower ρ | partly | confidence High → Medium | — |
| C-05 | Typo in Conclusion | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-08 said no carrier density was found in the cited copies; [14] plots RH(T) | Rewritten with the values; C-008 marked corrected | group_B.md, ref_14.md, 06_synthesis.md, citations.json | B-08 | no |
| 2 | C-08 said neither κ is usable and argued from λc/ξc, which is not a κ relation | Replaced by the anisotropy-order argument; narrower statement stated | group_C.md, 05_methods.md, 06_synthesis.md | C-08 | yes |
| 3 | Defence-pass lowerings (section 5) | Blocks, synthesis text, tables and headline assessment updated; no Critical finding remains | group_B.md, group_C.md, 06_synthesis.md | B-02, B-07, C-03, C-08–C-11 | yes (B-02, C-03, C-08) |
| 4 | C-001 and C-003 records gave preprint ids with journal years | Journal DOIs | citations.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-008 is corrected and used as now described).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [16] (C-012): the TaSnS2 RRR and anisotropy values in B-03 and C-07, stated as unverified. [17] (C-013): the agreement with the powder lattice parameters (A-03) and the earlier powder report (F-02). No Critical or Major finding rests on either.
