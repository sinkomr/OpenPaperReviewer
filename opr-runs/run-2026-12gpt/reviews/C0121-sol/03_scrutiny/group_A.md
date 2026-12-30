## Group A: Device and boundary

### A-01: Nominal fabrication

**Check.** The schematic gives Nb→V→Ta and 40 repeats. Thickness sums to 120 nm. The nominal conducting cross-section is 30 µm × 120 nm = 3.6 × 10⁻⁸ cm². At 55.6 kA/cm² this gives 2.00 mA, plausible beside S2 at a different field. C-004 confirms the material family. Interdiffusion could change the realized profile. This is a process report. P-19. A layer map would matter for a structural inference. Device counts are absent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: PDF p2, Fig. 1a; C-004
- **Summary:** The stated process and nominal geometry are internally consistent.

### A-02: Stack inversion

**Check.** Inversion of the ideal repeat gives Ta/V/Nb. No cyclic shift restores the ABC order. This supports nominal polarity without quantifying chemical abruptness. P-15. A depth profile would quantify actual asymmetry.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: PDF p1, Fig. 1a
- **Summary:** The designed repeat breaks inversion.

### A-03: Operational midpoint

**Check.** Pages 2–3 specify a common target and distinguish interpolation from first samples above threshold. Fig. 3 repeats the criterion. C-047 uses a comparable field convention. A first crossing has finite grid bias. This is a protocol claim. P-9. Sweep steps needed for metrology.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: PDF p2–3, II; C-047
- **Summary:** A common nominal half-resistance rule is specified.

### A-04: Local square root

**Check.** At 3.4 K the plot gives about 0.28 ±0.03 T. A square root normalized there gives 0.18 T at 3.5 K, comparable to the points within roughly 0.03 T. C-041 Eq. 4 supplies the regime, C-001 unverified. A restricted near-transition comparison allows other models.   P-27. Fit residuals would refine it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: PDF p3, Fig. 1b; C-041
- **Summary:** A local square root describes the parallel trend.

### A-05: Departure on cooling

**Claim (verbatim).** "it gradually deviates from this behavior and approaches an approximately linear temperature dependence" (PDF p3, Fig. 1b)

**Internal evidence.** 0.95 × 3.57 K = 3.392 K. At 3.0 and 2.5 K the parallel series reads about 0.72 and 1.27 T (±0.05 T), giving a slope near −1.1 T/K. The near-transition extrapolation at 2.5 K gives about 0.70 T.

**Literature.** C-041 illustrates competing limits.

**Alternatives.** Other smooth crossovers could also look linear. The language already allows curvature.

**Standard practice.** P-15, P-16, P-27. Show residuals to assign a crossover temperature. The trend exceeds reading error.

**Strongest reading.** The parallel series departs toward a nearly straight segment.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: PDF p3, Fig. 1b; C-041
- **Summary:** The parallel series departs toward a nearly straight segment.

### A-06: Zero intercept

**Claim (verbatim).** "giving a Tc = 3.57 K at zero field" (PDF p2, Fig. 1b)

**Internal evidence.** Both branches converge at ≈3.56 ±0.03 K, also S10 low drive. The specified 3.57 K lies inside this range.

**Literature.** C-041 uses analogous midpoint extraction.

**Alternatives.** Temperature offsets can move the last digit.

**Standard practice.** P-15, P-16, P-27. Provide fit interval and thermometer uncertainty for precision.

**Strongest reading.** The graphical intercept agrees with the reported fit at plot precision.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: PDF p2, Fig. 1b; C-041
- **Summary:** The graphical intercept agrees with the reported fit at plot precision.

### A-07: Coherence scale

**Claim (verbatim).** "we estimate a zero-temperature GL coherence length of ξGL (0) = 12.7 nm" (PDF p3, Fig. 1b)

**Internal evidence.** With Φ0≈2.07×10⁻¹⁵ T m² and the perpendicular GL extrapolation, 12.7 nm requires Φ0/(2πξ²)≈2.04 T. Red line through ≈1.02 ±0.03 T at 1.8 K extrapolates to 2.06 ±0.07 T at 0 K using 3.57 K. This yields ≈12.6 ±0.2 nm from reading alone.

**Literature.** C-041 Eq. 3 supplies the perpendicular relation. C-001 unavailable.

**Alternatives.** Sentence follows parallel behavior. Parallel amplitude needs an effective thickness. Different ranges can change intercept.

**Standard practice.** P-15, P-16, P-27. Give slope, branch and covariance. Plot supports scale even without them.

**Strongest reading.** A GL length around 13 nm is recoverable under a perpendicular extrapolation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: PDF p3, Fig. 1b; C-041
- **Would settle it:** List fitted slope and parameter errors.
- **Summary:** A GL length around 13 nm is recoverable under a perpendicular extrapolation.

### A-08: Smooth anisotropic limit

**Check.** Eq. 2 inverts to the reciprocal square root of the sum of squared projections divided by squared endpoints. Smooth at zero and dimensionless, also C-041 Eq. 2 in the corresponding angle convention. P-27. Limiting expression only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: PDF p8, Eq2; C-041
- **Summary:** The quadratic limit is internally correct.

### A-09: Signed angular variable

**Claim (verbatim).** "the phenomenological interpolation formula proposed by Matsuoka et al." (PDF p8, Eq3)

**Internal evidence.** Substituting −90° and H=Hperp into Eq. 3 gives 1−2x. Eq. 1 gives −1. The plotted mirror cusp implies folding or absolute values.

**Literature.** C-041 Eq. 9 uses an absolute linear term with angle measured from the normal.

**Alternatives.** Restricting fits to positive angles and reflecting them works too.

**Standard practice.** P-15, P-16, P-27. Specify handling of negative angles for replication.

**Strongest reading.** The interpolation matches on the positive quadrant and extends by even reflection.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: PDF p8, Eq3; C-041
- **Would settle it:** Print magnitude bars on the linear term and state the implemented convention.
- **Summary:** The interpolation matches on the positive quadrant and extends by even reflection.

### A-10: Inner weight

**Claim (verbatim).** "yielding x = 0.99" (PDF p8, Fig. 1c Eq3)

**Internal evidence.** At 2 T, 1 T perpendicular scale and 2° tilt the normal ratio is about 0.07. A change of 0.1 in x changes the equation by only 0.0065, comparable to shifting the parallel intercept by ~7 mT.

**Literature.** C-041 Eq. 10 constrains x differently.

**Alternatives.** Endpoint and origin adjustment can trade against weight.

**Standard practice.** P-15, P-16, P-27. Publish parameter profiles. The red segment is visible.

**Strongest reading.** A fit close to the cusp limit is plausible, with precision unresolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: PDF p8, Fig. 1c Eq3; C-041
- **Would settle it:** Show weighted fit surface and residuals including x=1.
- **Summary:** A fit close to the cusp limit is plausible, with precision unresolved.

### A-11: Outer weight

**Claim (verbatim).** "yielding x = 0.81" (PDF p8, Fig. 1c Eq3)

**Internal evidence.** Fig. 1c gray track connects 1.02 ±0.02 T perpendicular to extrapolated 1.76 ±0.02 T. At 30°, 1.28 T gives normal ratio 0.63 and parallel 0.63. Eq. 3 gives 0.51+0.075+0.40≈0.99.

**Literature.** C-041 supplies form.

**Alternatives.** Other weights shift with fitted endpoints.

**Standard practice.** P-15, P-16, P-27. Provide outer fit covariance and window variation.

**Strongest reading.** The reported outer weight is consistent with the graph to coarse precision.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: PDF p8, Fig. 1c Eq3; C-041
- **Would settle it:** Give endpoints, residuals and uncertainty in x.
- **Summary:** The reported outer weight is consistent with the graph to coarse precision.

### A-12: Field convention

**Check.** SM I explicitly reports the applied field equivalent in tesla. Read as μ0H, this fixes the units. Internal induction could differ through screening, a separate issue for vortex identification. P-15. State demagnetization separately for local fields.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: PDF p8, SM I
- **Summary:** The applied-field reporting convention is clear.

## Group A summary

- Verdicts: 8 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-03, A-09
- Registry changes made in this phase: none

