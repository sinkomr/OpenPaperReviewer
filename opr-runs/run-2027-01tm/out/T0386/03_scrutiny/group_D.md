# Group D: Temperature dependence

### D-01: Amplitude has a local minimum below 15 K

**Claim (verbatim).** "a local minimum in oscillation amplitude as a function of temperature consistently appears below 15 K at all magnetic fields" (p. 10)

**Internal evidence.** Fig. 4c and its deposited data show dips at all five fields, deep at 1.7–2.7 T and 21 T, shallow at 0.8 and 35 T. A single LK term fits far worse than two (residual sum of squares 4 to 30 times larger in my refits). No amplitude error bars are visible, and the amplitudes depend on the background (B-02).

**Literature.** A non-monotonic LK amplitude is a known sign of two interfering components.

**Alternatives.** Temperature-dependent background shape (the resistance itself changes by about 25% at high field) or noise. The dip recurring at five fields argues against noise.

**Standard practice.** Error bars and a second background method (P-5, P-8). Optional beyond that.

**Strongest reading.** As written, for this analysis of one sample, with similar behaviour reported for sample 2 in the supplement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The dip appears at every analysed field in the plotted and deposited data.

### D-02: Interference of two level branches explains the temperature dependence

**Claim (verbatim).** "This same mechanism gives rise to interference effects between LLs, leading to clear deviations from the standard LK temperature dependence." (Conclusion)

**Internal evidence.** Eq. 6 is the correct sum of two cosines of equal frequency and fits the data with five free parameters per field on 11–13 points. The link to "this same mechanism" is not shown: the fitted masses are far from the model's (D-05), the model's crossings do not match the data (C-07), and the amplitude equation does not use the spectrum.

**Literature.** The two-component form follows ref. 48 (not opened; the algebra was checked directly).

**Alternatives.** Any two contributions with different damping (two pockets, surface and bulk, or a background term with its own temperature dependence) give the same form.

**Standard practice.** Predict masses and phase from the spectrum and compare without free parameters (P-12).

**Strongest reading.** The temperature dependence can be described by two LK-like terms with different masses and a relative phase. Their identification as the two Zeeman branches is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c–e, supplementary section 5; reviewer refit of deposited Fig. 4c data
- **Would settle it:** Parameter-free prediction of the amplitude curves from a spectrum that also gives the extremum fields.
- **Summary:** A two-term fit works; its origin in reentrant levels is not shown.

### D-03: LK damping formula

**Claim (verbatim).** "Each amplitude component follows an independent LK behavior, i.e., a↑ (B, T ) ∝ χ↑ / sinh(χ↑ ) and a↓ (T, B) ∝ χ↓ / sinh(χ↓ ), where χ↑/↓ = 2π 2 kB T B/(ℏem↑/↓ )" (p. 10)

**Internal evidence.** As printed, with B in the numerator and m in the denominator, χ is not dimensionless. The correct form is χ = 2π²kBTm/(ħeB). Supplementary Eq. 25 repeats the error. With the correct form, the paper's reported masses and phases reproduce its plotted fit curves to within 3% of the maximum amplitude, so the fit used the right one.

**Literature.** Standard LK theory.

**Alternatives.** None.

**Standard practice.** Dimensional check (P-7).

**Strongest reading.** The analysis is right; the equation is misprinted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10; supplementary section 4
- **Would settle it:** Correct the equation.
- **Summary:** Printed χ is dimensionally wrong; the numbers used the correct form.

### D-04: Two distinct masses, both increasing with field

**Claim (verbatim).** "The extracted masses m1 and m2 are distinct and both increase with magnetic field" (pp. 10–11)

**Internal evidence.** Refits of the deposited amplitudes reproduce the reported pairs at 1.5 (labelled 1.7), 2.7, 20 (21) and 35 T. At 0.8 T my best fit gives 0.019 and 0.004 me against 0.015 and 0.005 me reported, with masses exchanged in size, and at 35 T a solution with m = 1.4 me fits nearly as well. The heavier mass has errors up to 43%.

**Literature.** No independent values for this sample.

**Alternatives.** Because the temperature scale of the damping hardly changes between 0.8 and 35 T, a fitted m must rise roughly in proportion to B.

**Standard practice.** Correlations between the five parameters and alternative minima reported (P-12).

**Strongest reading.** From about 1.5 T upward the fitted effective masses rise with field; the lowest field is not well determined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** reviewer refit of deposited Fig. 4c data
- **Would settle it:** Parameter covariance and profile likelihood for each field.
- **Summary:** The trend reproduces above 1.5 T; the fit is weakly determined at the extremes.

### D-05: Field-driven mass enhancement signals band flattening

**Claim (verbatim).** "including the field-driven enhancement of the effective mass that signals band flattening" (Conclusion)

**Internal evidence.** The Dirac model used here has no band flattening: its mass is m = (EF ± gµBB/2)/v², which changes because the Zeeman shift moves EF relative to the level, not because the dispersion flattens. Numerically it gives about 0.10 me at low field and 0.57 and 0.37 me (magnitudes) at 35 T. The fits give 0.005 and 0.015 me at 0.8 T, some 7 to 20 times below the model. Supplementary Fig. S5b shows the mismatch and calls the agreement qualitative. With m = 0.10 me the damping at 0.8 T and 10 K would be about 4 × 10⁻⁷, yet oscillation amplitudes are reported there to 35 K and above.

**Literature.** Ref. 35 also reports a large field-induced mass enhancement and reads it as band flattening [C-004]; it attributes it to a Rashba-split band, not this Dirac model.

**Alternatives.** A damping temperature that is nearly field independent for any reason (D-04) appears as m ∝ B.

**Standard practice.** Masses compared with the model's values (P-12, P-6).

**Strongest reading.** Fitted LK masses increase with field in this analysis. Band flattening is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d, supplementary Fig. S5; C-004
- **Would settle it:** Independent mass or dispersion measurement in field, for example magneto-optics.
- **Summary:** The stated model has no flattening and predicts much larger low-field masses.

### D-06: The phase offset increases with field, as the model predicts

**Claim (verbatim).** "The phase offset ϕ also increases with field (Figure 4e), consistent with the LL calculation (Figure 3b and c) where the phase difference between successive LL crossing increases with field." (p. 11)

**Internal evidence.** Two points. (1) Eq. 6 depends on ϕ only through cos ϕ, so ϕ and 2π − ϕ are indistinguishable. The deposited ϕ/2 values are 1.24, 1.21, 1.28 rad below 3 T and 1.90, 2.00 rad at 20 and 35 T. Moved to the same branch the last two are 1.24 and 1.14 rad: the same as, or below, the low-field values. Fits started over both branches give the same curves. (2) In the paper's model the offset between spin branches is the difference of supplementary Eq. 11 for s = ±1, gµBEF/(eħv²), a constant (about 1.4 cycles) that does not depend on field.

**Literature.** Not applicable.

**Alternatives.** The apparent step is a choice of branch.

**Standard practice.** Identifiability stated (P-12).

**Strongest reading.** The data are compatible with a field-independent offset.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 6, supplementary Eq. 11; source data Fig. 4d, e
- **Would settle it:** Fits with ϕ restricted to [0, π].
- **Summary:** The step in ϕ is a branch ambiguity, and the model predicts no field dependence.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05
- Registry changes made in this phase: none
