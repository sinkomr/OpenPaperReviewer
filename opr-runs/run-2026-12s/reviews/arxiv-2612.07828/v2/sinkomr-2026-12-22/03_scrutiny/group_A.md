# Phase 3: Group A, symmetry framework

### A-01: Symmetry breaking lifts the orthogonality constraint

**Claim (verbatim).** "We show that this constraint is lifted when the heat-charge conversion plane breaks the symmetries that constrain the relevant off-diagonal elements of the ANE tensor to zero." (Abstract)

**Internal evidence.** S_z = Q_xz μ0 M_x + Q_yz μ0 M_y follows from the tensor ansatz. The End Matter proofs (mirror, normal-axis rotation, in-plane axes) were rechecked step by step and hold: for n = 2, 3 the determinant of I − r is 2(1 − cos φ) ≠ 0, so q = 0; for in-plane C3, C4 or 4̄ the block B is proportional to the identity and v = 0.

**Literature.** Symmetry conditions for in-plane transverse effects are established for the Hall case [C-005].

**Alternatives.** Not applicable to a symmetry statement.

**Standard practice.** Neumann's principle applied correctly (P-28). The introduction raises whether Onsager relations allow the geometry and does not return to it; a thermopower tensor has no Onsager symmetry constraint of its own, so nothing here depends on it.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: End Matter, p. 8; C-005
- **Summary:** The symmetry derivation is correct and matches established results for the in-plane Hall analogue.

### A-02: Two geometric conditions

**Check.** For noncubic crystals the two conditions were checked against the point-group cases (uniaxial, orthorhombic, monoclinic): a generic plane meeting them has nonzero Q_xz or Q_yz. The paper's restriction to noncubic crystals matters, since a cubic (123) plane meets both conditions and still has Q proportional to the identity; the paper states this on p. 5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The conditions hold for noncubic ferromagnets, the scope the sentence states.

### A-03: Geometry rather than point group

**Claim (verbatim).** "these conditions are set by sample geometry—the film epitaxial orientation or the bulk-crystal cutting plane—rather than by the intrinsic point group of the lattice" (p. 2)

**Internal evidence.** The conditions are statements about which point-group operations survive relative to the plane, so both matter. The paper says so itself in the conclusion ("depend jointly on the crystal point group and the orientation") and on p. 5 (cubic symmetry forbids dipolar IPANE for every orientation).

**Literature.** Consistent with [C-005].

**Alternatives.** Not applicable.

**Standard practice.** P-28.

**Strongest reading.** For a given noncubic crystal, the choice of plane decides whether dipolar IPANE is allowed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 conclusion; p. 5
- **Would settle it:** Wording "set jointly by point group and plane orientation".
- **Summary:** The point group matters too; cubic crystals are excluded for every plane, as the paper states elsewhere.

### A-04: Mechanisms behind the dipolar anisotropy

**Claim (verbatim).** "Qij is a real, symmetric second-rank tensor encoding the dipolar anisotropy of the crystal, which may arise from either intrinsic or extrinsic microscopic mechanisms" (p. 1)

**Internal evidence.** A definition plus a cited statement. Symmetry of Q is a restriction: p. 5 allows an antisymmetric part in some point groups.

**Literature.** [29] and [30] report skew-scattering analyses of the ordinary ANE, and their abstracts report no anisotropy tensor [C-007, C-008]. [32] treats a spin-orbit tensor for magnetization in altermagnets [C-010]. [31] was not read [C-009].

**Alternatives.** Not applicable.

**Standard practice.** A citation for anisotropy should report anisotropy (P-14).

**Strongest reading.** Intrinsic and extrinsic mechanisms contribute to the ANE.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-008; C-010
- **Would settle it:** A citation reporting orientation-dependent ANE from each mechanism.
- **Summary:** The sources read address ANE mechanisms or magnetization tensors, not ANE anisotropy.

### A-05: Toroidal channel

**Check.** An axial vector d is forced along the normal by C_nz or m_z, so its in-plane part vanishes; this agrees with the toroidal-dipole discussion in [48] [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5; C-004
- **Summary:** Standard axial-vector argument, consistent with the cited theory.

### A-06: Octupole in cubic crystals

**Check.** Cubic symmetry makes a rank-two tensor isotropic but allows a rank-four invariant; consistent with [48] [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5; C-004
- **Summary:** Standard tensor result.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
