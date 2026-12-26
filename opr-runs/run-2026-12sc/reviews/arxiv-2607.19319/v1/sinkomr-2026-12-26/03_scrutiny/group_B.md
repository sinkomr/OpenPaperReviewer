# Group B scrutiny

### B-01: lens coupling 0.46 taken from a pinhole calibration

**Claim (verbatim).** "the efficiency with which the microlens couples incident power onto the absorber along with unquantified efficiencies in the system ηo = 0.46 ± 0.06 [11] also contribute to the total detection efficiency." (p.5–6)

**Internal evidence.** ηtot contains no factor for angle of incidence. The thin-film transmission is at normal incidence (p.15). The paper itself refers to a 'lens acceptance cone' (p.5).

**Literature.** [C-001] obtained ηo = 0.46 by fitting photon rates from a blackbody seen through a 200 µm aperture: a very small solid angle. It gives lens diameter 870 µm and absorber diameter 70 µm. It quotes 0.46 without the ±0.06 given here.

**Alternatives.** Calculation of this review (not a measurement). Passive optics conserve étendue, so the lens-averaged acceptance obeys sin²θ ≤ n²(d_abs/d_lens)² = 11.7 × (70/870)² = 0.076, θ ≈ 16°. Dish light reaches the focus roughly uniformly in solid angle out to 55.8°; the fraction inside 16° is (1−cos16°)/(1−cos55.8°) = 0.09. For d_abs = 100 µm it is 0.18. If so, ηtot is about 5–10 times too large and χ limits about 2–3 times too strong (χ ∝ ηtot^-1/2). Assumptions: geometric absorber size sets étendue, illumination as stated, no other coupling path.

**Standard practice.** Optical efficiency is normally measured or simulated for the illumination used (P-9).

**Strongest reading.** 0.46 describes this lens–absorber system for a small-aperture source. It does not establish the coupling of dish light.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; paper: p.5–6, p.11, Fig. 1
- **Would settle it:** A ray or full-wave simulation, or a measurement, of absorbed fraction against incidence angle from 0 to 56°, weighted by the dish geometry.
- **Summary:** the factor was measured for near-normal light; the dish illuminates over a 55.8° half-angle

### B-02: total efficiency 1–23%

**Check.** The v2 notice (https://arxiv.org/abs/2607.19319v2) reports a numerical problem in efficiency estimation, so ηtot counts as not established. Independently, it omits angular acceptance (B-01). In v1 the product of the plotted factors reproduces Fig. 2 (0.95 × 0.8 × 0.96 × 0.46 × 0.65 = 0.22 at 50 meV).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: v2 notice; C-001
- **Would settle it:** A corrected ηtot(E) including acceptance angle.
- **Summary:** withdrawn efficiency estimate, and no angular-acceptance factor

### B-03: 18% efficiency uncertainty

**Check.** The v2 notice (https://arxiv.org/abs/2607.19319v2) reports a numerical problem in efficiency estimation. The quadrature of the quoted geometric (7%) and coupling (13%) terms with a few per cent for transmission is near 18%, but no term covers angle of incidence, which may be a factor of several (B-01).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: v2 notice; C-001
- **Would settle it:** An uncertainty budget including acceptance.
- **Summary:** does not cover the acceptance or the numerical problem

### B-04: geometric filling 0.82 ± 0.06

**Check.** Only the expected value and tolerance are stated; Fig. 2 plots 0.80. The defocus of 0.35 mm at 55.8° gives a blur of radius about 0.35 × tan 55.8° = 0.5 mm, comparable to a lenslet, so the number depends on details not given. No in-situ alignment measurement is reported.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.11
- **Would settle it:** The ray trace with tolerances, or a source at the conversion surface.
- **Summary:** no ray trace, image or in-situ check is shown

### B-05: coating model validated

**Claim (verbatim).** "The model reproduces the position and depth of the interference fringes across the band, validating its use for the on-substrate anti-reflection coating transmittance ηc ." (Fig. 6 caption)

**Internal evidence.** Fig. 6 shows close agreement to about 70 meV, poorer above. The caption says no parameters were fit to these data; Sec. 2.6 says three added oscillators 'are chosen so that the resulting transmittance reproduces our independent measurement'.

**Literature.** Ref. [26] [C-011] describes lenslets and coating; its Parylene data were taken on a 30 µm sample according to the arXiv text, while the paper says 24 µm.

**Alternatives.** If the oscillators were tuned to these points, the figure is a fit, not a validation.

**Standard practice.** Validation data should be independent of model tuning (P-4).

**Strongest reading.** The model describes the film's transmission well; independence is unclear. The effect on total efficiency is small, since bare Si already transmits 0.70.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; p.15; C-011
- **Would settle it:** State which data the added oscillators were chosen to match, and the film thickness measured.
- **Summary:** agreement is shown, but the text and caption disagree on whether the added oscillators used a measurement

### B-06: Eq. 1 prefactor

**Claim (verbatim).** "Rγ,det (mγ ′ ) = 4 photons/hour ×" (Eq. 1, p.4)

**Internal evidence.** P = α²χ²ρcA with α² = 2/3, χ = 1e-12, ρ = 0.45 GeV/cm³, A = 5163 mm²: ρc = 7.21e-5 J/m³ × 3.00e8 m/s = 2.16e4 W/m²; × 5.163e-3 m² = 112 W; × 1e-24 × 2/3 = 7.4e-23 W. Divided by 50 meV = 8.0e-21 J: 9.3e-3 s⁻¹ = 33 h⁻¹; × 0.22 = 7.4 h⁻¹. Fig. 2 bottom (peak 4.5e-5 Hz/meV, σ ≈ 9 meV) integrates to 3.7 h⁻¹ per channel at χ = 1.5e-12, matching the correct rate shared over four channels (3.9) and not Eq. 1 (2.25).

**Literature.** Horns et al. give P = ⟨α²⟩χ²ρA with ⟨α²⟩ = 2/3 [C-009].

**Alternatives.** A different definition of η would have to be stated; Eq. 1 normalizes η to 0.22 explicitly.

**Standard practice.** Printed rate formulae should recompute (P-6).

**Strongest reading.** The formula's scaling is right; the prefactor is low by 1.84. Fig. 2 suggests the analysis code did not use the printed number.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1; Fig. 2 bottom
- **Would settle it:** Check the prefactor in code [63]; if 4 was used, the χ limits change by 1.36.
- **Summary:** stated inputs give 33 photons/h before efficiency, so 7.4 at η = 0.22, not 4

### B-07: conversion photons converge at the focus

**Check.** Emission normal to a spherical surface converges at its centre of curvature [C-009]. Whether the sensor accepts that cone is a separate question (B-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.4; C-009
- **Summary:** standard dish-antenna geometry

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
