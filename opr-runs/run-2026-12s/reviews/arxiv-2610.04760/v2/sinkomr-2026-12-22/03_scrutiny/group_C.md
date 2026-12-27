# Phase 3: Group C, Graphene-layer simulation

### C-01: Weighted sum reproduces GL

**Claim (verbatim).** "A linear combination of the two geometric components (0.44 qoop + 0.56 qip ), following the formalism of Hébert et al. 41 (see Supporting Information, Methods), reproduces the experimental spectrum." (Results, p. 6)

**Internal evidence.** Eqs. 2-7 recomputed: with α 30 mrad, β 66 mrad, θE 2.55 mrad, a = 2.81 and c = 0.80, giving 0.44 and 0.56. The simulation has π* and σ* peaks about 6.4 eV apart, but sits about 1 eV above experiment and shows features near 289.5 and 292.5 eV that are absent from Fig. 2a.

**Literature.** Orientation weighting follows [C-013] (not opened beyond its record).

**Alternatives.** Agreement in two peak positions would also follow from most graphene models.

**Standard practice.** No overlay or residual is shown.

**Strongest reading.** The calculation reproduces the two principal peaks of graphene.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b; SI Eqs. 1-7
- **Would settle it:** Overlay of simulation and data with the applied shift stated.
- **Summary:** Main peaks are reproduced; several details are not.

### C-02: Out-of-plane channel content

**Claim (verbatim).** "the qoop channel, dominated by transitions into the π∗ manifold with additional σ∗ contributions" (Results, p. 6)

**Internal evidence.** For a flat layer and dipole transitions from 1s, momentum transfer along the normal reaches only pz (odd under reflection) final states [C-001]; σ* states, built of s, px and py, cannot contribute. Fig. 2b shows qoop with a sharp peak at 295 eV, at the same energy as the qip σ* peak and about 0.7 of the qoop π* peak; removing the 0.44/0.56 weights, it is still about 0.7 of the qip σ* peak. Fig. 2c has pz at 295 eV at about 0.2 of its π* value. The √3 model (Fig. S6b) shows the same peak.

**Literature.** The selection rule is standard [C-001].

**Alternatives.** The strongest reply is that pz-symmetry states exist at those energies (Fig. 2c) and matrix elements vary with energy; this can raise qoop, but the paper does not show that it raises a 0.2 pz feature to this size. Otherwise the channel may not be a pure normal projection (axis convention or mixing), which would count in-plane strength twice. The paper does not let a reader decide.

**Standard practice.** The channel definition and FDMNES polarisation axes should be stated and checked on free-standing graphene (P-19).

**Strongest reading.** qoop contains π* transitions and some pz-state intensity at higher energy; it contains no σ* states in a flat sheet.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c; C-001
- **Would settle it:** qoop for isolated flat graphene, with the pz projected DOS on the same scale and matrix elements.
- **Summary:** A sharp σ*-energy peak in qoop is not accounted for by the pz states of a flat sheet.

### C-03: Assignment of GL features

**Check.** Fig. 2c shows only pz at the π* energy and s, px, py dominating at the σ* energy, as expected for a flat sp2 sheet [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; C-001
- **Summary:** Standard assignment, shown in the projected DOS.

### C-04: GL in-plane degeneracy

**Check.** Required by the threefold symmetry of graphene; Fig. 2c shows the two nearly coincident.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Expected by symmetry and shown.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
