# Group C: Hydrodynamic theory and method

### C-01: Hydrodynamic thermal-velocity function and conditional mean

**Claim (verbatim).** "With access to this mean velocity, we can apply the machinery of the previous section to obtain …" (Sec. III, Eqs. 23-28)

**Internal evidence.** The integral of Eqs. 27-28 was evaluated numerically and compared with the closed form obtained from stationary position correlations, kBT[B(t+t*) - P(t)B(t*)] - M B(t)C_vv(t*), P being the position propagator: they agree. Eq. 26 is the half-normal mean.

**Literature.** Clercx-Schram theory is the description used for a trapped sphere with fluid inertia; Huang et al. report fitting it to data [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Eq. 27 assumes v(0) = 0 exactly and ignores the correlation of x(0) with v(-t*); the data analysis removes the starting position separately.

**Strongest reading.** As written, for ideal instantaneous velocities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 23-28; C-003
- **Summary:** Eqs. 26-28 agree with an independent closed-form Gaussian calculation.

### C-02: Position-conditioned mean trajectory

**Claim (verbatim).** "The resulting mean trajectory after conditioning is shown to be …" (Sec. III, Eq. 25; also Eqs. 29, C2-C6)

**Internal evidence.** Eq. 25 has x(0)(MA - γB + γ√τf D). Eq. C2 has +γx(0)B. Evaluated with the definitions of Eqs. C3-C5 (q taken as minus the roots in √s, which makes B the correct Green function), Eq. 25 gives 0.67 at t = 1 µs where the true propagator is 0.99995, and -0.46 at 30 µs where it is 0.974. The correct combination in that convention is MA + γB - γ√τf D, so Eq. C2 as printed also fails (0.72 at 1 µs) through the sign of its D term. Eq. C6 omits the square root on τf.

**Literature.** Supplementary Eq. S12 of [C-001] has +γx(0)B, the opposite of Eq. 25, and the same D sign as Eqs. 25 and C2.

**Alternatives.** Another root convention was tried; neither makes Eq. 25 correct.

**Standard practice.** Printed formulas should reproduce the curves. If Eq. 29 had been used as printed the variance at 1.5 µs would be orders of magnitude above the 1.6e-21 m² of Fig. 4, so the analysis evidently used a correct form.

**Strongest reading.** A position propagator of this structure exists; the printed signs are wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 25, C2; C-001
- **Would settle it:** Correct Eqs. 25, 29, C2 and C6 and release the code.
- **Summary:** The sign of the γB term differs from the paper's own Eq. C2 and from [41].

### C-03: Subtracted prediction for the fluctuation analysis

**Claim (verbatim).** "As a consequence of the hydrodynamic theory, the predicted trajectory, xp , we subtract off is …" (Sec. III, Eqs. 29-30)

**Internal evidence.** Φ^h (Eq. 28) is a velocity-force covariance, so V^-1 v Φ^h is a force; Eq. 29 adds it to positions. The position term is V^-1 v multiplied by the convolution of B with Φ^h (Eq. D1). The theory lines of Figs. 4 and 5 were reproduced with the convolution included. Neglecting the correlation of x(0) with past velocities changes the predicted differences by at most about 2 %.

**Literature.** None needed.

**Alternatives.** An omission in typesetting.

**Standard practice.** Dimensional consistency.

**Strongest reading.** The method is right if χ is the convolved quantity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 28-30; paper: Eq. D1
- **Would settle it:** Write χ with Ω^h in place of Φ^h.
- **Summary:** Eq. 30 adds a force to a length: the convolution with B(t) is missing.

### C-04: Convergence of numerical integration

**Check.** Fig. 7 shows the 10^-9.5 and 10^-10 s lines overlapping; the plotted theory curves of Figs. 3-5 were independently reproduced, so residual integration error does not matter at plot scale. The text points to "Fig. D" for Fig. 7.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** Fig. 7 shows convergence, and the final curves match a closed form.

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
