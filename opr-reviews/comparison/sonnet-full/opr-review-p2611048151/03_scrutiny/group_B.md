# Phase 3: Group B: Josephson origin of the zero-bias enhancement

### B-01: Zero-bias enhancement grows with junction conductance

**Check.** The inset of Fig. 1(c) shows the zero-bias feature emerging and growing across 15 setpoint currents (10 to 150 nA at 30 mV). R_J = 30 mV/10 nA = 3.00 MΩ and 30 mV/150 nA = 0.20 MΩ, so 1/R_J runs from 0.33 to 5.0 µS, matching the colour bar. One position and one tip only (P-37).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: The feature is Josephson tunnelling

**Claim (verbatim).** "This feature is consistent with Josephson tunneling, arising from the transfer of Cooper pairs between the superconducting tip and sample." (pp. 2-3)

**Internal evidence.** A peak centred on zero bias, inside the tip gap, that grows with conductance (B-01) and whose height scales roughly as 1/R_J² (B-03) is what pair tunnelling in a fluctuation-dominated junction gives. The width of the peak (a few tenths of a mV in the inset) is of the order of the lock-in modulation (200 µV) plus thermal broadening, so its shape carries no extra information. The statement is hedged ('consistent with').

**Literature.** Naaman et al. [C-001] showed the same zero-bias peak for a Pb tip on Pb, confirmed it with microwave response, and excluded self-heating because the gap edge did not move with R_N. Two concurrent papers [C-003, C-004] report the same zero-bias response with superconducting tips on other samples, and [C-004] shows only weak atomic-scale variation on conventional NbSe2 as a control.

**Alternatives.** (i) Quasiparticle conductance at zero bias: it would scale about linearly with 1/R_J, not quadratically, and the sub-gap quasiparticle conductance of a 1.4 meV tip at 1.6 K is small, so it is a poor match for a peak of this size; it is present as a floor, see A-04. (ii) Andreev or sub-gap states: these give structure at finite bias near ±Δ_tip, not a zero-bias peak. (iii) Electronic pickup at the lock-in frequency: not excluded by a measurement in the paper (P-31), but it would not scale like 1/R_J² or vary on atomic length scales. None is excluded by a temperature, field or microwave test in this paper.

**Standard practice.** Naaman et al. fitted the full I-V and tested with microwaves. This paper shows dI/dV at zero bias only and no T or B dependence (P-49). For a phrase as hedged as 'consistent with', the evidence is adequate; for a stronger statement it would not be.

**Strongest reading.** The zero-bias peak is consistent with fluctuation-dominated pair tunnelling between a Pb tip and the sample, with a quasiparticle floor.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,d); C-001; C-003; C-004

### B-03: Approximately linear in 1/R_J²

**Claim (verbatim).** "the measured zero-bias conductance exhibits an approximately linear dependence on the inverse square of the junction resistance" (p. 3, Fig. 1(d))

**Internal evidence.** I read the 14 points with 1/R_J² above 1 µS² from the 300 dpi image of Fig. 1(d) (x and y read to about 0.3 µS² and 0.5 units; my reading, not the authors' data). A fit through the origin gives a slope of about 1.55. The residuals are positive at low 1/R_J² (up to about +2.5 at 7 µS²) and negative at high (about -1 at 20 to 25 µS²), so the points curve below the line. A free power law g0 ∝ (1/R_J)^p gives p ≈ 1.8. The paper gives no slope, uncertainty, residuals or free exponent. 'Approximately' is accurate to roughly 20 percent over a factor of 15 in 1/R_J².

**Literature.** Naaman et al. [C-001] also found Ic ∝ 1/R_N from fits of the full I-V. The companion paper [C-004] reports the same 1/R_N² scaling for FeSe.

**Alternatives.** A zero-bias conductance with a linear (quasiparticle) part plus a quadratic part would also give a sub-quadratic apparent exponent, which is what the curvature suggests (a two-term fit puts roughly 16 percent of the top point in the linear part). Tip-height-dependent changes of the background are not separated.

**Standard practice.** Fit with a free exponent or a two-term model, report the residuals and the uncertainty (P-41 to P-45), and show it at several positions. None is given.

**Strongest reading.** g0 at one position rises with 1/R_J² along a line through the origin to about 20 percent over a factor of 15 in 1/R_J², with a small systematic curvature.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d)

### B-04: Consistent with phase-diffusive tunnelling and with pair-tunnelling origin

**Claim (verbatim).** "This behavior is consistent with phase-diffusive Josephson tunneling and provides further support for the Cooper-pair tunneling origin of the zero-bias enhancement." (p. 3; Abstract)

**Internal evidence.** What is shown is B-03. The regime is not demonstrated: the paper gives no estimate of the Josephson energy against k_B T, no environmental impedance and no I-V curves. Using Naaman's Eq. (2) [C-001], my own illustrative estimate (07_verification.md, numbers table) puts E_J/k_B T at about 0.002 to 0.01 for assumed environmental impedances of 50 Ω to 1.5 kΩ, so the phase-diffusive regime is plausible, but the estimate rests on assumptions about Z_env that the paper does not state. R_J is defined at 30 mV, not the normal-state resistance used in the model, so the proportionality R_J ∝ R_N holds only if the tip height is the only thing that changes with setpoint current.

**Literature.** Naaman et al. [C-001] derived and tested the same dependence for Pb on Pb with the full I-V, a fitted environment impedance (1.5 kΩ) and a noise temperature of 5.8 K that exceeds the base temperature, and used microwaves. That is stronger evidence than a one-position scaling. [C-001] applies to s-wave/s-wave junctions; the proportionality of Ic and 1/R_N for an s-wave/d-wave junction is assumed here.

**Alternatives.** A mixture of a quasiparticle floor (linear in 1/R_J) and a pair-tunnelling peak gives an apparent exponent between 1 and 2; the data show about 1.8. Incoherent (P(E)-type) or Andreev contributions at other regimes are not tested. A setpoint-dependent tip height or tip shape change between curves would alter the scaling.

**Standard practice.** Test of regime: full I-V or temperature dependence, an estimate of E_J/k_B T, and the environmental impedance (P-32, P-35, P-49). The paper shows none.

**Strongest reading.** g0 grows approximately as 1/R_J² at one position, as expected for fluctuation-dominated pair tunnelling and not for a pure quasiparticle floor. That the junction is in the phase-diffusive regime is plausible but not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d), p. 3; C-001
- **Would settle it:** E_J/k_B T from an I-V fit with the environmental impedance, or the temperature dependence of g0 at fixed setpoint.

### B-05: g0 proportional to Ic² in the phase-diffusive regime

**Check.** [C-001] Eq. (2): I(V) = (Ic,0² Z_env/2) V/(V² + Vp²), so dI/dV at V = 0 is Ic,0² Z_env/(2 Vp²), proportional to Ic² at fixed environment. [43] (Ivanchenko and Zil'berman, 1969) was not opened; the statement is the content of [C-001] Eq. (2), which cites it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Expected scaling g0 ∝ Ic² ∝ 1/R_J²

**Check.** [C-001] reports Ic proportional to 1/R_N from fits of the full I-V of Pb/Pb junctions. The step from R_N to R_J (setpoint resistance at 30 mV in a cuprate with a V-shaped density of states) assumes the ratio of zero-energy to 30 mV conductance stays fixed as the tip approaches; reasonable, but unchecked (P-27). Stated conditions ('fixed environment and tunneling geometry') are the right ones.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-07: Josephson coupling energy can be below k_B T

**Check.** [C-001]: 'even at the lowest resistance achieved in this work E_J/k_B ~ 1 K, thus E_J is comparable to, but still smaller than the thermal energy', with a current peak 'centered at finite voltage near zero bias' rather than a dc supercurrent. Applies the same way to a Pb tip on a cuprate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: Fig. 1(d) unit of g0

**Check.** The y axis of Fig. 1(d) is labelled g0 (µS), reaching about 38, while the inset of Fig. 1(c) labels the peak 'nS' with a maximum near 37, and Fig. 2(b) is scaled in nS. A value of 38 µS would exceed the total junction conductance of 5 µS. At 85 nA, 1/R_J² = (85/30)² = 8.03 µS², and the line through the origin (slope about 1.55) gives 12.5, equal to the 12.51 nS maximum of Fig. 2(b). The data are therefore in nS and the label is a typo.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1(d) axis g0 (µS) against Fig. 1(c) inset (nS)
- **Would settle it:** y axis of Fig. 1(d) reads µS; the inset and Fig. 2 are in nS and match the nS reading.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04
- Registry changes made in this phase: none
