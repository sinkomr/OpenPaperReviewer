# Group B: Zero-field second harmonic

### B-01: a quadratic 2ω transverse voltage exists

**Claim (verbatim).** "we detect a robust second-harmonic Hall voltage under zero magnetic field" (abstract)

**Internal evidence.** Fig. 2(a): |E^2ω| = 0.084 V/m at 0.047 mA/µm², 0.037 V/m at 0.0315, ratio 2.3 against 2.25 for a square law. Fig. 2(c) and (d) show the same quadratic form. Fig. 2(e) has a second device.

**Literature.** A zero-field quadratic 2ω transverse voltage in CoSi was reported in 2021 [C-002].

**Alternatives.** These concern the origin, judged in B-05.

**Standard practice.** Phase data and repeats would help (P-2); they are not needed for existence.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a,c,d); C-002
- **Summary:** A quadratic zero-field 2ω transverse voltage is clearly shown.

### B-02: polarity checks

**Check.** Fig. 2(a) shows even dependence on the drive sign and odd dependence on voltage-lead order, as described. Both are also what a Joule-heating thermoelectric voltage would do (see B-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The panel shows what is described.

### B-03: frequency independence

**Check.** The data are only in the supplement, which is not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** the supplementary frequency sweep.
- **Summary:** The evidence is in the missing supplement.

### B-04: the corner-geometry null

**Claim (verbatim).** "the second harmonic response V^2ω between terminals 3 and 4 is negligible. In other words, V^2ω depends critically on the Hall measurement geometry." (p. 4)

**Internal evidence.** Fig. 2(b) is flat (|E| < 0.002 V/m). The wiring is current in at one arm and out at the adjacent arm, voltage on the other two. This is a corner (van der Pauw) arrangement, not a longitudinal measurement.

**Literature.** The tensor allowed by point group 23 predicts a longitudinal second harmonic equal in size to the transverse one at ψ = 15° mod 30° (recomputed, A-03) [C-007].

**Alternatives.** In the corner arrangement the central current runs along a diagonal, about 45° from x'. For one of the two orientations in Fig. 1(c) and the text, the symmetry-allowed longitudinal term along that diagonal is zero; for the other it is maximal. This uses a uniform-current approximation.

**Standard practice.** A longitudinal 2ω measurement along each arm, with a separate voltage pair, is the direct control (P-3, P-11).

**Strongest reading.** Established: one corner wiring gives no signal (Fig. 2b). Not established: that this shows the signal is specific to a Hall geometry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); C-007
- **Would settle it:** longitudinal E^2ω on a Hall-bar device cut along x' and along y'.
- **Summary:** A corner wiring null does not show that the signal is specific to a Hall geometry.

### B-05: it is the nonlinear Hall effect of CoSi

**Claim (verbatim).** "we detect a robust second-harmonic Hall voltage under zero magnetic field, hosting all key signatures of the NLHE." (abstract)

**Internal evidence.** Quadratic in current, odd under voltage-lead swap, anisotropic. No longitudinal 2ω, lock-in phase, contact resistance, third harmonic or thermal estimate is shown. The two transverse components should be equal in magnitude (A-03) but differ by up to about 45% (100 K: 0.081 and 0.056 V/m), with the larger one changing with temperature. So at least part of the signal is not the allowed tensor of an ideal crystal.

**Literature.** Quadratic, frequency-independent 2ω signals are the usual NLHE signatures [C-003], and the paper shows them; a thermoelectric voltage from Joule heating, quadratic by construction, shares them. CoSi has a large thermoelectric and Nernst response [C-001]. Earlier CoSi work argues from odd field dependence that thermopower is excluded [C-002, abstract only]; that does not test the zero-field voltage.

**Alternatives.** Thermoelectric voltage from asymmetric Joule heating: quadratic, independent of drive sign, reverses with voltage leads, weakly frequency dependent below kHz. Scale estimate: with |S| of order 10 to 80 µV/K, E = 0.05 to 0.25 V/m needs a gradient of about 6×10² to 2.5×10⁴ K/m, that is about 6 to 250 mK over 10 µm. Nothing excludes this. Contact rectification and geometric mixing of a longitudinal term are not addressed either.

**Standard practice.** P-4, P-11, P-12 are not met in the main text.

**Strongest reading.** A quadratic zero-field transverse voltage exists; its origin is not identified. The supplement might add controls; none is mentioned for heating.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a-d), p. 4; C-001
- **Would settle it:** longitudinal and transverse 2ω with angle dependence on several orientations, which must follow cos3ψ and sin3ψ with equal amplitude, plus a thermal control (third harmonic, substrate-contact variation).
- **Summary:** Thermal and contact origins are not excluded and the symmetry test that could exclude them is not made.

### B-06: x' and y' differ

**Check.** Figs. 2(a) and 2(c) give 0.085 and 0.061 V/m at the same J; Fig. 2(d) also differs at 100, 200 and 250 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The panels show different values for the two drive directions.

### B-07: anisotropy attributed to the lattice

**Claim (verbatim).** "Since the crossbar device is four-fold symmetric, the anisotropy of the NLH conductivity is likely caused by further symmetry reduction by the crystalline lattice." (p. 5)

**Internal evidence.** The paper's own relation χ_y'x'x' = χ_xyz/√3 holds with equal magnitude for χ_x'y'y': rotating the drive by 90° changes 3ψ by 270°, and at ψ = 15° sin3ψ and cos3ψ are equal. At 14.8° the two differ by 2%. The measured difference is 40% in Fig. 2(a,c).

**Literature.** One independent tensor element in P213 [C-007].

**Alternatives.** Strain from FIB or mounting, Ga-damaged surfaces, misorientation (ψ would have to be far from 15°), unequal arm cross-sections, thermal gradients.

**Standard practice.** P-11.

Not treated as headline: the title and abstract do not depend on the anisotropy.

**Strongest reading.** The two drive directions differ (B-06). The ideal CoSi lattice does not produce that difference at the stated orientation.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3-5, Fig. 2(a,c); C-007
- **Would settle it:** measured orientation and an angle series.
- **Summary:** The allowed tensor gives equal x' and y' magnitudes at this orientation, so lattice symmetry cannot explain the difference.

### B-08: symmetric and antisymmetric parts, Te

**Check.** The decomposed values are only in the supplement. Ref. 40 reports a nonlinear conductivity in Te that is odd under inversion [C-008]; a search of its text found no symmetric/antisymmetric decomposition of this kind. In ideal CoSi at 15°, one of the two combinations should vanish.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5-6; C-008
- **Would settle it:** the supplementary values and the cited Te passage.
- **Summary:** The values are in the missing supplement and the Te analogy is not evident in ref. 40.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: B-07 set to not headline (the abstract does not depend on it)
