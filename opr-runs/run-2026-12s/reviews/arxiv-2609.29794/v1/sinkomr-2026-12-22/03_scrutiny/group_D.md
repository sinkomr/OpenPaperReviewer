# Phase 3: Group D, Series trends and crystal field

### D-01: Easy-axis change

**Claim (verbatim).** "the crystal field favors an easy a-axis for R = Tb–Ho and an easy b-axis for R = Er, Tm" (Abstract)

**Internal evidence.** chi_a is largest for Tb, Dy, Ho and chi_b for Er, Tm above TN; alpha_J is negative for Tb, Dy, Ho and positive for Er, Tm. Ho and Er are only weakly anisotropic. Errors in the appendix statements are judged separately (D-07, D-08).

**Literature.** Sign change between Ho and Er is textbook (not separately opened).

**Alternatives.** Anisotropic exchange instead of CEF above TN: not excluded, but the Stevens sign argument fits.

**Standard practice.** P-14: inelastic neutron data would fix the scheme; the paper says so.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 6a-10a, 13, A.14
- **Summary:** Anisotropy above TN and the Stevens-factor sign change support it.

### D-02: TN scaling

**Check.** Recomputed from Table 1: TN/TN(ideal) = Tb 1.70, Dy 1.83, Ho 1.10, Er 1.21, Tm 2.07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 11a, Table 1
- **Summary:** Tb and Dy lie well above the line from Gd.

### D-03: Deviation factors

**Check.** With the derivative value 37.4 K for Tb the factor is 1.62; with Table 1 39.3 K it is 1.70. The defining formula is printed as (g - J)^2 J(J+1); it should be (g - 1)^2 J(J+1), which is what the tabulated dG values use.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 11a, Table 1
- **Summary:** Factors recompute to 1.6-1.7, 1.8 and 2.1.

### D-04: θavg scaling and RKKY

**Claim (verbatim).** "The substantially improved linearity between dG and θavg support RKKY mediated exchange in the RAlGe series" (Sec. 4.1; Fig. 11b)

**Internal evidence.** Line from Gd (-66 K x dG/15.75): predicted -44.0, -29.7, -18.9, -10.7, -4.9 K for Tb-Tm; measured -43.8, -23.4, -8.9, -7.6, -2.0. Ratios 1.00, 0.79, 0.47, 0.71, 0.41. In absolute terms the scatter (up to 10 K of 66) is smaller than for TN; in relative terms Ho and Tm deviate as much as any TN (factors 2.1, 2.4). With the average of the directional values in Fig. 13 instead, Tb, Dy, Ho become -51, -30, -10 K (Dy moves onto the line, Tb and Ho do not).

**Literature.** [45] (not opened) is cited for CEF cancellation on averaging.

**Alternatives.** Any isotropic spin exchange, not only RKKY, scales with dG; lattice contraction also changes couplings across the series; fit-window and averaging effects at small theta.

**Standard practice.** P-13: uncertainties and averaging definition; a quantitative goodness of fit for both panels.

**Strongest reading.** θavg becomes less negative monotonically from Gd to Tm and roughly tracks dG.

**Severity (Phase 7).** Table 1 and Fig. 11b answer much of the objection: θavg is monotonic in dG while TN is not (Tb 39.3 K above Gd 34.7 K), and the rms departure from the line through Gd is 5.6 K of 66 K (8 %) for θavg against 9.4 K of 34.7 K (27 %) for TN (Tb to Tm). The comparative statement holds; RKKY is worded as support and is not repeated in the abstract or Sec. 5. A caveat on the large relative misses suffices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 11b, Table 1, Figs. 5-10 captions, Fig. 13
- **Would settle it:** Fits of an averaged χ done one stated way over one window, with the residuals against dG compared for θ and TN.
- **Summary:** θavg falls with dG, but Ho and Tm are off by factors above 2 and the values depend on the averaging.

### D-05: Stevens factor sign

**Check.** alpha_J is negative for Ho and positive for Er and Tm; the sentence should read R = Er, Tm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. 4.1
- **Would settle it:** None
- **Summary:** Ho cannot be in both lists; Er and Tm are meant.

### D-06: CEF parameter signs

**Claim (verbatim).** "we indeed observe a change in sign of both B02 and B22 from positive values for R = Tb–Ho to negative values for R = Er, Tm" (Sec. 4.1; App. A; Fig. A.14)

**Internal evidence.** I recomputed Fig. A.14 from Fig. 13 and Eqs. A.2: every point reproduces, provided θb(Er) = +6 K. Fig. 13d labels it -6.0(4) K, but the plotted b-axis line (H/M = 16.6 at 200 K, 25.2 at 300 K, mu = 9.7) gives θb of about +4 K, so the label has the sign wrong. The Er closed-circle B22 is about +0.004 meV, positive. With θp set to the mean of the three directional values (-4.3 K) all routes give B22 = -0.013 and B20 = -0.018 meV.

**Literature.** Eqs. A.2 cited to [48,53,54] (not opened).

**Alternatives.** None.

**Standard practice.** P-14.

**Strongest reading.** B20 changes sign between Ho and Er; B22 does so in two of three routes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. A.14, Fig. 13d
- **Would settle it:** Use a self-consistent θp and correct the Fig. 13d label.
- **Summary:** B20 changes sign; for Er one of the three B22 routes stays positive.

### D-07: Which parameter sets the easy axis

**Claim (verbatim).** "the change from having an easy a- to b- axis on crossing from HoAlGe to ErAlGe is due to the changing sign of the leading B22 parameter" (Appendix A)

**Internal evidence.** With z = b, x = c, y = a: θa - θc = K B22/5 and θb - (θa+θc)/2 = -3 K B20/10, K = (2J-1)(2J+3). Easy b against a requires B22 < -3 B20, which the sign of B22 alone does not give. The paragraph itself says negative B20 favours b, and the main text stresses B20.

**Literature.** Stevens operator definitions (textbook).

**Alternatives.** Typo for B20.

**Standard practice.** P-14.

**Strongest reading.** The change to easy b follows mainly from the sign change of B20 (jointly with B22).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. A, Eqs. A.2
- **Would settle it:** Correct the sentence.
- **Summary:** By the paper's own frame, B20 governs the b axis; B22 alone splits a from c.

### D-08: Origin of the spread

**Claim (verbatim).** "The wide range of possible values may reflect either unaccounted for uncertainties in the determination of the Weiss temperatures and/or the limitations of using a Hamiltonian truncated at second-order terms." (Appendix A)

**Internal evidence.** Adding Eqs. A.2 gives (θa+θb+θc)/3 = θp exactly. The paper sets θp = θavg from a fit to the averaged susceptibility, which differs from that mean (Tb -43.8 vs -51.3 K; Dy -23.4 vs -29.9; Tm -2.0 vs -5.1). With θp equal to the mean, the three routes coincide: B20, B22 = Tb 0.119, 0.114; Dy 0.077, 0.083; Ho 0.018, 0.038; Er -0.018, -0.013; Tm -0.086, -0.080 meV (using θb(Er) = +6 K).

**Literature.** None.

**Alternatives.** The mismatch between θavg and the mean is itself a Weiss-temperature determination effect, so the paper's first reason covers it loosely.

**Standard practice.** P-14.

**Strongest reading.** The spread is a consequence of the choice of θp; second-order truncation may still make the values inaccurate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. A.2, Fig. 13, Table 1
- **Would settle it:** Repeat Fig. A.14 with θp = mean of θa, θb, θc.
- **Summary:** The spread comes from a θp that breaks the identity built into Eqs. A.2.

### D-09: Averaging definition

**Claim (verbatim).** "The right axis shows the average of the individual inverse (M/H)−1 curves for each orientation." (Fig. 5 caption (and Figs. 6-10))

**Internal evidence.** Sec. 3.2.2 and 4.1 define (M/H)avg as the mean of the three M/H, then inverted. For DyAlGe at about 32 K, chi = 0.37, 0.08, 0.08: inverse of mean is about 5.6 and mean of inverses about 9. The purple curve in Fig. 7a has its minimum near 5.5, so the text is right and the captions wrong. The two definitions give different θ (for Dy roughly -17 to -20 K against -29 K from the Fig. 13 parameters).

**Literature.** None.

**Alternatives.** None.

**Standard practice.** P-13.

**Strongest reading.** The averaged curve is 1/mean(M/H).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2.2, Fig. 7a
- **Would settle it:** State the formula in the captions.
- **Summary:** The text and the plotted curve use the inverse of the averaged susceptibility.

### D-10: CEF splitting scale

**Claim (verbatim).** "diagonalizing the approximate CEF Hamiltonians indicates that the scale of the CEF splitting is largest for DyAlGe and TmAlGe, on the order of 150 K, and smallest (≈ 50 K) in HoAlGe and ErAlGe" (Sec. 4.1)

**Internal evidence.** No table or figure of levels, and which of the parameter estimates was used is not said.

**Literature.** None.

**Alternatives.** Fourth and sixth order terms can change the splitting substantially.

**Standard practice.** P-1, P-14.

**Strongest reading.** Qualitative ordering consistent with observed anisotropy.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1
- **Would settle it:** Tabulate the eigenvalues and the parameters used.
- **Summary:** No eigenvalues or parameter set are given.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
