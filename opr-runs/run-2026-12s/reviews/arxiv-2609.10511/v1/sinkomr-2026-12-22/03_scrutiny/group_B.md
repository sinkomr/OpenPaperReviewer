# Group B: measured magnetoresistance

### B-01: positive magnetoresistance

**Claim (verbatim).** "We report the observation of positive magnetoresistance in high-mobility GaAs Corbino devices." (Abstract)

**Internal evidence.** R rises by up to about 650 ohm between 0 and 0.2 T (Fig. 2c), far above the trace noise.

**Literature.** A positive B^2 magnetoresistance is expected for any Corbino disk, diffusive or viscous [C-003]; the paper says so.

**Alternatives.** A field-dependent contact resistance could add to it (see E-02); it cannot plausibly remove it, since the Ohmic Corbino term alone is of the observed size.

**Standard practice.** Two devices per radius (P-9).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2, Fig. 3
- **Summary:** Large positive magnetoresistance is evident in every trace of Fig. 2.

### B-02: quadratic in B to 0.2 T

**Claim (verbatim).** "over the entire low-field range used in our measurements, up to B = 0.2 T, the magnetoresistance follows a purely quadratic magnetic-field dependence." (Sec. II, p. 4)

**Internal evidence.** The traces in the vector graphics of Fig. 2 are convex in B^2 at low T. Lowest-temperature trace, local slope for B^2 < 0.0025 T^2 and for 0.02-0.03 T^2: 11 um 5.4 and 7.0 kohm/T^2; 12 um 7.0 and 9.0; 18 um 14.9 and 16.6. The departure from a straight-line fit reaches 5 ohm on a signal of 260-650 ohm. The curvature weakens with T and is below about 2 percent at 60 K. No residuals or fit range are reported.

**Literature.** A field-independent viscosity predicts an exact parabola; a field-dependent one [C-001] predicts upward curvature in B^2 at low T, as seen (C-05).

**Alternatives.** Another low-field effect or a field-dependent contact term could also curve the traces.

**Standard practice.** Residuals from the B^2 fit, and alpha from more than one field window.

**Strongest reading.** R(B) is close to quadratic up to 0.2 T (within about 2 percent of the field-induced change), exactly so at high T; at low T the coefficient rises with field by up to about 30 percent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-001
- **Would settle it:** Report alpha in field windows up to 0.05, 0.1 and 0.2 T with residuals.
- **Summary:** Not purely quadratic: low-temperature traces in Fig. 2 curve upward in B^2, the local slope rising by up to about 30 percent; high-temperature traces are straight.

### B-03: temperature and radius trends of alpha

**Claim (verbatim).** "The coefficient α decreases strongly with increasing temperature. In addition, α becomes smaller as the outer radius Rb is reduced." (Sec. II, p. 4)

**Internal evidence.** Fig. 3: alpha(18 um) falls from about 16.4 to 5.3 kohm/T^2 between 7 and 60 K; at 10 K the three radii give about 15.2, 8.2 and 6.7 kohm/T^2.

**Literature.** Both follow already from the Ohmic Corbino formula, B^2 ln(Rb/Ra)/(2 pi rho0 (ns e)^2) [C-003].

**Alternatives.** The trends alone do not discriminate viscous from Ohmic transport.

**Standard practice.** Two devices per radius.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Both trends are plain in Fig. 3 for all six devices.

### B-04: two samples per radius

**Check.** Fig. 3 pairs agree to about 4 percent or better, with distinct point values, so they are distinct data sets.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Six series appear in Fig. 3; pairs agree within a few percent.

### B-05: nonmonotonic zero-field R

**Claim (verbatim).** "At zero magnetic field, the resistance exhibits a nonmonotonic temperature dependence. At low temperatures, the resistance decreases slightly with increasing temperature" (Sec. II, p. 4)

**Internal evidence.** Fig. 2c: intercept about 382 ohm at the lowest temperature, about 354 ohm at the minimum and about 357 ohm at intermediate and high temperature (+/-5 ohm). No R(T, B=0) plot is given, so the shape has to be read from crowded intercepts.

**Alternatives.** Temperature dependence of the contact resistance (see B-06).

**Standard practice.** An R(T) plot at B = 0 would be normal (P-5).

**Strongest reading.** The two-terminal zero-field resistance varies by tens of ohms and not monotonically.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Summary:** Fig. 2c intercepts fall from about 382 to 354 ohm and panels a, b turn upward at high T.

### B-06: zero-field drop attributed to Gurzhi effect

**Claim (verbatim).** "which is qualitatively consistent with the Gurzhi effect." (Sec. II, p. 4)

**Internal evidence.** The annulus resistance rho0 ln(Rb/Ra)/2pi is 0.8 ohm at 4.2 K and about 4 ohm at 60 K for Rb = 18 um, yet Fig. 2c drops by about 28 ohm. The paper (pp. 1-2) places viscous voltage drops at the contacts; this review's estimate of that drop from dissipation in potential flow, eta (1/Ra^2 - 1/Rb^2)/(pi ns^2 e^2), is about 0.4 ohm with the paper's viscosity at 10 K.

**Literature.** Reviews of the Corbino geometry place the viscous voltage drop at the metal contacts [C-007].

**Alternatives.** A temperature-dependent contact (interface) resistance, which dominates the two-terminal signal.

**Standard practice.** A four-terminal or multi-radius separation of contact and bulk parts would be needed.

**Strongest reading.** The two-terminal resistance decreases at low T; its origin is in the contacts or interfaces, and may or may not be hydrodynamic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; Sec. II, p. 4; Sec. I, p. 2; C-007
- **Would settle it:** Measure R(T, B=0) in a multiterminal Corbino device, or extrapolate R(T) against ln(Rb/Ra).
- **Summary:** The sign matches, but the drop (about 28 ohm) is far beyond the annulus resistance or an estimated viscous contact drop below 1 ohm, so the data do not show a Gurzhi effect.

### B-07: relative magnetoresistance

**Claim (verbatim).** "Assuming that the resistance of the two-dimensional electron gas in the Corbino annulus is comparable to that of the bulk Hall-bar samples ... the relative magnetoresistance can be estimated to be as large as ∆R/R0 ∼ 104 %." (Sec. II, p. 4)

**Internal evidence.** alpha B^2 at 0.2 T: 16e3 x 0.04 = 640 ohm (18 um), over R0 = 0.8 ohm = 8e4 %; 11 um: 270 ohm over 0.43 ohm = 6e4 %.

**Strongest reading.** The relative magnetoresistance of the annulus is of order 10^4 to 10^5 percent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2, Fig. 3; Sec. II, p. 4
- **Would settle it:** State the temperature, device and field used.
- **Summary:** Fig. 2 and the stated R0 give roughly 6e4 to 8e4 percent, nearer 10^5 percent.

### B-08: alpha against Rb

**Check.** At 10 K alpha = 6.7, 8.2, 15.2 kohm/T^2 at Rb = 11, 12, 18 um: slopes 1.4 and 1.2 per um. It is affine, not proportional, and three radii cannot distinguish this from ln(Rb/Ra) well; 'approximately' covers it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Three radii give slopes of about 1.4 and 1.2 kohm/T^2 per um at 10 K.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
