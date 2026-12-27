# Group C: Angle-resolved second-harmonic transport

### C-01: Quadratic current scaling

**Check.** The second-harmonic voltage is linear in I² at every angle. Frequency independence, lock-in phase and lead reversal are not shown (P-15); these would exclude parasitic second harmonics but are not needed for the scaling itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,d
- **Summary:** Fig. 2c,d show straight lines in I squared at all angles.

### C-02: Fit of the angular dependence

**Claim (verbatim).** "those are well fitted with the equation (3)." (Results p. 7; Fig. 2e)

**Internal evidence.** Eq. (3) gives V(22.5°)/V(45°) = sin45° = 0.71. From Fig. 2c at 1 µA² (±3 µV): LH 52/128 = 0.41 and 56/128 = 0.44; RH (Fig. 2d) 88/178 = 0.49 and 92/184 = 0.50 (Fig. 2e at 202.5° and 225° gives 0.31 for LH). Fig. 2e: LH 45° point 1.28 against a curve maximum of about 0.96 (10⁸ V/A²), RH 1.78 against 1.52; the 22.5° points lie below the curves (0.52 against 0.68; 0.88 against 1.07). The same pattern repeats in every quadrant. The in-plane data (Suppl. Fig. 1) likewise have V(22.5°) = V(67.5°) ≈ 0.50 V(45°), where the stated in-plane form sin²θ cosθ requires 0.38 and 0.92; its curve peaks near 55°, the data at 45°.

**Literature.** Suárez-Rodríguez et al. report that the sin²θ cosθ form captures their in-plane data [C-003].

**Alternatives.** Current flow that is not uniform or not along θ (anisotropy, contact geometry) could change the shape; then Eq. (3) does not apply and chi cannot be read from its amplitude. Nothing in the paper addresses the misfit.

**Standard practice.** Show residuals and test the model before extracting a coefficient (P-7).

**Strongest reading.** The signal is odd about θ = 90° with zeros at 0° and 90°, as symmetry suggests, but its shape is not that of Eq. (3).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c-e, Suppl. Fig. 1
- **Would settle it:** Raw values at all angles with a map or simulation of current flow in the actual electrode geometry.
- **Summary:** Data at 22.5° are about 0.41 to 0.50 of the 45° value, not the 0.71 that sin cos requires; the 45° points exceed the curves by 15 to 33%.

### C-03: Sign reversal between devices

**Claim (verbatim).** "Angle-resolved measurements on left- and right-handed Te devices reveal a second-order transverse response whose sign reverses with crystal chirality." (Abstract; Fig. 2c-e)

**Internal evidence.** Fig. 2e shows opposite signs at all nonzero angles. The cross-axial component keeps its sign under 180° rotations of a flake about any of the three axes (own symmetry argument), so for fixed wiring it is a sound handedness marker; this is a strength of the geometry. One device per handedness is shown.

**Literature.** Sign reversal of chi_xxx between enantiomers was reported in Te [C-003].

**Alternatives.** Opposite lead or voltage polarity between the two devices, or an offset set by contact asymmetry, would also flip the sign. Wiring convention and reversal tests are not reported.

**Standard practice.** State the polarity convention, show lead-reversal checks and more than one device per handedness (P-13, P-15).

**Strongest reading.** Two devices, labelled as opposite enantiomers, give cross-axial signals of opposite sign, as symmetry requires.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c-e; C-003
- **Would settle it:** Several devices of independently verified handedness measured with one stated wiring convention.
- **Summary:** The two devices show opposite signs; attributing this to chirality rests on one device each and an assignment not shown for those devices.

### C-04: Magnitudes in the two devices

**Check.** 6.26/5.27 = 1.19. 'Similar' is fair for two devices; the absolute values are subject to C-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Summary:** Table 1 values differ by 19% and have opposite signs.

### C-05: The ratio of chi_yxz to chi_xxx

**Claim (verbatim).** "The cross-axial second-order susceptibility is experimentally measured 2.28 and 2.81 times larger than the longitudinal one for the LH-Te device and the RH-Te device, respectively" (Conclusion p. 12; Abstract; p. 7)

**Internal evidence.** 5.27/2.31 = 2.28 and 6.26/2.22 = 2.82 (paper 2.81). The measured in-plane voltages are about 16 to 18 times the out-of-plane ones (2.35 mV against 128 µV at 45°, LH), so the order of the two susceptibilities rests entirely on the geometric factors, which are not given. Neither fit follows the data (C-02).

**Literature.** chi_xxx agrees with 2.1 to 2.5×10⁻³ Ω⁻¹V⁻¹ of Suárez-Rodríguez et al. [C-003].

**Alternatives.** An error in the assumed cross-section, Ay, Ryy or thickness rescales one value against the other.

**Standard practice.** Give inputs and propagated uncertainties (P-3).

**Strongest reading.** Under the authors' geometric assumptions, the fitted chi_yxz is a few times the fitted chi_xxx.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Suppl. Table 1, Fig. 2e, Suppl. Fig. 1
- **Would settle it:** Device dimensions and resistances, a model that fits the angle dependence, and uncertainties.
- **Summary:** The arithmetic is right, but both values come from fits that miss the data, with no uncertainties and unstated geometry.

### C-06: Ratio as evidence for the BCD

**Claim (verbatim).** "indicating a strong BCD-driven contribution." (Abstract; p. 7; Conclusion)

**Internal evidence.** That chi_xxx has no intrinsic BCD term (A-02) does not mean that chi_yxz is mostly intrinsic. The paper's own Eq. (6) puts side-jump and skew terms into the cross-axial signal. The two components are different tensor elements with independent extrinsic values, so no ratio between them measures the intrinsic share.

**Literature.** Du et al. give side-jump and skew-scattering contributions to the nonlinear conductivity beside the dipole term [C-008]. Cheng et al. and Suárez-Rodríguez et al. find extrinsic mechanisms dominant in Te in-plane [C-004, C-003].

**Alternatives.** Anisotropic extrinsic scattering giving chi_yxz larger than chi_xxx is not excluded by any measurement.

**Standard practice.** Separate the mechanisms by a scaling analysis with uncertainties, or by a second independent probe (P-8).

**Strongest reading.** chi_yxz is a symmetry-allowed channel to which the BCD can contribute.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. (2), Eqs. (5)-(6); C-003; C-008
- **Would settle it:** A quantitative separation of intrinsic and extrinsic parts of chi_yxz.
- **Summary:** Skew scattering and side jump are also allowed in chi_yxz, so its size relative to chi_xxx does not show how much comes from the BCD.

### C-07: Extracted chi_yxz

**Claim (verbatim).** "By fitting the observed data to the equation (3), the corresponding non-linear susceptibilities are obtained for both Te devices with opposite chirality as shown in Table 1." (Results p. 7; Table 1)

**Internal evidence.** Eq. (3) needs Rxx, Ryy, Rzz, Lx and Ay; none is reported. Lock-in readings are normally rms; the paper does not say whether V and I are rms or amplitudes, which matters by a factor √2 against the amplitude convention of Eq. (1).

**Literature.** Sodemann and Fu define the response with complex amplitudes [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Report all inputs and uncertainties.

**Strongest reading.** A fitted coefficient of order 10⁻³ to 10⁻² Ω⁻¹V⁻¹ is reported.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Eq. (3), Fig. 2e
- **Would settle it:** The inputs to Eq. (3) for both devices and the rms or amplitude convention.
- **Summary:** The values cannot be recomputed: no dimensions or resistances, no uncertainties, and the fitted form does not describe the data.

### C-08: Extracted chi_xxx

**Claim (verbatim).** "the corresponding longitudinal susceptibility (χxxx) governing in-plane NHE is determined" (Results p. 7; Suppl. Table 1)

**Internal evidence.** Data: V(22.5°) and V(67.5°) are both half of V(45°). The model requires 0.38 and 0.92. No uncertainty is given.

**Literature.** Suárez-Rodríguez et al. measured (2.13 ± 0.18) and (2.49 ± 0.18)×10⁻³ Ω⁻¹V⁻¹ [C-003].

**Alternatives.** Current-path effects as in C-02.

**Standard practice.** Residuals and uncertainties.

**Strongest reading.** chi_xxx is about 2×10⁻³ Ω⁻¹V⁻¹ in order of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Suppl. Fig. 1, Suppl. Table 1; C-003
- **Would settle it:** A fit that reproduces the angle dependence.
- **Summary:** The value agrees with earlier work, but its fit curve peaks near 55° while the data peak at 45°.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-03, C-06, C-07
- Registry changes made in this phase: none
