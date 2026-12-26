# Group C: Magnetic source

### C-01: magnetic force probed

**Claim (verbatim).** "By varying coil currents, we probe a spatially varying magnetic force with three interferometers in a line." (Abstract)

**Internal evidence.** Fig. 3b,c: the slope rises from 0.16 to 1.43 rad/mm over a threefold range of β. M/β² is 0.077, 0.077, 0.074, 0.071, 0.076; a least-squares line M = aβ² + b made for this review gives a = 0.075 and b = −0.004 rad/mm. This is the quadratic-Zeeman signature.

**Literature.** α as in A-07.

**Alternatives.** A field-independent optical or gravitational slope would not scale with β². Current-dependent heating or vibration would not give a clean β² law.

**Standard practice.** Order-of-magnitude check (P-14): for a uniform gradient G = 4.32 G/cm, the phase slope is Keff T² · (2h|α|G²/m) = 3.22 × 10⁷ × 10⁻⁴ × (2 × 6.63 × 10⁻³⁴ × 287.6 × 432² / 1.443 × 10⁻²⁵) = 3.22 × 10³ × 0.493 = 1.59 rad/mm, against 1.43 measured (0.90). The agreement for a finite coil is good.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b, 3c
- **Summary:** Phase slope scales as the square of the applied gradient with the expected magnitude.

### C-02: slope and curvature from one joint fit

**Claim (verbatim).** "A joint fit recovers the phase slope from the outer sites and estimates curvature using the middle site." (Abstract)

**Internal evidence.** Definitions on pp. 4–5; Figs. 2c, 3c, 3d.

**Literature.** Three-cloud curvature measurement is established [C-001].

**Alternatives.** Not applicable: a statement of method.

**Standard practice.** Uncertainties from whole-shot resampling (P-2).

**Strongest reading.** As written; "estimates" does not assert that the curvature is resolved (see C-07).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: pp. 4–5
- **Summary:** Slope and second difference are both obtained from the three fitted site phases.

### C-03: steeper with gradient

**Check.** Fig. 3b shows monotonic steepening from 0.32 to 2.85 rad across 2 mm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly.

### C-04: fitted coil offset

**Check.** Fig. 3c's curve with x_c = −1.23 mm follows the five slopes (largest visible gap at 3.60 G/cm, about 1.5 error bars). No uncertainty on x_c, no residuals, and the "fixed" amplitude calibration is not given (P-3). The fit has no static background slope; the review's own line fit (C-01) suggests it is small.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** One-parameter fit reproduces the slopes; its uncertainty is not quoted.

### C-05: gradient precision

**Check.** M ∝ β², so δβ/β = δM/(2M). With δM ≈ 0.018 rad/mm (Fig. 3c bar, read) and M = 1.43, δβ = 0.63 % of 4.32 G/cm = 0.027 G/cm = 0.27 µT/mm, consistent with 0.30. It is statistical only, as the sentence says ("standard error").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the slope error.

### C-06: curvature agrees with prediction

**Check.** 0.150 ± 0.089 against 0.121 rad/mm² at 4.32 G/cm is 0.3σ; the other points are within 0.5σ (Fig. 3d).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** All points agree with the model within their errors.

### C-07: the comparison tests the interior prediction

**Claim (verbatim).** "This comparison tests the predicted change in the interior response using a calibration based on the endpoint slope." (p. 6)

**Internal evidence.** The same data agree with no change at all. Read from Fig. 3d, (value/error)² for zero change is 0.14, 0.22, 0.59 and 2.84, about 3.8 for four points (they share the reference, so this is indicative). The largest point is 1.7σ from zero. The predicted full-range change, 0.121, is 1.4 times its error bar.

**Literature.** Rosi et al. resolved a three-cloud curvature from source masses [C-001], showing what a resolved test looks like.

**Alternatives.** "No curvature change" fits; so would a curvature twice the model's.

**Standard practice.** A test should be able to reject the plausible null (P-4, P-7).

**Strongest reading.** The measured curvature change is consistent with the model and does not yet discriminate it from zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d; p. 6
- **Would settle it:** About 3 to 4 times smaller curvature errors (roughly 10 times more shots if errors average as N^(−1/2)) or a source with a larger curvature, so that model and zero differ by several σ.
- **Summary:** The curvature data agree with the model and also with no change, so they do not test it.

### C-08: separation from fixed offsets

**Check.** Curvature is differenced against the 1.44 G/cm setting, removing static offsets. The slope is fitted without a static term; the review's fit M = aβ² + b gives b = −0.004 rad/mm, so this does not matter at the plotted precision.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Modulating the source separates it from static terms.

### C-09: one coil model for both observables

**Claim (verbatim).** "This calculation links both spatial observables to the same coil geometry and pulse sequence." (p. 5)

**Internal evidence.** Eq. (6) is stated; coil dimensions and currents are deferred to the Supplementary Information. The model curve of Fig. 3d rises almost linearly: 0, 0.033, 0.065, 0.095, 0.121 rad/mm² (600 dpi crop, ±0.002). For a field wholly proportional to β, every term of |B|² scales as β², and the change from 1.44 G/cm would be 0, 0.019, 0.045, 0.079, 0.121. The difference, up to 0.02, is well above the reading error. A part of the field that does not scale with β (bias, earth or unequal coil currents) could explain it; none is described.

**Literature.** None.

**Alternatives.** As above: an undisclosed fixed field or non-proportional currents; or a modelling error.

**Standard practice.** Coil parameters needed to repeat the calculation (P-3).

**Strongest reading.** A model calculation was made; its curvature prediction cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Eq. (2), (6)
- **Would settle it:** Coil dimensions, both coil currents at each setting, and any bias field.
- **Summary:** Model inputs are missing, and the plotted curvature change is linear in β where a proportional field gives β².

## Group C summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
