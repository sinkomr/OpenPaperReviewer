# Phase 3: Group E

### E-01: Angle dependence of F

**Check.** Fig. 3c points run from about 159.3 T to 161.1 T (read at 400 dpi, ±0.1 T). The red curve is a guide, not a fit; the 2.5° offset rests on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Matches the plotted points.

### E-02: Phase nearly constant

**Check.** Fig. 3d reads about 0.58π (−10°), 0.70π (−5°) and 0.63–0.68π elsewhere. No error bars; the S_xx fit function is not stated (P-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** Constant to about ±0.06π across the range.

### E-03: Misalignment explains the frequency mismatch

**Claim (verbatim).** "making a slight difference in sample orientation a plausible explanation for the frequency mismatch between the magnetization and ME measurements." (Sec. III, p. 6)

**Internal evidence.** Fig. 3c: over −10° to 15° the frequency spans 159.3–161.1 T, with the minimum near the c axis. V_ME gives 157.05 T, below every value at any angle, including S_xx measured in the same cryostat. The 2.05 T M–V_ME difference exceeds the whole 1.8 T angular variation; tilting only raises F from the c-axis value. For an ideal 2D surface the difference would need a 9° tilt (cos θ = 157.05/159.10), and Fig. 3c varies more weakly with angle than that. A tilt out of the scanned plane would need about 9–10° to hide a 157 T minimum, which is not "slight".

**Literature.** None needed.

**Alternatives.** Field-calibration difference between PPMS and the Oxford magnet, sweep lag in the lock-in channel, bonding strain on the ME sample, background subtraction. None is tested (P-8).

**Standard practice.** A calibration of both magnets with one reference would decide it (P-13).

**Strongest reading.** A few degrees of tilt can change F by a few tenths of a tesla.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c; Table I
- **Would settle it:** Same field standard for both probes, and the ME sample measured unbonded and bonded.
- **Summary:** Fig. 3c never reaches 157 T and varies by less than the mismatch.

### E-04: No field-induced reconstruction

**Check.** S_xx traces show no visible jump from 8 to 14 T between −10° and 15° (Fig. 3a). That excludes a sharp transition there; it does not test lower fields, larger angles or continuous canting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Torque or magnetization against angle over the full field range.
- **Summary:** No sharp transition is visible in the measured range; gradual canting is not excluded.

### E-05: Misalignment negligible, comparison reliable

**Claim (verbatim).** "a misalignment of a few degrees does not measurably alter the phase of quantum oscillations in YbMnBi2 , supporting the reliability of the phase comparison between magnetization and the ac magnetostrictive coefficient." (Sec. III, p. 6)

**Internal evidence.** Fig. 3d shows the S_xx phase stable at one temperature as angle changes, with F free (E-02). This says nothing about why M and V_ME have different F, which carries 0.39π of phase across the window (D-03).

**Literature.** None cited.

**Alternatives.** The mismatch is instrumental rather than angular (E-03).

**Standard practice.** The control tests the wrong variable (P-8).

**Strongest reading.** A tilt of a few degrees changes the S_xx fitted phase by at most about 0.07π.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3c,d; Table I
- **Would settle it:** Equal M and V_ME frequencies on a common field scale.
- **Summary:** Angle stability of the thermopower phase does not validate the M–V_ME comparison.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
