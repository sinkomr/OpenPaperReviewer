# Group B: Josephson origin of the zero-bias enhancement (Fig. 1)

### B-01: zero-bias enhancement grows with junction conductance

**Check.** Fig. 1c and its inset show a zero-bias peak that grows monotonically with 1/R_J (about 17 curves from 0.33 to 5.0 µS), reaching about 38 nS. This is an observation and plain from the figure (P-16). The y axis of Fig. 1d is labelled µS while the inset of Fig. 1c, with the same peak at about 38, is in nS; this is a labelling error (see B-04).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: the enhancement is Josephson Cooper-pair tunneling

**Claim (verbatim).** "This feature is consistent with Josephson tunneling, arising from the transfer of Cooper pairs between the superconducting tip and sample." (pp. 2–3)

**Internal evidence.** The feature sits at zero bias, lies well inside the Pb gap, grows with junction conductance and follows an approximately quadratic law (B-04). A quasiparticle zero-bias conductance would be proportional to junction conductance, not its square; this review's digitised Fig. 1d points fit a power law of about 1.8 in 1/R_J (07_verification.md), and a fit linear in 1/R_J is clearly worse. For a 1.4 meV gap at 1.6 K, thermally activated quasiparticle conductance at zero bias is about e^(-10.2) ≈ 4×10⁻⁵ of the gap-edge value, so a peak of about 4% of the gap-edge conductance (38 nS against about 0.9 µS in Fig. 1c, read from the figure) is not thermal. No temperature or field dependence, no I–V curve and no measurement with a normal or non-superconducting tip are shown (P-6, P-22).

**Literature.** Naaman et al. (C-002) establish the phase-diffusive STM Josephson signal and its 1/R scaling; Kimura et al. (C-009, abstract) observed a Josephson current from a Pb tip on overdoped Bi2212, with the peak at a small finite voltage in I–V; the concurrent study C-005 sees a zero-bias peak on Bi2212 with an Nb tip at 50 mK.

**Alternatives.** Quasiparticle leakage through sub-gap states of the tip or sample; instrumental or lock-in artefacts; tip-state changes at high current (150 nA). The scaling argues against the first; nothing tests the others, but the same signal appears in an independent experiment (C-005).

**Standard practice.** A careful identification adds the I–V peak at finite voltage, temperature or field dependence and ideally an rf response (C-002, P-22). The paper's single scaling plot at one position is weaker than that, and the missing controls are noted, not counted against a claim worded only as "consistent with".

**Strongest reading.** The zero-bias peak is most plausibly Josephson tunneling in the phase-diffusive regime; the evidence shown is the scaling and the position, supported by the literature, but not confirmed by independent controls.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,d; C-002; C-009; C-005

### B-03: Ivanchenko–Zil'berman scaling of g0

**Check.** C-002 (full text) gives the phase-diffusion form I(V) = (Ic,0² Z_env/2) V/(V² + V_p²), whose zero-bias slope is proportional to Ic,0² Z_env/V_p², and E_J ∝ 1/R_N, so g0 ∝ 1/R_N² at fixed environment and temperature, as the paper states ("for a fixed electromagnetic environment and tunneling geometry"). The original article [43] could not be opened (C-019, unverified); the result is confirmed from C-002.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: g0 is approximately linear in 1/R_J²

**Claim (verbatim).** "the measured zero-bias conductance exhibits an approximately linear dependence on the inverse square of the junction resistance; the solid line is a linear fit constrained through the origin." (p. 3, Fig. 1d)

**Internal evidence.** Fig. 1d has about 16 points from (0.16, ~0) to (25, ~38). Digitised from the figure (07_verification.md), a line through the origin has slope about 1.55 (in the units of the inset, nS per µS²) with an rms residual about 1.1, about 3% of the largest value; the log-log exponent for points above 1.5 µS² is about 0.92 in 1/R_J², that is 1.8 in 1/R_J; a fit linear in 1/R_J has rms about 4.0. The points scatter by about the line's own thickness, with a mild S-shape (above the line near 5–9 µS², below it near 13–17). No slope, uncertainty or fit statistic is given (P-3, P-19). The y axis says µS but the inset of Fig. 1c and the point at 25 µS² give about 38 nS (P-14). g0 as plotted includes the baseline (A-04). The slope predicts g0 ≈ 12.4 nS at the 85 nA setpoint of Fig. 2, close to the 12.5 nS maximum of that map (P-15).

**Literature.** The quadratic law is the Ivanchenko–Zil'berman expectation (B-03).

**Alternatives.** A mixture of a linear quasiparticle term and a quadratic Josephson term would show as an intercept or curvature; the fit is forced through the origin, so none could appear. Data from one position only.

**Standard practice.** Report slope, uncertainty and residuals, and test an exponent and an intercept.

**Strongest reading.** At one position, g0 grows approximately as 1/R_J² over a factor of 15 in conductance, with exponent about 1.8 in 1/R_J by this review's digitisation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c inset, Fig. 1d

### B-05: consistent with phase-diffusive Josephson tunneling

**Claim (verbatim).** "This behavior is consistent with phase-diffusive Josephson tunneling and provides further support for the Cooper-pair tunneling origin of the zero-bias enhancement." (p. 3)

**Internal evidence.** The paper does not estimate E_J/kB T. This review's estimate for an ideal Ambegaokar–Baratoff junction with Δ = 1.4 meV at 1.6 K is E_J/kB T ≈ 0.16 at 0.2 MΩ and ≈ 0.011 at 3 MΩ (07_verification.md); the real cuprate/Pb junction has a smaller Ic, so E_J ≪ kB T holds across the range and the phase-diffusive regime is expected. The zero-bias form (a peak in dI/dV at V = 0 with I(V) peaking at V_p) matches C-002.

**Literature.** C-002 shows E_J of order kB × 1 K at 50 kΩ for Pb–Pb, and the same regime at the MΩ range scales down as 1/R. C-009 reports the thermal-fluctuation-dominated peak on Bi2212 with a Pb tip.

**Alternatives.** Any process with g0 ∝ G² would mimic the scaling; the position at V = 0 and the gap-edge structure of Fig. 1c favour the Josephson reading.

**Standard practice.** State E_J/kB T and the environment impedance (P-26). Omitted here, but the missing estimate can be reconstructed and supports the claim.

**Strongest reading.** As written: the scaling and the junction parameters are consistent with phase-diffusive Josephson tunneling.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-002; C-009

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (A-04, C-01, C-10, D-08)
- Registry changes made in this phase: none
