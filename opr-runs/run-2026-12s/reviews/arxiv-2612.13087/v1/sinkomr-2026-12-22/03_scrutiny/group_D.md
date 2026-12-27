# Scrutiny, group D: Azimuthal dependence and octupole readout

### D-01

**Claim (verbatim).** "At 0 T, the octupole in the remanent state rotates with the crystal and produces sinusoidal 360◦ -periodic variations in both THz signals with a phase difference of about 90◦ (Fig. 3a)." (p. 3, Fig. 3a)

**Checks.** Both signals are 360°-periodic sinusoids; the fitted phase difference is about 101°. Whether their phases fit the octupole alone is D-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** The periodicity and near-quadrature are in the data.

### D-02

**Claim (verbatim).** "Applying a 7-T magnetic field reduces the periodicity to 180◦ (Fig. 3b)." (p. 3, Fig. 3b)

**Checks.** Ey follows an offset |cos φ| (fit phase within 1°) and Ex a −sin 2φ form (within 2°), with steep Ex sign changes near 90° and 270°, as a field-flipped order predicts. The caption's "cos 2φ" is drawn as −sin 2φ. The unequal Ey minima are consistent with a crystal-locked term.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** The 180° pattern is clear and consistent with flipping.

### D-03

**Claim (verbatim).** "Azimuthal-angle measurements at 10 K further demonstrate the cross-product relation in Eq. (1)." (p. 3)

**Checks.** For K in the kagome plane, ẑ × K gives current only along the in-plane c axis, so Eq. (1) requires Ey ∝ cos φ and Ex ∝ sin φ. Sinusoid fits to the points of Fig. 3a (vector coordinates from the PDF) put the Ey maximum at 212° and the Ex maximum at 110°: shifts of 32° and 20° (±1–2°). The 7 T reference shapes of Fig. 3b fit with φ = 0 within 2°, so the angle scale is not the cause. A current fixed to the crystal along the kagome plane (Ey = −M cos φ + S sin φ, Ex = gM sin φ + gS cos φ) describes the shifts: M = 1.42, S = −0.87, gM = 1.25, gS = −0.46, that is 0.35–0.6 of the magnetic term. At 0 T this is by construction, since each channel's phase is free. At 7 T the same term has the same sign, S = −0.42 (Ey rms residual 0.39 → 0.25) and −0.40 in Ex: it matches in Ex but is half the 0 T value in Ey. The paper identifies a crystal-locked signal (Eeven, p. 3) and invokes it for the 7 T minima, not for the 0 T data. That one non-magnetic current causes the shifts is a hypothesis, falsified if the shift reversed with the remanent state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3b, 2d, Eq. (1)
- **Would settle it:** Repeat Fig. 3a after opposite poling: the half-sum isolates the crystal-locked term and the half-difference tests Eq. (1).
- **Summary:** The 0 T phases depart from Eq. (1) by 32° and 20°; the paper does not account for this.

### D-04

**Claim (verbatim).** "confirming that the radiation is controlled by the easy-plane magnetic octupole rather than net magnetization" (abstract)

**Checks.** The rotation data exclude a soft magnetization that stays along the field: it would give an angle-independent Ey and no Ex. They do not exclude the weak moment that is locked to the kagome plane and moves with K, which has the same angular dependence, nor a current proportional to it. Raju et al. and Song et al. report a finite weak moment [C-007], [C-006]; this film's is not measured (P-12). The reply from p. 4, that transport studies tie Mn3X responses to the octupole [9, 10, 28], answers a moment-driven current (Song et al. find the moment only sets the chirality [C-006]) but not demagnetization radiation (B-07).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: Fig. 3; C-007; C-006
- **Would settle it:** Signal per unit moment of this film against a reference ferromagnet, or compositions with different moment.
- **Summary:** Excludes a field-following magnetization, not the anisotropy-locked weak moment.

### D-05

**Claim (verbatim).** "The THz electric-field vector thus tracks the in-plane octupole orientation, providing contact-free readout even at zero field." (p. 4)

**Checks.** In the film's geometry Eq. (1) fixes the magnetic THz field along the in-plane c axis, so the readout is of the sign of K and of the crystal azimuth. At 7 T and φ = 0 the Ey sign follows the field-set state, and the remanent Ey at φ = 0 is hysteretic (Fig. 2c): a sign readout of K through Ey at that orientation stands. At 0 T at other angles the vector (Ex, Ey) is rotated by about 20–30° from the Eq. (1) direction (D-03), so it does not by itself give the octupole orientation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Figs. 2c, 3a
- **Would settle it:** Measure the crystal-locked term by opposite poling, subtract it, and show the rest follows Eq. (1).
- **Summary:** Sign readout at φ = 0 stands; vector tracking at zero field is contaminated by a crystal-locked signal.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: none
