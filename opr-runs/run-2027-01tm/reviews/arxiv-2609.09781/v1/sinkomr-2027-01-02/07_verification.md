# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error, and none that the search found was cited without an entry in the citations table.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Abrikosov, Europhys. Lett. 49, 789 (2000) | metadata | could not open | none | kept as unverified; no verdict rests on its content, Eqs. 8-9 are used as the paper states them (Phase 4 logged the search for an open copy) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-013 (12 sources). The record lookup matched all 13 DOIs. Quotations of C-001, C-002, C-004, C-005, C-007 to C-010 were found by text match in the copies read; those of C-003, C-006, C-012 and C-013 were compared with the abstracts re-opened through OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-06, synthesis | MR at 2 T: 120 % (Fig. 5a), 264 % (4 K), 146 % (9 K) | 119 %, 262 %, 144 % | curves read from 600 dpi renders: ρ(5.5 K) = 0.317/0.145; Fig. 6a pixels at 2 T; Table III 0.3/0.139 | yes |
| C-06 | 5 T: 230 % vs 235 % (4 K), 193 % (9 K) | 221 %, 235 %, 194 % | same; Table III 0.45/0.139 = 224 % | yes; synthesis wording tightened |
| C-06 | at 20 K, 19 % and 39 % (Table III) vs 41 % and 47 % | 19 %, 40 % | ρ0 + αT² + α_ph T⁵ at 20 K; Fig. 6a pixels | yes |
| C-01, C-02 | 780 % at 14.8 T; slopes 55.5, 27.9, 4.9 %/T | 781 %; 55.6, 28.0, 4.9 %/T | straight-line fits over 5.5-14.9 T (9 K over 5.5-14.5 T) | yes |
| D-02 | without M, ρxx² share 4-6 % (9 points) | 3-5 % | least squares, c + α″(ρxx−ρ0) + bρxx² on re-digitized Fig. 7b | yes |
| D-02, I-2 | with M, one fit covers all 12 points, rms 0.004, b = 1.5×10⁻⁴, share 50-63 % | not reproduced: rms 0.014, b = 0.8×10⁻⁴, share 27-38 % (M at 5 T); rms 0.010, b = 1.8×10⁻⁴, share 56-69 % (M extrapolated to zero field) | M at 5 T (100-280 K): 1.07, 1.05, 1.025, 1.00, 0.97, 0.94, 0.895, 0.845, 0.815, 0.775, 0.73, 0.685; extrapolated M interpolated from 1.02 (90 K), 0.956 (150), 0.876 (200), 0.80 (230), 0.748 (250), 0.575 (280) | no; corrected |
| D-02 | nine points with M at 5 T: 54-64 % | 55-64 % | same | yes |
| D-03 | quoted parameters miss the top points by up to 25 % | 28 % | 0.511 predicted vs 0.399 read at ρxx = 52.1 | no; corrected |
| F-04, F-06 | γ = 0 to 1: 2.4-5.4, 3.3-7.3, 9.4-20.8 T; table matches γ ≈ 0.01 | same; γ = 0.0085 | Eq. 10 with Table IV inputs | yes |
| F-06 | kT = 1.7 meV, ħeB/m* = 1.0 meV at 5.5 T | 1.72, 1.03 meV | m* = 0.62 mₑ | yes |
| F-06 | (eB/ħ)^{3/2} = 2×10¹⁷ (2.56 T), 3×10¹⁸ cm⁻³ (15 T) | 2.4×10¹⁷, 3.4×10¹⁸ | direct | yes |
| E-05, F-06 | pocket density 6×10¹⁶ to 2×10¹⁸ cm⁻³ | 6×10¹⁶ to 3×10¹⁸ | k₁k₂k₃/3π² with 2×10⁸, 4.5×10⁷, 2×10⁸ to 10¹⁰ m⁻¹ | upper end no; corrected |
| F-07 | ρxy ≥ 10³ µΩ cm at 5 T | 1.04×10³ | B/(n0 e), n0 = 3×10¹⁸ cm⁻³ | yes |
| F-07, I-1 | pocket fraction of order 2×10⁻⁴ or less | 3×10⁻⁴ | 3×10¹⁸/10²² | no; corrected |
| F-02, I-1 | µ = 0.45 m²/Vs, µB ≈ 7 at 15 T | 0.449, 6.7 | 1/(neρ0), n = 10²² cm⁻³; about 1 for the 6×10²² of F-03 | yes; range added |
| A-01, A-02, A-03, F-03 | 98.505 Å³; 2.577 Å; RRR 467; n = 6×10²² cm⁻³ | 98.505; 2.577; 468; 6.2×10²² | direct | yes |

## 3. Quotations

All 39 registry claim texts were matched against the paper's text: 38 exact. E-01 was not matched because the Fig. 1 caption interrupts the sentence in the text extraction; checked by hand, it is verbatim. All "Claim (verbatim)" lines in the blocks matched apart from the same E-01 sentence.

## 4. Consistency

No verdict, severity or confidence differed between blocks and synthesis table before this phase's changes. `claims.json` was built from the registry and the corrected blocks with `build_claims.py`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-06 | headline MR and linearity come from the field sweeps, which agree with Table III at 5 T | no | severity lowered, Major to Minor | Sec. II D, Fig. 6a: Table III feeds only the α_mag reading (Sec. II D, C-07) and a remark on FAN (Sec. III, F-05), both judged on other grounds, so the 2 T discrepancy calls for a stated protocol and changes no surviving conclusion |
| C-07 | "evolves through SCR and FAN" refers to the rise from 0 to 2 T | partly | none | the 2 T value is the one in doubt, and the largest value is at 5 T in FM2 |
| D-02 | skew scattering is expected in a clean crystal; the fit is excellent to 250 K | partly | answered with evidence; refit figures corrected | — |
| D-03 | the fit is shown and describes most points | yes | none | — |
| D-05 | curvature of ρxy opposite to M and ρxx at 60 K; agrees with Shiomi et al. | yes | none | — |
| D-06 | the tilted helix of Yamazaki et al. allows a chirality | yes | none | — |
| E-01 | the claim says "semi-Dirac-like" and App. C gives the fits | yes | none | — |
| E-02 | identical cutoff and k-mesh for all phases (App. B) | no | answered with evidence | — |
| E-05 | the Fig. 8 insets show a minimum at Y rising both ways | no | answered: two directions do not show a closed pocket | — |
| F-02 | two-carrier compensation generally gives quadratic MR; the data are linear and the Hall slope positive | no | verdict lowered, Unsupported to Partially Supported; severity Major to Minor | Sec. III (compensation paragraph) with Fig. 6a: compensation of the named kind is disfavoured; wider multiband transport is judged under F-07, and no further conclusion depends on F-02 |
| F-04 | γ is stated as assumed from CrAs; even γ = 1 leaves FM2 within 15 T | partly | none (narrowed form survives, so Major) | — |
| F-05 | hedged ("may be attributed"); FM2 is argued separately | no | severity lowered, Major to Minor | Sec. III: the FM2 argument ("A particularly important consequence follows for the FM2 phase") does not use this explanation, so removing it leaves the other conclusions as written |
| F-06 | "can access" is hedged and Eq. 10 gives at most 6.6 T (FM2, 4 K) for any γ | no | γ objection accepted and the block rewritten; verdict and severity kept because no closed pocket is shown (E-05); confidence High to Medium; blocked-by E-05 added | — |
| F-07 | Sec. III allows a small pocket beside a large Fermi surface and offers only a framework | partly | answered with evidence | — |
| G-02 | Fig. 6 shows phase-dependent transport | yes (the narrowed form) | none | — |

F-06 is the closest call: a reader who accepts the calculated band as a pocket would rate it Partially Supported, Major.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | AHE refit with M overstated as a single good fit to all points | ranges for both M definitions and both point sets | group_D, synthesis | D-02 | no |
| 2 | "up to 25 %" | 28 % | group_D, synthesis | D-02, D-03 | no |
| 3 | pocket density upper end | 3×10¹⁸ cm⁻³ | group_E, group_F | E-05, F-06 | no |
| 4 | pocket fraction | 3×10⁻⁴ | group_F, synthesis | F-07 | no |
| 5 | γ range presented as a reason the regime may not be reached | stated that it does not put FM2 or FAN out of reach | group_F, synthesis | F-06 | no (confidence lowered) |
| 6 | µB quoted for one density only | range 1-7 | group_F, synthesis | F-02, F-07 | no |
| 7 | defence pass on C-06, F-02, F-05 | as in Section 5; C-06 finding and figure moved to minor points; group F counts updated | group_C, group_F, synthesis | C-06, F-02, F-05 | F-02 yes |
| 8 | abstract-only sources | notes record the re-opening | citations.json | none | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Abrikosov 2000), and the companion paper ref. [33], not opened. The review uses Eqs. 8-9 as the paper states them (F-06, F-07); the R = 1/(n0 e) estimate under F-07 therefore holds for the formulas as the paper gives them.
