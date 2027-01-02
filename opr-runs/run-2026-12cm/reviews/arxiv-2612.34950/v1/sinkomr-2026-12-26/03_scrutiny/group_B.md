# Phase 3: Group B, Optical resolution

### B-01: About 180 nm resolution with the SIL

**Claim (verbatim).** "Using this configuration, we achieve a spatial resolution of approximately 180 nm" (Abstract, p. 1; Fig. 2c)

**Internal evidence.** Erf fits to the plotted markers give 188 ± 12 nm (Fig. 2c) and 177 ± 21 nm (Fig. S4c). The Discussion gives 185 ± 1 nm, with no statement of what ± is; Fig. 2d near focus reads 186 and 189 nm.

**Literature.** Consistent with solid-immersion edge responses [C-002] and with Eq. 2 (167 nm at M² = 1.2).

**Alternatives.** An unmeasured gap or edge topography on the target could shape a single edge profile; the agreement of two illumination methods argues against a gross artefact.

**Standard practice.** Resolution is usually shown with a periodic or two-point test, or edges along two directions relative to the polarization, since a high-NA linearly polarized spot is elongated (P-24). One edge and direction are reported per method. (P-3, P-13, P-24)

**Strongest reading.** A reflectivity edge-response FWHM of about 180-190 nm on a chrome test target, along the measured direction. The magnetic channel is judged under C-01 and C-02.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. S4c
- **Summary:** Refits give 188 ± 12 nm (scanning) and 177 ± 21 nm (wide-field) as reflectivity edge widths on a test target.

### B-02: Twofold improvement

**Claim (verbatim).** "representing a twofold improvement over conventional microscopy" (Abstract, p. 1)

**Internal evidence.** Refit ratios: 2.0-2.4 across fit windows (410/188 = 2.2 full range, scanning), 314/177 = 1.8 and 339/177 = 1.9 (wide-field). The printed 360/180 = 2.0 corresponds to a fit of the central part of the edge (B-03).

**Literature.** Matches the factor of two in ref 15 [C-002].

**Alternatives.** Different focus or target spot with and without the SIL; Fig. 2d shows focus scans for both.

**Standard practice.** One edge each; no spread between locations. (P-6, P-17)

**Strongest reading.** About twofold relative to the same setup without the SIL (NA 0.8, air). "Conventional" here does not include immersion objectives (F-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, Fig. S4c
- **Summary:** With the same dry objective the plotted edges narrow by 1.8 to 2.2 times.

### B-03: 360 nm conventional resolution

**Claim (verbatim).** "The spatial resolution was determined to be 360 nm for the conventional configuration" (Sect. II B, p. 2; Fig. 2c)

**Internal evidence.** Marker centres and lines were taken from the vector drawing of Fig. 2c. An erf fit with free levels gives 347-371 nm for half-windows of 0.3-0.5 µm, 380 nm at 0.6 µm and 410 ± 13 nm over all 27 points. The blue line is an exact erf of 505 nm and is not the fit of its own markers. The orange data give 170-193 nm over the same range of windows, and their line is their fit (188 nm).

**Literature.** Not applicable.

**Alternatives.** The data have longer tails than one Gaussian edge, so the width depends on the fit window and levels, which are not stated. The blue line may come from a fit with fixed levels (levels 0.055 and 0.975 give 505 nm).

**Standard practice.** The plotted line is the fit that gives the quoted number, with its window stated. (P-17, P-18, P-2)

**Strongest reading.** The conventional edge width is about 350-410 nm depending on the fit; the drawn line does not represent the quoted value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c (blue markers and line)
- **Would settle it:** State the fit window and levels and replot the line that gives 360 nm.
- **Summary:** A fit to the centre of the edge gives 350-370 nm, the full plotted range 410 nm, and the drawn line 505 nm.

### B-04: Agreement with theory

**Claim (verbatim).** "The comparable degree of deviation in both configurations indicates that the measured values are reasonably consistent with the theoretical expectation" (Sect. III, p. 7)

**Internal evidence.** 346 and 167 nm recompute from 0.57 × 1.2 × 405/0.8 and /2.07. M² = 1.2 is an upper bound, not a value: at M² = 1 the predictions are 289 and 139 nm and the deviations 24% and 33%. A full-range fit of the conventional edge (410 nm) deviates by 18%, not 4%.

**Literature.** Scalar Eq. 1 is not accurate at NA 1.66.

**Alternatives.** Pupil filling also sets the coefficient (0.51 uniform, 0.57 at 1/e² fill, larger if underfilled) and was not measured.

**Standard practice.** Predictions carry the uncertainty of M², filling and focus. (P-4, P-17)

**Strongest reading.** Both widths are within a few tens of percent of a scalar estimate with assumed beam parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; Fig. 2c
- **Would settle it:** Measured M² and pupil filling, and a vector-diffraction estimate.
- **Summary:** Rough agreement holds, but it uses the upper bound of M², and the conventional width depends on the fit.

### B-05: Defocus tolerance

**Claim (verbatim).** "even at ±1.5 µm from the optimal focus position, the measured resolution remains superior to that of the conventional configuration at its optimal focus" (Sect. II B, p. 3)

**Internal evidence.** From the vector data of Fig. 2d: SIL points 278 nm at +1.26 µm and 509 nm at +1.76 µm; the plotted parabola is 391 nm at +1.5 µm. The conventional optimum in the same panel is 358 nm (point) and 360 nm (curve). The SIL points stop at -1.24 µm.

**Literature.** Not applicable.

**Alternatives.** If the conventional optimum were the 410-505 nm of Fig. 2c the sentence would hold on the positive side, but Fig. 2d is the focus scan the sentence refers to.

**Standard practice.** Statement limited to the measured range. (P-17, P-18)

**Strongest reading.** The SIL edge stays below the conventional optimum out to about ±1.25 µm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** Replace ±1.5 µm with the range the data support, or add points at ±1.5 µm.
- **Summary:** At +1.5 µm the SIL curve and data give about 390 nm, above the 358-360 nm conventional optimum; no data exist at -1.5 µm.

### B-06: Wide-field enhancement

**Check.** Refits reproduce 178 nm and, from the drawn curve, 340 nm (markers alone 314 ± 25 nm). One reflectivity edge each; this says nothing about magnetic contrast in wide field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4c
- **Summary:** Refits give 314-339 nm without and 177 nm with the SIL.

### B-07: Uniformity across the field

**Check.** Vector values: 375, 254, 286, 266, 225, 243, 246 nm from x = -46 to +9 µm, SD about 45-135 nm. The number of profiles per point is not given. Only one direction is scanned.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S5b
- **Summary:** Means of 225-286 nm out to -37 µm, rising to 375 nm at -46 µm, within large scatter.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
