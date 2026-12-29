# Scrutiny: group B, Optical calibration

### B-01: Colour-to-compression calibration

**Claim (verbatim).** "A cross-validated calibration combining RGB imaging and hyperspectral microscopy maps the colour to the local compression of the gel" (Abstract)

**Internal evidence.** A hue–wavelength fit is shown. The deposit holds 400 points; a least-squares line gives R² = 0.87 with 19 nm rms residual (binned by hue, 0.89) [C-001]. In Eq. 3 that residual is N × 19 nm = 39 µm of gel displacement per point (1σ), close to the stated 50 µm floor. Wavelength is turned into compression by Eq. 2 with λ0 ≈ 630 nm, while the Fig. 10a header uses δ = −2000 (650 nm − λ), a different rest wavelength.

**Literature.** Ducloué et al. report that compression deduced from colour and measured by a tensile machine give similar values for free gel discs of this family [C-002]. That supports Eq. 2 for the material, not for this gel inside the device.

**Alternatives.** Part of the hue scatter may be spatial non-uniformity (domains, streaks, illumination angle). Nothing separates these.

**Standard practice.** Calibrate compression against a known displacement in the assembled device, and test the fit on points or frames not used to fit it (P-19, P-20). The hyperspectral camera supplies the fitting reference, so 'cross-validated' describes a two-instrument comparison, not a held-out test.

**Strongest reading.** Hue correlates linearly with peak wavelength, well enough to map compression at the level of tens of micrometres per region.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2.6–2.7, Fig. 2; C-001; C-002
- **Would settle it:** A known-displacement test of the assembled device, with the raw and fitted λ against hue, and a single λ0.
- **Summary:** Hue is calibrated to wavelength with about 19 nm scatter; the step to compression is assumed, and no held-out check is shown.

### B-02: Fit statistics of Fig. 2d

**Claim (verbatim).** "Linear fitting (R2 = 0.92) of the 800 point pairs yields the hue–λ calibration curve shown in Fig. 2d." (p.4, Sec. 2.6)

**Internal evidence.** The deposit README says Fig. 2d was drawn with n_points = 400, 'now 800', and its fit header gives R² = 0.951 on binned data [C-001]. Refitting the 400 deposited points gives slope −1.41 nm per hue unit and R² = 0.87, against the plotted line's −1.35 (R² = 0.86 on the points). Neither matches 800 points and 0.92.

**Alternatives.** The README says the notebook now holds 800 points; a fit to 800 is not deposited, and it is not the data plotted.

**Strongest reading.** A linear hue–wavelength trend with a slope near −1.35 to −1.41 nm per hue unit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: Fig. 2d
- **Would settle it:** The 800-point data set and its fit, or the figure redrawn from it.
- **Summary:** The deposited figure data hold 400 points, with R² = 0.95 on binned data and 0.87 on the points.

### B-03: Agreement with earlier calibration

**Claim (verbatim).** "This calibration curve is consistent with the one obtained in previous work 40 ." (p.4, Sec. 2.6)

**Internal evidence.** No overlay, slope or number is given.

**Literature.** Ducloué et al., Fig. 1d inset, shows hue (arbitrary units, another camera) falling from 455 to 540 nm; its caption says 'The line is a guide for the eye' [C-002].

**Alternatives.** Agreement in the sign of the slope would follow for any RGB camera over this range.

**Standard practice.** Overlay the two curves in the same hue units, or restate as qualitative.

**Strongest reading.** Both studies find hue decreasing as the reflected wavelength increases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; paper: Fig. 2d
- **Would settle it:** An overlay in common hue units.
- **Summary:** Both curves fall with wavelength, but no quantitative comparison is shown and the earlier one is a guide for the eye.

### B-04: Number of reflective layers

**Claim (verbatim).** "with N = h/λ0 being the number of reflective layers, estimated from the gel thickness h = 1.3 ± 0.1 mm, giving N ≈ 2000, consistent with the fabrication specifications." (p.4, Sec. 2.7)

**Internal evidence.** h/λ0 = 1.3 mm / 630 nm = 2063. Bragg's law mλ = 2 n d sinθ gives a spacing d of at most λ/2 for first order and n ≥ 1, so the layer count is at least 2h/λ0 ≈ 4100 (about 5500 for n = 1.33). No fabrication figure for N is given.

**Literature.** Sasso et al. write the Bragg condition for such stacks as mλ_ref = 2d sin θ, with d the layer thickness [C-003].

**Alternatives.** N may have been meant only as the constant h/λ0; Eq. 3 then holds algebraically, since w = h Δλ/λ0, and no result changes.

**Strongest reading.** w = (h/λ0) Δλ, with h/λ0 a constant of about 2000.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 3; C-003
- **Would settle it:** State N as h/λ0 without calling it a layer count, or give the measured spacing.
- **Summary:** Bragg reflection places layers λ/(2n sinθ) apart, not λ apart, so h/λ0 is not the layer count.

### B-05: Displacement limits

**Claim (verbatim).** "The optical response of the gel limits the range of measurable compressive displacements to 50 µm ≤ wM ≤ 300 µm" (p.4, Sec. 2.7)

**Internal evidence.** Neither limit is shown. The 39 µm per-point scatter from the Fig. 2d data [C-001] is close to 50 µm, but averaging would lower it; a floor needs a stated noise criterion. For the top limit, 300 µm means λ = 630 × (1 − 0.3/1.3) = 485 nm; no saturation curve is shown.

**Alternatives.** The floor depends on averaging area and camera noise, the ceiling on white balance and hue definition, so neither is a property of the gel alone.

**Standard practice.** Show hue against displacement from zero to beyond saturation with repeated readings (P-18, P-19).

**Strongest reading.** Changes of several tens of micrometres up to a few hundred are visible in the images.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.7, Fig. 2d; C-001
- **Would settle it:** A displacement ramp with noise at rest and the onset of saturation.
- **Summary:** No noise or saturation measurement fixes either limit, although the dynamic range and design rules rest on them.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
