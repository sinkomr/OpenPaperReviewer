# Group C: model and fits

Method used for the checks: the blue curves of Figs. 2(e)-(h) and 4(e)-(h) are vector paths in the PDF. Each was fitted with I = A × F(k(p − p0); Δu), where F is Eq. (1) and p is the pixel coordinate. All eight are reproduced with A = 2.00, p0 = 0 (within 0.01 pixel) and rms 0.0004 or better, so Δu/k is the stripe width, in pixels, that was actually plotted.

### C-01: Eq. (1)

**Check.** For a unit plane wave on an opaque strip, adding the two half-plane Fresnel integrals (C-002 gives the form) yields exactly Eq. (1), normalized to 1 far from the strip. The plotted curves are twice Eq. (1), a scale factor the paper does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct opaque-strip intensity.

### C-02: opaque stripes parallel to the beam

**Claim (verbatim).** "Such a configuration is a well-known geometry in optics as opaque stripes placed parallel to the beam direction." (p3)

**Internal evidence.** The stripe orientation is stated (p2). Opacity is not examined: Cr film height, optical constants at 640 eV and the incidence angle do not enter. A thin metal film in reflection changes both amplitude and phase.

**Literature.** [43]-[45] concern strips and phase steps; they were not opened.

**Alternatives.** A partly transmitting phase strip also gives fringes and a shallow central minimum, which is a possible reason the narrow stripes differ from the model.

**Standard practice.** State the height and compute the complex transmission (P-15).

**Strongest reading.** The stripes behave roughly as absorbing strips; opacity is an untested assumption.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p2-3 (no film height given)
- **Would settle it:** Cr height and a model with complex transmission.
- **Summary:** Geometry is as stated; opacity is assumed without the film height.

### C-03: mapping between ν and x

**Claim (verbatim).** "Thus, m × (ν ± ∆ν/2) = q 2π (x + ∆x/2) in λD the object reference frame" (p4)

**Internal evidence.** As printed, ν = sqrt(2π/(λD)) x / m. The Fresnel-integral argument for the C and S the paper defines is sqrt(2/(λz)) x (C-002), without π. With cone-beam magnification z = D/M (C-001), so the object coordinate is multiplied, not divided, by a magnification factor. Numerically, with m = 48, D = 0.34 m and Δx = 1.005 µm the printed formula gives Δν = 9.76×10⁴ m⁻¹ × 1.005×10⁻⁶ m / 48 = 0.0020: Eq. (1) then has essentially no shadow. The plotted 1 µm curve needs Δu = 2.78.

**Literature.** C-001, C-002.

**Alternatives.** A typographical slip; the plotted curves show the code did not use the printed expression. What it used is not stated. The curves of Figs. 2(e)-(h) and 4(e)-(h) follow Eq. (1) exactly, so the printed relation needs correcting but no curve or conclusion rests on it.

**Standard practice.** P-12, P-13.

**Strongest reading.** Eq. (1) is evaluated with some linear pixel-to-u scale; the printed relation is not it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p4 formula, Fig. 2(e); C-001; C-002
- **Would settle it:** the expression and parameter values used in the code.
- **Summary:** The printed change of variables is wrong and cannot produce the plotted curves.

### C-04: fitting m and D

**Claim (verbatim).** "We fit our data using the Fresnel diffraction integral with the least-squares method, using m and D as fitting parameters." (p4)

**Internal evidence.** In the printed relation and in the correct one, a pixel-to-u scale depends on a single combination of magnification and distance (and pixel size). One line cut cannot fix both. D is a measured 340 mm, and no fitted D is reported. Widths are reported as fit values but not named as parameters. Intensity scale, offset and fit range are not given.

**Literature.** C-001.

**Alternatives.** D may have been held fixed; the text says otherwise.

**Standard practice.** One identifiable scale, calibrated independently, with parameter uncertainties and correlations (P-2, P-6).

**Strongest reading.** One pixel-to-u scale and one width per curve describe the curves.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p4, Table II; C-001
- **Would settle it:** the parameter list, fixed values, fit ranges and covariance.
- **Summary:** m and D are degenerate, and the fit procedure as described cannot yield the reported values.

### C-05: Table II holds the values of the Fig. 2 fits

**Claim (verbatim).** "The fit results are shown as blue solid lines in Fig. 2 (e)-(h), and the fit values are presented in Table. II." (p4)

**Internal evidence.** The Fig. 2 curves correspond to widths of exactly 60, 34, 16 and 12 pixels, all with one scale k = 0.04633 per pixel. Table II gives 1310, 589, 219, 181 nm for the same four. The ratios are 21.8, 17.3, 13.7 and 15.1 nm per pixel; one optical setup needs one ratio. For the Fig. 4 curves (52.6, 22.9, 10.0, 7.2 pixels) the ratios are 24.9, 25.7, 22.0, 25.1 nm per pixel: three agree with Table II within its uncertainties and the 100 nm one is about 12% off.

**Literature.** Not needed.

**Alternatives.** A different pixel-to-u scale per panel would explain it, but all four Fig. 2 curves share one k.

**Standard practice.** P-8, P-9.

**Strongest reading.** Table II matches the Fig. 4 curves at 25 nm per pixel (the Fig. 2 scale bar), not the Fig. 2 curves, which at that calibration are strips 1.50, 0.85, 0.40 and 0.30 µm wide.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(e)-(h), Fig. 4(e)-(h), Table II
- **Would settle it:** fit values for each of the eight curves.
- **Summary:** The Fig. 2 curves are not those of the Table II widths; Fig. 4's nearly are.

### C-06: central shapes reproduced with high accuracy

**Claim (verbatim).** "Features such as the wavy and protruding shapes at the center of the Cr lines in Fig. 2 (e)-(h) were successfully reproduced with high accuracy using the Fresnel diffraction integral." (p4)

**Internal evidence.** For 100 nm (Fig. 2g) the calculation has minima of 0.55 on both sides of a central bump of 0.96. Data medians 8-16 pixels from centre are 0.95-1.32, and no minima appear; the data centre (1.22-1.43) is above the model's. The 1 µm centre agrees well and 500 nm roughly.

**Literature.** Not needed.

**Alternatives.** Blur or a partly transmitting stripe would wash out the minima; neither is modelled, so the model as used does not reproduce them.

**Standard practice.** Residuals and a goodness of fit (P-7).

**Strongest reading.** The central minimum of wide stripes is reproduced; the fine structure of the narrow ones is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(g)
- **Would settle it:** residual plots with a blur-convolved model.
- **Summary:** The predicted double minimum at 100 nm is absent from the data.

### C-07: ripple period

**Claim (verbatim).** "The periodicity of the ripples observed on both sides of the Cr lines aligns well with the Fresnel diffraction integral calculations." (p4)

**Internal evidence.** High-pass filtered data and curves (31-pixel window, 55-115 pixels from centre) correlate at 0.62-0.81 for 1 µm and 500 nm (one cut 0.26). For 100 and 50 nm the zero-shift values are 0.02-0.50 and reach 0.40-0.82 only after shifts of up to 4 pixels.

**Literature.** Not needed.

**Alternatives.** Fringes from the optics or illumination contribute noise.

**Standard practice.** A Fourier or peak-position comparison.

**Strongest reading.** Ripple spacing is consistent for the wide stripes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e)-(h)
- **Would settle it:** measured against predicted fringe positions with uncertainties.
- **Summary:** Good for wide stripes, weak or shifted for narrow ones.

### C-08: calculations reproduce the observed images

**Claim (verbatim).** "Using a simple model from classical optics, our calculations successfully reproduce the experimentally observed images of the nanostructures." (abstract)

**Internal evidence.** The curves reproduce a central dark region, bright first fringes near the measured positions and side ripples, most clearly at 500 nm (Fig. 2f). They do not reproduce: the right-hand intensity of the 1 µm cut (model 3.0, data 0.4-1.75), the narrow-stripe centre (C-06), or much of Fig. 4(g, h). Residual rms within ±100 pixels is 0.6-0.97 on a background of 2, and includes the unmodelled illumination. The Fig. 2 curves, at 25 nm per pixel, are 1.5 to 2.4 times the SEM widths. The p4 text itself says the fit "does not yield an excellent match".

**Literature.** Not needed.

**Alternatives.** With a width and a scale free per curve, matching the two first maxima is not a strong test.

**Standard practice.** Independent calibration, flat-field correction, widths fixed from SEM and then compared (P-14, P-16).

**Strongest reading.** An opaque-strip Fresnel pattern with adjusted widths reproduces the main features semi-quantitatively.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(e), (g), Fig. 4(g), (h), Table II
- **Would settle it:** a forward prediction with SEM widths and calibrated geometry, compared with flat-fielded data.
- **Summary:** Main features are matched qualitatively, not the images quantitatively.

### C-09: two-dimensional calculations match

**Claim (verbatim).** "Comparisons between Fig. 3 (a) and (b) and between Fig. 3 (c) and (d) show remarkably good matches. …" (p4)

**Internal evidence.** Band and fringe positions look similar. The calculation is a one-dimensional pattern repeated vertically with a donut mask and added noise; illumination, which dominates the data, is absent. The added noise increases the visual likeness without testing anything. No difference image or metric is given.

**Literature.** Not needed.

**Alternatives.** Any strip model with a tuned width would look comparable.

**Standard practice.** Overlay or residual map (P-5).

**Strongest reading.** Dark band and fringe placement agree by eye.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** flat-fielded residual maps without added noise.
- **Summary:** Only a by-eye likeness, helped by added noise.

### C-10: overestimate of widths and magnification

**Claim (verbatim).** "we find that the calculation overestimates the widths and the magnification by approximately 1.16 - 1.46 times …" (p4)

**Internal evidence.** Table II over Table I: 1.30, 1.46 (reading 1.19 as µm), 1.16, 1.30, 1.32, 1.34, so the range is right for widths. Table II prints "1.19(3) nm" for 800 nm. The magnification has one value: 48/41 = 1.17 (48/40.5 = 1.19). The reference value 41 is itself not the magnification (A-08). The quoted fit uncertainties (1-16 nm) are far smaller than the 16-46% excess.

**Literature.** Not needed.

**Alternatives.** Not needed.

**Standard practice.** P-2.

**Strongest reading.** Fitted widths exceed SEM widths by 16-46%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Tables I, II
- **Would settle it:** corrected units and a calibrated magnification.
- **Summary:** The width range recomputes; the magnification ratio does not span it.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-08
- Registry changes made in this phase: none
