# Phase 3: Group B, Apparatus, calibration and errors

### B-01: Two calibrations agree

**Claim (verbatim).** "Both effective areas calculated by Eq. (12) were found to be in agreement with the values in Eq. (8) determined from the generation of static magnetic field." (Sec. III)

**Internal evidence.** No number from the AC solenoid calibration is reported, nor how close "in agreement" is. The magnitude result needs the product of emitter moment and sensor area to be right to much better than the 9-41% deficit.

**Literature.** Not a literature question.

**Alternatives.** A common scale error would shift all magnitudes: a single factor of 0.86 on the Drude magnitudes fits all 150 points to 4.3% rms (my fit). Nothing shown excludes a scale error. Also, from the stated turns and radii a uniformly wound emitter has NA of about 1.25e-3 m^2 against 1.40e-3 m^2 quoted; winding distribution could account for this, so it is only a flag.

**Standard practice.** An end-to-end check on a known field, for example the direct emitter field already recorded in the reference configuration (about 8 uT at x = 42 mm from the quoted moment), is the normal control (P-14).

**Strongest reading.** The authors performed a second calibration; its result is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III
- **Would settle it:** Publish the AC calibration values and the direct-field reading against the dipole formula at each x.
- **Summary:** No AC calibration value or agreement tolerance is given, although the whole magnitude disagreement depends on the absolute scale.

### B-02: Calibration uncertainties

**Claim (verbatim).** "(4.731 ± 0.001) × 10−3 Am2" (Sec. III, Eqs. (7)-(9))

**Internal evidence.** Eq. (8) gives (1.400±0.005)e-3 and (2.490±0.001)e-2 m^2. The values come from fitting B = mu0 m/(2 pi z^3). A 0.04% uncertainty needs z to about 0.013% (0.013 mm at 100 mm), and the Gaussmeter and probe to the same level. No uncertainty on z or on the Gaussmeter is stated; other distances in the paper are good to 0.2 mm. The arithmetic of Eq. (9) is consistent.

**Literature.** Nothing beyond the internal evidence.

**Alternatives.** Fitting many distances reduces random error only.

**Standard practice.** A component-by-component uncertainty budget (P-2).

**Strongest reading.** The fit's statistical errors may be this small.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (6)-(8)
- **Would settle it:** The calibration data and an uncertainty budget.
- **Summary:** Quoted errors down to 0.02% come with no budget for distance, probe accuracy or fit.

### B-03: Phase zeroing removes systematic shifts

**Claim (verbatim).** "The subtraction of the phase difference (16) removes all systematic phase shifts due to circuit elements, inductances and capacitances of cables, the emitter coil and sensor coil with ferrite core etc." (Sec. IV)

**Internal evidence.** Referencing to the direct field with the same coils and electronics cancels their common phase. It does not decide whether the remaining lock-in reading is +phi or -phi in the theory's exp(-i omega t) convention (see D-03). Against the sign-corrected Drude phase the data differ by -5.0 to +0.9 degrees, with a mean of -2.8 degrees at 12 Hz and -0.5 degrees at 50 Hz (my calculation), larger than the 0.02 degrees quoted.

**Literature.** Nothing beyond the internal evidence.

**Alternatives.** Plate-dependent effects not captured by Drude theory on an infinite plate, noise pickup, or unsubtracted background.

**Standard practice.** A known phase shifter or a high-frequency plate measurement.

**Strongest reading.** Electronics and cable phases are removed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV-V; Fig. 5
- **Would settle it:** Repeat at high frequency, where the reflected phase must approach zero.
- **Summary:** Common circuit phases cancel, but this fixes neither the sign convention nor a 0.02 degree total accuracy.

### B-04: Lock-in sign tested with RC and RL circuits

**Claim (verbatim).** "The sign and value of the phase measured by the Lock-in amplifier were tested and confirmed by measuring voltages and currents of RC and RL electric circuits with known values of R, L and C." (Sec. IV)

**Internal evidence.** No circuit values or readings are given. Even if the lock-in reads lead as positive (the usual sine convention [C-006]), the theory uses exp(-i omega t), in which a positive phase is a lag. The test as described does not address that step.

**Literature.** A dual-phase lock-in with a sine reference returns signal phase minus reference phase [C-006].

**Alternatives.** Not applicable.

**Standard practice.** Report the test values and state the convention.

**Strongest reading.** The instrument behaves as specified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** State which sign the RC test gave for a known lag.
- **Summary:** No data are shown, and an instrument check does not map lock-in phase onto the theory's phasor convention.

### B-05: Background subtracted

**Claim (verbatim).** "This background was subtracted from all subsequent measurements." (Sec. IV)

**Internal evidence.** The text gives emf at x = h = 42 mm before and after subtraction. With A = 2.490e-2 m^2, B = emf/(2 pi f A). At 12, 20, 25, 50 Hz the plotted points (202.9, 226.2, 241.7, 278.0 nT) equal the UNsubtracted emf (203.0, 225.9, 241.7, 277.8 nT); the subtracted values would give 191.8, 219.2, 236.2, 275.1 nT. At 15 Hz the plot (210.7) is nearer 207.5 (unsubtracted) than 198.6. The text also quotes 203 nT at 12 Hz.

**Literature.** Not a literature question.

**Alternatives.** The example emfs might be single readings and the plot a different run; four frequencies matching to 0.2% makes that unlikely. Subtracting a scalar noise amplitude of random phase is also not the right operation for a phasor mean.

**Standard practice.** Vector (X, Y) background subtraction, applied as described.

**Strongest reading.** A 21 nV background was measured.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; Fig. 4
- **Would settle it:** The raw X and Y values with and without plate.
- **Summary:** The plotted magnitudes correspond to the unsubtracted emf values.

### B-06: Misalignment tolerance met

**Claim (verbatim).** "the angle of misalignment should be in the limit of 0.0085◦, which is comfortably achieved by the experimental setup used" (Sec. IV)

**Internal evidence.** The limit is derived from an auxiliary experiment whose data are not shown. The axes were set with plastic blocks and an L scale, followed by nulling the signal. Nulling the sensor without the plate would give good relative alignment, but its residual is not quoted.

**Literature.** Nothing beyond the internal evidence.

**Alternatives.** Residual direct field adds a real, frequency-independent offset.

**Standard practice.** Quote the null residual.

**Strongest reading.** Nulling to background constrains relative orientation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** The null residual in nV.
- **Summary:** No data or method shows that alignment to 0.0085 degrees was achieved.

### B-07: Point-dipole approximation

**Check.** (2.7/42)^2 = 0.4% sets the order; the paper's 0.3% is consistent and negligible against the discrepancies discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. VI
- **Summary:** Coil radii of under 3 mm at 42 mm or more give corrections of order (R/r)^2, a few tenths of a percent.

### B-08: Finite plate size has no effect

**Claim (verbatim).** "As to the finite lateral size of the plate, computations show that it does not make any impact on" (Sec. VI)

**Internal evidence.** The paper attributes this to k_d r of about 3e-8. Edge effects on eddy currents are set by plate size over h (150 mm over 42-62 mm), not by k_d r. I ran a surface-impedance sheet model (stream-function on a square grid): a 30 cm plate differs from a 60 cm plate by 0.35-1.3% in magnitude and at most 0.11 degrees in phase at four geometries and 12 and 50 Hz. The approximation is rough in absolute value but adequate for the difference.

**Literature.** Nothing beyond the internal evidence.

**Alternatives.** None.

**Standard practice.** A finite-element check with the real plate.

**Strongest reading.** Finite size cannot explain the 9-41% deficit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI
- **Would settle it:** A finite-element calculation of the 30 cm plate.
- **Summary:** The effect is small, about 1%, but the stated reason (small k_d r) is not the relevant parameter.

### B-09: High-precision measurement; errors are random

**Claim (verbatim).** "We report a high-precision experiment on measuring the low-frequency magnetic field reflected from a metallic plate." (Abstract; Sec. IV)

**Internal evidence.** The error bars come from ten readings 15 s apart without repositioning, plus emf, frequency and area terms. The quoted examples (3 nT in 203, 0.6 nT in 93) are consistent with the plotted arms. They omit emitter moment (0.6%), repositioning, alignment and background handling (B-05). Eq. (18) also multiplies the random term by 0.67.

**Literature.** Not a literature question.

**Alternatives.** Scale or geometry errors do not show in the scatter of repeated readings.

**Standard practice.** Independent repeats with re-mounted coils and plate, and a full absolute budget (P-10).

**Strongest reading.** The readings are repeatable to about the quoted level.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV; Sec. III
- **Would settle it:** Repeat runs after remounting, and the control of B-01.
- **Summary:** Repeatability of about 0.2-4% is shown; absolute accuracy at that level is not.

### B-10: Theoretical band error

**Check.** Since B falls roughly as h^-3, 0.2 mm in h alone gives 1.0-1.4%, consistent with the quoted range. This assumes the stated 0.2 mm is the real accuracy of h.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. VI
- **Summary:** 0.2 mm in x and h at 42-62 mm gives about 1%, as quoted.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-09
- Registry changes made in this phase: none
