# Group B: Device and model-data link

### B-01: SH-SAW resonance

**Claim (verbatim).** "The resonant frequency of phonon is identified as: = 4.1584 GHz." (Sec. 2.2)

**Check.** Fig. 4a shows the off-resonance minimum at 4.1584 GHz within reading error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** The -500 Oe trace has its minimum at 4.158 GHz.

### B-02: Quality factor

**Claim (verbatim).** "The SAW resonator exhibits a measured quality factor of approximately 81" (Sec. 2.2)

**Check.** The value rests on S3, which is not supplied. The text does not say whether Q is loaded or unloaded. An unloaded Q = f/(2 kp) with the kp = 26.6 MHz inferred under B-03 would be 78, close to 81, which is consistent but not a measurement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 2.2
- **Would settle it:** S3 data and the definition of Q used.
- **Summary:** The measurement is in the missing supplement; loaded or unloaded is not said.

### B-03: Model connects measured S11

**Claim (verbatim).** "A unified one-port input–output model connects the measured complex S₁₁ response to the field-driven dynamics of the reflection zeros and the angle-tuned intrinsic magnon–phonon eigenmodes." (Abstract)

**Check.** Shown: the computed map (Fig. 4c) has near-zeros at about the measured frequencies and fields. Not shown: any overlay of Eq. (2) on a measured complex trace, fit values of kappa or gamma, or residuals. Recomputation: Fig. 4d thresholds and Fig. 4f mean Im lambda imply km/2pi = 48.8, kp = gamma/2 = 26.6 MHz (methods, Topic 3). With kp - gamma/2 = -1.6 MHz these put zeros on the axis at detunings of -62 and +62 MHz, at 4.1604 and 4.1564 GHz, matching Fig. 2d and Fig. 3a. Eq. (2) as printed gives a single resonance minimum of -27 to -20 dB (kp - gamma/2 = -1.6 to +1.6) against -34 dB measured; an overall amplitude factor of about 0.45, not in Eq. (2) or stated, closes most of that gap. No detuning gives the measured double minimum. The parameters are this review's inference.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 2d, 3a, 4a, 4c, 4d, 4f
- **Would settle it:** Overlay of Eq. (2) on the measured Re and Im S11 at each field and angle, with all parameters, uncertainties and residuals.
- **Summary:** Inferred parameters reproduce the zero positions, but no fit to complex data is shown, and Eq. (2) as printed misses the resonance depth and double minimum.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: see registry Depends on lines
- Registry changes made in this phase: none
