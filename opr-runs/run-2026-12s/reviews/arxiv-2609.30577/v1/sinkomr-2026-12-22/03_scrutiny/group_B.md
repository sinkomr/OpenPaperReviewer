# Phase 3: Group B, Finite-frequency invariant and angular asymmetry

### B-01: Asymmetry opens a gap

**Check.** Fig. 2G and S8A show a gap growing with δθ (the text cites S2 and S3, which vary θ instead). Recomputed bands from Eqs. 2-6 (Topic 1) give 92-125 and 162-183 rad/s against about 88-127 and 161-184 read from Fig. 2G.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2G, Fig. S8A
- **Summary:** Fig. S8A shows the gap growing with δθ; recomputation gives the same bands.

### B-02: σz term is momentum independent

**Check.** With hinge stiffness zero, Eq. 16 has constant diagonal entries, so dz is constant. This holds for this case only; see D-04 for the hinge-stiffness case.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 16-17
- **Summary:** The diagonal entries of Eq. 16 carry no q dependence.

### B-03: Projected winding as robust diagnostic

**Claim (verbatim).** "The invariant 𝑤 therefore remains a robust topological diagnostic despite the loss of exact chiral symmetry" (§2.1, p. 7)

**Internal evidence.** For constant dz the off-diagonal part of Eq. 17 has an integer winding and Eq. 20 gives it correctly. Discarding dz changes no eigenvector phase of the off-diagonal term but does change the eigenvectors: with dz nonzero the model is a Rice-Mele chain.

**Literature.** Wang and Hao define a projected winding for chiral-broken chains [C-001] and report end states that split in energy. Hattori and Yamaguchi state that the Zak phase of this kind of chain 'is not quantized unless m = 0' and find a different quantized invariant [C-006]. Mochizuki et al. [29] treats systems with chiral symmetry [C-002] and does not support a construction without it.

**Alternatives.** Interface states may be present because of the specific termination and on-site values, not because an integer protects their frequency. The paper shows no disorder or perturbation test.

**Standard practice.** Protection claims normally come with a stated protecting symmetry or a perturbation study (P-17).

**Strongest reading.** w correctly labels which off-diagonal coupling dominates, and the ideal finite chains show an interface state when it changes. The interface state is not pinned to mid-gap and its robustness to disorder has not been shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 3, 17-20; C-001; C-002; C-006
- **Would settle it:** Diagonalize finite chains with random perturbations of angles and stiffness and report whether the interface state persists, and state what symmetry or bulk quantity guarantees it.
- **Summary:** The projected winding is well defined, but it is not symmetry quantized protection, and one cited source is about chiral systems.

### B-04: Topological when θ and δθ share a sign

**Claim (verbatim).** "the finite-frequency channel enters a topological phase whenever 𝜃 and 𝛿𝜃 share the same sign and a trivial phase when their signs are opposite" (§2.2, p. 7)

**Internal evidence.** Fig. 3A shades w = 1 for δθ < 0 over 0 < θ < π/7 and for δθ > 0 over −π/7 < θ < 0, the reverse of the stated rule. §2.3 itself reports the reversal at ±π/7. Recomputation gives the boundaries at ±0.143π.

**Literature.** Not a literature question.

**Alternatives.** The statement may have been meant for θ = ±π/3 only; the sentence says 'whenever'.

**Severity.** Minor: §2.3 (p. 10) and Fig. 3A state the reversal at ±π/7 and warn against over-generalizing it, so the §2.2 sentence needs only that cross-reference.

**Standard practice.** Text and phase map should agree (P-13).

**Strongest reading.** For |θ| > π/7, including the experiment, w = 1 when θ and δθ share a sign.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3A; §2.3
- **Would settle it:** Restrict the sentence to |θ| > π/7 for the stated geometry.
- **Summary:** The paper's own phase map reverses the rule for |θ| < π/7.

### B-05: A δθ wall gives an interface state

**Check.** Reversing δθ exchanges the two couplings, so w changes by one away from the boundaries. Fig. 2H,I and S2-S3 show the interface state; a 39-node recomputation gives it at 138.6-138.9 rad/s, and for one wall termination a second interface state at 158 rad/s (Topic 1). This is a statement about the ideal model; robustness is judged in B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2H,I; Figs. S2, S3
- **Summary:** Supercell spectra show the state, and recomputation reproduces it near 139 rad/s.

### B-06: Ratio crossing sets the transition

**Check.** Residue evaluation of Eq. 19 gives Eq. 20; the ratio |A/B| = 1 is the standard SSH condition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 20
- **Summary:** The off-diagonal winding changes where the two couplings are equal in magnitude.

### B-07: π/7 boundaries are geometry specific

**Check.** The boundary sits at 0.166π for r_h/r = 2, 0.143π for 1.75 and 0.130π for 1.6, so it depends on geometry as stated. The ratios used are not printed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §2.3; Fig. S4
- **Summary:** Recomputation moves the boundary with r_h/r.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-05
- Registry changes made in this phase: none
