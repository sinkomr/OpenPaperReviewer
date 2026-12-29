# Group A: Devices and measurement

### A-01: Common process

**Check.** Stated in Sec. II and consistent with Table I. Standard SOI also differs in top-Si (88 vs 75 nm) and BOX (145 vs 200 nm) thickness, which matters for comparisons (E-01) but not for this statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stated process; wafers differ only in substrate and, for standard SOI, layer thicknesses.

### A-02: Kinetic inductance agreement

**Check.** Recomputed: Lk = ħR_N/(πΔ0) with R_N = 26.0 Ω/sq and Δ0 = 1.76 k_B(3.7 K) = 8.99e-23 J gives 9.71 pH/sq. 9.95/9.71 = 1.025. A Tc of 3.65 K would give 9.84 pH/sq, so 'within 2 %' is inside the rounding of the inputs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 9.95 against 9.7 pH/sq differs by 2.6 %, within the rounding of Tc = 3.7 K.

### A-03: Kinetic inductance fraction

**Check.** 1 − (5.02/10.88)² = 0.787.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes from the stated frequencies.

### A-04: Coupling quality factor

**Check.** The Zenodo fit tables give median Qc = 5026 (HR SOI), 5771 (trap-rich) and 5865 (standard SOI), so the range is about 5000 to 5900. The high-Qc designs give 52600 (trap-rich) and 63200 (HR bulk); the text gives 53000 and 58000.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. II; C-011
- **Would settle it:** State the fitted Qc per device.
- **Summary:** Deposited fits give median Qc of 5026, 5771 and 5865.

### A-05: Photon-number formula

**Claim (verbatim).** "the average number of photons circulating in the resonator < nphoton >, estimated from the input power on the sample Pin" (Sec. III, p7, Eq. 2)

**Internal evidence.** Eq. 2 reads <n> = P_in Q²/(ħ π² f_r² Q_c). The deposited notebook implements the same expression.

**Literature (calculation).** For a notch resonator, the decay rate into the line κ_c = ω/Q_c is shared equally between two directions, so the drive couples with κ_c/2. On resonance <n> = (κ_c/2)(P/ħω)/(κ/2)² = 2κ_c P/(κ² ħω) with κ = ω/Q, giving <n> = 2Q²P/(ħω²Q_c) = Q²P/(2π² ħ f_r² Q_c). Units: W/(J·s·s⁻²) = 1. Eq. 2 is larger by exactly 2.

**Alternatives.** A different definition of Q_c (decay into one direction only) would absorb the factor; Eq. 1 uses the usual Q⁻¹ = Q_c⁻¹ + Q_i⁻¹ with |S21|_min = Q_i⁻¹/Q⁻¹, which is the two-sided Q_c.

**Standard practice.** The attenuation chain that fixes P_in is not described (P-4).

**Strongest reading.** The photon axis is an estimate good to a factor of order 2. It rescales n_c and the abscissa of Fig. 2; no loss ranking or Q value changes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 2, Eq. 1
- **Would settle it:** Correct Eq. 2 (or state the Q_c convention) and give the input-line attenuation with its uncertainty.
- **Summary:** Eq. 2 is twice the standard hanger-geometry expression, and the power calibration is not described.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
