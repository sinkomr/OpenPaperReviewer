# Group D: Coupled-mode model and coupling rates

### D-01: Eq. 4 as the eigenvalues of Eq. 3

**Claim (verbatim).** "The magnon-photon eigenmodes, resulting from Equation 3 are then given by the expression [70]:" (p. 9)

**Internal evidence.** Eq. 3 has off-diagonals g + i gamma and g - i gamma. A 2 x 2 matrix's eigenvalues contain the product of the off-diagonals, (g + i gamma)(g - i gamma) = g^2 + gamma^2, which is real and positive: level repulsion only, with g = 0 and gamma = 0.2 GHz acting as a coherent coupling of 0.2 GHz. Eq. 4 instead has (g - i gamma)^2, which needs both off-diagonals equal to g - i gamma. Eq. 4 also has (kappa_m + kappa_p)/4 inside the root; the determinant gives (kappa_m - kappa_p)/4.

**Literature.** Wang and Hu [C-002], cited for Eq. 3, write the dissipative case with the same J - i Gamma on both off-diagonals.

**Alternatives.** Typesetting errors, with the code using the correct matrix; the paper does not give the code, so this cannot be checked (P-1, P-10).

**Strongest reading.** A symmetric matrix with J - i Gamma is meant. Fig. 5a shows the slope suppression such a matrix gives, and gamma and g are read from measured intervals (sec. 4.3), so correcting the equations leaves the conclusions standing.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 3, 4; C-002
- **Would settle it:** the corrected equations and the simulation code showing which matrix produced Figs. 5, S16-S19.
- **Summary:** Eq. 4 does not follow from Eq. 3, and Eq. 3 as printed cannot give dissipative coupling.

### D-02: gamma_diss of 0.2 GHz

**Claim (verbatim).** "we obtain quantitative parameter estimates for γdiss ≈ 0.2 GHz" (p. 9)

**Internal evidence.** It is half of a 0.4 GHz interval marked by eye on one mode in Fig. 5c. In Fig. 3d the slope at the same mode and temperature falls from about 0.072 to 0.051 GHz/mT and stays below its mid value over about 1.1-1.3 GHz. The paper's simulation with 0.2 GHz (Fig. 5a, digitized by this review) does show a suppression, to about 0.03 GHz/mT, but only about 0.5 GHz wide: deeper and narrower than the data. Eigenvalues of the symmetric matrix alone give about 7% suppression, so the simulated depth comes from the S21 expression, which is not given. The recipe "half the range" is not derived: with unequal widths (2 and 0.6 GHz) the real parts of these eigenvalues coincide only at zero detuning, so there is no coalescence interval to halve.

**Literature.** Level attraction theory [C-002], [C-003] does not supply this recipe in the sections read.

**Alternatives.** Another value of gamma with another input-output expression; line-shape distortion (C-05).

**Standard practice.** Global fit with uncertainty (P-9, P-11).

**Strongest reading.** A dissipative rate somewhere in the 0.1-1 GHz range, if the features are dissipative; the value 0.2 GHz is not determined.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3d, 5c, sec. 4.3
- **Would settle it:** complex-S21 or line-position fits of several modes, reporting gamma and its uncertainty.
- **Summary:** Read by eye from one mode with an underived recipe, no fit or uncertainty; the simulated suppression is narrower than the measured one.

### D-03: coherent coupling, g of about 0.8 GHz

**Claim (verbatim).** "...achieving substantial coherent coupling between the STO cavity and the Fe ferromagnetic resonance in a wide temperature range." (p. 13)

**Internal evidence.** Fig. 5f gives a splitting near 1.6 GHz on one mode at 50 K; g = 0.8 GHz. Including unequal widths, splitting = 2 sqrt(g^2 - ((kappa_m - kappa_p)/4)^2), so g is about 0.87 GHz. With kappa_m = 2 GHz > g this is not strong coupling; the paper does not say it is. Anticrossings persist from 20 to 300 K (Fig. S13). No uncertainty is given.

**Literature.** [C-002].

**Alternatives.** None credible for the anticrossings.

**Standard practice.** Fit over several modes (P-9, P-11); not needed for the order of magnitude.

**Strongest reading.** As written, g of order 0.8 GHz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5f, S13
- **Summary:** The measured splitting supports g near 0.8 GHz, without a fitted uncertainty.

### D-04: damping rates

**Check.** No cavity widths are shown for kappa_p = 0.6 GHz. kappa_m = 2 GHz follows from 34 mT x 0.063 GHz/mT = 2.1 GHz, but the 34 mT is not shown, is a Fe-side value, and is then used for the STO-side model, where the radiative loading differs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: sec. 4.3
- **Would settle it:** the width fits for both configurations.
- **Summary:** Neither damping rate is backed by shown data.

### D-05: the model reproduces the main features

**Claim (verbatim).** "...it enables a satisfactory reproduction of the most important physical features." (p. 9)

**Internal evidence.** At 50 K the STO-side model reproduces the number and place of anticrossings (Fig. 5d,e). At lower temperature the agreement fails in mode frequencies: Fe side, model peaks in Fig. S18 are spaced about 1.1 GHz at 5 K against 1.35 GHz measured, and about 3.2 against 2.7 GHz at 30 K (± 0.2). STO side at 5 K, the model (Fig. S17f) predicts a dense set of strong features where the data (Fig. S17c) show almost none. No residuals or fit quality are given.

**Alternatives.** Effective permittivity or mode assignment that differs between configurations (B-03).

**Standard practice.** Overlay of measured and model frequencies (P-11).

**Strongest reading.** Qualitative agreement, good at 50 K, not quantitative at 30 K and below.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S17, S18
- **Would settle it:** mode frequencies from data and model tabulated at each temperature.
- **Summary:** Good at 50 K; mode spacings and low-temperature spectra disagree with the data.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05
- Registry changes made in this phase: none
