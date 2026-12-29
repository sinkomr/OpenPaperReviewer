# Group C: DFT and thin-film tests

### C-01: DFT parabola

**Claim (verbatim).** "Crucially, the results confirm the parabolic dependence of P on strain gradient" (p.8, Fig. 2C)

**Internal evidence.** Points in Fig. 2C are concave with a maximum near 2.5e5 m-1 and P about -0.5 µC/cm2 at 4.6e5 m-1, and the drawn curve follows them. The printed formula P = -1.8e-13 G² + 1.2e-7 G does not: it gives +1.7 µC/cm2 at 4.6e5 and peaks at 3.3e5 m-1 at 2.0 µC/cm2. A curve through the points needs a quadratic coefficient near -2.3e-13 to -2.7e-13. Methods IV says the gradient is about 10^7 m-1, the axis 10^5 m-1. Fig. 2 caption puts the evaluation cell at zero strain; Methods IV says strain and gradient are both nonzero.

**Literature.** None needed.

**Alternatives.** At 10^5 m-1 and a 2.4 nm period the peak strain is about 1e-4, so numerical noise from a 0.005 eV/Å force tolerance should be assessed (not quantified here).

**Standard practice.** Give strain amplitude, convergence test and boundary condition.

**Strongest reading.** The calculation gives a concave P(G) at some large gradient.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C; paper: Methods IV
- **Would settle it:** State εmax for each point, fix the fit and axis, and show convergence.
- **Summary:** The computed points curve downward, but the printed formula does not match them and the gradient scale is inconsistent.

### C-02: DFT linear coefficient

**Claim (verbatim).** "The tangent slope at G = 0 yields the linear coefficient µeff = 0.12 µC/m, in good agreement with prior DFT calculations [19]" (p.8)

**Internal evidence.** The slope is only as good as the gradient scale (C-01).

**Literature.** Hong and Vanderbilt give an effective beam coefficient of -0.246 µC/m for cubic BaTiO3 at fixed E using a room-temperature dielectric constant, under an assumption they call possibly strongly inadequate; fixed-D values are about 0.1 nC/m [C-003].

**Alternatives.** None.

**Standard practice.** Say which boundary condition and sign convention are compared.

**Strongest reading.** Same order as one published fixed-E estimate, within a factor of two in magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; paper: Methods IV
- **Would settle it:** A like-for-like comparison.
- **Summary:** Order of magnitude agrees with the fixed-field estimate; sign, geometry and boundary condition differ.

### C-03: DFT neutral gradient agrees

**Claim (verbatim).** "with a maximum at 𝐺 ′ = − 𝜇eff ⁄2𝑤eff ~3 × 105 𝑚−1 , i n e xcellent a greement w ith our predicted range" (p.8)

**Internal evidence.** Depends on the axis of Fig. 2C (10^5) against Methods IV (10^7). The predicted range is one decade, built from a film threshold that is itself misstated (B-04).

**Literature.** None.

**Alternatives.** A rescaled gradient would move G' by the same factor.

**Standard practice.** Resolve the scale.

**Strongest reading.** A turning point exists in the computed curve at a gradient that cannot be fixed from the text.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2C; paper: Methods IV
- **Would settle it:** The strain amplitudes of the DFT runs.
- **Summary:** The gradient scale is stated two ways two orders apart, and the range compared spans a decade.

### C-04: film thickness and quality

**Check.** S3 extrapolates 8.5 nm from a pulse-number calibration; S4 shows oriented (111) peaks and S5 reversible domain writing. Thickness was not measured on the film itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S3; paper: Fig. S4
- **Summary:** Thickness by pulse calibration and XRD/PFM support this.

### C-05: coercive voltages versus gradient

**Claim (verbatim).** "the positive coercive voltage decreases with increasing pressure, as expected" (p.8, Fig. 2F)

**Internal evidence.** Vc1 falls from about 1.65 to 0.9 V as load rises; |Vc2| rises then falls. One fixed position, no repeats or error bars.

**Literature.** Ref. 23 (mechanical writing) was not opened; not needed for the observation.

**Alternatives.** Contact area, screening and tip wear also change coercive voltage; they bear on interpretation (C-06).

**Standard practice.** Repeats at several sites would be normal.

**Strongest reading.** At one site the loop shifts and narrows with load as plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2F
- **Summary:** The trend is visible at one location across eight loads.

### C-06: film neutral gradient matches

**Claim (verbatim).** "the experimental value 𝐺 ′ ~1.2 × 106 𝑚−1 is within the expectation range given by Eq. 4" (p.8)

**Internal evidence.** Only Vc2 is fitted with a parabola; Vc1, which the same model should curve oppositely, is drawn with a straight line. Gradients come from a simulated contact with a nominal 25 nm radius. The film is 8 nm against h_t of 5-50 nm, so the thin-limit formula is not secured. The Vc2 minimum is not shown to measure dP/dG = 0.

**Literature.** None.

**Alternatives.** Load-dependent contact area and screening, electrochemical effects, repeated-cycling drift.

**Standard practice.** Reverse loading order, repeat sites, compare non-ferroelectric control (P-22).

**Strongest reading.** One coercive branch is nonmonotonic in load.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2F; paper: p.6
- **Would settle it:** Several sites, randomised load order, both branches fitted with the same model.
- **Summary:** A parabola fit to one branch at one site does not identify flexoelectric nonlinearity.

### C-07: verified two independent ways

**Claim (verbatim).** "We have verified the predicted critical curvature of films in two independent ways" (p.7)

**Internal evidence.** DFT gives about 3e5 and the film 1.2e6 m-1.

**Literature.** None.

**Alternatives.** Both can fall in a decade-wide range by chance.

**Standard practice.** A verification needs a narrower prediction.

**Strongest reading.** Both show nonmonotonic behaviour at large gradient.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03, C-06
- **Basis:** paper: Fig. 2C; paper: Fig. 2F
- **Would settle it:** Resolve C-01 and C-06.
- **Summary:** Neither test fixes the gradient well enough, and they differ by a factor of four.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
