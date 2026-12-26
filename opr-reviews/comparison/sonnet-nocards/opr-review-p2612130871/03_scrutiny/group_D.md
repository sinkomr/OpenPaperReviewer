# Group D: Azimuthal dependence and octupole control

### D-01: zero-field pattern rotates with the crystal

**Claim (verbatim).** "At 0 T, the octupole in the remanent state rotates with the crystal and produces sinusoidal 360◦ -periodic variations in both THz signals with a phase difference of about 90◦ (Fig. 3a)." (p. 3, Fig. 3a)

**Internal evidence.** Fig. 3a (curves are "sinusoidal fits", parameters not given): Ey has amplitude about 1.6, a minimum near 30 degrees and a maximum near 215 degrees; Ex has a maximum near 115 degrees and a minimum near 295 degrees. Read from the figure the phase difference is about 100 degrees, and the whole pattern is offset by about 30 degrees from the position the geometry implies (Ey extremal at 0 and 180 degrees, as at 7 T in Fig. 3b). The plotted values are raw peak amplitudes, so they include the field-even crystal-locked component. The paper says that component "becomes comparable to Eodd at 7 T" when the kagome plane lies along y, and Fig. 2d puts it at about 1.8, similar to the zero-field remanent signal (about 1.5 to 1.6); it also rotates with the crystal. At zero field the paper's decomposition cannot separate the two parts. The remanent-state preparation is not described, and Ey at φ = 0 (about -1.5) has the opposite sign to the +7 T value (about +5) without comment.

**Alternatives.** The 0 T pattern includes the non-magnetic crystal-locked signal; it also has the same symmetry for a locked weak moment (D-05).

**Standard practice.** Measure both remanent states at each angle and show the pattern reverses, or show the field-odd part (P-7, P-11, P-14, P-15).

**Strongest reading.** At 0 T, after an unspecified preparation, both THz components vary sinusoidally with sample angle with a 360 degree period and a relative phase of about 100 degrees. At φ = 0 the field-even term vanishes (Fig. 2c, easy-plane geometry), so the signal there (about -1.5) is magnetic; at other angles the two terms cannot be separated, and the fraction is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 2d, p. 3
- **Would settle it:** the zero-field angular scan for both remanent states (prepared at +7 T and -7 T) and their difference.

### D-02: 180 degree periodicity at 7 T

**Check.** Fig. 3b shows Ey and Ex both with two cycles over 360 degrees. This is as stated. The amplitude (about 5) is in the same range as Fig. 2c at 7 T (about 4.5).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: rectified |cos φ| shape with V-shaped minima

**Claim (verbatim).** "This switching rectifies Ey into a |cos φ|-like dependence with sharp V-shaped minima near these angles." (p. 3, Fig. 3b)

**Check.** The Ey data in Fig. 3b do fall to a sharp minimum near 90 and 270 degrees, but the plotted curves are "offset |cos φ| and cos 2φ reference curves", not fits. The Ex data deviate visibly from the cos 2φ curve (the paper says "skewed"), and the model has no free parameters tested. A hard-axis canting contribution of the size seen in Fig. 2d (about half the easy-plane amplitude) is expected to add a term of period 360 degrees, and the paper's account uses it only qualitatively. The shape is consistent with the qualitative picture but the quantitative agreement is not tested; the explanation of the fold from 360 to 180 degrees is plausible for any in-plane order vector that flips when the field projection reverses, whether octupole or locked moment.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b caption, p. 3
- **Would settle it:** a fit of Ey and Ex with a model including the K, canting and field-even terms.

### D-04: why the two minima differ

**Check.** The sentence says the two minima differ in amplitude and deviate from zero because of the crystal-locked Eeven. In the plotted reference curve both minima are drawn at about -1; the data near 90 and 270 degrees are too sparse to read a difference from the figure. No fit that includes Eeven with the sign change is shown, and the stated size of Eeven for this orientation (Fig. 2d) would give a larger effect than the offset visible. The explanation is offered without a test.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** the same fit as for D-03, with Eeven measured separately for φ = 90 and 270 degrees.

### D-05: radiation controlled by the octupole rather than net magnetization

**Claim (verbatim).** "Rotating the sample about the film normal induces periodic angular variations in both orthogonal THz polarizations, confirming that the radiation is controlled by the easy-plane magnetic octupole rather than net magnetization." (Abstract; p. 3-4, Fig. 3)

**Internal evidence.** The argument is that in a ferromagnet the net magnetization follows the applied field above saturation, so rotating the sample gives an angle-independent output and no signal along the field, whereas here the emission has components along both axes and varies with angle, with a large Ex parallel to the field. The data of Fig. 3 show that the emission follows an order vector fixed in the crystal and not the applied field direction. They do not distinguish between the octupole K and the weak net moment of the same material. In the Mn3X family the weak moment is a consequence of the octupolar texture and is locked to it; it does not follow the field like a ferromagnet's saturated moment, and the paper's own account of Eq. (1) takes K to rotate with the crystal at 0 T. The cross product with ẑ gives the same pattern for a locked moment as for K, so the angular dependence at 0 T (D-01), the 180 degree fold at 7 T (D-03) and the large Ex all hold for a crystal-locked weak moment as well. The ferromagnet argument of the text only excludes a moment that is aligned with the field.

**Literature.** [35] (full text [C-001]) treats ferromagnetic emitters, where the saturated moment follows the field; the argument is correctly applied to ferromagnets. [17] and [34] were not opened. [28] (abstract [C-006]) reports a "weak net magnetic moment of about 0.05 muB per formula unit" for Mn2.4Ga and, in the same work, a Hall sign reversal under a small rotating field, showing that the weak moment and chirality are coupled to the field direction in these films. For Mn3Sn films [22] (abstract [C-009]) reports that THz emission is "controlled by the spin structure" and has a magnetic-dipole part, so a locked moment is a known source. That the ANE of these materials is set by K and not by the weak moment is, as I recall, the view from dc work such as [9] (record only [C-017], unverified, not opened); it is the premise of this paper, not a result of it.

**Alternatives.** (1) Anomalous Nernst or dipole emission from the locked weak moment; (2) the field-even crystal-locked term at 0 T (D-01); (3) anisotropic ordinary Nernst effect.

**Standard practice.** To separate K from M in this class of material one needs a state where they are not parallel, or a quantitative comparison of the emission with the magnitude of the net moment across temperature or composition (P-7, P-16, P-17). Neither is given.

**Strongest reading.** The emission is controlled by the crystal-locked in-plane magnetic order of the film (the octupole and its associated weak moment), not by a moment that simply follows the applied field. A choice between the octupole and the locked weak moment is not made by these data.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b, p. 3-4; C-001; C-006; C-009
- **Would settle it:** a comparison of the emission amplitude with the measured net moment as a function of temperature or composition, or a field configuration where K and the weak moment are known to differ in direction.

### D-06: the THz field tracks the octupole, giving contact-free readout at zero field

**Claim (verbatim).** "The THz electric-field vector thus tracks the in-plane octupole orientation, providing contact-free readout even at zero field." (p. 4)

**Check.** What the data show: at 10 K, the emission at 0 T has opposite signs for the two remanent branches (Fig. 2c) and rotates with the crystal (Fig. 3a, with the caveats of D-01). That supports a readout of the remanent in-plane state, at 10 K, of a single film prepared by a field. It does not show readout of independently known octupole states (no second probe such as Hall or magnetization is compared), it is at 10 K (the room-temperature data are taken at 7 T), and it inherits D-05 (octupole versus locked moment) and D-01 (non-magnetic part). No zero-field signal above 10 K is shown. "Octupole orientation" is therefore an interpretation.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. 3a, p. 4 (data at 10 K only)
- **Would settle it:** zero-field emission at several temperatures up to 300 K after field cycling, with an independent probe of the same state.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05 (D-06, F-05)
- Registry changes made in this phase: none
