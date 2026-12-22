# Group B

### B-01: prompt rise and damped oscillations

**Check.** Visible in Fig. 1a and Fig. S3 (0.275 and 0.429 eV).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Directly visible in the traces.

### B-02: five-fold smaller signal at 0.470 eV

**Check.** Fig. 1a: non-oscillatory level about 3.5e-3 at 0.429 eV (3.6 mJ/cm2) and 0.65e-3 at 0.470 eV (3.9 mJ/cm2), a ratio of about 5. The observation holds. Its cause matters for E-04: absorption is the same at both energies (Fig. S5), and the A1 amplitude falls by a similar factor (6.0e-4 to 1.0e-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The factor of about five is read directly from Fig. 1a.

### B-03: delayed background rise

**Check.** Fig. 1a and Fig. 4b show the step reaching its plateau by about 0.5 ps and then staying flat. In Fig. 4b it is flat until about 0.3 ps and then rises in about 0.2 ps, so 'delayed rise' is as apt as 'slow rise'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The late rise and flat plateau are visible.

### B-04: A1, E-prime, E-double-prime peaks

**Check.** Fig. 1c shows a dominant 3.6 THz peak and small side peaks near the stated frequencies; a 5 ps Hann window limits resolution to about 0.4 THz. The side peaks are weak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Peaks are visible at the stated frequencies.

### B-05: linear fluence dependence below the gap

**Check.** Fig. 2a: points at 0.275, 0.325 and 0.355 eV lie on lines through the origin within symbol size. The text calls Fig. 2a 'below the band gap', but its 0.355 eV series is above the 0.325 eV gap (a wording slip; the linearity statement holds for the two series at or below the gap).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Linear within the plotted precision.

### B-06: linearity at 0.358 and 0.429 eV

**Claim (verbatim).** "the 0.358- and 0.429-eV responses are approximately linear at low fluences but deviate from linearity above approximately 2 mJ cm−2" (p. 2, Fig. 2b)

**Internal evidence.** Read from Fig. 2b, amplitude over fluence (1e-4 per mJ/cm2) at 0.358 eV is 0.92, 1.1, 1.4, 1.7, 2.2 from 0.65 to 3.85 mJ/cm2; at 0.429 eV it is 0.93, 1.1, 1.3, 1.6, 1.9 from 0.7 to 4.45. The two lowest points at each energy are close to the dashed lines (slope about 1.0), within symbol size or nearly, but the ratio already rises between them. A straight line in the ratio through the end points gives a zero-fluence slope of about 0.66 (0.358 eV) and 0.75 (0.429 eV) (calculation: 0.92 - 0.65 x (2.23 - 0.92)/3.2; 0.93 - 0.7 x (1.88 - 0.93)/3.75).

**Literature.** None cited.

**Alternatives.** A quadratic (two-photon or threshold-like) term, fluence-dependent detection sensitivity, or a fluence calibration change; none is examined.

**Standard practice.** State which points enter each fit and show the slope against fit range (P-7, P-11). No uncertainties are given.

**Strongest reading.** Both series are superlinear, as the paper says; the low-fluence slope lies somewhere between about 0.7 and 1.1 and depends on how it is defined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** More low-fluence points, and responsivity with uncertainty against fit window.
- **Summary:** A linear range is barely resolved, so the above-gap responsivity depends on which points are fitted.

### B-07: weak increase across the gap

**Claim (verbatim).** "We observe that the amplitude of the coherently excited A1 mode increases only weakly as the excitation photon energy increases across the band gap" (p. 2; abstract; Fig. 2c)

**Internal evidence.** Fig. 4a: 0.64, 0.67, 0.85, 0.95, 0.97, 1.02, 1.05 (1e-4 per mJ/cm2) from 0.275 to 0.429 eV, a factor of 1.6, against about 200 for N_surf (Fig. S5b). Using the high-fluence ratios of B-06 instead (about 2 at 0.358-0.429 eV) the factor is about 3.5, still far below 200.

**Literature.** No outside value needed.

**Alternatives.** Sub-gap response from a non-resonant Raman force would give a smooth crossing; this changes the interpretation, not the observation.

**Standard practice.** Error bars (P-2) and a common-energy cross-calibration (P-13) would be expected; the size of the contrast makes neither decisive.

**Strongest reading.** The A1 responsivity rises by a factor of a few at most across the gap.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. 4a
- **Summary:** The weak rise survives the fit-window ambiguity, which changes it from 1.6 to about 3.5.

### B-08: weak enhancement then strong decrease

**Claim (verbatim).** "the responsivity is weakly enhanced upon crossing the band gap and then decreases strongly at higher photon energies" (p. 3, Fig. 2c)

**Internal evidence.** The enhancement on crossing the gap is already present in the linear series of Fig. 2a (0.64 at 0.275 eV, 0.97 at 0.355 eV). The decrease is large: about 1.0 at 0.429 eV to 0.25 at 0.470 and 0.19 at 0.485 (one fluence, near noise). The fit-window question of B-06 changes the 0.358-0.429 eV values (about 0.7 to 2) but not the direction of either change.

**Literature.** None cited.

**Alternatives.** The non-oscillatory signal falls by the same factor at 0.470 eV (B-02), so an energy-dependent sensitivity or effective-fluence problem is not excluded.

**Standard practice.** Uncertainties and the fit rule (P-2, P-7).

**Strongest reading.** As written: a modest rise on crossing the gap, then a strong fall at 0.470-0.485 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Fig. 4a
- **Would settle it:** Responsivity with uncertainties at matched, low fluences for all energies.
- **Summary:** The qualitative rise and fall survive the fit-window ambiguity, though uncertainties are not given.

## Group B summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06, B-07, B-08
- Registry changes made in this phase: none
