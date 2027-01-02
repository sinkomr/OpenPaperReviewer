# Phase 3: Group A, Model and clean-limit theory

### A-01: Q and the real part of the eigenvalue

**Check.** Methods (p.23) derives Q = ω0 cΣ/|Re λ0| from a single-pole Lorentzian and states agreement with the full |Zab|^2 to 2%. The relation needs one dominant eigenvalue and a slope that is purely imaginary, both stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Methods p.23, Eq. (21)
- **Summary:** Follows from first-order expansion of the dominant pole; Methods checks it against the full response to 2%.

### A-02: Three exceptional points

**Check.** Recomputed from c1 = 1.005 nF, c2 = 2.212 nF, cg = 333 nF, L = 1.915 µH, R = 270 Ω: f0 = 198347 Hz, |Y(1/R)|/ω = 4.727 nF, and the minima of |Y(1/R + iµ)|/ω give 4.482 nF at µ = ±2.93 mS. All agree. The Jordan-block argument for coalescence (Eq. (S88)) is consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (10)-(12), S11.4
- **Summary:** Recomputed couplings 4.727 and 4.482 nF from the paper's parameters.

### A-03: Dimer broadening coefficient

**Check.** Eq. (7) gives Re λ± = δ/2 on the lossless branch at ζ = 0. A direct diagonalisation of the 2-node Laplacian at κ = 3.072 nF, 198579 Hz, gives a gain-node weight 0.500 - 1.88i.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (7)
- **Summary:** Exact from Eq. (7); reproduced numerically.

### A-04: Lattice broadening coefficient at EPc

**Check.** The 32-node Laplacian built from Methods gives, at κ = 4.688 nF and 198514 Hz, a weight on node 17 of -0.278 + 4.19i, matching S11.5 (-0.278 + 4.19i). Table S1 gives -0.248 nearer EPc. The value is for a fluctuation on node 17 alone (see B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: S11.5, Table S1
- **Summary:** Full 32-node diagonalisation reproduces the gain-node weight -0.278 at the simulation point, consistent with -0.24 at EPc.

### A-05: Gain-insensitive point

**Check.** 1/R* = ω sqrt(c2^2 - c1^2) gives R* = 407.2 Ω (recomputed). Table S1 gives η = -0.001 from the full Laplacian there. It was not built or measured, which the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1
- **Summary:** R* = 407 Ω recomputed; the first-order limitation is stated.

### A-06: Strong EP response goes into frequency at EPc

**Check.** Eq. (S95) splits the weight into i/(2Yu''ε), divergent and imaginary, and a finite real part. This holds for a real admittance perturbation. For a reactive one the divergent term enters the linewidth; S11.5 says so, and B-04 takes it up.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (S95)
- **Summary:** Eq. (S95) shows the divergent 1/ε term is imaginary for a real (gain) perturbation at node b.

## Group A summary

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-06
- Registry changes made in this phase: none
