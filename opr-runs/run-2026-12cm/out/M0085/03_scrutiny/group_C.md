# Phase 3: Group C, Magnetic imaging at room temperature

### C-01: Magnetic resolution 390 to 200 nm

**Claim (verbatim).** "The extracted spatial resolution values were approximately 390 nm without the SIL and 200 nm with the SIL, demonstrating an approximately twofold enhancement in magneto-optical spatial resolution." (Sect. II C, p. 3; Fig. 4)

**Internal evidence.** Refits give 408 ± 12 and 205 ± 9 nm, confirming the plotted fits. Each is one hand-placed line (Fig. 4a, b). Fitting only the centre of the no-SIL profile gives larger widths (about 530 nm within ±0.25 µm), so the conventional value also depends on the fit range. Fig. S5b, the only repeated magnetic measurement, gives 243 nm at x = 0 and 225-286 nm within 37 µm, SD about 45-70 nm near the centre. 390/243 = 1.6.

**Literature.** No outside source needed.

**Alternatives.** A selected sharp wall; wall orientation; wall motion during a slow scan; different regions with and without SIL. No distribution is given without the SIL.

**Standard practice.** A distribution of edge widths over many walls for both configurations, chosen by rule (P-7, P-20). (P-3, P-7, P-20, P-23)

**Strongest reading.** With the SIL, magnetic edges as narrow as about 200 nm occur and typical ones are about 250 nm, against one 390 nm conventional profile: an improvement is indicated, its factor is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, Fig. S5b
- **Would settle it:** Edge-width distributions from many walls, same selection rule, with and without the SIL, ideally on the same area.
- **Summary:** The single profiles give these widths, but repeated SIL profiles at the centre average 243 ± 45 nm, so 200 nm and the factor of two are not typical values.

### C-02: Sub-200 nm MOKE microscope

**Claim (verbatim).** "The developed MOKE microscopy setup achieves sub-200 nm spatial resolution by implementing SIL-assisted scanning and wide-field imaging configurations" (Sect. V, p. 8; title)

**Internal evidence.** Below 200 nm: reflectivity on the USAF target (Fig. 2c, 188 nm refit; Fig. S4, 177 nm). Magnetic contrast: 200-205 nm from the best profile shown (Fig. 4) and 225-375 nm means (Fig. S5b). No wide-field magnetic resolution is given.

**Literature.** Not applicable.

**Alternatives.** Wall width and motion may broaden magnetic edges, as the paper suggests; then the magneto-optic resolution could be better than the walls show, but that is not demonstrated.

**Standard practice.** A magneto-optic resolution claim rests on magnetic contrast or a magnetic test object. (P-14, P-16, P-13)

**Strongest reading.** The microscope reaches sub-200 nm reflectivity edge width; its magnetic-contrast edges are about 200-290 nm near the centre.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4c, S4c, S5b
- **Would settle it:** A magnetic test structure with a sharp known edge, or wall-width distributions that fall below 200 nm.
- **Summary:** Sub-200 nm is shown only for reflectivity edges; no magnetic width the paper reports is below 200 nm.

### C-03: 50× images: SIL reveals clearer domains

**Claim (verbatim).** "Introducing the SIL into the conventional system (Fig. 3b) significantly improves the image contrast and spatial definition, revealing clearer domain features." (Sect. II C, p. 3; Fig. 3a,b)

**Internal evidence.** Both panels are dominated by pixel-scale noise by eye. From the embedded images (56×56 and 60×60 data pixels): nearest-neighbour correlation 0.44 (a) and 0.45 (b); two-pixel correlation -0.04 and -0.03; both power spectra have a ring at a domain period of about 0.9 µm. No contrast or width is quantified, and the grey scales are unlabelled.

**Literature.** Not applicable.

**Defence.** Fig. S3a, at the same galvo step but four times the pixels, is clearly better, and the paper says (Sect. II C, p. 3) that the SIL also gives finer sampling. So the SIL does improve the 50× image as acquired; only the matched panel cited in the sentence does not show it. No conclusion in the abstract or Sect. V rests on Fig. 3a,b; the resolution conclusions rest on Figs. 2, 4 and S4. Fig. 4a,b (100×) does not show a visible gain either: the no-SIL image looks cleaner than the SIL image.

**Alternatives.** Different sample areas, focus, noise level or display scaling could make either look better. Block subsampling discards three quarters of the SIL data, which lowers its signal-to-noise against what the same data would give if binned.

**Standard practice.** A figure of merit (domain-wall width, contrast-to-noise) on the same area (P-8, P-22). (P-8, P-18, P-19, P-22)

**Strongest reading.** The unsubsampled SIL image (Fig. S3a) shows domains much more clearly than Fig. 3a, but it has four times as many pixels; the matched comparison shows no clear difference.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b
- **Would settle it:** Same area with and without SIL, binned rather than decimated to equal sampling, with contrast-to-noise and power spectra.
- **Summary:** At the matched sampling the two panels look alike and have similar spatial statistics; no improvement is shown.

### C-04: 100× SIL sharply resolves domains

**Check.** The domains in Fig. 3c are plain and its spectrum has a strong domain-period ring. This compares 100× with about 250 pixels across against 50× with 60, so the gain is not from NA alone.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Fig. 3c shows well resolved stripe domains.

### C-05: Matched sampling

**Claim (verbatim).** "The resulting pixel spacing was approximately 183 nm, closely matching the approximate 184 nm spacing of the conventional configuration." (Note 5, p. S9)

**Internal evidence.** Fig. 3a has 56 data pixels across 13.6 µm by its scale bar (243 nm per pixel); Fig. 3b has 60 across 13.3 µm (221 nm). Subsample 1 in Fig. S3b is pixel-identical to Fig. 3b (correlation 1.000) but its bar implies 12.35 µm (206 nm). Fig. S3a: 124 across 13.4 µm, 108 nm against the stated 92.

**Literature.** Not applicable.

**Alternatives.** Wrong scale bars, or calibrations for a different objective. The stated factor 61.2 µm/deg with a 3 mdeg step does give 184 nm.

**Standard practice.** Scale bars follow from the stated calibration. (P-16, P-19, P-5)

**Strongest reading.** The two panels have similar pixel counts, so their sampling is roughly matched; the absolute scale of Figs. 3 and S3 is uncertain by 10-30%.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3a, 3b, S3b
- **Would settle it:** Correct the scale bars and state the calibration and pixel number for each panel.
- **Summary:** Pixel counts and scale bars give about 243 and 221 nm, and one identical image carries two different scales.

### C-06: Kerr amplitude ±1.5 mrad

**Claim (verbatim).** "The MOKE contrast shows a Kerr rotation amplitude of approximately ±1.5 mrad in both the conventional and SIL-assisted configurations." (Sect. II C, p. 3)

**Internal evidence.** No figure or table carries the value; images have "Max/Min" scales. The calibration is not described. Fig. S8 (zero gap, NA near 0) gives θ_K of about 0.85×10⁻⁴ rad, about 18 times smaller.

**Literature.** Not checked against outside data.

**Alternatives.** Speculation: the calculation used g = 0.020+0.015i as the off-diagonal permittivity, a size typical of a Voigt parameter; if so it is low by about |ε_Co| = 11, which would bring it near 1 mrad. Or the measured value is miscalibrated.

**Standard practice.** Signal traces or histograms in radians, with the calibration. (P-3, P-5, P-10)

**Strongest reading.** Domain contrast is visible in both configurations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. S8
- **Would settle it:** Show calibrated profiles or histograms for both configurations and reconcile them with the calculation.
- **Summary:** No data, calibration or uncertainty is shown, and the paper's own calculation gives about 0.085 mrad.

### C-07: Resolution gain preserves the MO signal

**Claim (verbatim).** "This result confirms that SIL integration improves the spatial resolution while preserving the magneto-optic signal." (Sect. II C, p. 3-4)

**Internal evidence.** Images with the SIL show domain contrast (Figs. 3c, 4b, 5). The quantitative equality rests on C-06.

**Literature.** Not applicable.

**Alternatives.** Equal normalized display would hide a change in amplitude or noise.

**Standard practice.** Amplitude and noise with and without SIL on one area. (P-14)

**Strongest reading.** Polarization contrast is retained with the SIL.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-06
- **Basis:** paper: Figs. 3c, 4b, 5b
- **Would settle it:** Contrast-to-noise with and without SIL under equal power and integration time.
- **Summary:** Domain contrast survives with the SIL; equality of signal size is not shown.

### C-08: Wide-field resolves domains

**Check.** Fig. 3d and the 0 mT panels of Fig. 5d show the stripe pattern, noisier in Fig. 3d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3d, 5d
- **Summary:** The domain pattern is visible.

### C-09: Consistent field evolution

**Check.** Fig. 5 shows the same trend at 0, ±57, ±69 and ±80 mT in both modes. The panels of the two modes differ, as separate measurements should.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Both modes show minority domains narrowing and saturation near 80 mT for both polarities.

### C-10: Sensitivity of 10⁻⁶ rad

**Claim (verbatim).** "combines balanced photodetection with lock-in detection to achieve high Kerr-rotation sensitivity" (Sect. III, p. 7)

**Internal evidence.** The figure "∼ 10⁻⁶ rad" appears once, with no data.

**Literature.** Not applicable.

**Alternatives.** It may be a typical value for balanced lock-in detection rather than a measurement here.

**Standard practice.** A noise floor with its bandwidth. (P-3, P-5)

**Strongest reading.** The detection scheme can in principle be very sensitive.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Noise spectrum or repeated-pixel scatter in radians, with time constant.
- **Summary:** No noise measurement, bandwidth or integration time supports the quoted 10⁻⁶ rad.

### C-11: Real-time compatibility

**Claim (verbatim).** "improves the spatial resolution of optical magneto-optic imaging while retaining experimental accessibility and compatibility with real-time measurements" (Sect. V, p. 8)

**Internal evidence.** 4000 frames at 190 Hz is 21 s per image; 300-500 frames at 12 Hz is 25-42 s cryogenic. No scan time is given.

**Literature.** Not applicable.

**Alternatives.** Fewer frames might suffice; not shown.

**Standard practice.** A single-frame or short-average image at a stated rate. (P-14)

**Strongest reading.** Camera readout is faster than raster scanning in principle.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sect. IV D, E
- **Would settle it:** A domain image or movie at a stated frame rate with SIL.
- **Summary:** Every wide-field image shown is an average over many seconds, with a saturated reference.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-06
- Registry changes made in this phase: none
