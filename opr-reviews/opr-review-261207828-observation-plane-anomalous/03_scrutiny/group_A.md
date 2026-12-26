# Group A: Symmetry framework

Re-read for this group: p. 1-2, End Matter (p. 8), p. 5 outlook.

### A-01: Constraint lifted when the conversion plane breaks the relevant symmetries

**Claim (verbatim).** "We show that this constraint is lifted when the heat-charge conversion plane breaks the symmetries that constrain the relevant off-diagonal elements of the ANE tensor to zero." (Abstract)

**Internal evidence.** The End Matter writes S_z = mu0 q^T M_par with q = (Q_xz, Q_yz) and applies Neumann's principle with Q' = O Q O^T (both S and M are axial, so the determinant factors cancel). I re-derived each case: m_z sends q to -q; a rotation C_nz sends q to r(phi) q with det[I - r] = 2(1 - cos phi) nonzero; an in-plane C3 or C4 forces v = (Q_xy, Q_xz) = 0 and B isotropic, so Q_yz = 0; -4 acts like C4 on a second-rank polar tensor. All steps are correct. The statement is therefore a sound consequence of treating Q as a symmetric polar second-rank crystal tensor.

**Literature.** Kurumaji gives the same type of symmetry conditions for in-plane Hall responses (for example, a C2 axis along x or a vertical mirror kills rho_yx for B along x) [C-004]. Liu et al. develop the dipolar/octupolar decomposition on which the paper builds [C-005]. Dai et al. and Peng et al. report the Hall analogues [C-003], [C-006].

**Alternatives.** None for a symmetry statement. The claim says the constraint "is lifted" when symmetry permits; it does not by itself say the signal is large (the paper says so on p. 3-4).

**Standard practice.** A symmetry derivation needs to be complete and correct; it is (P-4).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: End Matter Eqs. (1)-(6); C-004

### A-02: Two geometric conditions for dipolar IPANE

**Claim (verbatim).** "dipolar IPANE in noncubic ferromagnets requires only two simple geometric conditions on the conversion plane: (i) the absence of mz, C2z, and C3z; and (ii) the absence of any in-plane C3, C4, and 4̄ axis." (p. 2; End Matter A-C)

**Internal evidence.** The End Matter proves each listed operation forces q = 0 (checked under A-01). The list is complete for proper and improper point operations of a symmetric second-rank tensor: inversion acts trivially; a vertical mirror or an in-plane C2 kills only one component of q (End Matter D, A-03); C4z, C6z, -3, -6 contain C2z or C3z; an in-plane C6 contains C3. "Requires" is read as necessary conditions; the paper does not claim they guarantee a measurable amplitude (p. 3-4). The word "noncubic" is consistent with A-04.

**Literature.** Consistent with the equivalent Hall conditions [C-004] and with the dipole analysis of [C-005].

**Alternatives.** Not applicable.

**Standard practice.** P-4 complies.

**Strongest reading.** As written, as necessary conditions for a nonzero symmetric dipolar Q_xz or Q_yz.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: End Matter A-C, Eqs. (2)-(6); C-004; C-005

### A-03: In-plane C2 axis

**Check.** For C2 along x, R_x(pi) = diag(1, -1, -1) gives Q_xy = Q_xz = 0 and leaves Q_yz free, so S_z = mu0 Q_yz M_y, which vanishes for M along x. The derivation is correct and matches Kurumaji's condition 1 for rho_yx(B_x) [C-004].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Cubic symmetry forbids dipolar IPANE

**Check.** A symmetric polar second-rank tensor is isotropic in every cubic point group, so Q_xz = Q_yz = 0 in any rotated frame. Liu et al. state the same for the symmetric dipole and show the octupole survives [C-005].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: Toroidal channel symmetry

**Check.** An axial vector d is pinned along any rotation axis and along the normal of any mirror; so C_nz or m_z each force d_x = d_y = 0, and an in-plane axis leaves an in-plane d allowed. Liu et al. state exactly this, including the "at most one rotation axis or one mirror plane" rule [C-005].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: AHE vs ANE energy windows

**Check.** The paper cites [25]-[28] (not opened). Weischenberg et al., opened in this run, compute alpha from the generalized Mott formula with the derivative of the Fermi function, which restricts the integrand to about +/-0.5 eV around the Fermi level, while sigma_xy is a Fermi-sea quantity [C-001]. The statement is standard and correctly used.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-07: Whether IPANE is observable given IPAHE is "open and nontrivial"

**Claim (verbatim).** "A material may therefore exhibit a sizable IPAHE while showing a vanishingly small IPANE, so whether IPANE is robustly observable in real ferromagnets remains an open and nontrivial question." (p. 1)

**Internal evidence.** The paper measures the transverse thermopower S_xy = -V_y/Delta T_x, not the Nernst conductivity alpha_xy. No figure addresses this framing.

**Literature.** For the measured thermopower, Weischenberg et al. give 4 pi M Q = rho_xx (alpha_xy - S sigma_xy) [C-001]. The term -rho_xx S sigma_xy is nonzero whenever the Hall conductivity and the Seebeck coefficient are nonzero, so a sizable IPAHE in a material with a finite Seebeck coefficient already implies a finite in-plane transverse thermopower even if the in-plane alpha_xy vanished. The first sentence holds for alpha_xy; the second overstates how open the question is for the measured quantity.

**Alternatives.** Not applicable.

**Standard practice.** Separating alpha_xy from the S sigma_xy term needs rho_xx, sigma_xy and S_xx measured on the same sample; the paper reports none of them for either platform (P-27).

**Strongest reading.** A small in-plane Nernst conductivity can coexist with a sizable IPAHE; a finite in-plane transverse thermopower is nonetheless generically expected where IPAHE and a Seebeck coefficient coexist.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1, Fig. 2a (S_xy definition); C-001
- **Would settle it:** measure rho_xx, the in-plane anomalous Hall conductivity and S_xx on the same LCMO and Co samples and report alpha_xy separately from S_xy.

### A-08: Conditions set by sample geometry rather than point group

**Claim (verbatim).** "Crucially, these conditions are set by sample geometry—the film epitaxial orientation or the bulk-crystal cutting plane—rather than by the intrinsic point group of the lattice[20, 33]." (p. 2)

**Internal evidence.** The paper's own later text says "The relevant symmetry constraints depend jointly on the crystal point group and the orientation of the conversion plane" (p. 3) and that cubic symmetry forbids dipolar IPANE "for any conversion-plane orientation" (p. 5; A-04). The point group therefore decides whether any orientation works; the geometry decides which orientations do. "Rather than" contradicts the paper's own A-04 and p. 3 wording, while the narrower statement (within a noncubic point group, the cut decides) holds.

**Literature.** Kurumaji frames the conditions as crystal symmetries relative to the measurement plane [C-004], consistent with the "jointly" reading.

**Alternatives.** Not applicable.

**Standard practice.** P-12: abstract and introduction wording should match the derivation.

**Strongest reading.** For a noncubic ferromagnet, the choice of conversion plane decides whether dipolar IPANE is symmetry-allowed; the point group decides whether such a plane exists.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, p. 3, p. 5
- **Would settle it:** reword to "set jointly by the point group and the orientation of the conversion plane", as on p. 3.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02 (D-03, E-02), A-03 (B-09, D-11), A-04 (E-05), A-08 (E-02)
- Registry changes made in this phase: none
