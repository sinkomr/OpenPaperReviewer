# Phase 3: Group B, Decomposition and field dependence

### B-01: Abstract

**Claim (verbatim).** "The spectra reveal electrons and holes with different degrees of localization." (Abstract)

**Internal evidence.** Two precession peaks with very different g factors are plain in Figs. 2c and 4a. In Fig. 3 the two hole components differ in zero-field shift; in Figs. 2c, 5 and 8 they differ in width.

**Literature.** Ref. [4] also reports electrons and strongly and weakly localized holes in MAPbI3 crystals [C-001].

**Alternatives.** A continuous distribution of hole localization would look similar; Sec. VIII says so itself. Domains or twins with different g factors are a further possibility (Ref. [7] preprint invokes twinning [C-005]); the paper assumes one hole g factor.

**Standard practice.** Fits with a nuclear width fixed from f0 (P-12) affect the numbers more than the existence of more than one population.

**Strongest reading.** As written: carriers of both signs, with more than one degree of hole localization.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 3, 8
- **Summary:** Separate electron and hole precession peaks and two hole widths are visible; the split into two hole species is stated to be effective.

### B-02: Sec. VIII, p. 9

**Claim (verbatim).** "Our data show that a single Voigt profile cannot reproduce the hole spin noise spectrum" (Sec. VIII, p. 9)

**Internal evidence.** Fig. 2c shows a two-component hole fit. No single-component fit, residual or goodness-of-fit is shown. The hole region also overlaps two zero-frequency Lorentzians of unstated origin, which can absorb shape differences.

**Alternatives.** One Voigt plus a different background treatment.

**Strongest reading.** Two hole components give a good description.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 2c
- **Would settle it:** Residuals of one- and two-hole-component fits with the same backgrounds.
- **Summary:** The two-component fit is shown, the failing one-component fit is not.

### B-03: Sec. III, p. 4

**Claim (verbatim).** "These contributions do not depend on the magnetic field, but are power and detection energy dependent." (Sec. III, p. 4)

**Internal evidence.** No figure or table shows the two zero-frequency components at different fields. Power and energy dependence can be seen in part in Figs. 5 and 8; field independence cannot. These components lie under the hole peaks, so their treatment affects f0 at 2.5 mT.

**Strongest reading.** Their size changes with power and energy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Parameters of the two components against B.
- **Summary:** No figure shows the zero-frequency components against field.

### B-04: Sec. III, p. 4

**Claim (verbatim).** "f0 is the HF-induced shift equal to 25 ± 10 MHz for electrons, 12 ± 5 MHz for holes with narrow spectrum (h1 , orange line) and 35 ± 10 MHz for holes with broad spectrum" (Sec. III, p. 4)

**Internal evidence.** Calculation from Fig. 3b: at 2.5 mT, h fL/µB B ≈ 2.75 (e), 0.52 (h1), 1.07 (h2), giving f0 ≈ 27, 12 and 35 MHz, consistent with the quoted values. For electrons the shift is a 4% deviation at one field: δf0/f0 ≈ (fZ/f0)² δfL/fL, with fZ = 92 MHz, so a 1% error in fL or in the field moves f0 by about 14%. h2 is supported by two or more points. Field calibration and the origin of the ± values are not given (P-2, P-3).

**Alternatives.** A small field offset, or bias from the overlapping zero-frequency components, would mimic f0 at the lowest field.

**Strongest reading.** h2 has a clear low-field shift; e and h1 shifts are indicative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Points below 2.5 mT and at reversed field, with a field-offset term.
- **Summary:** Electron and h1 values rest essentially on the single 2.5 mT point.

### B-05: Sec. III, p. 4

**Check.** A nonzero precession frequency at B = 0 is expected for carriers in a frozen Overhauser field, and is clearest for h2. Calculation: for isotropic Gaussian field components of standard deviation σ, the frequency magnitude is Maxwell distributed with its peak at √2 σ, which is Eq. (2). Fit bias at low field is the main alternative (see B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** A zero-field offset is the expected signature of a quasi-static random nuclear field.

### B-06: Sec. III, p. 4

**Check.** No plot or table of FWHM against field is given, although Table I averages over field. The statement justifies fixing σ and averaging γ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** FWHM of each component against B.
- **Summary:** The field dependence of the widths is not shown.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
