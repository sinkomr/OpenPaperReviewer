# Phase 3: Group B: Readout and calibration

### B-01: SQUID-array readout

**Check.** Fig. 2a and the inset of Fig. 2c show sharp steps that repeat over 25 sweeps. Shunt and bias values are not given. The cited precedent [25] could not be confirmed from its preprint [C-008].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The raw curves show sharp, reproducible switching steps.

### B-02: Ic from intersecting fits

**Claim (verbatim).** "the critical current Ic is found by fitting linear regions in the superconducting and resistive branches and determining their intersection." (II, p. 3)

**Internal evidence.** The four Ic values of Fig. 2a are 56, 61, 70 and 78 times 25/99 = 0.2525 µA; the two values of Fig. 2c are 66 and 67 times it, to within the coordinate precision. The dashed markers sit at the jumps. The superconducting branch is flat at zero, so its intersection with an extrapolated resistive line would not fall at the jump.

**Literature.** Switching thermometry normally defines Isw at a stated switching probability [C-004].

**Alternatives.** The procedure may snap to the nearest sweep point, which the text does not say.

**Standard practice.** Describe the step, ramp rate and number of switching events (P-21).

**Strongest reading.** Ic is read from a visible jump with a resolution of one sweep step.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2c (vector coordinates)
- **Would settle it:** The extraction code, the sweep step and the raw sweeps
- **Summary:** Every plotted Ic in Fig. 2 sits on the current grid of the sweep, which an intersection of fitted lines would not generally give.

### B-03: Independent of the MXC thermometer

**Claim (verbatim).** "we can get an independent estimate of the temperature that does not rely on the temperature of the MXC when the thermometers are combined with and cooled down in the same package as the qubits." (II, p. 3)

**Internal evidence.** Ic(0) = 23.34 µA comes from a Bardeen fit to data from a similar device mounted on the MXC, so the MXC thermometer is in the calibration chain. Tc comes from another similar device in an ADR. Neither constant was measured on any of the three thermometers, and no uncertainty is given. The curve is stated not to be a fit to the plotted data, which avoids circularity for Fig. 2b.

**Literature.** Calibrating switching current per device against a calibrated RuOx thermometer is the practice in Zgirski et al. [C-004].

**Alternatives.** Device-to-device spread of Ic(0) or Tc; a different mounting changing the reference temperature.

**Standard practice.** Per-device calibration or a measured spread across devices (P-22).

**Strongest reading.** The conversion uses no temperature reading from the qubit cooldown itself.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** Each bridge calibrated against a reference thermometer on the chip, with the calibration constants' uncertainties
- **Summary:** Independent of that cooldown's MXC reading, but both constants come from similar devices and Ic(0) was fitted against MXC temperature.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: splits or merges, or none: none
