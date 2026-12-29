# Group A: Instrument and calibration

### A-01: Instrument built and calibrated

**Check.** Fig. 1 shows the optical layout; Fig. 2 shows chessboard calibration with erf edge fits for 5x to 100x, ten edges each. The resonator was measured in a closed-cycle optical cryostat. Distortion, a separate statement, is judged in A-05 and A-06. The spot sizes are 2 to 6 times the Gaussian limit of Fig. 2d, which the calibration shows openly.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract
- **Summary:** Design and chessboard calibration of scale and spot size for five objectives are shown.

### A-02: Little spot distortion below 50x

**Check.** Fig. 2c: 5x, 10x and 20x points lie within roughly ±15% of their means with no systematic rise toward x/a = ±4.5. The plotted error bars are much smaller than the point-to-point scatter, so they are fit errors and not the uncertainty of the spot size.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Apparatus, p. 2, Fig. 2c
- **Summary:** 5x to 20x spot sizes scatter about their means with no edge trend.

### A-03: 50x spot grows toward the boundary

**Check.** Fig. 2c, 50x: about 1.8 µm at x/a = -4.5 and 1.5 µm at +4.5, against about 1.25 µm near the centre (reading ±0.05 µm).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Scan calibration, p. 2, Fig. 2c
- **Summary:** The 50x spot is larger at one edge and slightly at the other.

### A-04: 100x spot grows toward the boundary

**Check.** Read from Fig. 2c at 300 dpi, 100x, x/a from -4.5 to +4.5: about 0.9, 1.15, 0.83, 1.15, 1.05, 0.94, 1.0, 0.81, 1.2, 1.0 µm (±0.05 µm). The two boundary points (0.9, 1.0) are at or below the mean of about 1.0 µm. The 50x trend (A-03) is not seen at 100x. The caveat that the scatter (±20%) limits what can be resolved applies; a trend as large as at 50x would be visible.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Scan calibration, p. 2, Fig. 2c
- **Would settle it:** Two-dimensional spot-size maps at 100x with repeated line scans.
- **Summary:** The 100x points in Fig. 2c show scatter and no rise toward the edges.

### A-05: Distortion amplitude

**Check.** The text reports a hyperbolic fit but no figure, fit parameters, objective or uncertainty. The value may well be right; it cannot be checked from the paper (P-1, P-8).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Scan calibration, p. 2
- **Would settle it:** Plot of measured line positions against distance with the fit, per objective.
- **Summary:** No distortion data or fit is shown.

### A-06: Distortion is negligible

**Check.** 6 µm / 1 mm = 0.6%, negligible for scale. As an absolute position error it is larger than the 1 to 4 µm spots of 20x to 100x (Fig. 2d), so it matters when images are stitched or overlaid with design files. Narrower statement: negligible for relative scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Scan calibration, p. 3
- **Would settle it:** The distortion amplitude within each objective's field of view.
- **Summary:** 6 µm is 0.6% of 1 mm but exceeds the spot size of the 20x and higher objectives.

### A-07: Simultaneous optical and electrical images

**Check.** The photodiode and the device signal are read during one scan with a common chopper reference, so the two images share pixel coordinates.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Apparatus, p. 2
- **Summary:** A direct consequence of the described optical and electronic arrangement.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: A-03 and A-04 split from one sentence
