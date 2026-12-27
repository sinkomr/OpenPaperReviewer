# Group D: Second harmonic and current dependence

### D-01: The 2f maps plotted as A cos φ

**Claim (verbatim).** "(d) A cos φ for the second-harmonic frequency (2 f -component)." (Fig. 3 caption)

**Internal evidence.** The paper defines T = A sin(2π f' t + φ) with φ relative to the current I0 sin(2π f t). Its Eq. 8 gives a Joule term proportional to 1 - cos(4π f t), whose oscillating part is sin(4π f t - 90 deg). So φ = -90 deg and A cos φ = 0 with no thermal lag; a lag δ gives -A sin δ, which is zero or negative. Fig. 3d and Fig. 4f-j show large positive values, up to about +6 K and more. The plotted quantity or the phase reference differs from the one defined.

**Literature.** Not needed: trigonometry on the paper's own definitions.

**Alternatives.** A cosine or sign-inverted reference in the 2f channel, or plotting amplitude A, would give positive values. Any of these keeps the physical reading.

**Standard practice.** State the phase reference for each harmonic (P-9).

**Strongest reading.** The maps show the size of the in-phase-with-power temperature oscillation, under a different convention than stated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 definition; Eq. 8; Figs. 3d, 4f-j
- **Would settle it:** State the reference waveform used for the 2f demodulation and show the phase image.
- **Summary:** With the stated definitions the Joule A cos φ cannot be positive.

### D-02: 2f image is Joule heating

**Check.** Uniform heating of crystal and clips that grows roughly as current squared (Fig. 4l) is what Joule heating does. The labelling problem is D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Spatial pattern and scaling fit Joule heating.

### D-03: Contact resistance explains the FEM shortfall

**Claim (verbatim).** "the temperature increase is small, which may originate from a contact resistance between the copper clip and the crystal, which has not been accounted for here." (p. 4)

**Internal evidence.** The FEM 2f amplitude is about 1-1.3 K (colour reading, Fig. 3e) against about 6-7 K measured, a factor of about five. No contact resistance is measured or modelled. In Fig. 3d the crystal is hottest and no hot spot marks the contacts, which does not obviously favour the explanation. The Fig. 1b caption calls the clips "low-contact-resistance copper clips".

**Literature.** Not needed.

**Alternatives.** Wrong crystal thickness or cross-section in the model, heat-transfer coefficient, heat capacity, or emissivity and phase calibration of the camera could each change the amplitude. None is examined.

**Standard practice.** Measure the two-terminal resistance and put it in the model (P-12).

**Strongest reading.** A possible cause, not shown to be the cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, e; Fig. 1 caption
- **Would settle it:** A four-terminal and two-terminal resistance measurement and a FEM run with the difference included.
- **Summary:** A factor of about five is assigned to an unmeasured quantity.

### D-04: Linear and quadratic current dependence

**Claim (verbatim).** "The f and 2 f data are attributable to the Peltier and Joule effects, and as expected, exhibit roughly linear and quadratic dependencies on current, respectively." (p. 4)

**Internal evidence.** Plotted values (vector graphics) at 0.6-3 A: f: 0.031, 0.118, 0.186, 0.261, 0.380 K. The ratio ΔT/I rises from 0.051 to 0.127 K/A; a free line has slope 0.14 K/A and intercept -0.057 K, where a Peltier signal must pass through zero. 2f: ΔT/I^2 = 0.91, 0.75, 0.99, 0.74, 0.71 K/A^2; the 1.8 A point sits 0.8 K above the curve. Each current has one value, with no error bar or repeat.

**Literature.** Not needed.

**Alternatives.** The backgrounds of C-03 can shift the f values; heating changes material constants at high current.

**Standard practice.** Error bars or repeats, and a background-subtracted series (P-7, P-9).

**Strongest reading.** Both signals increase with current, roughly as expected at the highest currents; strict proportionality at f is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 4k, 4l
- **Would settle it:** Repeated current sweeps with background removal and error bars.
- **Summary:** The f data miss proportionality and one 2f point is well off; "roughly" covers only part.

### D-05: Printed RMSE of the f fit

**Claim (verbatim).** "RMSE = 0.055 K" (Fig. 4k)

**Internal evidence.** The drawn line has slope 0.114 K/A. Its residuals from the plotted points are -0.038, -0.019, -0.019, -0.013, +0.038 K, with RMSE 0.027 K, consistent with the printed R^2 = 0.948. The residual panel shows -0.075, -0.038, -0.038, -0.027, +0.075 K, exactly twice, and the printed RMSE is that of the doubled values. Fig. 4l is consistent.

**Literature.** Not needed.

**Alternatives.** A residual panel computed with a factor of two (for example a full difference against a half difference) would produce this.

**Standard practice.** Residuals should be data minus the drawn fit (P-6).

**Strongest reading.** The fit and R^2 are right; residual panel and RMSE are not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4k
- **Would settle it:** Replot the residual panel from the fitted line.
- **Summary:** Residuals and RMSE are twice what the plotted data and line give.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
