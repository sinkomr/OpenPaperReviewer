# Group E: Magnetic-field dependence

### E-01: Zero-field polarization

**Claim (verbatim).** "The experiment reveals that in the absence of an applied magnetic field mainly x -polarized SHG is observed" (p.5, Fig. 3a)

**Checks.** Fig. 3a gives x ≈ 0.77 and y ≈ −0.03 at 0 T. Band-pass filtering the deposited traces [C-009] as the plotting script does gives an x:y rms ratio of about 2. x dominance stands; the near-vanishing y is a property of the unexplained reduction to signed values. Checklist: P-7, P-8.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-009
- **Would settle it:** A description of how signed amplitudes were formed.
- **Summary:** x exceeds y, by about two in the raw traces and by far more in the plotted values.

### E-02: y component changes sign

**Claim (verbatim).** "It leads to the emergence of the y-component, which undergoes a sign change in the vicinity of zero applied field." (p.5, Fig. 3a,b)

**Checks.** In the deposited traces [C-009] the 1.2 to 1.6 THz phase at +1 T and −1 T differs by about 170 to 190°, and y at +5 T and at −4 to −10 T differs by 80 to 150°. The sign change is in the data; the reversal is less clean at high negative field. Checklist: P-8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; C-009
- **Summary:** The raw y traces at −1 and +1 T are close to opposite in phase.

### E-03: x nearly zero at −3 T

**Claim (verbatim).** "The x-component exhibits a strong asymmetry and is nearly zero when the external magnetic field reaches −3 T." (p.5, Fig. 3a,c)

**Checks.** No −3 T measurement is plotted. At −4 T Fig. 3a gives 0.02, but the deposited trace [C-009] has a 1.2 to 1.6 THz amplitude of 0.55 of the x maximum, with an off-band level of 0.38. Fig. 3c shows waveforms of amplitude 1.13 (−6 T) and 0.75 (−2 T), while Fig. 3a gives 0.31 and 0.08 for the same fields. The asymmetry is visible; a near-zero crossing at −3 T is an interpolation of values whose construction is not described. Checklist: P-8, P-12.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a and 3c; C-009
- **Would settle it:** Signed amplitudes with a stated algorithm, and a scan at −3 T.
- **Summary:** No point at −3 T, and the traces near it are not small.

### E-04: Curves are Eqs. 8

**Claim (verbatim).** "Solid lines represent the fits plotted according to Eqs. 8a and 8b." (Fig. 3 caption, p.6)

**Checks.** The deposited script figure_3_magnetic_field.py [C-009] plots J_x(B) + c_x and J_y(B) + c_y, with c_x = 0.455 and c_y = −0.070 in figure units. Neither appears in Eqs. 7 or 8, the text or the caption. At 0 T, c_x is 71% of the plotted x value of 0.638. With the same parameters and no offsets, χ² rises from 16 to 101 (36 points). The split is not unique: c_x largely cancels the model's own high-field Nernst constant (−0.49), leaving a net field-independent part of −0.04 in x and −0.41 in y. Checklist: P-17.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption; C-009
- **Would settle it:** The fit of Eqs. 8 alone, or the offsets stated and justified.
- **Summary:** The plotted curves add constant offsets that are not in Eqs. 8.

### E-05: Agreement shows thermoelectric origin

**Claim (verbatim).** "By conducting a simultaneous fit for both polarization components, a good agreement with the experimental data is observed, providing compelling evidence that the second harmonic generation in Cd3As2 indeed arises from thermoelectric and thermomagnetic effects." (p.5-6)

**Checks.** Eqs. 8 force a symmetry: with J_x = E(B)g_x + O(B)g_y and J_y = E(B)g_y − O(B)g_x (E even, O odd in B), J_x² + J_y² must be even in B. The data give 1.55 at +4 T and 0.31 at −4 T (2.5σ). My refit of the deposited points [C-009] with Eqs. 8 alone gives χ² = 53 for 30 degrees of freedom (p ≈ 0.006); adding two constants gives 11 for 28. Error bars from n = 2 make these probabilities rough. The pump power in the deposit also drifts from 122 mW at +10 T to 95 mW at −10 T (x), in the order of measurement; with the intensity exponent of Fig. 2d this is only about a 10% amplitude effect, too small to remove the asymmetry but uncorrected. Qualitative compatibility with a field-rotated current stands; 'compelling evidence' does not. Checklist: P-10, P-17, P-18.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-009
- **Would settle it:** Fit without offsets, or measure the constant background independently and subtract it.
- **Summary:** Eqs. 8 alone follow the trend but fit poorly; agreement needs an unexplained constant.

### E-06: µ and B0 comparable to literature

**Claim (verbatim).** "the charge carrier mobility µ = σRH ≈ 2300 cm2 /(V s) and the critical field B0 ≈ 2.6 T are of the same order of magnitude as reported in [54, 55]" (p.6)

**Checks.** Deposited parameters give µ = 2267 cm²/(V s) and B0 = 2.64 T [C-009]. [C-004] studies bulk crystals with mobility up to about 1e7 cm²/(V s), four orders above this value; [55] was reached only as an abstract [C-010]. B0 is of tesla order as in the tanh form of [C-004]. No uncertainties are given. Checklist: P-3, P-4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; C-009; C-010
- **Would settle it:** Fit uncertainties and a transport measurement of µ on this film.
- **Summary:** The values reproduce from the deposit, but carry no uncertainty and [54] is a very different material quality.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04, E-05
- Registry changes made in this phase: none
