# Group A: Samples, preparation and basic methods

### A-01: 2212 phase identified by XRD and TEM

**Check.** Fig. 1b shows XRD peaks labelled (008), (0010), (119), STO and (319), read at 2θ ≈ 23°, 29°, 35°, 47°, 60° (±0.5°). With Cu Kα (1.5406 Å, an unstated but standard assumption) the (008) and (0010) peaks give c ≈ 30.8–30.9 Å and (119) gives d ≈ 2.56 Å, which match the 2212 cell (a ≈ 5.4 Å, c ≈ 30.8 Å, a recalled literature value, unverified). Fig. S1b gives d = 0.264 nm from one TEM image with SAED rings, indexed (119); the XRD (119) spacing is 3 % smaller, a plausible calibration difference. Not shown: which sample the XRD belongs to, an intensity scale that would reveal minority phases, and TEM "over multiple regions". The claim says the samples "exhibit" the 2212 phase, not that they are single phase, which the data support.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** peaks match 2212 c-axis and (119)/(319) spacings; sample unnamed and minority phases not addressed.

### A-02: annealing conditions stated for all films

**Claim (verbatim).** "Following deposition, the films were annealed in an oxygen atmosphere at 850 ◦ C for 1 h to promote crystallization and oxygenation." (p. 7)

**Internal evidence.** Table S2 (p. 18) lists the annealing of the four named samples: B18 880 °C for 1 h; B08D 850 °C for 1 h; B59g 830 °C for 3 h; B06C 850 °C for 3 h. The general statement therefore holds for one of the four. Table S2 also gives RF power 50 W for B08D (the text says 100 W was maintained), base pressures 1.2 × 10⁻⁷ to 4.2 × 10⁻⁷ mbar (the text says ≈ 10⁻⁸ mbar) and deposition pressure 5 × 10⁻³ mbar (the text says ~10⁻³ mbar).

**Literature.** Not needed.

**Alternatives.** A general-procedure sentence meant as a typical value. The paper does not say so.

**Standard practice.** A paper that reports sample-to-sample comparisons should give the preparation of each sample once, consistently (P-16).

**Strongest reading.** One sample (B08D) was annealed as stated; the others differ in one or more parameters, which Table S2 records.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4, p. 7; Table S2, p. 18
- **Would settle it:** one list of conditions per sample in the main text.
- **Summary:** Table S2 shows different anneal temperature, time or RF power for three of four samples.

### A-03: thickness of sample B18

**Claim (verbatim).** "Temperature-dependent resistance of the BSCCO thin film (thickness t = 35 nm)" (Fig. 1 caption, p. 3)

**Internal evidence.** The caption closes with "Results shown are for sample B18". Table S3 (p. 19) gives B18 40 nm and B08D 35 nm. The only AFM profile (Fig. S1a, p. 11) is of B08D and shows a step of about 35 nm. Table S1 gives "≈ 30 nm" for "this work". The 35 nm of Fig. 1 therefore matches the thickness of the sample used for Figs. 2 and 3, not B18.

**Literature.** Not needed.

**Alternatives.** A typo in either place.

**Standard practice.** Thickness enters the 2D argument (ℓφ against t, G-01, D-09) and should be given per sample with an uncertainty (P-3, P-16).

**Strongest reading.** B18 is between 35 and 40 nm thick; the difference changes no conclusion because ℓφ and t are compared by factors of several.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 caption, p. 3; Table S3, p. 19
- **Would settle it:** AFM thickness of B18.
- **Summary:** Fig. 1 caption and Table S3 give different thicknesses (35 vs 40 nm) for B18.

### A-04: thickness by AFM

**Check.** Fig. S1a shows one AFM line profile (B08D) with a step of about 35 nm, which matches Table S3. Profiles for the other samples are not shown and no uncertainty is given; the stated method is standard.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** AFM step shown for B08D and consistent with its table entry; other samples not shown.

### A-05: normal-state background by a linear fit

**Check.** Fig. S3a (B08D) shows the linear fit R0 = 193.89 Ω, A = 0.7606 Ω/K, which follows the data above about 110 K. The fit for B18 is not shown. The caption says the fit range is 110–300 K and the text says linearity is "in the range 110-130 K". The linear extrapolation is a modelling choice that defines the "excess" in every later SF analysis (see B-03); the claim only states the method.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** linear fit shown for B08D; range is stated inconsistently and the B18 fit is not shown.

### A-06: anti-symmetrised Hall signal

**Check.** Taking [R_xy(+B) − R_xy(−B)]/2 removes any component even in B, as the claim says. It does not remove odd-in-field artefacts, which the claim does not assert. Whether R_xx was symmetrised in the same way is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** anti-symmetrisation does what is claimed.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05 (B-01, B-03, C-01), A-03 (G-01, D-09)
- Registry changes made in this phase: none
