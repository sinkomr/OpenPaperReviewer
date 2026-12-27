# Group D: Azimuthal dependence

### D-01: 0 T rotation pattern

**Claim (verbatim).** "produces sinusoidal 360◦ -periodic variations in both THz signals with a phase difference of about 90◦ (Fig. 3a)." (p. 3)

**Internal evidence.** Fig. 3a shows two sinusoids. Reading the fitted curves: Ex peaks near 110 degrees and Ey near 215 degrees, a phase difference of about 105 degrees; the Ey amplitude (about 1.7) exceeds the Ex amplitude (about 1.3) by 30%. The 90-degree statement is approximately true. Each ideal pair, Ey proportional to cos(phi) and Ex to sin(phi), would have equal amplitudes and exactly 90 degrees; the deviations are not explained and could reflect the field-even signal, a stage-zero offset or unequal channel sensitivity (P-41). The 0 T raw amplitude includes Eeven, which cannot be separated at 0 T. The preparation of the remanent state is not described (P-34). Ey at phi = 0, 0 T is negative (about -1.5) while Fig. 1c shows a positive 0 T pulse; this may be a different preparation or a different time point, and is not explained.

**Literature.** none needed.

**Alternatives.** See D-02.

**Standard practice.** P-23, P-34, P-41.

**Strongest reading.** Both channels vary sinusoidally with a 360-degree period; the phase difference is closer to 105 degrees and the amplitudes differ.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** the fitted amplitudes and phases with uncertainties, and the history used to prepare the remanent state.

### D-02: the octupole rotates with the crystal and drives both channels

**Claim (verbatim).** "As the film rotates about the z axis, the easy-plane octupole reorients in the laboratory frame, and its x and y components drive the vertical Ey and horizontal E x THz emission, respectively." (p. 3)

**Internal evidence.** A remanent in-plane axial vector locked to the crystal and an emitted field perpendicular to it, as in Eq. (1), gives 360-degree-periodic Ey and Ex with a 90-degree phase shift. That is what Fig. 3a shows, to within the deviations in D-01. The geometry needs care: with kagome planes standing on the substrate, the in-plane projection of the octupole is always along the plane's in-plane direction, so the "x and y components" are the projection of one vector, sign-locked.

**Literature.** [C-004]: the weak in-plane moment of Mn3Ga is locked to the octupole; the paper does not address the distinction.

**Alternatives.** (1) The crystal-locked, field-even signal Eeven of C-06 and C-07: the paper says it is "comparable to Eodd at 7 T" when the kagome plane lies along y; at 0 T only a third of the 7 T odd amplitude remains (C-01), so a crystal-locked nonmagnetic term of that size could contribute substantially to Fig. 3a and has the same 360-degree-sinusoid form. (2) The weak net moment, which rotates with the crystal as well. (3) The octupole, as claimed. The pattern fits all three.

**Standard practice.** P-8, P-12, P-34.

**Strongest reading.** At 0 T an emitted field locked to the crystal and to a remanent in-plane order is observed; the part due to the octupole, the part due to the weak moment and the part due to a nonmagnetic crystal-locked term are not separated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 2d; C-004
- **Would settle it:** a 0 T rotation scan after reversing the remanent state (sign reversal separates odd from even), which is equivalent to an odd/even split at zero field.

### D-03: 180-degree period at 7 T

**Check.** Fig. 3b: both channels repeat with a 180-degree period; Ey is |cos|-like and Ex roughly cos 2phi-like.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: the flip model for the 7 T pattern

**Claim (verbatim).** "This switching rectifies Ey into a |cos φ|-like dependence with sharp V-shaped minima near these angles." (p. 3)

**Internal evidence.** The reference curves in Fig. 3b are described as "offset |cos φ| and cos 2φ reference curves"; they are not fits, and no parameters are stated. The Ey data follow the |cos phi|-like shape with a minimum near 90 and 270 degrees, with the data lying slightly above the reference there (about -0.4 against -1). For Ex the data are shifted by about 10 degrees from the reference curve, and the idealized flip model predicts a jump in Ex at 90 and 270 degrees (the in-plane octupole component along y would flip between about -K and +K), whereas the data cross zero smoothly over about 70 degrees. The paper acknowledges only that the zero crossings are "steeper" than cos 2 phi.

**Literature.** [9] for field switching in Mn3Sn [C-010].

**Alternatives.** A superposition of the flipped easy-plane term and a hard-axis (canting) term of about half the amplitude (Fig. 2d against Fig. 2c) would also give 180-degree periodicity, and would smooth the jump. The paper partly includes this term in D-05. A gradual rotation of the order in a multidomain film (the zero-field remanence is only 34%) would also smooth it.

**Standard practice.** P-11, P-22, P-23: fit the model with parameters and show the residuals.

**Strongest reading.** The 7 T pattern is qualitatively what a lattice-locked in-plane order that follows the field's projection would give, with a contribution from field-induced canting; the model is not fitted and the Ex data do not show the abrupt flip it predicts.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b (reference curves not fitted); paper: p. 3, canting term
- **Would settle it:** a fit of the full model (flip, canting and Eeven terms) to the 7 T data with residuals, and a measurement at an intermediate field.

### D-05: why the minima differ

**Claim (verbatim).** "The two observed minima differ in amplitude and deviate from zero because Eeven is fixed to the crystal and changes sign along y under a 180◦ rotation, while the field-induced canting contribution does not." (p. 3)

**Internal evidence and check.** From Fig. 2d at 7 T: the hard-axis odd term is about -2.3 and Eeven is about +1.75. If the same quantity enters Fig. 3b at phi = 90 and 270 degrees, with Eeven reversing sign and the canting term not, the two minima should be at about -2.3 + 1.75 = -0.6 and -2.3 - 1.75 = -4.1. Fig. 3b shows two minima that look alike (about -0.4 to -0.6 each). This conflicts with the stated explanation unless "peak amplitude" in Fig. 3 is taken at a different delay from the one in Fig. 2d; the definition is not given (P-9, P-11). The claim that the two minima "differ in amplitude" is also hard to see in the figure.

**Alternatives.** Eeven might not change sign under a 180-degree rotation, in which case the minima would be equal, as drawn.

**Strongest reading.** The minima are nonzero; the explanation offered gives numbers that do not match the plotted ones, and cannot be checked without the peak definition.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 3b
- **Would settle it:** the time point used for "peak amplitude" and the full waveforms at 90 and 270 degrees.

### D-06: contrast with magnetization-driven emitters

**Claim (verbatim).** "The azimuthal modulation of both orthogonal THz channels and the large E x component parallel to the magnetic field distinguish Mn3 Ga from magnetization-driven emitters." (p. 3)

**Internal evidence.** Fig. 3 shows strong azimuthal modulation and Ex of similar size to Ey. In the cited ferromagnet work [17, 34, 35, 44] the magnetization follows the field above saturation, so a rotation gives a constant output and no signal parallel to the field. That is the case being contrasted.

**Alternatives.** The weak net moment in Mn3Ga is not free: it is locked to the kagome plane by strong anisotropy and cannot follow a field along c. An emitter whose magnetization is lattice-locked, which also exists in anisotropic ferromagnetic films, would show the same modulation. The data distinguish Mn3Ga from a freely rotating ferromagnet, not from "magnetization-driven" emission in general, which includes the weak moment of Mn3Ga itself.

**Strongest reading.** The emission is not that of a magnetization that follows the field.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-004
- **Would settle it:** the same rotation on a film in which the weak moment is lattice-locked but the octupole is absent, such as a ferromagnetic film with strong in-plane anisotropy.

### D-07: octupole rather than net magnetization (headline)

**Claim (verbatim).** "The angular dependence in Mn3 Ga demonstrates that the emission stems from the easy-plane … magnetic octupole rather than net magnetization, consistent with magnetotransport studies of Mn3 X [9, 10, 28]." (pp. 3-4; abstract)

**Internal evidence.** Fig. 3 shows an emitted field that follows an in-plane order locked to the crystal (D-02, D-04). It contains no quantity that tells an octupole from the weak net moment: both transform in the same way, both lie in the kagome plane, and Eq. (1) can be written with either (B-13). The paper offers no magnitude comparison with the weak moment or with a dc coefficient.

**Literature.** [9] shows that in Mn3Sn the dc ANE is large despite a moment of about 0.002 muB per Mn, i.e. that it does not scale with the moment [C-010]; [28] says the weak moment "plays no role ... except to control the chirality" [C-004]. These are dc results in other samples and are the real basis of the "octupole" label.

**Alternatives.** The weak moment drives the emission directly, as magnetic dipole radiation (B-12) or through a magnetization-proportional ANE; the nonmagnetic crystal-locked term (C-07) confuses the 0 T pattern; the field-induced canting term adds to the 7 T pattern.

**Standard practice.** P-12, P-13, P-42.

**Strongest reading.** The emitter is a lattice-locked in-plane order parameter that flips to follow the projection of the field on the kagome plane, not a freely rotating magnetization. Whether it is the octupole or the associated weak moment cannot be told apart in this experiment.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-11
- **Basis:** C-004; C-010; paper: pp. 3-4, Fig. 3
- **Would settle it:** a scaling of the THz amplitude with the film's measured net moment, and its comparison with the dc ANE coefficient, in films of different composition.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-06 (D-07); D-07 (F-02)
- Registry changes made in this phase: none
