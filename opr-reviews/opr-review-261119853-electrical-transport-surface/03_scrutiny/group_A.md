# Group A: Method and helium benchmark

Passages re-read: Sec. II (pp. 2), Sec. III (pp. 2-4), Fig. 1, Fig. 2 (page image viewed).

### A-01: Cc and C0 calibration

**Check.** The procedure (capacitance bridge on the empty cell at 1.2 K, then C0 from the cross-talk signal via Eq. 3) is stated. No uncertainty is given, and C0 to six significant figures implies a precision that is not justified in the text (P-19). Nothing later depends on C0 beyond the percent level except through V0, which enters the neon analysis as an estimate anyway.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Screening density on helium

**Check.** eps0 eps V/(e d) = 8.854e-12 x 1.056 x 32 / (1.602e-19 x 1.3e-3) = 1.44e12 m^-2. Agrees with 1.4e12.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Bessel-series model fits helium data

**Check.** In Fig. 2(a) the solid line follows the circles over the whole locus. The pool diameter was adjusted to match V0, so one parameter was fitted; the shape of the locus is then a genuine test. Standard practice for this method (P-32).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Helium density from sigma^-1 vs mu^-1

**Check.** Fig. 2(b) shows sigma^-1 linear in the calculated mu^-1 (0 to 0.9 Vs/m^2) and the dashed fit. I recomputed the vapour mobility with the paper's Eq. 4 and mu = 8eb/(3 pi hbar A nG): mu ~ 47 m^2/Vs at 1.17 K and ~1.1 m^2/Vs at 2.17 K, matching the plotted range. 1.2 vs 1.4e12 m^-2 agree within about 15%. The text points to "dashed line in Fig. 2(c)", but the dashed line is in Fig. 2(b) (cosmetic). The Saitoh formula [C-004] could be checked only at abstract level.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-05: C = 0.214 pF

**Check.** 164.674 pF x 13 uV / 10 mV = 0.214 pF. Agrees.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-06: In-phase R linear in mu^-1 on helium

**Check.** Fig. 2(c) circles lie on a straight line through near-zero intercept up to mu^-1 = 0.9 Vs/m^2. Phase-derived values (triangles) fall ~15% below at the largest mu^-1, which the text calls "a similar result"; that is fair.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-07: gamma ~ 0.29

**Check.** Reading Fig. 2(c), R ~ 1.45 MOhm at mu^-1 = 0.9 Vs/m^2, slope ~1.6e6 Ohm Vs/m^2; gamma = slope x e x ns = 1.6e6 x 1.602e-19 x 1.2e12 ~ 0.31. Consistent with 0.29 within plot-reading accuracy. No uncertainty is stated, and gamma inherits the ~15% uncertainty of ns. Whether this gamma transfers to neon is a separate question (D-01, E-02).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-08: In-phase analysis adequate on helium

**Claim (verbatim).** "the analysis based on the in-phase response of the electron system in our Sommer-Tanner setup can provide an adequate description of the dc transport of the surface electrons on liquid helium." (Sec. III, p. 4)

**Internal evidence.** Fig. 2(c): R from Eq. 5 is linear in the calculated mu^-1 and, combined with the density from Fig. 2(b), gives a geometric factor. The lumped model (dashed line, Fig. 2(a)) reproduces the locus "satisfactorily", and the quadrature is not wildly off, so using only Vx is a choice, not a necessity, on helium.

**Literature.** The lumped-element treatment [17, C-010] and the Sommer-Tanner method [16] are standard; only records were checked.

**Alternatives.** None material: the system and mechanism are well known and the density agrees with screening.

**Standard practice.** Validating the analysis on helium before applying it to a new substrate is good practice (P-32). Excitation-level and frequency independence are not shown (P-21), which is optional here.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)-(c)

### A-09: Helium density variation negligible

**Check.** With Clausius-Mossotti, Delta eps/eps ~ ((eps-1)/eps) Delta rho/rho = 0.053 x 6e-3 ~ 3e-4, below the stated 1e-3 bound. The source [27, C-008] was not opened beyond its record (and its first author is printed "Harris-Lower"; record: Harris-Lowe).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 9 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05 (C scaling for neon), A-07 (gamma used for neon density), A-08 (validation of Eq. 5)
- Registry changes made in this phase: none
