# Scrutiny, group C: Diffusivity scale

### C-01: Isolated sphere shows the deficit

**Claim (verbatim).** "an isolated sphere shows the same deficit" (Abstract; Fig. 5)

**Internal evidence.** Lab Dx 0.102, video Dx 0.111 and video Dy 0.138 µm²/s are 0.43–0.58 of 0.239; lab Dy 0.242 shows no deficit.

**Literature.** No outside source is needed.

**Alternatives.** The lab Dy is not reproduced on the images, so that record is the likelier fault; the paper says so (p. 3, Fig. 5 caption, Discussion) and has not identified the cause.

**Standard practice.** A stuck-bead or stage-displacement calibration would say which value is right (P-3, P-4).

**Strongest reading.** At 23 °C the image-based values along both axes are low for a single sphere. Caveats: 'same' holds in size along x (0.111 against the pair's 0.098) more closely than along y (0.138), only 23 °C was tested, and one laboratory axis (0.242) matches water. All three are visible in the paper's text or figures, and the conclusion that the pair is not needed (C-02) stands.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 5a,b
- **Would settle it:** Calibration of both axes with a known displacement, and isolated-sphere runs at other temperatures.
- **Summary:** On the retracked images both axes are low for a lone sphere at 23 °C; the one value matching water (laboratory Dy, 0.242) is not reproduced on the images, which the paper states.

### C-02: Deficit not from the pair

**Claim (verbatim).** "not in the pair interaction." (Abstract (second half); Results, p. 3)

**Internal evidence.** Video Dx and Dy of a lone sphere are 0.46 and 0.58 of the water value (Fig. 5b).

**Literature.** No outside source is needed.

**Alternatives.** Pair hydrodynamics adds further reduction, which the claim does not deny.

**Standard practice.** The single-sphere control is the right one (P-4).

**Strongest reading.** The deficit in the single-sphere scale is present without a second sphere.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Summary:** A lone sphere already has a low diffusivity on the retracked images, so pair hydrodynamics is not needed to produce the deficit.

### C-03: Deficit attributed to the measurement

**Claim (verbatim).** "so the missing diffusivity scale originates in the measurement" (Abstract)

**Internal evidence.** The only step is that one sphere shows the deficit. The lab and video Dy differ by 1.75, so the measurement chain does have a fault. The Discussion says the viscosity and temperature are not established.

**Literature.** Wall coupling changes pair and single-sphere diffusion even at tens of radii; Dufresne et al. measured it with the height set and salt added [C-011].

**Alternatives.** Wall drag: the recalled Faxén series (not checked against a source here) gives D/D0 ≈ 0.43 for radius/height ≈ 0.9; no height is reported. Viscosity or temperature of the fluid: not measured. Pixel scale: see C-05.

**Standard practice.** Height above the walls, medium and pixel calibration are all absent (P-3, P-14).

**Authors' best reply.** 'Measurement' is contrasted with the pair interaction, and the Discussion says viscosity and temperature are not established (pp. 6-7). The abstract carries neither caveat, and wall drag is a physical effect of the surroundings that the paper does not mention.

**Strongest reading.** Part of the discrepancy lies outside the pair interaction, and at least one data record has an axis-dependent error; whether measurement or environment causes the deficit is open.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Discussion, pp. 6-7; Fig. 5; C-011
- **Would settle it:** Isolated-sphere D at several measured heights, with pixel scale from a stage micrometer and in-cell thermometry.
- **Summary:** An isolated sphere excludes the pair, not the sample or its surroundings: wall drag, viscosity and fluid temperature remain untested, as the Discussion partly concedes.

### C-04: Horizontal value as the calibration

**Check.** 0.102/0.239 = 0.43. Dx from file and video agree within errors, but the video Dy is also image-based. The quoted SD of 390 nm at 0.89 s implies D = 0.085, about 2 standard errors below 0.111.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; p. 3
- **Would settle it:** A calibrated known displacement on both axes.
- **Summary:** Two reductions agree on Dx, which is not an independent calibration; the image-based Dy gives 0.58.

### C-05: Pixel rescaling dismissed

**Claim (verbatim).** "Second, a single rescaling of the pixel size cannot remove it" (Results, p. 3)

**Internal evidence.** For lab values the factor 2.34 sends Dy to 0.57. For video values the factor 0.239/0.1245 = 1.92 gives Dx = 0.213±0.023 and Dy = 0.265±0.019, within 1.4 standard errors of 0.239. This corresponds to 68 nm per pixel instead of the nominal 49 nm.

**Literature.** No outside source is needed.

**Alternatives.** A wrong pixel scale, with a faulty lab Dy, is not excluded. It would also move every gap (by this factor, h becomes about 1.39h + 0.75 µm), so it is not a harmless rescaling. The authors could point to Table 1: D/D0 runs from 0.74 to 0.27 across the set points, which no single scale removes. That holds only if the set points are the fluid temperatures, which the Discussion (p. 7) says were not established.

**Standard practice.** The pixel scale is only called nominal (P-3).

**Strongest reading.** No single factor reconciles both laboratory axes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** Image a stage micrometer with the same optics and camera crop.
- **Summary:** True for the laboratory pair of values, not for the retracked pair: one factor of 1.92 gives 0.213±0.023 and 0.265±0.019, both near 0.239.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: the second abstract clause was split into C-02 (not the pair) and C-03 (the measurement)
