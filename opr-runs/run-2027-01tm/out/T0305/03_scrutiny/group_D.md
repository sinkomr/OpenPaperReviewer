# Phase 3: Group D, 125Te spectra and Knight shift

### D-01: FFT against field sweep

**Claim (verbatim).** "the spectra from both methods matched perfectly" (Sec. 4.3, p.9; Fig. 6)

**Check.** The FFT and field-sweep points overlap within their scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** The FFT and field-sweep points overlap within their scatter.

### D-02: Kiso and Kax from the powder fit

**Claim (verbatim).** "we successfully obtained the best simulated spectrum with Kiso = 0.02% and Kax = −0.05%" (Sec. 4.3, p.11; Fig. 6)

**Internal evidence.** For K(theta) = Kiso + Kax(3cos^2 theta - 1) a powder pattern spans 3|Kax|: 0.15%, or 0.021 MHz at 13.71 MHz. The dashed curve in Fig. 6 runs from about 13.679 to 13.725 MHz, 0.046 MHz. Fitting an axial powder pattern with Gaussian broadening to the traced dashed curve gives |Kax| = 0.117% (rms 0.009 of peak height); to the data, 0.119%. The lower shoulders in Figs. 8(a) and 9(a) are similarly wide. The Kax values of Figs. 8(b) and 9(b) (-0.03 to -0.06%) are small by about the same factor, and Kiso, which depends on Kax and on an unstated reference, is affected.

**Alternatives.** A different definition of Kax (three times smaller) would reconcile Fig. 6, but the paper states this one. Broadening cannot, since it is fitted separately.

**Standard practice.** Show fit over data and give the shift reference (P-4, P-18).

**Strongest reading.** The line is an axial-like powder pattern of total width about 0.34%. The trends the paper draws (Kax flat, Kiso rising then falling) are also visible in the spectra of Figs. 8(a) and 9(a) and do not depend on the size of Kax.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6; Fig. 7 caption formula
- **Would settle it:** Refit all spectra, state the definition and reference.
- **Summary:** The plotted simulation spans three times the width that Kax = -0.05% allows.

### D-03: Single-crystal angular dependence

**Claim (verbatim).** "two distinct groups of resonance lines (A and B) were observed, and both lines exhibit two-fold rotational symmetry with respect to θ" (Sec. 4.3, p.11; Fig. 7)

**Check.** Fig. 7(c) shows it. The caption speaks of 90 degree rotational symmetry, and assigns panels (a), (b) to field directions opposite to the labels inside them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7(c)
- **Summary:** Both branches follow a 180 degree period.

### D-04: Crystal data against powder model

**Claim (verbatim).** "This behavior is consistent with the assumption of uniaxial symmetry used in the powder spectrum fit (see Fig. 6)." (Sec. 4.3, p.11)

**Internal evidence.** Line A spans about 0.00 to 0.05% (Kax = +0.015%), line B -0.07 to -0.02% (Kax = -0.017%): total range about 0.12%, against a powder width near 0.34% (D-02). The printed line A values also say Kiso twice. The paper states that consistency with the powder pattern has not been examined, which limits the effect.

**Strongest reading.** Both crystal lines are axial-like under rotation in one plane.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 6, 7
- **Would settle it:** Rotation about two axes, then a powder simulation from those tensors.
- **Summary:** Convergence of two lines at one angle does not show that the crystal values build the powder pattern.

### D-05: Axial shift against T and P

**Claim (verbatim).** "Kax shows little dependence on either temperature or pressure" (Sec. 4.3, p.12; Figs. 8(b), 9(b))

**Check.** Supported as a relative statement. The two series disagree at ambient conditions (-0.048% against -0.033%), and the absolute size is questioned in D-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 8(b), 9(b)
- **Summary:** The fitted values change little within each series.

### D-06: Isotropic shift against T

**Claim (verbatim).** "the Kiso gradually decreases with increasing temperature, suggesting the temperature-dependent magnetic susceptibility" (Sec. 4.3, p.12; Fig. 8(b))

**Check.** Kiso falls from +0.018 to about -0.01%. The link to susceptibility is hedged; no susceptibility data are shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(b)
- **Summary:** A trend of about 0.03% over 280 K is visible above the scatter.

### D-07: Kax written for Kiso

**Claim (verbatim).** "Kax exhibits a distinctive pressure dependence: it initially increases rapidly up to about 0.7 GPa" (Sec. 4.3, p.12)

**Check.** It is Kiso that rises; Kax is flat.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 9(b)
- **Would settle it:** Correct the symbol.
- **Summary:** It is Kiso that rises; Kax is flat.

### D-08: Isotropic shift against pressure

**Claim (verbatim).** "Upon further pressure increase, Kiso begins to decrease" (Sec. 4.3, p.12; Fig. 9)

**Check.** Line position for Kax < 0 is near Kiso - Kax. Predicted from Fig. 9(b): 0.05, 0.10, 0.11, 0.19, 0.19, 0.13, 0.10% for 0.01 to 2.03 GPa. Read from Fig. 9(a): 0.07, 0.12, 0.20, 0.12, 0.21, 0.13, 0.11%. Five agree within 0.02%; 0.32 and 0.40 GPa are off by +0.09 and -0.07%, as if exchanged. Kiso still peaks near 0.4-0.7 GPa and falls above it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9(a),(b)
- **Would settle it:** Check the labels of the 0.32 and 0.40 GPa spectra.
- **Summary:** The rise and fall stand, but the 0.32 and 0.40 GPa spectra do not match the plotted shifts.

### D-09: Shift against relaxation

**Claim (verbatim).** "its overall pressure dependence closely resembles that of the nuclear spin-lattice relaxation rate divided by temperature, 1/T1T" (Sec. 4.3, p.12)

**Internal evidence.** Fig. 9(b): Kiso 0.147% at 0.68 GPa, 0.061% at 2.03 GPa, a ratio of 2.4. Fig. 11(a): 1.73 to 1.60 (s K)^-1, 8%, inside the error bars of +-0.22. Both rise at low pressure; they part above 0.7 GPa.

**Alternatives.** A changing chemical or orbital shift, or a changing hyperfine coupling, could move Kiso without moving the DOS; neither is separated (no K-chi analysis). If so, the constant-coupling assumption behind Eq. (3) is also in question.

**Strongest reading.** Both rise to about 0.4-0.7 GPa and neither rises above it. Only the magnitude of the change above 0.7 GPa differs. The conclusions of Sec. 5 do not use the shift.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 9(b), 11(a)
- **Would settle it:** K-chi and Korringa-ratio analysis under pressure.
- **Summary:** The rise is shared, but above 0.68 GPa Kiso falls by a factor of 2.4 while 1/T1T falls by under 10%.

### D-10: Transition not seen in the line shape

**Claim (verbatim).** "The structural phase transition from Td to 1T′ phase was not detected through either the temperature or pressure dependence of the 125Te NMR line profiles." (Sec. 5, p.18)

**Check.** A statement of non-detection; the spectra show no new lines or step. Pressure points near the boundary are few (0.68, 1.10 GPa).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 8(a), 9(a)
- **Summary:** No abrupt change of lineshape is visible across 250 K or near 1 GPa.

### D-11: Sensitivity of the hyperfine coupling

**Claim (verbatim).** "the transferred hyperfine interactions are largely insensitive to changes in crystal symmetry and slight variations in lattice parameters" (Sec. 5, p.18)

**Internal evidence.** Line widths of about 0.3% would hide small site-dependent differences, and Fig. 9 shows large pressure changes of the shift, which the paper does not separate into coupling and DOS.

**Literature.** A mixed-phase region of about 0.75-1.4 GPa is reported for single crystals [C-001].

**Strongest reading.** No change in line shape attributable to the transition is resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 8, 9
- **Would settle it:** Single-crystal spectra across the transition.
- **Summary:** The broad powder line cannot resolve modest changes; the shift itself changes strongly with pressure.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none across groups
- Registry changes made in this phase: none
