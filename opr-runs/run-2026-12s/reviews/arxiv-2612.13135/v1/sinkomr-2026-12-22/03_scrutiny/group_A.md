# Phase 3: Group A, Model and facet spectrum

### A-01: Bulk gap and phase

**Check.** Recomputed on a 41×41×41 grid: the two middle bands reach −0.495 and +0.495. The paper uses t'1 = 2.3 where Fu used 2.5 [C-001]; the gap stays open at 2.3, 2.4 and 2.5, so the phase carries over.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed gap of ±0.495; continuously connected to Fu parameters.

### A-02: Side-facet gap

**Check.** Recomputed for a 30-cell (100) slab: the smallest energies are ±0.105, a gap of 0.21, matching Δside ≈ 0.2 (Sec. III). Triviality follows from local time reversal (B-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed side gap 0.21 agrees.

### A-03: Alignment of the two QBTs

**Claim (verbatim).** "These potentials align the two crossings at the common Fermi energy E = 0." (Sec. II)

**Internal evidence.** The paper gives Vtop ≃ −1 and Vbottom ≃ +1 (Fig. 1 caption: Vtop = −Vbottom ≈ −1). With exactly ∓1 a recomputed Nz = 21 slab puts the bottom QBT at E = −0.015 and the centre of the top gap at E = +0.014. With ∓1.0151 both nodes sit at E = 0.

**Literature.** No outside source is needed.

**Alternatives.** The offset at exactly ∓1 is an artefact of reading "≃" as an equality.

**Standard practice.** The exact potentials would be stated (P-8). This is a note, not a failure of the claim.

**Strongest reading.** As written: potentials close to ∓1 (within 2%) align the two crossings at E = 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II, Fig. 1 caption, App. D
- **Summary:** Potentials of ∓1.015, consistent with the stated ≃ ∓1, align both nodes at E = 0.

### A-04: Facet-selective gapping

**Claim (verbatim).** "This term gaps the top-surface QBT, while the bottom-surface QBT remains gapless and the side facets retain their topologically trivial gaps." (Sec. II, Fig. 1d)

**Internal evidence.** Fig. 1d shows the gap on the top cone only. Recomputed (Nz = 21): top states at M̄ lie at −0.481 and +0.509 (direct gap 0.99, about 2m times the surface weight) and the bottom doublet stays degenerate at −0.015.

**Literature.** Consistent with the symmetry-allowed surface terms of Fu's model [C-001].

**Alternatives.** A finite-size coupling between the surfaces could gap the bottom node; the recomputed doublet is degenerate, so it does not.

**Standard practice.** Meets P-3: the untouched surface is the built-in null.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1d; C-001
- **Summary:** Reproduced by direct diagonalization.

### A-05: Surface parameters

**Check.** A fit to the recomputed slab bands near M̄ gives |α| = 0.050 and |β| = 0.497, with identical splitting along 0 and π/4, so |γ| = 2|β|. The sign of α depends on which surface node is meant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed values agree.

### A-06: Symmetry protection

**Check.** The argument (C4 excludes linear terms, T = K excludes the τy mass) matches Fu's Letter [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard symmetry argument, matches the cited source.

### A-07: Continuum charge

**Check.** The skyrmion number of d = (γqxqy, meff, β(qx²−qy²)) is (W/2) sgn meff = ±1. The paper states that this is a node charge and not a lattice invariant.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct and properly qualified.

## Group A summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
