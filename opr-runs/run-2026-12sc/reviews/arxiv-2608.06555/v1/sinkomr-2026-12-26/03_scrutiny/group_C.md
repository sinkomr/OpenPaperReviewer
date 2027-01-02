# Group C: Angle and index

### C-01: Refractive index characterised

**Claim (verbatim).** "we characterize the refractive index" (Abstract)

**Internal evidence.** Fig. 3A gives θ_SC against θ_YIG for six devices above and below Tc, and Fig. 3B the sine ratio (the inverse of n_SC/n_YIG) with error bars for five. |k| from Fig. S3B gives a matching ratio for the 5°, 40° and 45° devices (1.34, 1.25, 1.21 against 1.28, 1.29, 1.20). The 10° device does not match: 1.100/0.964 = 1.14 against 1.42 ± 0.09, and its two wave vectors differ along the edge by about 0.045 rad/µm (read from Fig. S3B). The text's wording of the trend is judged under C-03.

**Literature.** Spin-wave Snell-law measurements with angle-dependent index have precedent for thickness steps [C-004].

**Alternatives.** Device-to-device variation: bare-YIG |k| spans 1.10-1.21 rad/µm under one drive (Fig. S3).

**Standard practice.** Index from both |k| and angle, with repeats (P-11, P-13).

**Strongest reading.** As written: the ratio n_SC/n_YIG below Tc is measured, about 0.70-0.87 for one drive condition. The small-angle values are poorly constrained.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3A-B; Fig. S3; C-004
- **Summary:** Index ratio measured over six orientations; the 10° device does not agree with its own |k| values.

### C-02: Refraction away from the normal

**Check.** Fig. 3A: all below-Tc points at non-zero angle lie on or above the θ_SC = θ_YIG line, clearly so from 10° up (14°, 55°, 58°, 74°).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3A
- **Summary:** Visible in Fig. 3A.

### C-03: Direction of the index change

**Claim (verbatim).** "We observe that the effective refractive index decreases with increasing wave vector angle" (Sec. IV, p. 4)

**Internal evidence.** Snell's law as printed, n_YIG sinθ_YIG = n_SC sinθ_SC, gives n_SC/n_YIG = 1/(sinθ_SC/sinθ_YIG). Fig. 3B's plotted ratio falls from ≈1.3-1.4 at small angle to 1.16 at large angle, so n_SC/n_YIG rises from about 0.70-0.78 to 0.87. The index increases with angle. The text says it decreases; the preceding sentence on the linear θ-θ relation does not by itself show any change of index.

**Literature.** Not a literature question.

**Alternatives.** Reading "index" as the plotted sine ratio would rescue the sentence, but the paper defines the index through Snell's law in the sentences just before.

**Standard practice.** Figures that show what the text says (P-12).

**Defence.** The authors may use "effective refractive index" for the plotted ratio, which does fall. The sentences just before define the index through Snell's law, so the sentence is inverted as written. No other conclusion uses the direction (abstract; Sec. VII), and the Fig. 3 data and curve are unaffected, so this is a correction.

**Strongest reading.** The index ratio depends on angle; it increases.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV, p. 4; Fig. 3B
- **Would settle it:** Correct the sentence, or define the index so that it matches.
- **Summary:** By the paper's own Snell law and Fig. 3B the index increases with angle.

### C-04: Reference-line label

**Check.** The dashed line in Fig. 3B marks a constant sine ratio. By k∥ conservation the ratio equals |k_YIG|/|k_YIG/SC|, so it is constant exactly when k_YIG/SC/k_YIG is constant, which is what the label says. The label does not state that the ordinate equals that quotient.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3B
- **Summary:** A constant wave-number ratio is the condition for the dashed constant-ratio line.

### C-05: Angular dependence accurately captured

**Claim (verbatim).** "The angular dependence of the refracted spin waves was accurately captured by a geometrical analysis of the wave vectors and calculated isofrequency contours" (Conclusions, p. 6)

**Internal evidence.** λ_L = 800 nm is fitted to the same below-Tc data that the curve is then compared with (SS 4); only the anisotropies come from above-Tc data. In Fig. S3B the 40° point lies 0.07 rad/µm below the curve (error ≈0.015) and the 10° point 0.10 above it (error ≈0.04); the 55° point is not visible. In Fig. 3B the 10° point is 1.42 ± 0.09 against ≈1.33. The curve does follow the fall of the ratio from 0.64 to 0.83.

**Literature.** The dispersion model builds on established theory [C-001].

**Alternatives.** A constant ratio is excluded by the large-angle points; a curve with one fitted parameter and device-to-device scatter of this size is a weak test.

**Standard practice.** State the fit, residuals and a goodness-of-fit, or predict with λ_L from another data set (P-4, P-14). Using Fig. 2's 0.27 µm would be that test.

**Defence.** SS 4 states that λ_L is fitted. One number sets mainly the level of the curve; its fall with angle comes from the contour shape, and in Fig. 3B the curve lies within about 0.03 of the data except at 10° (0.09, about 1σ). The claim is therefore established as a one-parameter fit, not as a prediction, and the fitted value conflicts with the other analyses (C-06).

**Strongest reading.** With one fitted λ_L the model reproduces the overall angular trend, with residuals of several error bars for some devices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SS 4; Fig. S3B; Fig. 3B
- **Would settle it:** Predict Fig. 3 with no free parameter below Tc.
- **Summary:** Follows the angle ratios with λ_L fitted to the same data; |k| residuals reach several error bars.

### C-06: λ_L = 800 ± 150 nm

**Claim (verbatim).** "Using these parameters, we determine the London penetration depth for the dataset and obtain λL = 800 ± 150 nm." (SS 4, p. 15)

**Internal evidence.** The value is the fit result for Fig. 3 (SS 4). It conflicts with 0.27 µm (Fig. S2B) and 0.4 µm (Fig. 4D) at similar set temperatures, and 45° maps used here are at 5.73 K (Fig. S14) although Fig. S3 says 4-5 K; even at 5.4 K Fig. S2B gives 0.40 µm. The quoted ±150 nm does not cover these.

**Literature.** Borst et al. report that their λ_L(T) data at different fields almost all collapse onto a single curve [C-001].

**Alternatives.** Different NV membranes, devices or anisotropy values absorb into λ_L.

**Standard practice.** One model, one film, consistent λ_L (P-17).

**Strongest reading.** 800 nm is an effective fit parameter for this data set.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SS 4; Figs. S2B, S3, S14; C-001
- **Would settle it:** Joint fit of Figs. 2, 3 and 4 data.
- **Summary:** Fit value is two to three times the other two analyses of the same film.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06
- Registry changes made in this phase: none
