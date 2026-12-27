# Group B: Josephson origin of the zero-bias conductance

### B-01: Zero-bias enhancement grows with junction conductance

**Check.** Fig. 1(c) shows 16 spectra at one position, color-coded by 1/R_J from 0.33 to 5.0 microsiemens (R_J from 3.00 to 0.20 megohm, which agrees with 30 mV divided by 10-150 nA). The inset shows the zero-bias peak rising from nothing to about 36 nS over the series, on a background that also grows. The statement is an observation and the figure shows it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: g0 approximately linear in 1/R_J^2

**Claim (verbatim).** "the measured zero-bias conductance exhibits an approximately linear dependence on the inverse square of the junction resistance; the solid line is a linear fit constrained through the origin." (p. 3, Fig. 1(d))

**Internal evidence.** Fig. 1(d) has 17 points over 1/R_J^2 from about 0.1 to 25 microsiemens squared (1/R_J from 0.33 to 5.0 microsiemens, a factor of 15) and a straight line through the origin. Values read off the plot (accuracy about 1 nS): slope about 1.55 nS per microsiemens squared; residuals from the line between -0.9 and +2.5 nS, the largest at 1/R_J^2 between 3 and 9, where the points lie above the line; the top point is about 38. A log-log slope fitted to the points I read gives an exponent of about 1.8 in 1/R_J (not 2), and a two-term fit (linear plus quadratic in 1/R_J) describes the same points with a linear term of the same order as the inset's background. These are my readings of a figure and not a fit of the authors' data. The data are therefore "approximately" quadratic, as the paper says, and a small linear component is plausible. No fit uncertainty, no exponent from a free fit and no measurement at a second position are given (P-3, P-4, P-23). The y-axis is labelled in microsiemens (up to 40), while the inset of Fig. 1(c) shows the same peak as about 36 nS; the unit is a labelling error that does not affect the reading (P-16). The value at the setpoint used for Fig. 2 (85 nA, 1/R_J^2 about 8.0) is about 14 nS, similar to the Fig. 2 maximum (12.5 nS), which is consistent if the white cross is at an O site.

**Literature.** The expected scaling is g0 proportional to G_N^2 (C-002, Eq. 2 and Fig. 3 inset: the peak height grows as the resistance is lowered, with I_c0 proportional to the conductance).

**Alternatives.** A mixture of a quadratic (pair) and a linear (quasiparticle or leakage) term would look "approximately quadratic" over a factor of 15 in G; a free exponent would reveal it.

**Standard practice.** A scaling claim normally comes with the fitted exponent and its uncertainty on log axes, and at more than one position (P-3, P-4).

**Strongest reading.** At one position the zero-bias conductance rises with 1/R_J roughly as the second power (exponent near 1.8 to 2 within reading error), with a possible small linear part.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,d); C-002

### B-03: Consistent with phase-diffusive Josephson tunneling (headline)

**Claim (verbatim).** "We observe a zero-bias conductance enhancement whose approximately quadratic dependence on junction conductance is consistent with phase-diffusive Josephson tunneling." (abstract; p. 3)

**Internal evidence.** The evidence is the scaling of Fig. 1(d), together with the existence of a narrow zero-bias peak inside the tip gap (Fig. 1(c), Fig. 3). Not shown: the peak shape against the Ivanchenko-Zil'berman form, its dependence on temperature, field, microwave power or modulation amplitude, or the width scaling. The lock-in modulation of 200 microvolt (Fig. 1 caption) is comparable to the peak half-width read from the inset (about 0.2-0.3 mV), so the measured peak height is affected by it; since the same modulation is used for all curves, the scaling is not.

**Literature.** Fluctuation-dominated Josephson peaks of this kind are the established signature of Josephson tunneling in STM junctions with superconducting tips ([31], C-002, opened in full; [33], C-008, abstract: "A Josephson current is observed with a peak centered at a small finite voltage due to the thermal-fluctuation-dominated superconducting phase dynamics", on Bi2212 with a conventional tip). Phase diffusion needs E_J below about k_B T; for the resistances used my estimate from the Ambegaokar-Baratoff expression (shown in 07_verification.md) gives E_J/k_B T of 0.01 to 0.04 at 3 MOhm and 0.16 to 0.66 at 0.2 MOhm, taking s-wave junction formulas as an upper bound for the d-wave sample, so the regime is right.

**Alternatives.** (i) Quasiparticle tunneling: excluded for the peak, because the tip is gapped (full gap |V| < 1.4 mV in the calculation of [38]) and thermal excitations at 1.6 K are negligible (exp(-1.4/0.138) is about 4e-5), so the zero-bias peak must come from pair processes. (ii) Another second-order pair process (Andreev-type) would give a similar G^2 scaling (reviewer's reasoning, not checked against a source in this run); it is also Cooper-pair transfer, so it does not change the paper's conclusion, but it does mean that the scaling alone does not single out the phase-diffusive Josephson picture. (iii) The junction resistance is defined at 30 mV and not as the normal-state resistance, so the exponent is a proxy; this adds scatter, not a different exponent.

**Standard practice.** One scaling plot at one position is the minimum; a lineshape fit or a second signature is usual (P-24, P-25). Not needed for a claim worded "consistent with".

**Strongest reading.** The zero-bias peak is Cooper-pair transfer between tip and sample in the fluctuation-dominated regime, with a coupling that scales approximately as G^2; that is what the paper says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,d); C-002; C-008

### B-04: Further support for a Cooper-pair origin

**Check.** With a fully gapped tip, a zero-bias feature at 1.6 K cannot be single-particle tunneling (see B-03, alternative i), and the G^2 scaling, the narrow width and the established precedent ([31], [33]) all point to pair transfer. "Further support" is a modest wording and the evidence meets it. The limit is the single measured position and the absence of a lineshape or temperature test.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: g0 proportional to the square of the critical current

**Check.** [31] (C-002, opened in full) gives I(V) = (I_c0^2 Z_env / 2) V / (V^2 + V_p^2) with V_p = (2e/hbar) Z_env k_B T_n (its Eq. 2), so dI/dV at zero bias is I_c0^2 / (2 Z_env (2e k_B T_n / hbar)^2) times a constant, proportional to I_c0^2 at fixed environment impedance; and I_c0 is proportional to 1/R_N through Ambegaokar-Baratoff (its Eq. 1). With I_c proportional to 1/R_N, g0 is proportional to 1/R_N^2, which is the paper's statement, including the condition "for a fixed electromagnetic environment". [43] was not opened; its content is reproduced in [31].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Josephson energy below the thermal energy

**Check.** [31] (C-002) states the same: E_J is "vanishingly small compared to k_B T" at high resistance; "even at the lowest resistance achieved in this work E_J/k_B ~ 1 K, thus E_J is comparable to, but still smaller than the thermal energy" (at 50 kOhm and 2 K). For R_J of 0.2 to 3 MOhm here the ratio is smaller still (07_verification.md, Numbers). The qualitative statement and the reference agree.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: Coherence peaks near +-20 meV

**Check.** Fig. 3(e) (a stack over a 40 mV window, peaks at about -20 and +20 mV) shows well-defined peaks. The peak position is not stated with an uncertainty; "approximately" covers that. It agrees with the gap amplitude Delta0 = 19 meV used in the calculation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: Superconducting region, not dominated by the pseudogap

**Check.** At 1.6 K, sharp coherence peaks together with a Josephson response to a superconducting tip show that the surface region measured has phase-coherent pairing locally. The paper does not give the doping or Tc, which would settle where the sample sits on the phase diagram. The inference from the peaks alone is generic, but the Josephson peak itself is the stronger evidence and is in the paper.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 8 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (C-10)
- Registry changes made in this phase: none
