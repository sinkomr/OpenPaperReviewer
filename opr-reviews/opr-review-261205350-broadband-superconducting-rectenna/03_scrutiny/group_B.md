# Group B: Harmonic and angular transport observations

Re-read before this group: Sec. 2.1 (pp. 4–5), Sec. 2.2 (pp. 5–6), Sec. 4.2, Figs. 2b–e and 3 (rendered at 220 dpi and zoomed).

### B-01: Rω symmetric under field reversal

**Check.** Figs. 2b and 2d show Rω(T) curves for ±B overlapping and Rω(B) curves even in B at every temperature from 2 to 16 K, as expected for linear response.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: R2ω is odd in field

**Claim (verbatim).** "R2ω displays a pronounced antisymmetric behavior with respect to the magnetic field, namely R2ω(B) = -R2ω(-B)" (Sec. 2.1, p. 4; Abstract; Fig. 2c, e)

**Internal evidence.** Fig. 2c shows R2ω(T) for B from −9 to +9 T: positive for B > 0, negative for B < 0, mirror images, reaching about ±0.13 Ω near 5 K at ±9 T, and close to zero at B = 0. Fig. 2e shows R2ω(B) passing through zero at B = 0 and odd at each temperature. The size is about 10^−3 of Rω at the same point (0.13 Ω against about 100 Ω at 9 T, 5 K). The paper does not say whether the R2ω data were antisymmetrized, as the VDC data of Fig. 4 were (Q-3, P-14, P-15), which lock-in output and phase are plotted (P-45), or how the field was aligned in the plane (P-63). If the data were antisymmetrized, the odd symmetry is partly imposed and the even part is unknown.

**Literature.** Odd-in-field second-harmonic resistance is the standard observable of magnetochiral nonreciprocity; [16] uses the same measurement on NbSe2 [C-001].

**Alternatives.** Pickup or source distortion at 2ω is even in field and would show at B = 0 (it does not, in Fig. 2c). Odd-in-field 2ω signals of thermal origin are taken up under B-04.

**Standard practice.** Show raw ±B data or state the symmetrization, and state the lock-in phase (P-14, P-45). These are disclosure gaps; the odd component itself is clearly measured.

**Strongest reading.** The film shows an odd-in-field second-harmonic resistance of up to about 0.13 Ω at 9 T, near zero at zero field.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: R2ω strongest near the transition

**Check.** In Fig. 2c, R2ω at 9 T peaks near 5 K where Rω (Fig. 2b) is about 100 Ω, inside the resistive transition, and vanishes above about 12 K where Rω saturates at about 330 Ω; at lower fields the peak moves to higher temperature with the transition. Fig. 2e shows the same. The statement is a direct reading of the data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: The odd R2ω is nonreciprocal superconducting transport

**Claim (verbatim).** "we report the observation of nonreciprocal superconducting transport ... in Nd0.8Sr0.2NiO2 thin-film devices" (Abstract; Sec. 2.1, p. 4: "a hallmark of nonreciprocal transport")

**Internal evidence.** The evidence is the odd-in-field R2ω of B-02 and its angular dependence (B-09). Nonreciprocal transport means a resistance that depends on the sign of the current, V = R0 I (1 + γBI); its 2ω signature must then scale as I² in voltage, so that R2ω is linear in I. The paper does not state the excitation current or frequency (Q-1, P-30), does not show R2ω against current (Q-2, P-72), and shows no DC current-reversal measurement (R(+I) against R(−I)). From the γ definition and the plotted values one can back out the current: at 9 T and 5 K, R2ω/Rω ≈ 1.3 × 10^−3 and |γ| ≈ 3 T⁻¹A⁻¹ (Fig. 2f) imply Ixx = √2 × 1.3 × 10^−3/(9 × 3) ≈ 70 μA rms. That is plausible but is the reviewer's inference, not a stated value.

**Literature.** For a nickelate superlattice, [40] shows R2ω increasing with current amplitude as part of the case for nonreciprocity [C-004]. Second-harmonic voltages can also be thermoelectric: in-plane current heats the film at 2ω and sets up a vertical temperature gradient [C-011, abstract only]. In superconducting films, fluctuating Cooper pairs generate a Nernst signal near and above Tc [C-012, abstract only]. A Nernst field E ∝ B × ∇T with ∇T along z and B in-plane perpendicular to the current lies along the current, is odd in B, appears at 2ω, and varies as the sine of the angle between B and I, the same symmetry as a term ∝ I·(P×B).

**Alternatives.** (1) Joule-heating-driven Nernst voltage: same field symmetry and angular form, and it could peak in the same regime; nothing in the paper excludes it. A frequency-dependence test, an I-scaling test, or a direct DC current-reversal test would separate the two. (2) Non-ohmic contacts through the cap: produce mostly even-in-field 2ω; excluded by the near-zero signal at B = 0. (3) Inhomogeneous current paths: could convert other effects into odd 2ω signals; not addressed (P-29).

**Standard practice.** A careful demonstration of electrical magnetochiral nonreciprocity shows the I-scaling of V2ω, states Ixx and frequency, and addresses thermal contributions (P-9, P-30, P-47, P-72, P-73). The I-scaling and the thermal control are needed for the claim as written; neither is shown.

**Strongest reading.** The film shows an odd-in-field second-harmonic voltage, peaked in the resistive transition, with the symmetry expected from nonreciprocal transport; that it is current-direction-dependent electrical transport rather than a heating-driven thermoelectric signal of the same symmetry is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2 and Fig. 2 (no excitation current, frequency or I-dependence given); C-004; C-011; C-012
- **Would settle it:** R2ω against excitation current (at least a decade) and frequency at fixed B and T, together with a DC measurement of V(+I) − V(−I).

### B-05: Rω(α) two-fold, quasi-2D

**Check.** Fig. 3b (9 T, yz plane) shows Rω maximal at α = 0°, 180° (field out of plane) and minimal at 90°, 270°, two-fold, as expected for a thin superconductor. The temperature of the rotation is not stated (Q-5); at α = 0 Rω is about 200 Ω, below the about 330 Ω normal state, which fits a temperature below 5 K but cannot be checked (P-71). The claim does not depend on it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-06: Sharp R2ω peaks at 90° and 270°

**Check.** Fig. 3c shows R2ω near zero over most angles with a narrow positive spike of about +0.105 Ω at about 90° and a negative spike of about −0.118 Ω at about 270°, each one or two points wide. Their size matches R2ω at β = 0 in Fig. 3f (about 0.10 Ω), so the two rotations agree at the shared in-plane orientation (P-6). The angular step and temperature are not stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-07: Out-of-plane component switches the response

**Claim (verbatim).** "by controlling the out-of-plane field component, one can switch the nonreciprocal response on and off, a feature relevant for field-programmable cryogenic sensing elements." (Sec. 2.2, p. 5)

**Internal evidence.** Fig. 3c shows that tilting a 9 T field a few degrees out of the plane suppresses R2ω to near zero. Tilting changes both components at once, and no measurement holds the in-plane component fixed while adding an out-of-plane one. No switching (time trace, repeatability) is shown.

**Literature.** A similar sub-degree sensitivity is reported for the Ti2O3/GaN interface superconductor [41] [C-008, abstract].

**Alternatives.** Out-of-plane field drives the film towards the normal state and adds Hall and vortex contributions; the suppression could reflect that rather than a controllable "switch".

**Standard practice.** A switching claim needs a demonstration of switching between two set states (P-63).

**Strongest reading.** At 9 T, tilting the field a few degrees out of the plane suppresses R2ω; it is not shown as a controllable on/off operation.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Sec. 2.2, p. 5; C-008
- **Would settle it:** R2ω at fixed in-plane field with a separately stepped out-of-plane component (vector magnet or two-axis rotator), repeated on/off.

### B-08: Four-fold Rω in the xy plane

**Check.** Fig. 3e shows four maxima of Rω over 360° with an amplitude of about 105–122 Ω and a fitted four-fold curve; the scatter about the fit is several ohms (P-20). Ji et al. report four-fold in-plane magnetoresistance anisotropy growing with field in Nd0.8Sr0.2NiO2 films [C-006], so the comparison is apt.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-09: R2ω largest for B ⊥ I, near zero for B ∥ I

**Check.** Fig. 3f (β measured from the in-plane y axis, current along x) shows a single sinusoid with its maximum near β ≈ 20° and minimum near 200°, crossing zero near 110° and 290°, i.e. near B ∥ I. The statement holds up to the offset discussed in B-11.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-10: Angular form ∝ I·(P×B)

**Claim (verbatim).** "Such angular dependence is consistent with the nonreciprocal transport observed in inversion-asymmetric two-dimensional systems[40,42], where the nonlinear resistance can be phenomenologically described by a term proportional to I ⋅ (P × B), with P representing a possible out-of-plane polar axis." (Sec. 2.2, pp. 5–6)

**Internal evidence.** The xy rotation (Fig. 3f) fits the cos form expected from I·(P×B). The yz rotation (Fig. 3c) does not: with P along z and I along x, I·(P×B) ∝ By = B sin α. At α = 80° this is 98.5% of its value at 90° (9 sin 80° = 8.86 T), yet R2ω in Fig. 3c falls from about 0.105 Ω to about 0.005 Ω, while Rω changes only from about 112 to about 120 Ω. A term ∝ I·(P×B) with a smooth coefficient cannot produce this; the paper invokes sensitivity to the out-of-plane component without a model.

**Literature.** [40] reports a cosine angular dependence of R2ω/Rω in nickelate superlattices for in-plane rotation [C-004], matching Fig. 3f. A Nernst term E ∝ B × ∇T with ∇T ∥ z has, by its geometry, the same in-plane angular form; thermoelectric second-harmonic and superconducting Nernst signals of this kind are documented [C-011, C-012], so the xy data do not discriminate between the two.

**Alternatives.** As in B-04.

**Standard practice.** Fit both rotations with one model; show the out-of-plane dependence at fixed in-plane field.

**Strongest reading.** The in-plane angular dependence has the I·(P×B) form reported for asymmetric 2D systems; the out-of-plane dependence is not described by that term alone.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 3f; C-004
- **Would settle it:** a single model fitted to both the yz and xy rotations, with R2ω measured against out-of-plane field at fixed in-plane field.

### B-11: Phase offset from a residual out-of-plane component

**Claim (verbatim).** "the maximum position deviates slightly from 0°, which may originate from a small residual out-of-plane magnetic-field component during the rotation process" (Sec. 2.2, p. 6)

**Internal evidence.** The maximum in Fig. 3f is near β ≈ 20°, which is a sizeable offset for a rotator. No misalignment is measured (for example from a Hall voltage during rotation). Given B-06/B-07, a residual out-of-plane component would suppress R2ω, not shift its phase; a rotation of the sample about z relative to the stated axes (current not exactly along x) would shift the phase directly. Neither is tested.

**Literature.** None.

**Alternatives.** Misalignment of the current direction with the rotator axis; a contribution with different angular form (B-10).

**Standard practice.** Measure the misalignment during rotation (P-63).

**Strongest reading.** The sinusoid is offset by about 20°; its origin is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; Sec. 2.2, p. 6
- **Would settle it:** the transverse (Hall) voltage recorded during the xy rotation, giving the out-of-plane field component at each angle.

## Group B summary

- Verdicts: 7 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04 (C-07, D-06, F-02, F-03)
- Registry changes made in this phase: none
