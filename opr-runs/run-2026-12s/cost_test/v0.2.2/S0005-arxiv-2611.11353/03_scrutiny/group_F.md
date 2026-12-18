# Group F: Continuous limit and topology

### F-01: Superspace symmetry does not give a common smooth field

**Check.** S9A shows that a common field on all four Mn sites requires h1 = h2 = h3 = h4 (Eq. S17), which gives three independent complex constraints with the solution (p0, p1, p2, p3) = p0(1, 1, e^{−iπ/3}, e^{iπ/3}), the same as Eq. 4. I checked the consequence numerically: Eq. 6 equals the sum of four ideal helices with the sign pattern of Eqs. S21–S23 (agreement 4 × 10⁻¹⁵), and the field is divergence-free (max |∇·m| = 2 × 10⁻¹⁰ on 2000 random points). I did not re-derive the passage from Eq. 3 to Eq. 5 symbolically. The statement is a restriction of the model's parameter space, correctly described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The common-field condition reproduces Eq. 4 and the field of Eq. 6 is consistent numerically.

### F-02: Zeros and charges

**Check.** I evaluated Eq. 6 at ξ = (π/2)(1 + 2n_x, 1 + 2n_y, 1 + 2n_z) for the eight combinations: |m| = 0 at all of them, and the sign of the Jacobian determinant is +1 for n_x + n_y + n_z even and −1 for odd, i.e. Q = (−1)^(n_x+n_y+n_z), four positive and four negative, as stated. The zero lines along x̃ at ỹ = n_yπ, z̃ = n_zπ also vanish identically at α0 = 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The eight zeros and their charges reproduce numerically.

### F-03: The common phase cannot be translated away

**Check.** The argument is that Σν kν = 0, so a translation leaves the phase sum unchanged while a common phase α0 adds 4α0. Numerically, at α0 = 0 the maximum of |m| along the line (x̃, π, π) is 0 (a zero line), at α0 = 0.02 rad it is 0.08, and at α0 = 0.3 rad it is 1.18, so the zero line is lifted by the common phase, as the paper says. At α0 = 0.02 rad the eight points ξ = π(n_x, n_y, n_z) remain exact zeros. The satellite intensities do not depend on α0 (Eq. S11–S13 and the ideal-helix structure factors contain only moduli).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The zero line is lifted by a common phase, and the eight point zeros stay, as stated.

### F-04: Topologies are illustrations

**Check.** The statement is the paper's own limit, repeated in Sec. I and Sec. VII; the paper does not claim a connection to the topological Hall effect. It follows from E-03 that the diffraction data cannot select among configurations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A stated limitation consistent with E-03.

## Group F summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
