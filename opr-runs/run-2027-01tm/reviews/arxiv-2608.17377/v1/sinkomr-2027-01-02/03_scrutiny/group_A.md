# Group A: technique, sample and geometry

### A-01: earlier uses of the technique

**Check.** The abstract of [39] (C-009) reports videos of fluctuating antiferromagnetic domains and thermally activated wall motion in Ni2MnTeO6; the full text of [38] (C-003) reports imaging of antiphase domain boundaries in Fe2Mo3O8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both cited works report what is attributed to them.

### A-02: real-space images without Fourier inversion

**Check.** Figs. 2 and 4 show detector images that contain the stripes directly, and [38] (C-003) states that no numerical reconstruction is needed. These are near-field images with fringes, not inversions-free images of the object itself.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The stripes are visible in unprocessed detector geometry.

### A-03: structure and Néel temperature

**Check.** [42] (C-004) and [40] (C-005) give TN = 24 K and R-3m. The abstract of [41] (C-006) reports synthesis and structure but no magnetic transition, so support for TN rests on [42].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** TN = 24 K agrees with the opened sources.

### A-04: actual stripe widths

**Check.** Table I gives 1.005(3) µm, 814.5(8), 509.6(1), 292.9(1), 165.4(8), 135.3(9) nm, which agrees with the sentence. The text calls these widths "thicknesses"; the film height is never given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table I supports the statement; these are widths, not film thicknesses.

### A-05: divergence from the zone plate magnifies

**Check.** A focusing zone plate upstream of the sample gives a diverging beam beyond its focus, which magnifies a near-field pattern (C-001). The donut-shaped images are consistent with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard cone-beam magnification.

### A-06: magnification of 41 from two distances

**Claim (verbatim).** "The ratio of the sample-to-detector distance (340 mm) and the FZP-to-sample distance (8.4 mm) provides a magnification, which is approximately 41." (p2)

**Internal evidence.** 340/8.4 = 40.5. Cone-beam magnification is set by the distance from the focus to the sample, not from the zone plate to the sample: M = (z1 + z2)/z1 with z1 from the source point (C-001). The zone plate's focal length is not given. The result conflicts with the paper's own numbers: at M = 41 the quoted 900 µm fringe spacing is 900/41 = 22 µm on the sample, while the field of view is "approximately 5 µm" (p3). The 2 µm scale bar of Fig. 2 (80 image pixels, 25 nm each) would be 82 µm at the detector, about 1 µm per pixel.

**Literature.** C-001 gives the cone-beam relations. The same beamline and detector are described in [38] (C-003): 30 µm pixels, and a magnification calibrated from marks on the sample.

**Alternatives.** A different pixel size or binning changes the pixel-based estimate, not the conflict between 900 µm, 5 µm and M = 41.

**Standard practice.** Calibrate M on an object of known size (P-14); the lithographic stripe pitch would serve.

**Strongest reading.** 41 is the ratio of the two quoted distances; it is not the image magnification. If the pixels are 30 µm (assumption, from [38]), the scale bars imply M ≈ 1.2×10³ (Fig. 2) to 1.5×10³ (Fig. 4); the two differ by 21%. Without any pixel size, the Fig. 2 curves (Eq. (1) in u = 0.0463 per pixel) and 25 nm per pixel give z_eff = 0.30 mm, M ≈ 1.1×10³. A focus about 0.3 mm before the sample would do this.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p2 (900 µm), p3 (≈5 µm field of view); C-001
- **Would settle it:** focus-to-sample distance, detector pixel size and a pitch-based magnification calibration.
- **Summary:** A magnification of 41 is incompatible with a 900 µm fringe spacing inside a 5 µm field.

### A-07: fringe spacing for parallel illumination

**Claim (verbatim).** "In Fresnel diffraction, the distance between the first and second constructive interference lines is xmax = q 3λD 4 , …" (p2)

**Internal evidence.** sqrt(3 × 1.94×10⁻⁹ m × 0.34 m / 4) = 2.22×10⁻⁵ m, so the arithmetic is right. For a straight edge, sqrt(3λD/4) is the distance of the first maximum from the geometric edge (u = 1.22 with u = sqrt(2/(λD)) x, C-002). The first two maxima (u ≈ 1.22, 2.34) are 1.12 sqrt(λD/2) ≈ 20 µm apart.

**Literature.** C-002 for the reduced variable.

**Alternatives.** None needed.

**Standard practice.** P-13.

**Strongest reading.** The parallel-beam fringe scale at 340 mm is about 20 µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p2; C-002
- **Would settle it:** restating the formula as the first-maximum position, or using 0.79 sqrt(λD).
- **Summary:** The expression is the first-maximum position, not the spacing of the first two maxima.

### A-08: magnification from the observed fringe spacing

**Claim (verbatim).** "The observed distance between the first and the second bright lines at the detector is ≈ 900 µm. Thus, the divergence provided by the Fresnel zone plate creates the magnification, m ≈ 41 in our experiment setup." (p2)

**Internal evidence.** The paper divides the detector spacing by the parallel-beam spacing. In a cone beam the pattern is that of a parallel beam at z_eff = D/M, enlarged by M (Fresnel scaling theorem, C-001). The detector spacing is then M × 1.12 sqrt(λD/(2M)), which grows as sqrt(M), not M. So 900/20 = 44 (or 900/22 = 41) estimates sqrt(M), giving M ≈ (900/22)² to (900/20.3)² = 1.6×10³ to 2.0×10³.

**Literature.** C-001 (scaling theorem), C-002 (fringe variable).

**Alternatives.** Partial coherence or source size blur fringes but do not change their positions to this degree. A pattern produced by something other than the stripe edge would invalidate the estimate both ways.

**Standard practice.** P-12 is not followed.

**Strongest reading.** The observed spacing indicates sqrt(M) ≈ 41-44. This agrees in order of magnitude with the scale-bar estimate under a 30 µm pixel assumption (1.2-1.5×10³). The 900 µm itself fits the images: 30 such pixels, near the 21-24 pixels between the calculated first two maxima.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p2, p3; C-001; C-002
- **Would settle it:** a pitch-based calibration of M and the focus-to-sample distance.
- **Summary:** Fringe spacing scales as the square root of the magnification, so M is of order 10³, not 41.

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-08
- Registry changes made in this phase: none
