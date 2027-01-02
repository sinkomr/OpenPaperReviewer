# Group D: Hall response

### D-01: The traces are linear at high field

**Check.** Fig. 3a shows straight lines of negative slope over ±9 T. The units of the ordinate are questioned under D-05, which does not affect linearity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Summary:** The traces are linear at high field.

### D-02: A feature is plotted, but its size conflicts with Figs. 2a and 3a and processing is unstated

**Claim (verbatim).** "An unconventional low-field Hall response also emerges below approximately 20 K." (Abstract; Sec. 2.4, Fig. 3b)

**Internal evidence.** Fig. 3b shows an odd-in-field low-field feature at 2–10 K that shrinks on warming; no data between 10 and 20 K are shown enlarged. Its size is not credible as plotted: ±28 mΩ·cm at 0.2 T and 2 K is about 23 times ρxx(2 K) = 1.23 mΩ·cm (Hall angle near 88°), and about six times the whole Hall signal at 9 T in Fig. 3a, where no such excursion appears. The plotted traces return to zero at ±1 T, so a background was evidently removed; this is not stated, nor is antisymmetrisation.

**Literature.** No outside source needed.

**Alternatives.** Mixing of the longitudinal cusp or contact misalignment into the Hall voltage, imperfect antisymmetrisation, field-sweep hysteresis near zero field, background subtraction, two-carrier transport. None is excluded by a control.

**Standard practice.** Raw ρxy for both sweep directions and both field polarities, antisymmetrised, with swapped contacts (P-5, P-7).

**Strongest reading.** A low-field nonlinearity is present in the Hall channel below about 10 K; its magnitude and intrinsic origin are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 3a, Fig. 3b
- **Would settle it:** Raw antisymmetrised Hall data with correct units, on a second contact configuration.
- **Summary:** A feature is plotted, but its size conflicts with Figs. 2a and 3a and processing is unstated.

### D-03: The exclusion of two-band transport is asserted, not shown

**Check.** No two-band fit is shown. A two-carrier model can give a peak and dip once a high-field line is subtracted; the peak moving to lower field on warming would then need mobility rising with temperature, which argues for the authors, but only a fit can decide.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, no two-band fit in any figure
- **Would settle it:** The two-band fit to σxy with residuals.
- **Summary:** The exclusion of two-band transport is asserted, not shown.

### D-04: No magnetic order or spin texture is measured

**Claim (verbatim).** "This eventually results in a topological Hall signal in the ultra-low-field limit [62–64]." (Sec. 2.4, p. 7; Sec. 4)

**Internal evidence.** The argument is that a small magnetic field acts like a proximitised ferromagnet and that the surface termination acts as an effective Dzyaloshinskii–Moriya interaction. No magnetisation measurement, local moment or imaging of spin texture is reported; no estimate of the Hall signal from a surface texture in a millimetre-thick metallic crystal is given.

**Literature.** The cited precedents concern topological-insulator/magnet heterostructures (ref. [62] title) and were not opened in this review.

**Alternatives.** All the alternatives under D-02.

**Reply considered.** Sec. 4 words the spin-texture mechanism conditionally ("can", "possibly"), but Sec. 2.4 states that it results in a topological Hall signal, and Sec. 4 offers it as an effect of dual topology seen in transport.

**Standard practice.** Magnetometry and elimination of measurement artefacts (P-6).

**Strongest reading.** Nothing beyond the low-field nonlinearity of D-02.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.4, Sec. 4
- **Would settle it:** Magnetisation data showing moments or texture, after artefacts are excluded.
- **Summary:** No magnetic order or spin texture is measured.

### D-05: Fig. 3a and Fig. 3c disagree in scale and temperature trend

**Claim (verbatim).** "The carrier density remains nearly constant over a wide temperature range, exhibiting only a modest reduction at room temperature." (Sec. 2.4, p. 7, Fig. 3c)

**Internal evidence.** n = B/(e ρxy). Fig. 3c gives 5×10²⁰ cm⁻³, which requires |ρxy(9 T)| = 0.011 mΩ·cm. Fig. 3a shows about 4.6 mΩ·cm, which gives 1.2×10¹⁸ cm⁻³: a factor of about 400. At 300 K the trace in Fig. 3a is shallower (about 2.9 mΩ·cm), which means a larger n (1.9×10¹⁸ cm⁻³), while Fig. 3c shows n lower at 300 K (3.1×10²⁰ cm⁻³). The sign of the carriers is not stated.

**Literature.** No outside source needed.

**Alternatives.** A unit error in Fig. 3a would remove the factor in magnitude only if the axis were µΩ·cm and then leaves a factor of about 2; it does not remove the opposite temperature trend (taking the shallow trace as 300 K from its legend colour). The 10 K and 300 K colours are similar; if it were 10 K, it would still conflict with the flat Fig. 3c value at 10 K.

**Standard practice.** Consistent units and recomputable n (P-12).

**Strongest reading.** Not determinable from the figures.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Fig. 3c
- **Would settle it:** Corrected Fig. 3 with sample thickness and R_H at each temperature.
- **Summary:** Fig. 3a and Fig. 3c disagree in scale and temperature trend.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
