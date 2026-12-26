# Group B: noise extraction

### B-01: transmission efficiency

**Claim (verbatim).** "resulting in η = 0.8 (see Appendix B)." (Sec. III.A)

**Internal evidence.** The text gives a mismatch of -0.7 dB, which is a power transmission of 0.85. Appendix B says the coupler and bias tee together average -0.7 dB, and that the nominal transmission is "eta_1 = 0.7". Main-text eta is said to hold mismatch plus bias tee. Three values or definitions are given. The data of Fig. 4(b) are consistent with 0.7 (see D-01).

**Literature.** The preprint of [7] lists a dc block, isolator and filter (0.93), coupler and bias tee (0.95), and an SNTJ-package transmissivity of at least 0.94; a -0.7 dB mismatch was not found in it [C-001].

**Strongest reading.** eta lies between 0.7 and 0.85. The spread is about 0.8 dB, against the 0.1 dB uncertainty propagated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.A p. 5; App. B pp. 9-10
- **Would settle it:** One loss table from SNTJ die to the stated reference plane, with the value used in code.
- **Summary:** 0.8, 0.7 and -0.7 dB (0.85) are all given.

### B-02: the intercept as excess noise

**Claim (verbatim).** "the y-intercept of the resulting fit to Eq. (12) yields the excess noise." (Sec. III.A)

**Internal evidence.** Three points, using Eqs. (B1)-(B3).
(1) Eq. (B1), Y = G_sys N_source, has no amplifier-noise term, and neither does Eq. (16). G_sys and the fitted T0 then take up whatever noise the chain adds, and Y/G_sys is close to the model source noise. For data lying exactly on that curve, a second fit against N_in = eta N + (1-eta)/2 returns slope 1/eta and intercept -(1-eta)/(2 eta), which says nothing about the amplifiers. Fig. 4 is what this printed model gives: the plotted curve of Fig. 4(a) is G_sys N_HE with T0 = 4.25 K and no constant term (refit of the digitized curve, rms 0.07 Gquanta), and with eta = 0.7 its N_in at 1.0 and 2.5 mV (10.4, 16.1) matches the span of Fig. 4(b). The plotted slope 1.34 and intercept 1.00 differ from 1.43 and -0.21 only by how the data depart from the stage-1 curve.
(2) If the true relation is Y = G (N_in + N_ex), a fit of Y/G_slope against N_in (with G_slope = G eta) gives slope 1/eta and intercept N_ex/eta. The intercept then needs multiplying by eta to be the excess at the stated plane. Fig. 4(b) has slope 1.34, not 1.
(3) The SNTJ is broadband, so it also drives the idler port. Eq. (12) keeps that term but Eq. (B3) does not. If G_sys comes from the bias slope it is about twice the signal gain, and the intercept divided by it is about half the total excess.
Effects (2) and (3) act in opposite directions, by about 0.7-0.85 and about 2.

**Literature.** Malnou et al. show that leaving out the idler input underestimates system noise by about a factor of two [C-002], and their method paper stresses the idler input mode [C-004]. The group's earlier preprint states that it splits the excess between signal and idler [C-001].

**Alternatives.** The analysis code may include the idler and a noise term that the appendix omits. The paper does not show it. The SNTJ sweeps are not plotted, so whether they were fitted in the same way as the MR sweep cannot be checked. The SNTJ traces do rise where the chain gain is low (Fig. 3(a,c)), as a noise measurement should, so this review does not conclude that they are not measurements of noise.

**Authors' best reply.** (i) The text says Eq. (12), which keeps the idler, is what is fitted, and cites [7], whose method has an idler term and moves the reference plane, splitting the excess between signal and idler [C-001, Eqs. (17)-(18)]. Appendix B, which gives the fitted expressions, shows neither step, and the 1.00 of Fig. 4(b) is quoted as the direct intercept. (ii) The free slope a of Eq. (B2) absorbs gain errors. It rescales N_in but does not change which gain the intercept was divided by; a slope of 1.34, near 1/eta rather than near 2, indicates that G_sys already contains both ports.

**Standard practice.** State the fitted model including both ports, the gains, and the reference plane (P-16, P-17).

**Strongest reading.** The fits give an intercept of the order of one quantum; its conversion to excess noise at the KTWPA1 input is not established to better than a factor of order 1.5.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (12), (B1)-(B3); Fig. 4(b); C-002
- **Would settle it:** The model actually fitted, and one raw SNTJ sweep refitted with signal and idler terms.
- **Summary:** Printed model lacks a noise term, idler input and plane conversion.

### B-03: what dominates the uncertainty

**Claim (verbatim).** "Of the free parameters not directly addressed by the statistical treatment, η plays the biggest role in determining uncertainty and is propagated separately." (Sec. III.B)

**Internal evidence.** Appendix B gives u_stat = 0.35 and u_eta = 0.015 quanta at 7 GHz, 0.2 % of the variance. The sentence ranks eta only among parameters outside the fit, which is narrower than it reads in Appendix B ("largest individual effect on the extracted excess noise"). The small u_eta is itself suspect (B-02, point 2). The 0.7-0.85 spread of B-01 is not propagated.

**Strongest reading.** eta's quoted 0.1 dB contributes little; its effect on the noise value is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B; App. B, Eqs. (B6)-(B7)
- **Would settle it:** An uncertainty table with eta, T0, idler gain ratio and fit range.
- **Summary:** The calibration budget omits the larger eta ambiguity.

### B-04: HAC estimator

**Check.** A block-multiplier bootstrap at five frequencies and three block lengths agrees with the sandwich errors to 6.49 %, with bootstrap bias 0.111 standard deviations. This supports the statistical part only (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Bootstrap cross-check reported and adequate for statistical errors.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
