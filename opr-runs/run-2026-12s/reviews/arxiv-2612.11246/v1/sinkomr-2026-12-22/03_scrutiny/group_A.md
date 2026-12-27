# Scrutiny, group A: Sample and electronic structure

### A-01: cubic structure

**Check.** Fig. 1a: a = 4.606(1) Å, R_B 4.11 %, flat difference curve.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Summary:** Rietveld fit with stated lattice constant and R factors.

### A-02: DFT metallic bands

**Check.** Fig. 2a shows several crossings and a finite DOS at E_F.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Calculated bands cross E_F.

### A-03: Dirac crossing in AFM phase

**Claim (verbatim).** "Notably, the Dirac crossing persists even in the AFM phase, indicating the robustness of the symmetry protected band topology against magnetic ordering." (§III.B, p.3)

**Internal evidence.** Fig. 2b is an unfolded spectral-weight plot from −5 to +2 eV with no enlargement, so the crossing and any gap at it cannot be read. The NM text credits C4z with protecting a crossing on Γ–X; C4z leaves the kz axis, not kx, invariant (in the cubic NM phase the axes are equivalent, so this is labelling there, but not once C-type order breaks cubic symmetry). The moment direction and magnetic space group are not given, and no U is stated for the 4f states (unoccupied 4f appear only 0.3–1 eV above E_F).

**Literature.** An earlier calculation reports a C4z-protected magnetic Dirac phase in antiferromagnetic GdIn3 [C-004], so the statement is plausible for one magnetic structure.

**Alternatives.** An apparent crossing in an unfolded plot can hide a small gap.

**Standard practice.** Enlarged bands, little-group analysis, stated moment axis and U (P-20).

**Strongest reading.** An earlier calculation supports a protected crossing for an assumed magnetic structure; this paper's figure does not show it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-004
- **Would settle it:** Enlarged bands along the invariant axis with irreducible representations, for a stated magnetic space group.
- **Summary:** Unresolvable in Fig. 2b; moment axis, magnetic group and U are not stated.

### A-04: RKKY stabilises order

**Check.** No exchange constants or competing-structure energies are computed; the statement rests on the established RKKY picture.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Standard mechanism for metallic Gd intermetallics, worded as possibility.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
