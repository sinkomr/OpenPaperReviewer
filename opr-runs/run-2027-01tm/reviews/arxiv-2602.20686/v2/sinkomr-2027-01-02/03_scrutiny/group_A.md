# Group A: Samples, setup and thermal input

### A-01: Film samples

**Check.** S1 gives sputtering, anneal, AlOx cap and SEM-EDX compositions for eight samples. [C-004] describes a matching anneal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Preparation and compositions are stated in S1.

### A-02: One-dimensional modelling

**Check.** Probe 0.16 mm and pump 0.45 mm exceed the film thickness by a factor above 4000, so lateral strain relaxation is negligible on picosecond times.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 0.16–0.45 mm spots against 15–40 nm films.

### A-03: Electron-lattice equilibration

**Check.** Fig. S2 shows equilibration within about 10 ps (S3 says 'approximately 10 ps'), well before most of the fitted window. [C-006] reports equilibration 'within several picoseconds'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches S3 and the cited measurement.

### A-04: Electron heat capacity

**Claim (verbatim).** "where 𝐶𝑒 = 596 J m−3 K−1" (S3, p. 19)

**Internal evidence.** Fig. S2 peaks near 1530 K. With C_e = γT_e, (596/2)(1530² − 295²) = 6.7e8 J/m³, which equals C_l × 205 K = 3.3e6 × 205 = 6.8e8 J/m³. A constant C_e of 596 J m⁻³ K⁻¹ would give a peak near 10⁶ K.

**Strongest reading.** 596 is the Sommerfeld coefficient γ, and the units should read J m⁻³ K⁻².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: S3; Fig. S2
- **Would settle it:** Correct the units.
- **Summary:** Value works only as γ in C_e = γT_e (J m⁻³ K⁻²).

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
