# Group A: Interferometer design and phase extraction

### A-01: asymmetric interferometer regime

**Claim (verbatim).** "we open the reference junction, tuning the interferometer to an asymmetric regime, with … such that the flux-dependent modulation is predominantly sensitive to the target junction" (p. 2, text before Fig. 2)

**Internal evidence.** Fig. 2a,b: the switching current oscillates between about 3 and 8 nA (a) and 4 and 14 nA (b). The modulation depth is 2·min(IR, IT) and the maximum IR + IT, which gives IR of about 5.5 and IT of about 2.5 nA at 40 mT, and about 9 and 5 nA at -25 mT (my estimate, rough). So IR/IT is of order 2 and changes with H∥. The paper gives no IR or IT values.

**Literature.** C-003 uses a pinched-off junction as a zero-current baseline; the paper does not show an equivalent.

**Alternatives.** For a sinusoidal CPR the oscillation phase equals the target phase whatever the ratio; the ratio matters through higher harmonics, which the paper itself invokes for the diode effect (p. 3).

**Standard practice.** Careful practice states both critical currents and shows a baseline with one junction off (P-24, P-25).

**Strongest reading.** The interferometer is asymmetric in the sense IR > IT with a ratio near 2, which makes the modulation phase follow the target junction to leading order.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2, text before Fig. 2
- **Summary:** Asymmetric regime is consistent with the modulation depths in Fig. 2; the ratio itself is not reported.

### A-02: flux period

**Check.** Fig. 2a,b peaks are spaced by about 0.46-0.47 mT. The implied loop area Φ0/460 µT ≈ 4.5 µm² agrees with the SEM in Fig. 1a (wires about 4 µm long and 1-1.5 µm apart, about 5 µm², by eye). Recomputed: 2.07e-15 Wb / 4.6e-4 T = 4.5e-12 m².

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2; Fig. 2a,b
- **Summary:** Period and loop area are consistent between Fig. 2 and Fig. 1a.

### A-03: sinusoidal fit of the oscillations

**Claim (verbatim).** "We extract the relative phase offset by fitting the oscillations to ISW (H⊥ ) = A sin(2π H⊥ /δH⊥ + φ0 ) + I0" (p. 2; Fig. 2a,b dashed fits)

**Internal evidence.** Fig. 2a,b show the sinusoidal fits (dashed) following the switching-current boundary closely; no fit parameters, residuals, constraint on the sign of A, or unwrapping procedure for phases beyond 2π are given. The result is used only as relative phase.

**Literature.** C-003 extracts relative φ0 from the baseline crossing and models screening; screening is negligible here (my estimate: βL ≈ 2LI/Φ0 ≈ 1e-2 for L ≈ 1 nH and I ≈ 10 nA).

**Alternatives.** A non-sinusoidal CPR plus ratio changes with H∥ could distort the fitted phase; hysteresis and gate dependence would remain, the magnitude of the phase would be uncertain.

**Standard practice.** A careful demonstration states the fit constraints and shows that the result does not depend on the fitting window (P-9, P-11, P-25).

**Strongest reading.** Fitting a sinusoid to the oscillation gives a relative phase offset adequate for tracking continuous shifts, with an unquantified systematic from harmonics.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2; Fig. 2a,b dashed fits; C-003
- **Summary:** Standard method, shown on two examples; fit details and robustness are not given.

### A-04: cross-talk correction

**Claim (verbatim).** "the perpendicular-field axis was corrected for geometric cross-talk arising from an approximately 1◦ out-of-plane misalignment between the chip and the vector-magnet coordinate system." (SM p. 9 (Measurements); main p. 2)

**Internal evidence.** SM p. 9 says the perpendicular axis was corrected for cross-talk from an 'approximately 1°' misalignment; the main text says the correction is 'small'. Order of magnitude: at 40 mT, 40 mT × sin 1° ≈ 0.70 mT, about 1.5 flux periods (460 µT); between -40 and +40 mT about 3 periods, or about 6π. That is larger than the reported excursion (2.1π-2.7π), so the correction is not small. The angle's determination and uncertainty are not given. An angle error of 0.1° would shift δφ0 by 2π × 80 mT × 1.7e-3 / 0.46 mT ≈ 0.6π, the same for every gate setting.

**Literature.** C-003: 'an accurate determination of φ0 requires a reproducible Bz control on the microtesla scale, while an in-plane field of the order of tens or hundreds of millitesla is swept.' C-005 calibrated the magnet offset with a nonmagnetic loop.

**Alternatives.** An internal check exists: a residual angle error of 0.1° adds the same slope of about 0.024 rad/mT to both sweep branches at a plateau. At the +40 to +60 mT plateau of Fig. 2c the two branches have slopes of about -0.014 rad/mT (red) and +0.015 rad/mT (blue) (readings ±0.005), so their mean, the part a common tilt would contribute, is about 0 ± 0.005 rad/mT, which bounds a residual tilt to under about 0.05° (Phase 7 re-measurement; the Phase 3 wording gave the opposite signs as being at the two plateaus). Gate-to-gate differences are unaffected by a fixed angle error.

**Standard practice.** Careful practice states the angle, how it was found (for example a nonmagnetic reference loop) and its uncertainty (P-5, P-26).

**Strongest reading.** A cross-talk correction was applied; the flat plateaus indicate that residual linear tilt is small; the absolute size of δφ0 carries an unquantified systematic.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM p. 9 (Measurements); paper: main p. 2; C-003
- **Summary:** Correction stated and indirectly checked by plateau flatness; its angle and uncertainty are not given.

### A-05: difference removes a common offset

**Check.** δφ0 = φ0(-40 mT) - φ0(40 mT) is defined on p. 2 for one sweep direction; a common offset cancels in a difference by construction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2
- **Summary:** A difference cancels a common offset.

### A-06: compensation of the switching-current ratio

**Claim (verbatim).** "compensating with the target junction gate to maintain an approximately constant switching-current ratio … and minimize changes in the interference response arising from junction asymmetry" (p. 2)

**Internal evidence.** The paper says the target-junction gate compensates changes in the gates to keep ISW^R/ISW^T roughly constant (p. 2) and that below VBG = -7 V it cannot (p. 3). No compensation voltages, no ratios and no evidence that the ratio stayed constant are shown. The Fig. 3a insets show ISW scales of 2-6 nA (-7 V) and 10-40 nA (10 V), a factor of about 7.

**Literature.** C-001 holds the junction-gate voltage fixed to keep transparency and harmonic content approximately constant; the paper uses the opposite strategy and reports nothing about it.

**Alternatives.** If the ratio changes with the gates, a part of the gate dependence of δφ0 could come from changed junction asymmetry or harmonic content, and the target-gate voltage itself changes the junction.

**Standard practice.** Careful practice lists the compensating voltages and shows the ratio at each point (P-28).

**Strongest reading.** Compensation was applied; whether it kept the ratio constant is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2-3 (no compensation voltages or ratios, Fig. 3 insets)
- **Would settle it:** A table of target-gate voltage and ISW^R/ISW^T for each point of Fig. 3.
- **Summary:** The ratio control is asserted; no values are given.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04 (via A-03, A-04), E-01 to E-03 (via A-06), D-02
- Registry changes made in this phase: none
