# Group B: Measurement and data reduction

### B-01: marker has no effect

**Claim (verbatim).** "These tests demonstrated that the marker did not cause changes in the membrane response, dielectric strength, and even breakdown field." (Sec. 3.1)

**Internal evidence.** No data, sample number or resolution is given for these tests.

**Literature.** None cited.

**Alternatives.** Dried marker dots could stiffen the film locally; nothing shown bounds this.

**Standard practice.** P-4: show the comparison with and without marker.

**Strongest reading.** The authors report such tests; the reader cannot assess them. The speckle covers a small area fraction in Fig. 2, so a large effect is not expected.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.1
- **Would settle it:** Report the with/without-marker measurements.
- **Summary:** No data are shown for the marker verification tests.

### B-02: voltages below breakdown and loss of tension

**Check.** Data to 7 kV vary smoothly. The review's neo-Hookean solution with the measured λe = 1.121 leaves the disk Cauchy stress at 0.89 of its prestretch value, so the disk stays in tension (model-dependent).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3.2, Fig. 6
- **Summary:** Data and a stress estimate agree with the statement.

### B-03: radial displacement

**Claim (verbatim).** "The measured displacement is essentially radial" (Abstract)

**Internal evidence.** Fig. 4: u_r/u near 1 and u_θ/u mostly near zero over the interior; departures at the centre and rim, where u is small. The centre is fitted from the same data (Eq. 12), which removes translation but cannot make a non-radial field radial.

**Literature.** Not needed.

**Alternatives.** A broad black strip, apparently an electrode lead, crosses the membrane in Fig. 2 and is not mentioned; Figs. 3-4 show straight-edged patches that may be interpolation over it (hypothesis). Its effect on the rest of the field is small in Fig. 4.

**Standard practice.** P-11: no static-pair noise floor.

**Strongest reading.** As written, for the analysed region.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Tangential component is small over the interior.

### B-04: near-homogeneous disk deformation

**Claim (verbatim).** "the deformation inside the coated disk is nearly homogeneous." (Abstract)

**Internal evidence.** Homogeneity means u_r = (λe−1) r0. The review read the annular means of Fig. 5: they depart from the model line by +1.7 px at r0 = 171 px and −1.6 px at the edge (peak 26 px), and lie about 1.4 px above it from 40 to 140 px. u_r/r0 falls from 0.16 at 24 px to 0.13 at 134-180 px and 0.12 near 200 px; adjacent-bin slopes are about 0.15 between 24 and 43 px and 0.11 between 107 and 134 px. At the innermost bin u_r = 1.7 ± 1.0 px, where it should vanish.

**Literature.** Not needed.

**Alternatives.** The offset may come from the centre fit, DIC noise, the lead strip or wrinkling; nothing in the paper separates these.

**Standard practice.** P-6, P-11: show the strain field or fit residuals.

**Strongest reading.** Homogeneous to roughly ±15% in u_r/r0 beyond the two innermost bins and about 6% of the peak displacement, which is compatible with "nearly".

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6
- **Summary:** Deviations from a uniform stretch are about 6% of peak displacement; an unexplained near-centre offset remains.

### B-05: electrode stretch 1.121

**Claim (verbatim).** "In the region r0 < 2/3re0 for the 7000 V experiment the measured stretch ratio is λe ≈ 1.121." (Sec. 4)

**Internal evidence.** The fit is not described. Least squares on the Fig. 5 annular means below 151 px gives slope 0.124 with a free intercept (1.1 px) and 0.135 through the origin. The model then uses zero intercept. The quoted 1.121 is near the free-intercept value.

**Literature.** None.

**Alternatives.** A centre or rigid-motion error could produce the intercept.

**Standard practice.** P-2, P-6: state the fit and its uncertainty.

**Strongest reading.** λe − 1 ≈ 0.12-0.135, depending on an unstated choice. Through the Eq. (14) formula, 1.135 would lower the 7 kV bound by about 6%, so the bound stays a bound near 8 kPa or slightly below.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, Sec. 4
- **Would settle it:** State the fit, intercept and uncertainty.
- **Summary:** The value depends on an undescribed fit with a non-zero intercept (slope 0.124 free, 0.135 through origin).

### B-06: where relative scatter is large

**Claim (verbatim).** "Only in the outer passive ring, as r0 → ro and ur itself becomes small, do the relative variations become large." (Sec. 4)

**Internal evidence.** Read from Fig. 5: SD/mean is 0.57 at r0 = 6 px, 0.28 at 15 px and 0.17 at 24 px, all in the coated disk. In the outer ring it is 0.21-0.66 and above 1 in the last bin. Near the electrode edge it is about 0.10, as the text says.

**Literature.** Not needed.

**Alternatives.** Centre uncertainty explains large relative scatter near r0 = 0.

**Standard practice.** P-7.

**Strongest reading.** Relative scatter is large wherever u_r is small: at the centre and at the rim.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Would settle it:** Reword the sentence.
- **Summary:** Fig. 5 shows 57% and 28% relative scatter in the innermost bins, not only in the outer ring.

### B-07: insensitivity to bin number

**Check.** No comparison between bin numbers is shown. P-6. It does not affect a conclusion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 4
- **Would settle it:** Show means for two or three N.
- **Summary:** Asserted without showing the comparison.

### B-08: other voltages scale with voltage

**Claim (verbatim).** "The clouds recorded at the other voltages have the same shape as the 7000 V field, scaled with the applied voltage." (Sec. 4)

**Internal evidence.** Only annular means are shown (Fig. 6). Their peaks are about 0.027, 0.047, 0.074 and 0.115 for 4-7 kV: a ratio of 4.3 from 4 to 7 kV, against 1.75 for V and 3.06 for V². Shapes are qualitatively similar.

**Literature.** Maxwell stress is quadratic in voltage, plus thinning at constant voltage.

**Alternatives.** "Scaled with" may mean only "growing with".

**Standard practice.** P-7.

**Strongest reading.** The mean profiles have similar shape and grow steeply, faster than V², with voltage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Plot normalised profiles.
- **Summary:** Similar shape, but the amplitude is not proportional to voltage (factor 4.3 from 4 to 7 kV).

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
