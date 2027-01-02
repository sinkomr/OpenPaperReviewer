# Phase 3: Group C: Frequency dependence and models

### C-01: Critical force rises with frequency

**Check.** Fig. 3 shows the shift in all three wells, as thermally assisted hopping predicts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** All three wells show the onset shifting to higher force at 100 kHz.

### C-02: Size of the frequency dependence of the work

**Check.** 10.2 / 7.8 = 1.31 at 185 fN (well #2, still rising at 100 kHz); 1.1 / 0.08 ≈ 13 (well #3). Both agree with the text at its stated precision.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c
- **Summary:** Fig. 3b gives about 30 % at the largest force and Fig. 3c about 13 times, in line with the quoted 25 % and factor of about ten.

### C-03: Equation (1) for the displacement

**Claim (verbatim).** "the average displacement is described analytically as" (Results p. 7, Eq. (1))

**Internal evidence.** F l0 r_k / (k_BT √(4r_k²+Ω²)) is N·m·s⁻¹/(J·s⁻¹), a pure number, not a length. Eq. (2) is dimensionally a work and follows from l_Ω = 2F l0² r_k/(k_BT √(4r_k²+Ω²)) through W = πF l_Ω sin φ with sin φ = Ω/√(4r_k²+Ω²). Check for well #4: F = 4 fN, l0 = 6.6 nm gives F l0²/k_BT = 3.0 nm against 2.9 nm plotted, so the fit used l0².

**Literature.** The review from which the expression is taken was not opened beyond its abstract [C-009]; the finding rests on dimensions.

**Alternatives.** None: this is a typographical error.

**Standard practice.** P-17. Note also that Eq. (2) peaks at Ω = 2r_k, not at Ω ≈ r_k as the sentence above it says.

**Strongest reading.** The corrected form with l0² is what the fits use.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (1), (2); Supp. Table 2
- **Would settle it:** Print l0² in Eq. (1).
- **Summary:** As printed, Eq. (1) is dimensionless; a factor l0 is missing. Eq. (2) and the plotted fits are consistent with l0 squared.

### C-04: Quantitative agreement with two parameters

**Claim (verbatim).** "stochastic physics is evidently in quantitative agreement with the analytic expressions in equations 1 and 2, using only two fitting parameters" (Results p. 7; Fig. 5)

**Internal evidence.** Weak-drive curves of #4 to #10 follow the expressions over one to two decades. For #3 the l_Ω and W fits need l0 = 3.9 and 2.0 nm, stated in the text. Eqs. (1), (2) assume motion along the force, while the measured work carries cos θ (p. 4). If l_Ω is the full displacement, a response driven by F cos θ gives l0(l_Ω)² ∝ cos θ and l0(W)² ∝ cos²θ, so cos θ = (2.0/3.9)² = 0.26 (θ ≈ 75°). This is this review's hypothesis; θ is not reported for well #3, and it is falsified if the measured θ is near 0.

**Literature.** Not needed.

**Alternatives.** The paper suggests a small systematic error.

**Standard practice.** Fit procedure, fitted force values and residuals are not given (P-11).

**Strongest reading.** Stochastic-resonance line shapes describe the weak-drive data, with well-dependent parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; Supp. Table 2; Fig. 5c
- **Would settle it:** Report θ for every well and refit with F cos θ.
- **Summary:** Shapes agree; well #3 needs a third parameter (l0 = 3.9 and 2.0 nm), which the paper states and cannot explain.

### C-05: Simulations agree with strong-drive data

**Claim (verbatim).** "we can still rely on our numerical simulations, which agree well with the data" (Results p. 7; Fig. 5)

**Internal evidence.** Vector paths of Fig. 5 (about 5 % uncertainty) at the largest drive: l_Ω = 17 nm measured against 4.5 nm simulated (#3) and 17 against 8.4 nm (#4). Work, measured against simulated (the simulations stop at 100 kHz): #3 1.2e-22 against 5.5e-22 J at 0.3 kHz (×0.21), 4.8e-22 against 8.5e-22 J at 1 kHz, 1.55e-21 against 1.96e-21 J at 100 kHz (×0.8); #4 4.4e-22 against 1.1e-22 J at 0.13 kHz (×3.9), 3.0e-21 against 1.56e-21 J at 100 kHz (×1.9). Supp. Table 1 gives the reason for the displacement: the #3 potential has minima at ±3.47 nm, so square-wave motion has a first harmonic of only 4.4 nm. Supp. Note 1 quotes 18 nm for these wells.

**Literature.** Not needed.

**Alternatives.** If the 1D simulation stands for motion projected on the force, the displacements would agree for cos θ ≈ 0.26 (#3, the value C-04's hypothesis gives) and 0.5 (#4). The paper neither says this nor reports θ for these wells, it plots l_Ω on both sides as the same quantity, and the work differences remain.

**Standard practice.** A simulation used quantitatively is compared with data at the same parameters with stated tolerances (P-27); its inputs should reproduce the measured well separation, as the Methods (p. 10) say was intended.

**Strongest reading.** The simulations reproduce the qualitative trends (frequency dependence, onset) and give work within a factor of 2 at the highest frequencies (#3 within 1.5 above 5 kHz).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; Supp. Tables 1, 2; Supp. Note 1
- **Would settle it:** Rerun #3 and #4 with well separations that reproduce the measured strong-drive l_Ω, with the force projected by θ.
- **Summary:** At the largest drive, measured displacement is about 4 (#3) and 2 (#4) times the simulated one; work differs by up to 5 times (#3, low frequency) and 2 to 4 times (#4).

### C-06: Simulations capture all features for wells #1 and #2

**Claim (verbatim).** "our simulations capture all the features discussed above except for the experimental noise" (Results pp. 6–7; Fig. 4)

**Internal evidence.** Fig. 4a–d and g,h agree in trend and order of magnitude. Fig. 4e reaches about 4e-10 m at high frequency; Fig. 4f levels at about 2e-9 m (read from the plot, ±30 %).

**Literature.** Not needed.

**Alternatives.** A too-soft simulated well at low drive.

**Standard practice.** P-27.

**Strongest reading.** Qualitative features are reproduced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e,f
- **Would settle it:** Overlay simulation and data on one axis.
- **Summary:** Trends match, but the weak-drive displacement floor of well #2 is about 0.4 nm measured against 2 nm simulated.

### C-07: Stochastic resonance for weak drives

**Claim (verbatim).** "Results reveal characteristic stochastic resonance behavior for weak drives" (Abstract; Results p. 7; Fig. 5)

**Internal evidence.** Weak-drive W(Ω) rises and falls about a maximum and l_Ω(Ω) rolls off, in wells #3 to #10. Noise spectra without drive give 7±2 and 3±1 kHz.

**Literature.** The framework is standard [C-009, abstract only].

**Alternatives.** Deterministic relaxation in a single soft well would also give a Debye-like peak; the telegraph noise (Supp. Fig. 2) and Lorentzian noise excess exclude it.

**Standard practice.** Stochastic resonance is often shown against noise strength (temperature); here it is shown against frequency at fixed temperature, which establishes noise-assisted two-state response (P-25).

**Strongest reading.** As written: noise-assisted two-state response.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5; Supp. Figs. 5, 6; C-009
- **Summary:** Work peaks with frequency in eight wells, follows the two-state form, and independent noise spectra give compatible rates.

### C-08: Independent hopping rates agree with the fits

**Check.** Differences are 0.9σ and 0.1σ with uncertainties added in quadrature. The simulated rates (1.0 and 6.2 kHz) differ from experiment by about 5 and 2 times; the claim does not cover them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Supp. Fig. 6; Fig. 5c,g
- **Summary:** 7±2 against 5±1 kHz and 3±1 against 3.1±0.4 kHz agree within about one standard deviation.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
