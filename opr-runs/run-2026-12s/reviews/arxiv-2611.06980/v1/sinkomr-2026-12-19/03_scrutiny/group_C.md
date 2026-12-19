# Group C: Anhysteresis function and parameter identification

Calculations by the reviewer from Tables I and II are marked "calculation".

### C-01: Angular dependency of the anhysteresis function

**Claim (verbatim).** "The anhysteretic part of the model is also given an angular dependency." (Abstract; Sec. III-B)

**Internal evidence.** Eq. (14) is the Pacejka-type function; Eqs. (15)–(17) interpolate its four parameters between an easy-axis and a hard-axis set with weight w = tⁿ, where t = φ/(π/2). Table I gives both sets and four exponents. I evaluated Eq. (14) with Table I at 5000 kA/m: 1.309 T (easy) and 1.113 T (hard), which agree with the dashed curves of Fig. 6 at that field (±0.02 T), and at 1000 kA/m 1.263 T and 0.332 T (calculation). The dependence is defined as stated.

**Literature.** The function is taken from [17] (not opened, C-014).

**Alternatives.** Not needed for a statement of construction. Properties of the interpolation that matter for later claims are noted here and judged in D-01 and in the methods review: with n_Js = 0.2000, w at 15° is 0.70, so the interpolated Js is 1.314, 1.422, 1.439, 1.450, 1.458, 1.465 and 1.471 T at 0°, 15°, 30°, 45°, 60°, 75° and 90° (calculation). The saturation polarization of one material thus changes by 8% between 0° and 15° in the model, and the easy-axis and hard-axis values differ by 12%, while a saturation polarization is normally a property of the material and not of the field direction; the hard-axis curve in Fig. 6 reaches only about 1.1 T at 5000 kA/m, so Js = 1.471 T there is an extrapolation.

**Standard practice.** An angle-dependent anhysteresis is a common way to include anisotropy; physical constraints on its parameters (a single Js) are optional.

**Strongest reading.** The anhysteresis has an angular dependency through Eqs. (15)–(17).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (14)–(17), Table I, Fig. 6
- **Summary:** The angle-dependent anhysteresis is defined and reproduces Fig. 6 from Table I.

### C-02: "Convex combination"

**Claim (verbatim).** "each anhysteresis parameter p ∈ {Js , a, b, c} is a convex combination of its easy- and hard-axis fit" (p. 3)

**Check.** Eq. (17) is p(t) = p_easy^(1−w) · p_hard^w, a weighted geometric mean, and the Table I caption says "Geometric Interpolation". It is a convex combination of the logarithms of the parameters (and it lies between the two values) but not a convex combination of the parameters themselves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Eq. (17); Table I caption
- **Summary:** The interpolation is geometric, convex only in the logarithm.

### C-03: One additional fitting parameter

**Claim (verbatim).** "The only additional fitting parameter is the exponent n for every anhysteresis parameter, and the axis fits are unaffected because w = 0 and w = 1 on the easy and hard axes, respectively." (p. 4)

**Check.** The second half is correct. The first half reads as one exponent; Table I lists four (0.2000, 0.2081, 1.741, 2.937) and Sec. IV says "one interpolation exponent np per parameter ... (12 parameters in total)". The anhysteresis thus has 8 axis parameters plus 4 exponents, and the pinning adds 2, so 14 fitted parameters describe seven loops.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Sec. IV, p. 4
- **Summary:** Four exponents are fitted, not one, which matters for judging a fit.

### C-04: Fit to pulsed-field measurements

**Check.** The statement says what was done. Figs. 6–9 show measured curves at seven angles. The paper gives no sample, grade, shape, size, temperature, pulse length, calibration, field correction or uncertainty (AH-4, AH-5; Topic 1 of the methods review), so what the curves are cannot be checked from the paper. As a statement of what was fitted it stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Figs. 6–9
- **Summary:** The fit to pulsed-field data at seven angles is shown; measurement details are missing.

### C-05: Single pinning cell

**Check.** The reason is stated and sound: only major loops are measured, so more cells would not be identifiable. The consequence is that every inner trajectory of the model is a recoil line with constant j (the reversible field does not move inside the ellipsoid), so the model carries no information about minor loops (see D-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV, p. 4
- **Summary:** A single cell is a justified choice for major-loop data.

### C-06: Extraction of the anhysteresis

**Claim (verbatim).** "J meas is the anhysteresis extracted from the measured loops as the mean of the ascending and descending branch fields at equal polarization." (p. 4)

**Check.** For a single play particle with a symmetric pinning region the mean of the two branch fields at equal polarization is the anhysteresis, so the procedure is consistent with the model. In a real magnet with a distribution of switching fields it is an approximation (the loop centre is not necessarily the anhysteresis), and the paper does not compare with a measured anhysteresis. The branches must also exist at the same polarization: the loops of Figs. 7 and 9 are shown to ±2000 kA/m, while Fig. 6 runs to about 5000 kA/m, so the loop range used is not stated. Because the pinning stage then fits the loop width that remains, the two stages are coupled by construction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 4; Fig. 6
- **Summary:** Consistent with the single-particle model; not compared with an independent anhysteresis.

### C-07: Same data for fitting and comparison

**Check.** Stated by the paper in Sec. IV, and true of Eq. (18), which sums over all seven loops. This is the paper's own limitation. It is not repeated in the abstract or the conclusion (see D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV, p. 4; Eq. (18)
- **Summary:** The paper states that the comparison is a fit, not a prediction.

### C-08: κhard/κeasy = 0.9127

**Check.** 903.3/989.7 = 0.91270 (calculation), as stated. No uncertainty on either fitted value, so the ratio has none (P-3, P-4); the number of digits is not supported by anything shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II; Sec. IV
- **Summary:** The ratio follows from Table II.

### C-09: Why the ratio is near 1

**Claim (verbatim).** "is near 1 (isotropic materal), because the coercivity is only decreasing for high inclination angles, as seen in Figure 7" (p. 4)

**Internal evidence.** Fig. 7, read from the plot at 400–800 dpi: the measured loops at 0°–45° cross j = 0 at about ±0.9–1.0 MA/m (±0.1) and the 90° loop at about ±0.47 MA/m (±0.05, read from the curve's pixel position at j = 0), so the coercive field falls only at large angles, as written. The model crosses j = 0 at about 0.90 MA/m at 90° because κ_y = 903 kA/m (Phase 7 pixel reading of Fig. 7: ±0.88–0.92 MA/m; the first version of this block gave 0.96 MA/m). Calculation: with κx and κy of Table II, the effective pinning along a direction at φ to the easy axis is κ_d = (cos²φ/κx² + sin²φ/κy²)^(−1/2) = 989.7, 983.1, 965.8, 943.5, 922.8, 908.4, 903.3 kA/m at 0° to 90° in steps of 15°. So the ratio near 1 is the compromise of a fit that is dominated by the 0°–45° loops, and the model's hard-axis coercivity is about twice the measured one. In addition, in Fig. 7 the measured 60°–90° loops steepen at |h| ≈ 1.2–1.9 MA/m, above the model's switching at about 1 MA/m. The ratio "near 1" does not show that the pinning is nearly isotropic; it shows that the single ellipsoid cannot describe both groups of angles. The paper acknowledges the deviation above 45° (D-02).

**Strongest reading.** The fitted ellipsoid is nearly spherical because the loops for 0°–45° have nearly the same coercive field. The explanation does not support the parenthetical "isotropic material".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; Table II; calculation
- **Would settle it:** The measured coercive field and switching field as a function of angle, tabulated with uncertainty, next to the model values.
- **Summary:** Coercivity is flat to about 45° as stated, but the near-1 ratio is a fit compromise, not isotropy.

## Group C summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-01, E-01), C-04 and C-07 (D-01), C-08 (C-09)
- Registry changes made in this phase: none
