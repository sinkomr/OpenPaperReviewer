# Phase 5: Methods deep-dive

The Supplemental Material (SM Notes 1 to 7) was not supplied, and the main text has no Methods section; several topics below are therefore "not enough detail" rather than a finding that something is wrong. Own recomputations from the PDF's vector figures are approximate (about ±0.005 T, ±0.02 kΩ, ±2 nA) and are listed in `07_verification.md`.

## Topic 1: Electron temperature, thermometry and heating at large bias

**What the paper does.** Measures dV/dI against I_dc up to 200 nA at nominal temperatures from 60 mK (Figs. 3, 4) and reads the large-bias plateau at 4 kΩ as a "critical quantum fluctuation regime" (Sec. II.C, p.7). Thermometry, filtering, excitation current and the electron temperature at 200 nA are not stated.

**What standard practice requires.** An estimate or exclusion of electron heating at large dc bias: the same-class study [64] uses crossing points in |I_dc| that do not depend on the lattice temperature to rule out Joule heating (C-003).

**Assessment.** Gap. At 200 nA and about 4 kΩ the dissipated power is of order 0.1 nW (own estimate). The plateau equals the zero-field resistance above T_c, so heating of the electrons above T_c is an ordinary explanation that nothing in the paper excludes.

**Claims affected.** E-08, E-09, E-10, B-05, D-09, G-01.

**What would close it.** Electron-temperature estimate at 200 nA (for example from a thermometer or noise), crossing points in I_dc, and bias-versus-temperature scaling.

## Topic 2: Conversion to sheet resistance and the quantities near R_Q

**What the paper does.** Reports sheet resistances ρ_xx and, as ratios, R_c = 0.62 R_Q (3980 Ω) and 6.8 kΩ ≈ R_Q (Secs. II.A, II.B). The device geometry, contact arrangement and the geometry factor are not stated (the main text has no Methods; SM Note 1 not available).

**What standard practice requires.** A stated geometry factor with an uncertainty carried into every ratio to R_Q, since the headline claims depend on a few per cent of closeness (P-4, P-17).

**Assessment.** Gap in disclosure, with correct arithmetic. 3980/6453.2 = 0.617 and 6.8/6.453 = 1.054 were recomputed and agree. The statements "close to R_Q" and "nearly quantized" depend on a conversion whose uncertainty is not given.

**Claims affected.** C-02, C-03, D-01, D-02.

**What would close it.** Geometry, contact configuration (two-terminal or four-terminal and the aspect ratio), and an uncertainty on each quoted resistance.

## Topic 3: Finite-temperature scaling

**What the paper does.** Takes isotherms of ρ_xx(B⊥) at 0.3 to 1.9 K, finds a crossing, and collapses data from 0.3 to 1.1 K with B_c = 0.345 T, R_c = 3980 Ω and zν_B = 2.3 (Sec. II.B; Fig. 2b, 2c). No fit procedure or uncertainties are given.

**What standard practice requires.** A stated fit, the exponent with its error, a test against fixed values (4/3 and 7/3), and comparison of R_c with the normal-state resistance and of H_c with H_c2(0) (C-001; P-24, P-25).

**Assessment.** Gap with a reasonable collapse. Own digitisation: the seven isotherms cross at 0.375 T and 4.03 kΩ (spread 0.07 kΩ), not at 0.345 T; the 60 mK trace passes 4 kΩ at about 0.33 T; the collapse spread is 1% to 3% near the critical point and larger in the tails; the window is under 0.6 decade and reaches T_BKT; the sensitivity of the collapse to zν is weak (zν from about 2 to 3.4 give similar residuals once B_c is refitted, with B_c and zν correlated). The figure's x-axis label reads "T/K^2.3" where T^(1/2.3) is meant.

**Claims affected.** C-01, C-06, C-07, C-08, C-03, C-05.

**What would close it.** A fit with uncertainties and its window dependence; B_c stated as the crossing field or the fit parameter; R_c/R_N and H_c/H_c2.

## Topic 4: Definitions of T*, T_c and the BKT analysis

**What the paper does.** T_c is the 20% criterion with a 10-30% band; T_BKT = 1.05 K is read from a V ∼ I³ line in a log-log inset (Fig. 1e); T* is "the onset temperature of the deviation from metallic behavior" with ±1 K bars (Fig. 1b, 1d) and is read at ν = 1.62 as the superconducting onset (≈0.35 K) and at ν = 2.5 as a slope change on a 4 kΩ plateau (≈6 K).

**What standard practice requires.** T_BKT from an exponent α(T) crossing 3 (C-012); an identical, stated criterion for T* at all fillings; an independent pairing probe before T* is called a pairing scale (C-001, C-004; P-27, P-30).

**Assessment.** Gap. No α(T), no criterion for T*, and the symbol T* labels two different events. The 6 K scale is a shallow feature of a resistance plateau (a dip of about 4% below the 3 K maximum and a rise of about 6% to 7.5 K, read from Fig. 1b).

**Claims affected.** A-03, B-02, B-03, B-04, B-05, D-08.

**What would close it.** α(T) for the V-I curves, the T* definition with its error, and a pairing probe above T_c.

## Topic 5: Controls separating a bosonic from a fermionic reading

**What the paper does.** Offers R_c near R_Q, a zero Hall trace, a logarithmic resistance, a zero-bias peak and large-bias convergence as evidence for a localized-pair Bose insulator (Secs. II.B, II.C, III). It excludes weak localization (D-06) and compares with granular films [36].

**What standard practice requires.** A comparison where the effect should be absent: the normal-state resistance and H_c2 for the R_c test (C-001); a test of σ ∝ ln T against ρ ∝ -ln T and of the amplitude against interaction-correction theory (C-002); the Hall response across fillings (C-009); the zero-bias peak against bias dephasing of localized electrons (C-003).

**Assessment.** Gap, and the central one. Own checks: ρ, σ and ln ρ are equally linear in ln T over 0.2 to 3 K (rms residual about 3% of range), and the size of the logarithmic term at 0.5 to 1 T is 0.6 to 1.0 e²/h per e-fold, of the order of the interaction-correction scale e²/(2π²ħ) = 0.32 e²/h; the large-bias resistance, the zero-field resistance above T_c, the high-T plateau and R_c are all 4 kΩ. Each fermionic reading predicts the same observations (C-002, C-003).

**Claims affected.** C-03, C-05, D-03 to D-09, E-03, E-09, E-10, G-01.

**What would close it.** R_c/R_N and H_c/H_c2 across fillings, the Hall resistance at several fillings, a pair-sensitive measurement on the insulating side.

## Topic 6: Consistency between text and figures

**What the paper does.** Quotes B_c = 0.345 T, I_c ≈ 85 nA, R_c = 3980 Ω, 6.8 kΩ, T* ≈ 6 K, T_c ≈ 1.2 K and T_BKT = 1.05 K.

**What standard practice requires.** One value per quantity across abstract, text, captions and figures (P-16, P-18).

**Assessment.** Mostly sound with two mismatches. I_c = 85 nA (text) against the peak at ±58 nA (Figs. 3a, 3b, 3d); B_c = 0.345 T (text) against the crossing at 0.375 T (Fig. 2b arrows). R_c, 6.8 kΩ, 0.62 R_Q and the 4 kΩ large-bias value are consistent across Figs. 1b, 2b, 3a, 3e. Figs. 3a and 4b overlap in field values and appear to be the same data (consistent values), with the reuse not stated.

**Claims affected.** C-01 and E-01.

**What would close it.** Define I_c and B_c once and use them throughout.

## Topic 7: Model comparison (Fig. 4)

**What the paper does.** A two-channel (G_coh + G_inc) Andreev and Coulomb-blockade model is simulated and compared qualitatively with dV/dI(I_dc) (Sec. II.D; Fig. 4).

**What standard practice requires.** Stated parameters, the map from ε to I_dc, a fit with residuals, and the parameter trends with field (C-005, C-006; P-2, P-10, P-23).

**Assessment.** Gap. No parameters, no fit and no unit for G_A; the simulated peak is about twice the measured height with a divergent tip.

**Claims affected.** F-01, F-02, F-03, E-03, D-09.

**What would close it.** The fit values and uncertainties of G_A, E_C and J at each field.

## Topic 8: In-plane field, Pauli limit and the SM replications

**What the paper does.** Shows in-plane dV/dI (Fig. 3b) and refers all FTS, replication and doping-dependence evidence to SM Notes 3, 4, 5, 6 and 7.

**What standard practice requires.** The key replication in the main text or an accessible SM; the Zeeman energy compared with the Pauli limit (P-15, P-20).

**Assessment.** Cannot be assessed for the SM. The in-plane critical field of about 4.6 T is about twice the weak-coupling Pauli estimate (1.86 T/K × 1.2 K = 2.2 T), which is not discussed.

**Claims affected.** C-09, C-10, E-04, E-05, E-06, E-07, F-03.

**What would close it.** The SM; a discussion of Zeeman pair breaking.

## Topic 9: Availability of data and code

**What the paper does.** States that "the data that support the findings of this study are openly available" (p.9) with no repository or code statement; the SM URL is a placeholder, "[URL will be inserted by publisher]".

**What standard practice requires.** A named repository or a contact route, and the analysis code or enough description to repeat the FTS and model fits (P-1, P-2).

**Assessment.** Gap.

**Claims affected.** All (reproducibility); C-07 and F-03 in particular.

**What would close it.** A DOI for the data and the fitting scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Code or precise analysis description | departs | Topics 3, 7, 9; C-07, F-02 |
| P-3 | Uncertainty on headline quantities | departs | Topics 3, 4; C-01, C-07, B-03 |
| P-4 | Uncertainty carried into derived ratios | departs | Topic 2; C-02, D-02 |
| P-5 | Calibration (thermometry, bias, ν, D) | not enough detail to tell | Topics 1, 2; E-08 |
| P-6 | A comparison where the effect should be absent | departs | Topic 5; C-05, D-02, D-09 |
| P-7 | Analysis choices fixed in advance or disclosed | not enough detail to tell | Topic 3; C-06 |
| P-8 | Ordinary alternatives tested | departs | Topic 5; B-03, C-05, D-09, E-09 |
| P-9 | Steps from raw data to T*, T_c, B_c, R_c, zν | departs | Topics 3, 4; B-03, C-07 |
| P-10 | Raw data beside processed data | complies for Figs. 2b/2c; departs for Fig. 4 | Topics 3, 7; F-01 |
| P-11 | Robustness to processing choices | departs | Topics 3, 4; C-07, B-02 |
| P-12 | Tier-3 evidence strong enough to exclude ordinary explanations | departs | claims B-03, C-03, C-05, D-02, D-09, E-09, G-01 |
| P-13 | More than one independent measurement per headline | departs | B-03, D-09, G-01 |
| P-14 | Conclusions no stronger than results | departs | A-07, G-01, G-02 |
| P-15 | Values beyond established limits | departs | Topic 8; E-07 |
| P-16 | Same value across text and figures | departs | Topic 6; C-01, E-01 |
| P-17 | Derived numbers recomputable | complies | Topic 2; C-02, D-01 |
| P-18 | Figures show what the text says | departs (minor) | Topic 6; C-01, C-06, E-01 |
| P-19 | Separate panels show different data; reuse stated | departs (reuse of Fig. 3a data in Fig. 4b not stated) | Topic 6; F-01 |
| P-20 | Number of independent samples | not enough detail to tell | Topic 8; C-09 |
| P-21 | Effect sizes with uncertainties, not only collapse by eye | departs | Topic 3; C-06, C-07 |
| P-22 | Exclusion rules and example selection disclosed | not enough detail to tell | Topic 3; Figs. 1-3 |
| P-23 | Scatter fits the stated measurement | not enough detail to tell | Topic 3; C-06 |
| P-24 | B_c, R_c, zν by stated fit and against 4/3, 7/3 | departs | Topic 3; C-07, C-08 |
| P-25 | R_c versus R_N and H_c2 | departs | Topics 3, 5; C-03 |
| P-26 | Insulating behaviour tested against activated, ln T and interaction forms | departs (activated tested by eye; interaction corrections not) | Topic 5; D-03, D-06, D-07 |
| P-27 | T_BKT from α(T) | departs | Topic 4; A-03 |
| P-28 | Joule heating or electron temperature at large bias | departs | Topic 1; E-08, E-09 |
| P-29 | Hall resistance versus normal-state and prediction | departs | Topic 5; D-04, D-05 |
| P-30 | Independent probe for the pairing scale | departs | Topic 4; B-03 |

## Effect on verdicts

No verdict changed in this phase. The own recomputations in Topics 3 and 5 were made during Phase 3 and are already reflected there.
