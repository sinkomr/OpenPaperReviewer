# Group C: Magnetoconductance in the fluctuation regime (68–80 K)

### C-01: low-field MC cusp over a broad range

**Check.** Fig. 2a shows a cusp in normalized R(B) at every temperature from about 27 to 78 K, and Figs. 2b–g show it in ΔG up to 90 K; Fig. S4 shows it for B06C. This is plain observation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the cusp is visible in Figs. 2a–g and S4

### C-02: Tc ≈ 66.5 K

**Check.** 66.5 K is the Tc parameter of an SF fit over 72–80 K (Fig. S3b), 5–6 K below the fitted window. In Fig. 2h, R at the Tc marker is about 33 ± 5 Ω (about 13 % of the normal-state value), about 6–7 K below the resistive midpoint (≈ 73 K) and about 20 K above where R reaches zero on the plot. Table S3 gives Tc0 = 74 K for the same sample (P-15). Two different "Tc" are in use without a definition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3b; Fig. 2h; Table S3
- **Would settle it:** a stated definition of Tc and the uncertainty of the fitted value
- **Summary:** 66.5 K is a fit parameter; Table S3 gives 74 K for the same sample

### C-03: constraint on D

**Check.** Eq. 13 with Tc = 66.5 K and Bc2(0) = 50–150 T gives D = 3.4e-5 to 1.0e-4 m²/s (calculation: D = 0.8825 k_B Tc/(e Bc2); k_B Tc/e = 5.73 mV; 50 T gives 1.0e-4, 150 T gives 3.4e-5). The quoted range 1e-6–1e-4 is 30 times wider at the low end (it would admit Bc2(0) ≈ 5000 T). [49] gives a lower bound of about 60 T for Bi2212 and no Hc2(0) (C-014); [48] could be opened only as an abstract (C-013). The constraint is stated truthfully; its stated basis supports only the top factor of 3 of an allowed range that spans a factor of 100.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Eq. 13; C-014
- **Would settle it:** the fitted D at each temperature, with the bounds
- **Summary:** the D range is 30 times wider than the cited Bc2 values imply

### C-04: SF model describes 68–78 K

**Internal evidence.** Figs. 2b–d (68, 72, 78 K) show good agreement over ΔG from about −11 mS to −33 µS. The fit has four free parameters (Tc, C, τφ, D); values of C and D are reported nowhere. The AL amplitude is fixed, ΔG_AL(0) = e²/(16ħ ln(T/Tc)). Calculation with the printed T/Tc, treating ΔG as sheet conductance: at 68 K, ΔG_AL(0) = 0.73 mS and its change at 0.8 T is at most 0.07 mS for D ≤ 1e-4 m²/s, against −11 mS observed. The data therefore require the MT term with C ≈ 2.3–6 (D = 1e-4, τφ in 4e-11–4e-10 s) and C ≈ 6–64 for D = 1e-5; at 72 K C ≈ 2.3–69; at 78 K C ≈ 0.05–1.5. The needed C thus varies by one to two orders of magnitude across 68–78 K and is above 1 at 68–72 K, where the theory has C = 1. If G is not a sheet conductance these numbers scale with the Hall-bar length-to-width ratio (not given). At 68 K the excess conductance over the normal-state estimate (B08D: 1/(193.9 + 0.7606 T) = 4.1 mS) is 4–6 times that value (R ≈ 35–50 Ω), outside the perturbative range of Gaussian theory. [5], the source of the equations, fitted SF and WL together and found SF-only fits deviate beyond low field even at 1.02–1.33 Tc (C-011); [47] fitted AL, MT, DOS and WL together (C-010).

**Alternatives.** Field suppression of a distribution of local Tc (polycrystalline film, A-02) gives a similar cusp; no test is offered.

**Strongest reading.** At 68, 72 and 78 K the field dependence of ΔG has the shape of the AL+MT expression with free amplitude and T-dependent parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–d, p. 6; C-010; C-011
- **Would settle it:** a table of fitted Tc, C, D, τφ with uncertainties at every temperature, and a joint SF+WL fit
- **Summary:** the shape fits; the amplitude comes from an unreported free C, and parameters are not tabulated

### C-05: τφ from 4e-11 to 4e-10 s

**Internal evidence.** The paper gives D ≤ 1e-4 m²/s (p. 6), τφ ≤ 4e-10 s (p. 6) and ℓφ = sqrt(Dτφ) with ℓφ = 277.81 nm at 68 K (Fig. 2b). Then ℓφ² ≤ 1e-4 × 4e-10 = 4.0e-14 m², so ℓφ ≤ 200 nm, but ℓφ² = 7.7e-14 m² as printed: a factor of 1.9 in D·τφ (1.4 in ℓφ), which is outside any rounding that "approximately 4 × 10^-10 s" (p. 6) allows. Also ℓφ² falls from 7.7e-14 (68 K) through 1.84e-14 (72 K) to 7.8e-16 m² (78 K), a factor of 98, while τφ is said to vary by 10 and D is a constant (Eq. 13). With τφ in its stated range, D would have to rise to at least 1.9e-4 at 68 K and fall to 2e-5 at 78 K. If D is instead a free parameter refitted at each temperature inside its bounds (Eq. 13 only fixes its range), the factor of 98 can be absorbed, but the 68 K inconsistency (the first calculation) cannot. No τφ(T) is shown (P-14, P-16).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–d; p. 6 (the three stated ranges and ℓφ)
- **Would settle it:** the fitted D and τφ at each temperature
- **Summary:** τφ, the D bound and the printed ℓφ cannot all hold

### C-06: ℓφ ≈ 278 nm at 68 K

**Internal evidence.** The printed values 277.81, 135.69 and 28.00 nm (68, 72, 78 K) are in Figs. 2b–d. They are not reproducible from the stated D and τφ ranges (see C-05). The conclusion that ℓφ is much larger than the 35 nm thickness at 68–72 K survives even at 200 nm. D and τφ are unreported, so the quoted number cannot be checked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–d, p. 6
- **Would settle it:** the fitted D and τφ
- **Summary:** ℓφ ≫ thickness at 68–72 K; the 278 nm value is inconsistent with the stated bounds

### C-07: SF provide the dominant contribution

**Internal evidence.** The agreement is of shape (C-04). The amplitude is set by a free C that exceeds 1 at 68–72 K (C-04). No alternative is fitted and WL is omitted even though the sources of the equations include it [C-010, C-011]. [5] found MT about 77 % at T/Tc = 1.02 and equal to WL by about 1.2 Tc, with WL alone from about 1.4 Tc (C-011); the paper at T/Tc 1.02–1.17 fits only SF. Magnitude arguments fix the AL term at less than 1 % of the data at 68 K (C-04). Whether SF dominate the field-dependent conductance in this window is a reasonable expectation but the fit does not establish it.

**Alternatives.** Distribution of Tc values, flux-flow and phase-slip contributions below the mean-field Tc; a WL term.

**Strongest reading.** The field dependence at 68–78 K has the AL+MT form with free amplitude, which agrees with fluctuation conductance being a main contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–d, p. 6; C-011
- **Would settle it:** a joint SF+WL fit with a constant D and fixed C = 1, fit-quality comparison with an inhomogeneity model
- **Summary:** shape agrees; dominance rests on a free C and no alternative

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06, C-07
- Registry changes made in this phase: none
