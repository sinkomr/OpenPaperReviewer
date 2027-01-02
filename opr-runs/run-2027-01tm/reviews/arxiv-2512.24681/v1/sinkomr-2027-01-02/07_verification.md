# Verification log

Done in a fresh context: yes (a sub-agent on the same model, given the phase files and the review, not the reasoning behind it)
Web access: yes (record lookups; source texts read from the arXiv copies saved in Phase 4)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-014 (14 sources). Each recorded quotation was matched against the saved source text (C-010 and C-012 needed a manual or second-extraction match). The record lookup gave 6 matches and 8 year differences, all the arXiv posting year against the journal year; first authors and identifiers agreed. Journal DOIs for C-002, C-003, C-004 and C-011 were also looked up and matched. Published versions were not opened; each note says which version was read. The correction to ref. [3] mentioned in the synthesis comes from the Phase 1 record check; nothing rests on it.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-10, I-1 | V(ω_m) = I_p(R1 + 3R3 I0²/2); sidebands -1/2 of current part | same | 3R3 I0² sin²ω_c t · I_p sin ω_m t = (3/2)R3 I0² I_p sin ω_m t − (3/4)R3 I0² I_p [sin(ω_m+2ω_c)t + sin(ω_m−2ω_c)t] | yes |
| B-10, I-1 | 13 % fall of resistance at 40 nA | 13.1 % | (15.3−13.3)/15.3; it is the cycle-averaged differential resistance | yes, wording made precise |
| I-1 | C·R about 3 ns; 30 fF × 100 kΩ | 2.7 ns | 15×10^-6 / (5 × 2π×177) | yes |
| C-02, I-2 | A = 7×10^-6 V s/m per unit strain | 6.95×10^-6 | 6.58×10^-16 × 3/(2×1.42×10^-10) | yes; β = 3 is above the value of about 2 in C-001 |
| C-02, I-2 | E = 8×10^-6 V/m; 8×10^-11 V; ×30 = 2×10^-9 V; table rows | 7.7×10^-6; 7.7×10^-11; 2.3×10^-9 | ω = 1112 s^-1, u = 10^-3; 8×3.87×10^-5 S × 10^5 Ω = 31 | yes |
| C-02 | shortfall above 10^3 | 2×10^3 to 6×10^3 | 5 to 15 µV / 2.3 nV | yes |
| D-03, I-2 | pseudo/applied field < 10^-7; mixed term < 10^-9 V | 8×10^-8; bound about 10^-10 V | 8×10^-6/10^2; second-order term below E_pseudo × 10 µm | tightened to 10^-10 V |
| D-03 | 2.5 Ω, 0.1 µV | 2.5 Ω, 0.12 µV per sideband | 0.5 Ω/V × 5 V; × 98 nA / 2 | yes |
| A-01 | 1.17°; 2.81×10^12 cm^-2 at 1.1° | same | n = 8θ²/(√3a²) | yes |
| B-05 | intercepts within 0.3 and 1.5 µV | −0.2, −1.0 µV | straight lines through Fig. 3e,f end points | yes |
| E-04, E-06 | about 2 µV; −0.3 and −5 µV | 1.9; −0.33, −4.9 | straight lines through Ext. Figs. 4a,b, 5a end values | yes |

Figures looked at again: Fig. 3 and Ext. Fig. 2b (300 dpi). Both zero-current and sideband features are odd in D near neutrality and keep one sign across D = 0 at ν = ±4.

## 3. Quotations

All 36 claim texts were compared with two text extractions by `build_claims.py`: 19 exact, 2 as words only, 15 not found by the script. The 15 not found and the 2 words-only matches were compared by hand against the extracted text around their location (A-04, B-03, B-05 to B-09, C-01, C-03 to C-05, D-01 to D-04, E-05, E-07, F-03); the mismatches come from inline mathematics and line breaks. No wording error that changes meaning was found.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for B-03, B-06, D-04 and E-01.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-10 (Critical) | Near neutrality the signals reverse with D, as the dipole does and as a transverse voltage set by resistance need not; two devices; linear in drive | no: the review's pickup model was said to reproduce the set | finding rewritten to state what pickup does and does not reproduce; verdict and severity kept, now resting also on the ω_m scaling (B-06) | — |
| C-02 (Critical) | The zero-current voltage is odd in D, as Ω × pseudo-field should be | partly | reply stated; size shortfall stands; added that at ν = ±4 it is not odd in D | — |
| D-03 (Critical) | Pattern is even in D, changes sign at each filling, and grows with ω_m, which strain-driven resistance change should not | no: elastoresistance alone does not grow with ω_m | alternative completed with gate-line pickup (hypothesis) and the ω_m point conceded; kept | — |
| B-06 (Major, Contradicted) | The data agree with eq. (3); delivered strain might grow with ω_m | partly | reply stated; confidence High to Medium | — |
| B-09 (Major) | The overlay is the predicted ratio | yes: any modulated second-order term gives it | none | — |
| C-03 (Major) | Only the pseudo-field can act without current | yes, C-02 | none | — |
| E-04 (Major) | D-even, n-odd is the band-velocity signature | yes | none | — |
| F-03 (Major) | Demodulation removes static terms | yes: drive-synchronous extrinsic and electrical terms remain | none | — |
| B-03 (was Major, Contradicted) | Both maps are odd in D near neutrality (p.10 says "near the CNP") and "consistent with" is weak wording | no | verdict and severity lowered | p.10, "antisymmetric behavior under reversal of the perpendicular electric field (D/ϵ0) near the CNP", with Fig. 3a: the sideband carries the D-odd dipole reading, so no conclusion rests on the ω_m map |
| D-04 (was Major, Contradicted) | The sentence is about the zero-current and band-velocity-driven terms, which do vanish for real fields (SI Table 2) | no | verdict and severity lowered | p.13, "the band velocity-driven Vxy^ωm±ωc"; SI Table 2: no band-velocity term at sum or difference frequencies. The dipole terms that remain are covered by D-03 and I-1 |
| E-01 (was Major, Contradicted) | SI section II calculates a finite dipole in strained BLG | no | verdict and severity lowered | SI section II, Figs. S1, S2: the physics statement holds; what fails is one citation for background to Fig. 5, and no headline claim rests on it |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Pickup model presented as reproducing all observations; D reversal dismissed | Limits stated; gate-line route added as hypothesis; ω_m scaling made the first ground | group_B, 06 | B-10 | no |
| 2 | B-03 judged Contradicted on the ω_m map | Partially Supported, Minor | group_B, 06 | B-03 | yes (Contradicted, Major) |
| 3 | D-04 read "these signals" as every ω_m±ω_c voltage | Partially Supported, Minor, Medium | group_D, 05, 06 | D-04 | yes (Contradicted, Major, High) |
| 4 | E-01 rested on another group's different samples and ignored SI section II | Partially Supported, Minor | group_E, ref_50, 06 | E-01 | yes (Contradicted, Major) |
| 5 | B-06 confidence High with delivered strain unmeasured | Medium | group_B, 06 | B-06 | confidence only |
| 6 | D-03 alternative did not account for the ω_m dependence; bound loose | Gate-line pickup added; bound 10^-10 V; D-03 no longer says eq. (1) captures these components | group_D, 06 | D-03 | no |
| 7 | C-02 omitted the D parity; β range stated as 2-3 | Parity at both fillings added; β about 2, 3 taken as generous | group_C, 06 | C-02 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review relies on. The paper's other references were checked for their records only (Phase 1), and the review makes no statement about their content.
