# Group E: Phenomenological analysis

Re-read for this group: pp. 5, 12–15 and Fig. 5 (rendered page 14). The Methods (model, parameters) and Extended Data Figs. 4–5 were not supplied. Refs. 27, 36 and 40 were opened in this run.

### E-01: Presence of two-fold anisotropy necessarily requires a nematic SC state

**Claim (verbatim).** "Although the absence of a two-fold anisotropy does not necessarily imply that the superconductivity is non-nematic, … its presence necessarily requires a nematic superconducting state." (p. 5)

**Internal evidence.** The argument given later (p. 12) holds "with uniform pair-breaking parameter and a generic isotropic Fermi surface": then "a two-fold anisotropy cannot be generated unless the gap function itself is anisotropic". The implication therefore holds only if the normal state is rotationally symmetric. The paper itself says "some strain is likely present" (p. 12).

**Literature.** Ref. 47 shows that heterostrain makes the band structure and Fermi surface of twisted graphene strongly anisotropic [C-004]. Ref. 41 reports a principal axis of the normal metallic phase in MATTG [C-003]. Ref. 40 reports a nematic normal-state region in MATBG [C-002].

**Alternatives.** An anisotropic normal state (strain, normal-state nematicity) with a non-nematic or single-component gap gives two-fold anisotropy. In a strained crystal every SC state has two-fold symmetry, so the word "nematic" holds trivially and says nothing about spontaneity.

**Standard practice.** State the implication with its premise (isotropic normal state) and test the premise (P-39).

**Strongest reading.** For an isotropic normal state, a two-fold anisotropy requires an anisotropic (nematic) gap.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5, p. 12; C-004; C-003
- **Would settle it:** The model with a strained (two-fold) normal-state Fermi surface and a non-nematic gap, showing whether it gives an anisotropy of the observed size.

### E-02: No orbital (vortex) coupling for in-plane field; Zeeman only

**Check.** For a few-atom-thick superconductor, in-plane vortices do not fit, so the Doppler-shift (Volovik) mechanism of ref. 38 is absent. The remaining couplings are Zeeman-like (spin, or valley "orbital Zeeman" from interlayer flux), which the paper then discusses (E-03). Ref. 40 treats the in-plane coupling in MATBG the same way [C-002].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-03: Mirror symmetry suppresses orbital-Zeeman pair breaking in MATTG

**Claim (verbatim).** "However, in MATTG, mirror symmetry suppresses the pair-breaking effect contributed by orbital-Zeeman coupling." (p. 13)

**Internal evidence.** The statement is correct for MATTG at zero displacement field. The device (Fig. 1a,b) has only a bottom graphite gate, with the graphite tunnel probe above at a bias of a few mV, so at finite density the displacement field cannot be zero. Reviewer's estimate: at VBG = −3.8 V, ν ≈ −3.3 (read from Fig. 1d). With θ ≈ 1.55° (twist angle not stated), ns ≈ 5.6 × 10¹² cm⁻² and n ≈ 4.6 × 10¹² cm⁻². With D = en/2 for one-sided gating, D/ε0 ≈ 0.4 V nm⁻¹. The environment is also structurally asymmetric: hBN and gate below; a few-nm hBN spacer, trilayer hBN and graphite probe above. Neither D nor the degree of mirror breaking is discussed. The paper later grants that "if the mirror symmetry-breaking is sufficiently strong in the device", non-triplet states could respond (p. 15).

**Literature.** Ref. 27 [C-005]: "Finite D lifts the mirror symmetry and hybridizes the flat and Dirac bands", with D/ε0 = 0.2 V nm⁻¹ as its example. Ref. 36, by the same group on a similar tunneling geometry, wrote that "the mirror symmetry of the t-MATTG layer is likely broken by the highly asymmetric environment" and that "the in-plane orbital effects may not be negligible" [C-001].

**Alternatives.** Orbital-Zeeman pair breaking enabled by D and the asymmetric stack, which would let singlet or non-triplet states respond anisotropically to an in-plane field.

**Standard practice.** State D at each gate voltage; a dual-gated device to set D = 0, or measurements versus D (P-33).

**Strongest reading.** Mirror symmetry suppresses orbital-Zeeman pair breaking when it holds. That it holds in this single-gated device is not shown, and the paper's own earlier work says it likely does not hold in a similar geometry.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a,b, Fig. 1d; C-005; C-001
- **Would settle it:** The displacement field in the measured device, and the anisotropy measured at different D (requires a dual-gated tunneling device).

### E-04: Spin-Zeeman sensitivity to field direction requires a triplet component

**Check.** Without spin-orbit coupling, Zeeman coupling of a pure singlet is isotropic in field direction, so a direction-dependent response through spin-Zeeman alone needs a triplet (d-vector) component, entering through |d∥·B∥|². This is the standard result for spin-Zeeman coupling (Sigrist & Ueda, ref. 1; record only, C-009, unverified). The claim is conditional on the spin-Zeeman-only premise of E-03; the derivation is in the missing Methods.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: A small but non-zero SOC is required to lock the d-vector

**Claim (verbatim).** "Therefore, the observed anisotropy requires a small but non-zero SOC to lock the d-vector to the lattice" (p. 13)

**Internal evidence.** The logic holds: without SOC the d-vector turns perpendicular to B∥, and the response is isotropic. Whether a "small" SOC can lock it against a 0.7 T field is not estimated. The spin-Zeeman energy is gμB·B ≈ 2 × 0.0579 meV/T × 0.7 T ≈ 0.08 meV, comparable to the 0.15 meV gap in Fig. 5. The locking condition compares SOC-induced anisotropy energy with Zeeman energy, and the paper gives no SOC value or source.

**Literature.** None cited for the SOC scale.

**Alternatives.** If SOC is too weak, the triplet scenario predicts no anisotropy, and another coupling (E-03) would be needed.

**Standard practice.** An estimate of the required SOC and comparison with known values for graphene/hBN (P-39).

**Strongest reading.** Within the spin-Zeeman triplet scenario, finite SOC is necessary; that it is sufficient at 0.7 T is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13, Fig. 5 caption
- **Would settle it:** The SOC strength used in the Fig. 5 model and a bound showing it locks the d-vector at 0.7 T.

### E-06: Constraints leave nematic triplet with in-plane d-vector (E2u)

**Claim (verbatim).** "These symmetry-based constraints rule out singlet states, non-nematic triplet states, and nematic triplet states with out-of-plane d-vectors, leaving nematic triplet states with in-plane d∥ as the main candidate consistent with our observation." (p. 13)

**Internal evidence.** The elimination follows from the premises: isotropic normal state (E-01), mirror symmetry (E-03), spin-Zeeman only (E-02, E-04) and finite SOC (E-05). Two premises are not shown to hold in the device (E-01, E-03). The paper's own caveats (p. 15) note mixed singlet–triplet states, other flat-band pairings (ref. 56) and the mirror-breaking route.

**Literature.** Classification in D6h is standard (ref. 1, C-009, unverified).

**Alternatives.** Singlet or non-triplet pairing with orbital-Zeeman coupling (E-03). Any pairing in a strained normal state (E-01).

**Standard practice.** Show the premises hold, or evaluate the alternatives with the same model (P-39).

**Strongest reading.** If the normal state is isotropic, mirror symmetry holds and only spin-Zeeman couples, the observation selects a nematic triplet with in-plane d-vector.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01, E-03
- **Basis:** paper: p. 13, p. 15; C-001; C-005
- **Would settle it:** Anisotropy versus displacement field in a dual-gated device, plus the strained-normal-state model of E-01.

### E-07: Anisotropy negligible for fully gapped, sizable for nodal/quasi-nodal

**Claim (verbatim).** "Our calculation of the zero-bias tunneling conductance shows that the two-fold anisotropy is negligible for a fully gapped state with a nearly isotropic gap, but sizable for a nodal state or a quasi-nodal state…" (p. 13)

**Internal evidence.** Shown in Extended Data Fig. 4 with details in Methods, neither supplied. Fig. 5 shows only the nodal case.

**Literature.** None cited.

**Alternatives.** Not assessable.

**Standard practice.** The comparison shown with parameters (P-40).

**Strongest reading.** Not assessable.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p. 13; Extended Data Fig. 4 not supplied
- **Would settle it:** Extended Data Fig. 4 and the Methods model with its parameters.

### E-08: Model polar plot shows the characteristic two-fold anisotropy as in Fig. 2b

**Check.** Fig. 5B shows a smooth, elliptical two-fold pattern. Fig. 2b shows a two-fold pattern whose maxima are single-angle spikes (B-01). The symmetry agrees. The shape does not, and the model's axis orientation and parameters are not given in the main text.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5B, Fig. 2b
- **Would settle it:** Model parameters, and a fit of the model to Fig. 2b/2d.

### E-09: Gradual low-field increase of η qualitatively consistent with Fig. 2e

**Check.** Model η (Fig. 5C) rises convexly to ≈ 13% at 0.7 T. Measured η (Fig. 2e) rises from ≈ 1.3% at 0.1 T to ≈ 13% at 0.7 T, also convexly at first. Qualitative agreement holds; the model is said to apply only at low field.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-06, E-07
- Registry changes made in this phase: none
