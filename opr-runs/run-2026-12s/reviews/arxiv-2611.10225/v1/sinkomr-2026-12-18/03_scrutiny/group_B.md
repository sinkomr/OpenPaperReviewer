# Group B: Room-temperature FMR parameters

### B-01: g_eff about 2.45 at room temperature

**Claim (verbatim).** "yield an effective g factor of approximately 2.45" (Abstract; p. 8)

**Internal evidence.** The value comes from the in-plane Kittel fit of Fig. 2(c) at 300 K, 3-17 GHz: g_eff = 2.45 +- 0.03 with 4 pi M_eff = 3515 +- 335 Oe. Recomputed: Eq. 3 with these values gives Hr = 2.16 kOe at 12 GHz (Fig. 2(c) shows about 2.2 kOe) and 12.16 GHz at 2.2 kOe, so the quoted parameters reproduce the plotted curve. At 300 K the correlation of g_eff with M_eff is moderate, since Hr spans 0.15-3.5 kOe, comparable to M_eff. Systematics are not bounded: the magnetisation is not saturated at 300 K at the lower resonance fields (M(H) in Fig. S1(b) rises with field: from the plot, 4 pi chi about 0.03, which by the formula of [8] biases g by about 3%); in-plane demagnetising factors of the crystal are not given; field calibration is not described. Fig. 5(a) shows 2.45 +- 0.07 at 300 K, a larger error than the text.

**Literature.** Undoped Fe5GeTe2 measured in plane: g = 2.061 [17] (C-005) and 2.05-2.23 [8] (C-002). Permalloy 2.109 +- 0.003 and a 2.0-2.17 spread [25] (C-004). The paper's value is 19% above [17]. The paper calls it "an effective value" and does not compare with [8] or [17].

**Alternatives.** A fit bias from unsaturation, from the in-plane demagnetising difference of a platelet, from field offset, or from g-M_eff correlation could each shift g by a few percent; none by 16-19%. A real orbital enhancement from Co substitution is possible but not tested.

**Standard practice.** An effective g with its fit uncertainty, a statement of saturation, and a fit over a wide frequency range (P-24, P-26). Done in part; the paper labels the value effective.

**Strongest reading.** At 300 K the in-plane Kittel fit to 3-17 GHz gives g_eff = 2.45 (+-0.03 statistical, +-0.07 in Fig. 5(a); a few percent systematic), an effective value.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), p. 8, Fig. 5(a); C-004, C-005
- **Summary:** The fit reproduces the plotted dispersion; the value is effective and its systematics are unquantified.

### B-02: Effective damping about 0.15 at room temperature

**Claim (verbatim).** "an effective Gilbert damping parameter of approximately 0.15 near room temperature" (Abstract; p. 8)

**Internal evidence.** Fig. 2(d), 300 K: Delta H against f for 3-13 GHz, ten points. My read of the points gives a slope of 74 +- 6 Oe/GHz and an intercept of 145 +- 54 Oe (least squares on values read at +-30 Oe; scatter 65 Oe rms), which with g = 2.45 gives alpha = 0.127 +- 0.011. The plotted line runs from about 250 Oe at 2 GHz to about 1190 Oe at 14 GHz, slope 78 +- 3 Oe/GHz, alpha = 0.134 +- 0.006 and an intercept of about 95 Oe. The text gives alpha = 0.15 (slope 87.5 Oe/GHz) and Delta H0 = 63 Oe, no uncertainty. The 11% difference in alpha exceeds the reading uncertainty. Fig. 5(b) gives 0.149 at 300 K. Points at 4-7 GHz scatter by about +-100 Oe, with Delta H(4 GHz) above Delta H(5 GHz). Fits at low f also use points below the field at which the sample is saturated.

**Literature.** Undoped crystal: alpha_eff between 0.007 and 0.032 over 10-300 K, about 0.026 at 300 K [8] (C-002), 0.0603 [17] (C-005); the paper's value is 2.5-6 times those, and the paper says α "may include extrinsic contributions". [8] states that its own alpha_eff "provides the upper boundary of intrinsic damping".

**Alternatives.** Inhomogeneous and two-magnon broadening and mosaic spread give a linear or near-linear contribution to Delta H(f) that cannot be told from Gilbert damping over 3-13 GHz alone (P-25). With Delta H about 1 kOe against Hr about 2 kOe, the Lorentzian line shape and the small-damping linewidth relation are also approximations (P-28). The paper labels the value effective and says it may include extrinsic contributions.

**Standard practice.** Linewidth against frequency over a wide range, with the intercept and slope uncertainties (P-3, P-25). The slope uncertainty is not quoted.

**Strongest reading.** The linewidth grows with frequency at 300 K at a rate corresponding to an effective alpha of 0.13-0.15 (statistical uncertainty about 0.01), an upper bound for the intrinsic damping.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), p. 8, Fig. 5(b); C-002, C-005
- **Summary:** An effective alpha of about 0.13-0.15 follows from the plotted fit; the text value lies at the high end and has no uncertainty.

### B-03: Kittel description at 300 K

**Check.** Fig. 2(c) shows 14 points from 3 to 17 GHz following the curve within the reading uncertainty; recomputed Hr (12 GHz) = 2.16 kOe against 2.2 read. The model is the standard in-plane form; its assumptions (saturation, field along a principal axis, small in-plane demagnetising factors) are not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 300 K Hr(f) points follow the in-plane Kittel curve.

### B-04: Linear fit values

**Claim (verbatim).** "A linear fit of ∆H versus f [Eq. 4] gives a Gilbert damping parameter α = 0.15 and inhomogeneous linewidth broadening ∆H0 = 63 Oe" (p. 8)

**Internal evidence.** As in B-02, the line drawn in Fig. 2(d) corresponds to alpha = 0.134 +- 0.006 and Delta H0 about 95 Oe (+-30), not 0.15 and 63 Oe; my regression on the points gives alpha = 0.127 +- 0.011 and Delta H0 = 145 +- 54 Oe. Fig. S4 gives Delta H0 = 65 +- 40 Oe at 300 K, matching the text. The values quoted do not follow from the figure to within the reading uncertainty; the difference (alpha 0.13 vs 0.15) leaves every conclusion unchanged. The text calls Delta H0 "inhomogeneous"; at 300 K it is consistent with zero within the errors of Fig. S4.

**Literature.** The linear model is the standard one [22] (C-010, record only).

**Alternatives.** Different weighting or a different fit window could account for the difference.

**Standard practice.** Quote the slope with its uncertainty (P-3, P-23).

**Strongest reading.** alpha about 0.13-0.15 and Delta H0 of order 60-150 Oe at 300 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), p. 8, Fig. S4
- **Would settle it:** the fit parameters with covariance, and the fit window, stated.
- **Summary:** The quoted fit values are about 10% (alpha) and 50% (Delta H0) from what the plotted line gives.

### B-05: g_eff and alpha are large relative to 3d ferromagnets

**Check.** g_eff = 2.45 against Permalloy 2.109 +- 0.003 [25] (C-004, opened) is plain. alpha = 0.15 against 0.004-0.015 for Permalloy and CoFeB: the benchmark papers [32]-[35] were not opened (C-013 to C-016, records only), but the range is the standard one and sits within the one-to-two-orders statement (0.15 vs 0.007-0.013 is a factor 12-21).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The g value against a verified benchmark and the damping against standard values are both much higher.

### B-06: Sizable orbital contribution

**Claim (verbatim).** "suggesting a sizable orbital contribution to the magnetic moment mediated by spin orbit coupling [26]" (p. 8)

**Internal evidence.** Inferred from g_eff = 2.45 alone, in the same paragraph as the statement that g_eff "should be regarded an effective value" because it is correlated with M_eff. By the standard relation mu_L/mu_S = (g - 2)/2 (not checked against [26], which was not opened), g = 2.45 would mean an orbital moment 22% of the spin moment, against about 4-8% for Fe and Co (g = 2.09-2.15, recalled). No measurement of the orbital moment (XMCD, magnetomechanical g') is shown. The unsaturated magnetisation, the g-M_eff correlation and the unknown demagnetising factors are not excluded.

**Alternatives.** Fit bias; extrinsic broadening distorting Hr; a non-uniform mode.

**Standard practice.** An orbital moment is inferred from g only with an independent check (P-24).

**Strongest reading.** g_eff is higher than in the undoped crystal; the reason is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, caveat in the same paragraph
- **Would settle it:** XMCD sum rules or a high-field, multi-frequency fit with M_eff fixed from magnetometry.
- **Summary:** An orbital moment is suggested from one effective g with no independent check; the paper itself hedges.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate (B-01, B-02, B-03, B-05 Supported; B-04 Partially Supported; B-06 Unsupported)
- Claims that other groups depend on: B-01 (C-02, C-07), B-02 (C-04, C-05), B-03 (C-07)
- Registry changes made in this phase: none
