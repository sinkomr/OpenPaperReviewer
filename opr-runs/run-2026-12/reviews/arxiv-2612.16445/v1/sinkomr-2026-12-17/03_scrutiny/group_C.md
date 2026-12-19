# Group C: Magnetoresistance

### C-01: Giant positive MR approaching 1200%

**Claim (verbatim).** "We observe a giant positive magnetoresistance approaching 1200% at 2 K (9 T) in the coherently strained films deposited under optimized oxygen-deficient conditions." (Abstract)

**Internal evidence.** Fig. 4(a), 11.4 nm film, 2 K, 9 T: 1220 +/- 30%, read from the enlarged panel; symmetric in B. Consistent with rho(2 K) = 3.3e-8 ohm cm (Fig. 3c) and with a mobility of order 1e4 cm2/Vs (MR ~ (mu B)^2 near 12 at 9 T gives mu ~ 4e3, but the field dependence is not quadratic). One film; no repeat.

**Literature.** [43] (C-006, abstract only) reports MR up to 150 000% in SrNbO3/STO at n ~ 1e21; [28] (C-003) reports ~40 000% at 9 T for STA/STO. The size is in line with this family, so the value is unsurprising there.

**Alternatives.** An instrumental origin is unlikely for a symmetric, T-dependent signal.

**Standard practice.** Four-terminal measurement with symmetrization (stated, p. 7); the sample geometry for the MR curve is not stated.

**Strongest reading.** MR of ~1200% at 2 K and 9 T was measured on the 11.4 nm film.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)
- **Summary:** The plotted 2 K, 9 T MR of the 11.4 nm film is 1220%.

### C-02: Tenfold enhancement over thicker films

**Check.** Fig. 4, 2 K and 9 T, read: 11.4 nm 1220%, 22.3 nm 178%, 32.5 nm 185%, 41.2 nm 342%. The ratios are 6.9, 6.6 and 3.6, not ten; the 8.3 nm and 56.8 nm films are not shown. The "thinnest film" is 8.3 nm, not 11.4 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a)-(d)
- **Summary:** The enhancement is a factor of 3.6-6.9, and the 8.3 nm film is not shown.

### C-03: MR above 100% in all films

**Check.** The four films in Fig. 4 give 178-1220% at 2 K and 9 T. "All investigated thicknesses" covers six films, two of which (8.3, 56.8 nm) have no MR panel; the statement is shown for four.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** All four films shown exceed 100% at 2 K and 9 T.

### C-04: Classical parabolic MR above 50 K

**Check.** Fig. 4 stops at 50 K; no data above 50 K and no Kohler-scaling plot are in the paper. The statement is asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 (2-50 K only)
- **Would settle it:** MR curves at 50-300 K and a Kohler plot.
- **Summary:** The high-temperature regime is described but not shown.

### C-05: Low-field linear, high-field parabolic

**Check.** Read from Fig. 4: the 11.4 nm film at 2 K rises roughly parabolically below ~3 T and almost linearly above (increments of ~280-300% per 2 T from 4 T); the 41.2 nm film is linear from ~1 T; the 22.3 and 32.5 nm films bend over (sublinear) above ~4 T. The statement that the low field becomes linear is seen for the three thicker films, but "high-field regime remains parabolic" does not match any panel. No fits are given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)-(d)
- **Summary:** A linear low-field cusp appears in three films; the high-field behaviour is linear or sublinear, not parabolic.

### C-06: Pronounced weak antilocalization

**Claim (verbatim).** "Furthermore, low-field magnetoresistance measurements exhibit a pronounced weak antilocalization (WAL) effect." (Abstract)

**Internal evidence.** The evidence is the V-shaped low-field MR in Fig. 4 and the HLN fit of Fig. 5(a). No low-field zoom (|B| below ~1 T) is shown. The size of the effect is the problem. The weak-antilocalization correction to the conductance is of order e^2/(pi h) = 1.2e-5 S per conducting sheet; the text states that its fit needs a prefactor alpha ~ 10^6 (p. 8), and Fig. 5(a) shows Delta sigma ~ -500 S/um at 2 K and 5 T for the 22.3 nm film, 9e5 times the e^2/(pi h)/t = 5.5e-4 S/um expected for one sheet of that thickness. In absolute terms, the film's 2 K sheet conductance is ~28 S (rho = 8e-8 ohm cm, t = 22.3 nm), so the fitted change is of order 40% of it, against a quantum correction of order 4e-7 of it. The same holds for the low-field cusp itself: it is tens of per cent of the conductance in Fig. 4(b), which no quantum correction of order 1e-5 S on a 28 S sheet can produce, whichever channel carries the current. The signal being fitted is therefore the classical magnetoconductance of the sample, not a quantum correction.

**Literature.** The same family of work fits changes of order 0.1-0.4 sigma_0 with sigma_0 = e^2/(pi h) = 1.2e-5 S ([56], C-004; [30], C-001 normalizes the 2D fits in units of e^2/(pi h) and uses sheet quantities). [43] (C-006, abstract only) and [28] (C-003) report very large, mobility-driven, linear MR in this family with no WAL, at densities near 1e21 cm^-3.

**Alternatives.** (i) Classical orbital MR of a multi-band, high-mobility conductor (Hall angle of ~20 at 9 T, see D-08), which gives a linear or V-shaped MR at low field; (ii) inhomogeneity-driven linear MR; (iii) Dirac-like linear MR. Nothing in the paper separates these from WAL: no angle dependence, no low-field line shape on its own scale, no comparison of the cusp width with B_phi.

**Standard practice.** WAL is shown by a low-field MC cusp of order e^2/(pi h), with the fit field range matched to the correction (P-23, P-24), the 2D limit checked (P-25) and a tilted-field test.

**Strongest reading.** A low-field cusp is present in the MR of three of the four films at low temperature; it is not shown to be weak antilocalization, and its size excludes one.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: p. 8 (alpha ~ 10^6), Fig. 5(a) axis, Fig. 4(b); C-004; C-001
- **Would settle it:** MR at |B| < 1 T on its own scale, with the conductance change expressed in units of e^2/(pi h) per sheet, and a tilted-field measurement.
- **Summary:** The fitted magnetoconductance is ~10^6 times a quantum correction, so the signal is classical MR, not shown to be WAL.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06
- Registry changes made in this phase: none
