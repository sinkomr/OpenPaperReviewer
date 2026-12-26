# Group A: samples and measurement methods

### A-01: growth tuning for comparable films

**Check.** Table I: at nominal 50 nm the device A films have Rs 27.36 and 26.82 Ω/sq and the device B films 20.31 (wF) and 22.85 Ω/sq (wI), so resistivity (Rs d) is about 137 and 134 against 102 and 114 µΩ·cm. The stated aim of the tuning is clear; that it produced comparable films is not borne out in Rs. This matters when device is offered as the cause of a homogeneity difference (B-05).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** Report Tc, resistivity and thickness measured for films from both devices.
- **Summary:** Tuning is described, but 50 nm films from the two devices differ by 17–35 % in resistivity.

### A-02: Drude extraction with fast scattering

**Check.** Fig. 4(c) shows σ2 at 20 K far below σ1 (about 3×10² against 8×10³ Ω⁻¹cm⁻¹ near 10 cm⁻¹), so ωτ ≪ 1 holds, and σ1 is flat (Fig. 4b). Normal-state σ1 = 8.0×10³ Ω⁻¹cm⁻¹ × 50 nm gives 25 Ω/sq, matching DC Rs of D3 at 14.5 K (25.0).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The assumption is borne out by the 20 K conductivity.

### A-03: Rs from a Fabry–Pérot fit

**Claim (verbatim).** "By translating the wafer to access different positions, the Rs of this certain area is obtained using the Drude model by fitting the Fabry–Pérot oscillation." (Sec. III.A, p. 3)

**Internal evidence.** Fig. 1(c) inset shows the transmission for two points. The substrate gives a fringe period 1/(2nd) = 1/(2×3.44×0.0525 cm) ≈ 2.8 cm⁻¹, so the 9–10.5 cm⁻¹ window covers about half a period, one maximum. The absolute scale checks out: at a transmission maximum of this odd (quarter-wave) order T = 4n²/(1 + n² + Z0/Rs)²; with n = 3.44 and the read peak 0.065 this gives Rs ≈ 27 Ω/sq, close to the reported 26.8. The substrate thickness used, whether it is fitted, and any discretisation of the fitted value are not stated. The wC and wD histograms (Fig. 3a,b) have empty bins between tall ones, and Fig. 1(c) has repeated identical values, as a coarse parameter grid or rounding would give.

**Literature.** Pracht et al. state that the substrate parameters have to be determined beforehand [C-002].

**Alternatives.** Variation of substrate thickness across a wafer would enter the fit; nothing in the paper excludes it or gives its size. Because the maps reproduce after dicing and several wafers are flat to 0.6 %, it is not large for those.

**Standard practice.** A careful demonstration gives the substrate thickness treatment, fit parameters and repeatability (P-2, P-12, P-21).

**Strongest reading.** Rs maps at the level of a few per cent are obtained by this route; the fit is not described well enough to repeat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A, Fig. 1c, Fig. 3a,b; C-002
- **Would settle it:** The fit model, substrate-thickness treatment and fit resolution, with the raw spectra.
- **Summary:** Method works at the few-per-cent level, but substrate treatment and fit resolution are undisclosed.

### A-04: diced against on-wafer

**Claim (verbatim).** "The consistent deviation between the black (on-wafer) and red (post-dicing) data indicates the reliability of the measurement." (Sec. III.A, p. 3)

**Internal evidence.** Fig. 1(c): post-dicing minus on-wafer is about 0 (D5, D3), −1.1 (D4), +1.2 (D2) and +0.4 (D1) points, read ±0.3, against a total variation of about 10 points.

**Literature.** No outside source needed.

**Alternatives.** Both data sets use the same instrument and analysis, so a common systematic error would survive dicing.

**Standard practice.** A repeat measurement establishes repeatability; accuracy needs an independent method such as a four-point map (P-7).

**Strongest reading.** The position dependence is repeatable to about 1 point after dicing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** A four-probe Rs measurement on the same pieces at room temperature.
- **Summary:** Shows repeatability to about 1 point, not accuracy.

### A-05: Gaussian Tc and width

**Claim (verbatim).** "We take the center of the Gaussian distribution as Tc, and the full width of half maximum (FWHM) as the transition width" (Sec. III.B, p. 4)

**Internal evidence.** All three curves in Fig. 5(a) have a shoulder near 10 Ω/sq (read 7–11), so dRs/dT is not a single Gaussian. The inset bars are about twice the quoted FWHM in length (D3: 13.75–13.85 K against FWHM 0.05 K), so they appear to be ±FWHM.

**Literature.** No outside source needed.

**Alternatives.** Two regions with slightly different Tc, or contact geometry in the van der Pauw measurement, could give the shoulder.

**Standard practice.** Showing the derivative with its fit is usual (P-12).

**Strongest reading.** The quoted Tc marks the middle of each transition to about the width; the single width does not describe the two-step shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Would settle it:** The dRs/dT curves with their fits.
- **Summary:** Transitions have shoulders that a single Gaussian does not describe, and the shoulders are not mentioned.

## Group A summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
