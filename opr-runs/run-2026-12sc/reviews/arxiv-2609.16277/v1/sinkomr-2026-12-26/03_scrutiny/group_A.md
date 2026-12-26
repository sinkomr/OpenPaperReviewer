# 03 Scrutiny, group A: Sample, geometry and method

### A-01: Routine preparation

**Check.** The deposition is standard. The paper shows no structure data or Tc; the open copy of ref. [28] [C-003] reports single-crystal XRD for films of this type and Tc = 10.7 K (onset 15.7 K) for x = 0.145. Whether this is the same film is not stated (P-25). Reporting Tc and R(T) here is a note, not a reason to lower this verdict.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3; C-003
- **Summary:** Routine preparation; an earlier report by the group describes films of this composition and orientation.

### A-02: Nominal mounting only

**Claim (verbatim).** "The external magnetic field in our experiment was directed parallel to the conducting CuO2 planes." (Sec. 4, p. 5)

**Internal evidence.** The field is normal to the substrate and the film is grown with CuO2 planes normal to the substrate, so B is nominally in the planes. No alignment procedure, tolerance, rocking curve or angle sweep is given.

**Literature.** In single-crystal YBa2Cu3O7 intrinsic pinning appeared only within about 1 degree of the Cu-O planes [C-005]. That is a different compound; the width in this film is unknown.

**Alternatives.** A tilt or mosaic spread of angle θ gives a field B sin θ along c: 9 T × sin 2° = 0.31 T. This creates pancake vortices with their own pinning and dissipation; nothing in the paper excludes it.

**Standard practice.** Angle dependence through B ∥ ab is the usual way to show alignment and intrinsic pinning (P-24, P-7).

**Strongest reading.** B is nominally parallel to the planes by construction of the sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, Fig. 1; C-005
- **Would settle it:** R at fixed field against tilt angle through B ∥ ab, plus the XRD rocking-curve width.
- **Summary:** Nominal mounting only; no alignment accuracy, mosaic spread or angle dependence, although intrinsic pinning is very angle sensitive.

### A-03: The value Bc1 = 0.07 T has no measurement, formula or reference

**Claim (verbatim).** "as B increases (at B>Bc1 = 0.07 T), a system of Josephson vortices forms in the sample." (Sec. 4, p. 5)

**Internal evidence.** No source or calculation is given for 0.07 T. That Josephson vortices exist for in-plane fields above a small lower critical field is established physics.

**Literature.** No reference cited.

**Alternatives.** Not an interpretive claim.

**Standard practice.** State the formula and parameters or a reference (P-21).

**Strongest reading.** Josephson vortices are expected in this field range; the number is unsupported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4
- **Would settle it:** The formula and parameters, or a reference, for Bc1.
- **Summary:** The value Bc1 = 0.07 T has no measurement, formula or reference.

### A-04: No Ux data or noise comparison is shown

**Claim (verbatim).** "it has been empirically established that this method is more sensitive than measurements of the CV characteristics of Ux(j, B)." (Sec. 4, p. 9)

**Internal evidence.** The paper shows no Ux(j,B) curve, noise floor or signal-to-noise comparison.

**Literature.** None cited.

**Alternatives.** A larger voltage on one contact pair can come from geometry rather than sensitivity to vortex motion.

**Standard practice.** Show both channels for the same sweep.

**Strongest reading.** The authors used Uy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4, no Ux data
- **Would settle it:** Ux and Uy recorded in the same sweeps.
- **Summary:** No Ux data or noise comparison is shown.

### A-05: About 60 % holds at 4.2 K, 9 T

**Claim (verbatim).** "the contribution to Uy(j, B) from the magnetoresistance (symmetrical with respect to B) is about 60% of the total voltage" (Sec. 4, p. 9)

**Internal evidence.** R/(R+|RH|) from Figs. 4 and 5: 4.2 K, 9 T: 36.9/(36.9+23) = 0.62 (1.9e-4 A), 33/(33+25.6) = 0.56 (1.2e-4 A). 1.7 K, 9 T: 49.5/(49.5+21.7) = 0.70 (7.5e-7 A), 64.5/(64.5+16) = 0.80 (1.9e-4 A). 1.7 K, 6 T: 17.7/(17.7+1.9) = 0.90.

**Literature.** Not needed.

**Alternatives.** Not an interpretive claim.

**Standard practice.** State the field, temperature and current at which a ratio holds (P-3).

**Strongest reading.** The even part is the larger share, between about 55 % and 90 % depending on conditions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4, 5
- **Would settle it:** A statement of the conditions for the figure of 60 %.
- **Summary:** About 60 % holds at 4.2 K, 9 T; at 1.7 K the even share from Figs. 4 and 5 is 70-90 %.

### A-06: Anisotropy can amplify a small misalignment; neither is shown

**Claim (verbatim).** "which, as can be shown, is due to the strong anisotropy of the Nd2-xCexCuO4 compound, ρc/ρab ≈ 400" (Sec. 4, p. 9)

**Internal evidence.** No derivation is given. In Fig. 1 the current is along an in-plane axis and Uy is along c. For aligned principal axes the even-in-B part of the transverse resistivity vanishes by the Onsager relation ρij(B) = ρji(-B) and symmetry. An even part therefore needs misalignment of contacts or axes, inhomogeneity, or mixing of another resistivity component. Anisotropy cannot create such a term by itself, but it can amplify a small one: for a current direction tilted by θ from an in-plane axis within the plane of the bar, E_y/E_x = (ρc − ρab) sinθ cosθ / (ρab cos²θ + ρc sin²θ), which for ρc/ρab = 400 is about 6 at θ = 1° (normal-state tensor). The same mixing lets Uy pick up the longitudinal response.

**Literature.** The abstract of ref. [20] [C-017] reports c-axis resistivity of films on (110) SrTiO3; it was not used for the value 400. The paper gives no source for the even-in-B mechanism.

**Alternatives.** Contact offset picking up in-plane resistance; c-axis tilt relative to the bar; non-uniform current flow. None is tested.

**Standard practice.** Measure Ux and the zero-field offset, swap current and voltage contacts (P-7, P-9).

**Strongest reading.** With a small, unreported misalignment, the anisotropy the paper quotes could make the even part large. The paper does not say this or measure the tilt.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4 p. 9, Fig. 1
- **Would settle it:** Ux(B) measured with Uy(B), and reciprocal (contact-swapped) measurements.
- **Summary:** Anisotropy can amplify a misalignment into a large even-in-B voltage, but the paper shows no derivation or tilt, and aligned axes would give none.

### A-07: Ref. [9] is a review of phase-slip states in narrow superconducting ch

**Claim (verbatim).** "The theory of intrinsic pinning for Josephson vortices in a layered superconductor was developed in [9.10.11] in a weakly layered (nearly continuous) limit [4]." (Sec. 2, p. 4)

**Internal evidence.** Citation only.

**Literature.** The abstract of ref. [9] [C-006] is about current-carrying narrow channels and phase-slip centres. Ref. [10] [C-010] treats quantum creep in layered superconductors with B parallel to the layers, which is relevant.

**Alternatives.** Not applicable.

**Standard practice.** Cite the work that develops the theory.

**Strongest reading.** Theory of creep of vortices parallel to layers exists (ref. [10]).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-010
- **Would settle it:** Replace ref. [9] with the intended paper.
- **Summary:** Ref. [9] is a review of phase-slip states in narrow superconducting channels, not of intrinsic pinning.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-06
- Registry changes made in this phase: none
