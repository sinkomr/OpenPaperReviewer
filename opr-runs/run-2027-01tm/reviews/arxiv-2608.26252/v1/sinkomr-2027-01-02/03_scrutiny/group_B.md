# Phase 3: Group B, Main magnetotransport

### B-01: C = −6 state from neutrality

**Claim (verbatim).** "we observe a field-induced Chern gap with Chern number C = −6 emanating from charge neutrality" (Abstract; p. 3, Fig. 2A)

**Internal evidence.** The Rxx minimum in Fig. 2A runs from ν = 0 to about −0.62 at 8 T. n = 6eB/h gives 1.16×10¹² cm⁻² at 8 T, and with n_s = 1.86×10¹² cm⁻² this is ν = −0.62, as read. The same line appears in Figs. 3E, S7, S8 and S9, and Rxx falls to about 100 Ω with Ryx near −h/6e².

**Literature.** The Středa relation is the standard identification.

**Alternatives.** A Landau level of a Dirac-like neutrality point would also follow a Středa line; the paper's claim does not exclude that description, and Landau levels emanating from neutrality are what the Hofstadter calculation contains.

**Standard practice.** A slope fit plus concurrent Rxx and Ryx is the usual standard, and is met. The ±0.02 on the slope has no stated capacitance-calibration term (P-5).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2A–C; Fig. S7
- **Summary:** Fan slope, Rxx minimum and Hall value agree on C = −6.

### B-02: Hall quantization to 2%

**Claim (verbatim).** "in this gap, the Hall resistance is quantized to within 2% of the expected value, −h/6e2 , at 4.6 K." (Abstract; p. 3, Fig. 2C; p. 1)

**Internal evidence.** The claim rests on the Hall signal as measured at one field polarity (Fig. 2C). There it is at most 2.4% from −h/6e² (−0.1706 h/e² near 3.5 T), 2.0 to 2.4% from about 3.5 to 5 T, and inside 2% below about 3.3 T and above about 5.3 T. The paper's own field-antisymmetrized data, Fig. S7D, removes longitudinal admixture and reads −0.172 to −0.174 h/e² from 3 to 7 T and −0.171 at 8 T, that is 2.8 to 4.2% from −h/6e² between 3 and 8 T, below the gray ±2% band at all fields above about 2.3 T. Sec. S5 says antisymmetrized values exceed raw by 60 to 125 Ω, which agrees with the figures (about 90 Ω at 5 T).

**Literature.** Not needed; this is the paper's own data.

**Alternatives.** A gain or calibration error of a few percent could account for the offset (Sec. S5 suggests this), but then the 2% agreement of the raw data is not established either (B-04, C-03).

**Standard practice.** The Hall resistance is normally quoted after antisymmetrization in B, with an instrument uncertainty (P-23, P-5). No uncertainty is given.

**Strongest reading.** Raw Ryx is within about 2.4% of −h/6e² over the plotted gap; after antisymmetrization it is within about 4%; the value is consistent with C = −6 and with no neighbouring even integer.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S7D; Fig. 2C; Sec. S5
- **Would settle it:** Calibration of the current and voltage chain against a known resistor, with antisymmetrized Ryx and its error budget.
- **Summary:** Holds within about 4%: antisymmetrized data deviate 2.8 to 4.2% at 3 to 8 T; raw data up to 2.4%.

### B-03: Středa slope

**Check.** The slope read from Fig. 2A matches C = −6 to the reading precision. The ±0.02 (0.3%) is evidently a fit error: the gate capacitance calibration is not given (Sec. S1 assumes ε_BN = 3, no thicknesses) and the full-filling density of the same device carries 2.3% (Sec. S2). The identification of the integer is unaffected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A; Sec. S1, S2
- **Summary:** Integer identification holds; the quoted error omits calibration.

### B-04: Values along the gap, raw data

**Check.** Fig. 2B sits at about 100 Ω above 5 T. Raw Ryx in Fig. 2C is within 2% above about 5.3 T and reaches about 0.1% near 8 T, so the sentence holds for the unsymmetrized curves it cites. What the antisymmetrized data show is judged under B-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2B, C
- **Summary:** True of the raw curves at high field.

### B-05: Position of C = −6 in D and E

**Claim (verbatim).** "vertical dashed red lines indicate ν where C = −6 is expected for the given magnetic field." (Fig. 2 caption, p. 3)

**Internal evidence.** C = −6 requires n = 6eB/h. With 4n_s = 7.45×10¹² cm⁻²: at 3 T, n = 4.35×10¹¹ cm⁻², ν = −0.23; at 5.5 T, n = 7.98×10¹¹ cm⁻², ν = −0.43. Fig. 2A agrees with these. The red lines and the Fig. S6 labels are at ν = −0.13 (3 T) and ν = −0.83 (5.5 T), off by +0.10 and −0.40. In Fig. 2D, ν = −0.23 is near a local maximum of Rxx, between minima at −0.13 and −0.31. A single charge-neutrality offset from the separate cool-down cannot fix both: the two lines are 0.70 apart where C = −6 requires 0.20.

**Literature.** Not needed.

**Alternatives.** A wrong ν axis, a wrong field label, or data from a different gap would each produce this. The paper does not say which.

**Standard practice.** State the neutrality point and gate calibration of each cool-down (P-5).

**Strongest reading.** Both panels show thermally suppressed Rxx minima at the marked densities; that they lie on the C = −6 trajectory is not shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2A, D, E; Fig. S6; p. 3 (density)
- **Would settle it:** Rxx(ν, B) fan from the same cool-down as the temperature series, with the extraction densities marked.
- **Summary:** The marked densities do not lie where C = −6 falls at 3 T and 5.5 T.

### B-06: Arrhenius gaps

**Claim (verbatim).** "The state is thermally activated, with Arrhenius gaps that increase from 1.17 ± 0.04 meV at 3 T to 4.86 ± 0.05 meV at 5.5 T (Figs. 2D, E and Fig. S6)." (Magnetotransport, p. 3; Sec. S5)

**Internal evidence.** The fits are made at the densities of B-05, which are not where C = −6 falls, so the values are not shown to be gaps of that state. Separately, at 3 T the fitted points span Rxx of about 430 to 1500 Ω (half a decade) with Δ/2kBT from about 0.6 to 2, Rxx saturating near 125 Ω below 1.5 K; at 5.5 T the lowest points fall below the fit and turn negative below 5 K. The fit range was chosen by hand and the errors are fit errors.

**Literature.** Not needed.

**Alternatives.** Parallel conduction, probe mixing (Rxx < 0) or a different gap can each give activated-looking Rxx over a short range.

**Standard practice.** A decade or more in Rxx and a fit-range study, on symmetrized data (P-25).

**Strongest reading.** Rxx at the marked densities falls on warming-to-cooling with an activation scale of order 1 meV at 3 T and several meV at 5.5 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-05
- **Basis:** paper: Fig. 2D, E; Fig. S6; p. 3
- **Would settle it:** Arrhenius analysis at densities verified to lie on the C = −6 line, with fit-range variation.
- **Summary:** Fitted densities are off the C = −6 trajectory, and the 3 T window is narrow.

### B-07: Upper ν axis of Fig. 2B, C

**Claim (verbatim).** "(B,C) Rxx (B) and Ryx (C) interpolated along the dip in Rxx of (A)." (Fig. 2 caption, p. 3)

**Internal evidence.** The upper ν axis puts ν = 0 at 2.46 T and ν = −0.5 at about 5.9 T, a slope near −0.145 per tesla. The C = −6 line of Fig. 2A has −0.078 per tesla, giving ν ≈ −0.19 at 2.5 T and −0.46 at 5.9 T. The curves plotted against B agree with Figs. S7C, D in form, so the interpolation itself is not in question.

**Literature.** Not needed.

**Alternatives.** A mis-set secondary axis.

**Standard practice.** Axes that agree with the fan (P-17).

**Strongest reading.** The curves against B are interpolations along the dip; the ν labels on top are wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2A, B, C
- **Would settle it:** Corrected axis.
- **Summary:** The secondary filling axis disagrees with Fig. 2A by nearly a factor of two in slope.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-05, B-06
- Registry changes made in this phase: none
