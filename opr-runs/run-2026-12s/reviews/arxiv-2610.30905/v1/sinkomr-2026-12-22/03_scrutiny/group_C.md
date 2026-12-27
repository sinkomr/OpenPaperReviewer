# Scrutiny, group C: Imaging and localization

### C-01: Number of spots

**Claim (verbatim).** "Three emitters are revealed, whereas >100 spots are observed with the 1500 nm long-pass filter." (p. 5, Fig. 3b)

**Internal evidence.** Fig. 3b, enlarged, shows about ten clearly resolved spots and many fainter ones, not three. The long-pass image is not shown.

**Literature.** None needed.

**Alternatives.** "Three" may refer to spots above an unstated threshold, or to another field.

**Standard practice.** State the threshold and show both images (P-9).

**Strongest reading.** The band-pass filter leaves a sparse field with a few bright, isolated emitters.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** The counting threshold and the long-pass image.
- **Summary:** Fig. 3b shows many more than three spots.

### C-02: Spot size

**Check.** 9.9 px × 125 nm = 1.24 µm. For 1.55 µm and NA 0.7 the Airy FWHM is 0.514λ/NA = 1.14 µm, so the ratio is about 1.1. The paper's definition of the limit is not stated; either ratio means near diffraction-limited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5
- **Summary:** Near diffraction-limited; the ratio depends on the definition used.

### C-03: About 3 nm statistical precision

**Claim (verbatim).** "We conservatively quote a statistical localization precision of approximately 3 nm after accounting for the precision with which the fit uncertainty and pixel calibration are determined" (p. 6 and Abstract)

**Internal evidence.** Fit uncertainty 0.02 px × 125 nm = 2.5 nm (Fig. 3c: 21.73(2), 25.60(2)). One image of one dot.

**Literature.** Precision scales with photon number and background [C-009]; a shot-noise limit of 2.5 nm for a 530 nm Gaussian width needs about 4×10⁴ detected photons, not unreasonable for 800 ms on a bright spot. The photon number is not reported.

**Alternatives.** Fit covariance omits drift, pixel response and the non-Gaussian (Airy) shape; repeated frames would include them. The paper says this is statistical precision, not placement accuracy.

**Standard practice.** Scatter of repeated localizations (P-27).

**Strongest reading.** A fit uncertainty of a few nm for the investigated dot, as the paper states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, p. 5-6
- **Summary:** Fit precision for one dot, as stated; no repeat frames.

### C-04: Is enhanced extraction crucial?

**Claim (verbatim).** "Enhanced light extraction is crucial for wide-field photoluminescence imaging, enabling approximately 3 nm statistical centroid-localization precision of QD emitters due to improved signal-to-noise ratio." (Abstract)

**Internal evidence.** No image or localization without a DBR, no photon count and no noise budget. The only link is the simulated four-fold extraction.

**Literature.** Precision goes as N^-1/2 when shot-noise limited and N^-1 when background limited [C-009]. Removing a four-fold flux gain would then turn 2.5 nm into about 5 nm, or about 10 nm (calculation). Both remain nanometre-scale.

**Alternatives.** Longer integration, stronger excitation or the high-NA cryogenic objective could give the same precision.

**Standard practice.** A reference region or wafer without DBR, imaged identically (P-6).

**Strongest reading.** Higher extraction improves signal and therefore precision. That it is crucial, or that 3 nm depends on it, is not shown. The plural "emitters" also rests on one dot.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; p. 5-6; C-009
- **Would settle it:** Localize dots on an otherwise identical wafer without DBR under the same conditions.
- **Summary:** Extraction should help, but no comparison shows it is needed.

### C-05: ±60 nm integration accuracy

**Check.** The budget is only in the SI, which was not supplied. No lithography or markers are shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** SI Sec. A4, then a fabrication test.
- **Summary:** Budget is in missing SI.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
