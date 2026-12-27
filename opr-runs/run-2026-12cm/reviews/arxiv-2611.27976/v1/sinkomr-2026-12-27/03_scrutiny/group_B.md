# Phase 3: Group B, Theory of the edge and response

### B-01: Single-mode dipolar spectrum

**Check.** Eq. (9) reduces to Eq. (1) with the stated variables (checked). The static response χ ∝ 1/[k̃² + η_dd(2 + 1/ε_dd + G)] peaks at finite k. At η_dd = 4.2 the single-mode ε(k) has no roton minimum for ε_dd ≤ 1.8, so "softening" here means a finite-k peak in χ; the paper states μ ≈ 4ℏω_z, so the single-mode form is qualitative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1); p. 10
- **Summary:** The softening and the two control parameters follow from Eq. (1).

### B-02: Quadratic edge law

**Claim (verbatim).** "The initial growth n(x) = n0(mµ/ℏ2)x2 is fixed by the requirement that the momentum flux into the fluid at its boundary ℏ2(∂√n/∂x)2/(2m) equals the bulk thermodynamic pressure n0µ/2" (p. 2; Eq. (6))

**Internal evidence.** Eq. (5) is algebraically correct. P = n0μ/2 holds when μ ∝ n (contact-like, single axial mode). The experiment has μ ≈ 2.5–4 ℏω_z after removing zero-point energy (each value divided by its own trap frequency), towards the axially Thomas–Fermi regime where μ ∝ n^(2/3) and P = (2/5) n0μ, 20% lower. The Lee–Huang–Yang term in Eq. (11) also changes P. A z-integrated momentum flux does not make n(x) itself obey Eq. (6) when the axial profile depends on x.

**Literature.** Not needed.

**Alternatives.** None apply to a derivation.

**Standard practice.** State the regime of validity.

**Strongest reading.** Exact for a quasi-2D mean-field gas with a hard wall.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; p. 10
- **Would settle it:** Compare Eq. (6) with the small-x limit of the 3D GP solution.
- **Summary:** The coefficient holds in the single-mode limit, not at the stated chemical potential.

### B-03: Far-field 1/x tail

**Claim (verbatim).** "This results in algebraic decay n(x)/n0 = 1+3ϵddℓz/[(1+2ϵdd)√2πx] of the density toward its bulk value" (p. 2; Eqs. (7)-(8))

**Internal evidence.** The result follows from the side-by-side dipole tail and the single-mode compressibility. As printed, Eq. (7) integrates s from −∞ to x, through s = y = 0, and diverges; limits from x to ∞ give the printed result (typo). The compressibility is the single-mode one, while the gas is closer to axially Thomas–Fermi.

**Literature.** [48] treats the quasi-2D and Thomas–Fermi forms [C-006].

**Alternatives.** None.

**Standard practice.** State the regime.

**Strongest reading.** A 1/x tail with a coefficient exact in the single-mode limit. The paper says the tail cannot be resolved in the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-006
- **Would settle it:** Compare the tail with the 3D GP solution in a large trap.
- **Summary:** The 1/x form holds; the coefficient assumes the single-mode limit and Eq. (7) has a typo.

### B-04: Regge's boundary oscillations

**Check.** No open copy of [9] was found (OpenAlex and arXiv title search) [C-009]. The introduction of Wilson et al. [16] says that boundaries in superfluid helium have been suggested to give oscillations at the roton wavelength [C-004], consistent but not a check of [9].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-004
- **Would settle it:** Read Regge 1972.
- **Summary:** The cited paper could not be opened.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
