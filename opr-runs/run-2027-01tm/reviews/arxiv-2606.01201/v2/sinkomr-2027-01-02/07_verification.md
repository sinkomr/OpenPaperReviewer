# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source in the table has the result error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-016 (16 sources). Records: `verify_citations.py` on the 15 entries present at the start gave 14 matches and one year mismatch (C-013: arXiv year 2013, journal year 2014); its journal DOI was then checked and matches. C-016 (Tao, ref 41) was cited by the review without a table entry; it was added after an OpenAlex abstract and record check. The titles the script could not find in C-007, C-009 and C-012 differ only by markup. Every recorded quotation was matched mechanically against the opened text or abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01 g↑↓ (A12) | 1.9 × 10¹⁸ m⁻² | 1.85 × 10¹⁸ | 4π·Ms·t·Δα/(g μB); Ms = 9007/4π kA/m, t = 10 nm, Δα = 0.40e-3, g = 2.1 | yes |
| F-01 maximum J_s | 9 × 10⁻⁴ erg/cm² | 8.8 × 10⁻⁴ (B12: 4.7 × 10⁻³) | ħω g↑↓/4π at 9 GHz; 1 J/m² = 10³ erg/cm² | yes |
| F-01 excess | 5 × 10¹¹ | 5.3 × 10¹¹ (B12 3.9 × 10¹¹) | 4.66e8 / 8.8e-4 | yes |
| F-01, new: table J_s read as A/m² in Eqs. 5, 6 | not in draft | θ_SH ≈ 0.6-1.5 × 10⁻³ (A12), 0.9-2.2 × 10⁻⁴ (B12) | V/(G⁻¹·w·λ·tanh(t/2λ)·J_s); ρ_NiFe 30-100, ρ_Ti 100-200 µΩ·cm | added |
| F-03 θ ratio | 6.8-17; 6-7.5 | 6.7-17; about 7 for ρ_Ti = 2ρ_NiFe | 1.33/0.20, 1.39/0.08; (15.32/9.75)(1849/466)(G_A/G_B) | corrected |
| F-02 Δα(A12) uncertainty | ±0.15e-3, 35% | upper bound only | error bars at 0 and 12 nm do not extend past the markers (embedded figure image) | reworded |
| B-01 (0006) position | 18.6°, d 4.51 vs 4.77 Å | 18.58°; 4.51; 4.77 | sin θ6 = (6/15) sin θ15; Bragg, Cu Kα | yes |
| B-06 sheet conductance | 13, 11, 5.1, 3.6 mS | 12.5, 10.5, 5.1, 3.6 | t/ρ from Fig. 1c | yes; 4 nm value de-emphasised |
| B-08 Meff, resonance field | 8.6-9.8 kG; 1190 Oe | 8.57-9.84; 1187 | in-plane Kittel, γ/2π 2.80-2.95 | yes |
| E-03 V(16)/V(4) | 0.46-0.71 predicted | 0.41-3.1 once ρ(4 nm) = 32 ± 43 is varied over 5-75 | Eq. 5, Js ∝ Δα/α² | no: replaced by ratios to 8 nm |
| C-02 WAL size | compatible with l_φ of tens of nm | l_φ ≈ 29 nm | HLN, α = 0.76, −7 µS at 2 T | yes |
| B-07 | 26%; 35% is A over B | 26.1%; 35.3% | 9007.4, 6657.9 | yes |

## 3. Quotations

All 38 claim texts were matched against the text extraction: 28 exact, 3 as words only (C-03, E-01, F-03), 7 not found (B-02, C-02, E-04, E-05, F-01, F-02, G-04). The seven were checked by hand: each is verbatim apart from line breaks, symbols or the " / " that joins two passages. Eqs. 1-3, Table 1 and Eqs. 5, 6 were checked on rendered pages.

## 4. Consistency

`build_claims.py` reported no problems after the changes; `claims.json` was built from the blocks. Appendix A of the synthesis was updated for F-06, G-03 and E-03.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | Damping falls above 4 nm, as expected when only one surface remains accessible | yes, I-2 | none | — |
| F-02 | J_s has only a unit slip; θ_SH then follows from Eqs. 5, 6 | no | answered: rough reproduction needs J_s 1000 times smaller; V_SP, Δα and artefacts remain, so Critical stays | — |
| F-03 | The A/B ratio survives unit and V_SP factors and is several-fold | partly | answered: it rests on all of B12's damping excess being pumped into Bi2Se3, which p.12 itself puts in doubt; Critical stays | — |
| G-02 | WAL and reduced interdiffusion imply protected states | yes, I-2 | none | — |
| G-04 | Ti raises the voltage 1.5-fold | yes | none | — |
| F-01 | Typographical unit error | no | answered with evidence; Major stays because the table and Eqs. 5, 6 cannot be reconciled from the paper | — |
| E-03 | ρ(4 nm) is too uncertain to predict the trend | no | analysis redone without it; confidence lowered to Medium | Fig. 1c |
| E-04 | V_SP may be a two-polarity difference or another drive | partly | possibility added; Major stays | — |
| E-02 | Angular data in S5/S6 separate the terms; cited self-induced voltage is from another geometry | partly | geometry caveat added; Major stays | — |
| E-05 | A12 does give a larger voltage | yes | none | — |
| F-06 | One benchmark sentence; no conclusion uses it | no | severity lowered to Minor | Abstract (p.1) and summary paragraph (p.12) state only the A/B comparison, which stands or falls without refs 16, 17 |
| G-03 | An aside explaining series B; no conclusion uses localization | no | severity lowered to Minor | Abstract (p.1) and p.12 summary attribute the result to interdiffusion (judged under G-01), not localization |
| B-01 | The 47.6° peak alone supports texture | yes, strongest reading | none | — |
| B-06 | Surface conduction gives rising resistivity | yes | none (numbers now start at 8 nm) | — |
| B-08 | Anisotropy could reconcile VSM and resonance | yes | none | — |
| C-02 | α = −0.76 indicates two partly coupled channels [C-008] | yes | none | — |
| D-04 | The wording is only "consistent with" | yes, strongest reading | none; Medium confidence | — |
| G-01 | Higher magnetization and lower damping with Ti | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | J_s finding omitted the unit-slip reading | A/m² and factor-1000 analysis added | group_F, 06 | F-01, F-02 | no |
| 2 | Δα uncertainty stated as ±0.15 | stated as an upper bound | group_F, 05, 06 | F-02 | no |
| 3 | E-03 prediction depended on ρ(4 nm), whose error spans zero | ratios to 8 nm | group_E, 06 | E-03 | no (confidence High to Medium) |
| 4 | Ratio 6.8-17 and "6-7.5" | 6.7-17, about 7, with the condition for 9.7 | group_F, 06 | F-03 | no |
| 5 | Sheet conductance quoted from the 4 nm point | from 8 nm | group_B, 06 | B-06 | no |
| 6 | F-06, G-03 rated Major | Minor; I-5 folded into section 4 | group_F, group_G, 06 | F-06, G-03 | no (severity) |
| 7 | Possible reading of V_SP not mentioned; Tsukahara geometry not stated; Gautam's part in the G-03 sentence omitted | added | group_E, group_G, 06 | E-02, E-04, G-03 | no |
| 8 | Ref. 41 check had no citation entry; C-013 carried the arXiv id for a journal reference | C-016 added; DOI used | citations.json, 06 | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-009 to C-012 and C-016 were read as abstracts only; no Critical finding rests on them.
