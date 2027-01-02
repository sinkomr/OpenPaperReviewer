# Phase 3: Group E: Fits and statistics

### E-01: Ohm model describes the data

**Claim (verbatim).** "The continuum Ohm’s-law model describes the data well across all measurement configurations" (Sec. IV; Abstract)

**Internal evidence.** Table I gives a weighted RMS error of 64.8 ohm (Eq. 12). With weights 1/dR^2 and the Fig. 2 values, the weighted-RMS dR is 4.2 ohm, so chi-square is about 3600 for 13 degrees of freedom. The reviewer's finite-element model at the Table I parameters gives 61 ohm, and refitted 56 ohm; residuals reach about 0.02 to 0.03 RK (up to about 28 dR), and (4,5;2,1)+ is 0.0031 measured against 0.0050 modelled. Fig. 6 uses a log scale on which such differences are hard to see.

**Literature.** Bulk-dominated, Laplace-like potentials at elevated temperature are reported in C-007 and C-011, so the picture is plausible.

**Alternatives.** Contact geometry and device shape (reviewer variations of contact width and aspect ratio move the error between 39 and 75 ohm, never near 4 ohm); inhomogeneous conductivity; a further edge channel. The data's own identities can be met to about 7 ohm, so most of the misfit is the model, not measurement noise.

**Standard practice.** P-8: residuals are not compared with dR.

**Authors' best reply.** "Well" is relative to the other models, and Sec. IV.1 states that the modelled geometry is idealized. But the same section takes dR as the total uncertainty, and the conclusions (Sec. V, "all of the microscopic physics") do not carry the caveat.

**Strongest reading.** A two-parameter bulk model reproduces the main pattern of all configurations, to typically a few percent of RK, and far better than the chiral+non-chiral LB model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Eq. 12, Fig. 2
- **Would settle it:** Show linear-scale residuals; fit with the lithographic geometry and report reduced chi-square.
- **Summary:** The model follows the data to a few percent of RK, but misses by about 15 times the stated uncertainty (reduced chi-square near 280 using the paper's own error).

### E-02: Fitted conductivities

**Check.** Reviewer refit: sigma_xx = 0.322, sigma_xy = 0.955 (magnitude) for an assumed geometry; 0.31 to 0.33 and 0.94 to 0.97 across geometry variations. Scaling the weighted covariance by reduced chi-square gives about 0.016 and 0.020, against 0.002 and 0.005 quoted. The covariance formula in Sec. IV.1 uses an unweighted Jacobian while the fit is weighted. Strongest reading: sigma_xx about 0.30-0.33 and sigma_xy about 0.94-0.97 (in units the paper does not state, evidently e^2/h).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Sec. IV.1
- **Would settle it:** Use (J^T W J)^-1 scaled by reduced chi-square and add the geometry uncertainty.
- **Summary:** The central values are reproduced within geometry choices, but the quoted uncertainties ignore misfit and geometry and are several times too small.

### E-03: Near-equal model errors

**Check.** Reviewer refit: 56.3 to 55.7 ohm at nominal geometry. With aspect ratio changed by 5% the gain reaches 16%, but the fitted k is then negative, which is unphysical.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV.1
- **Summary:** The reviewer refit also finds the third parameter changes the error by well under 2% at the nominal geometry.

### E-04: Non-chiral coupling value

**Check.** Reviewer refit: k = -0.0035 +- 0.0075 (uncertainty scaled by reduced chi-square), and -0.017 to +0.010 across assumed geometries (contact width, aspect ratio). The reviewer geometry is estimated from Fig. 4, so these numbers are indicative. Strongest reading (reviewer's estimate): |k| of order 0.02 or less within this model class.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Would settle it:** Refit with the true geometry and propagate it into k.
- **Summary:** k is consistent with zero, but its uncertainty is understated; the reviewer estimates that the analysis supports a bound of order 0.01 to 0.02.

### E-05: Chiral model fits worst

**Check.** Reviewer refit gives 700 to 760 ohm against 56 ohm for the Ohm model. The model predicts near-zero values for (4,5;8,5)+ and (8,1;2,1)+ where 0.13 and 0.076 RK are measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Summary:** The difference is about a factor of ten in error and is reproduced.

### E-06: Chiral+non-chiral fit numbers

**Check.** With the Fig. 2 values, the stated weights and the stated lead-spacing factor, the reviewer gets k = 0.158 and 756 ohm; at k = 0.141 the error is 757 ohm. Other spacing factors and including the duplicates give 650 to 720 ohm. The unstated details of the fit may explain it. The ranking (E-05) is unaffected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Sec. III.D
- **Would settle it:** Publish the data and fitting code.
- **Summary:** A similar k is obtained, but the quoted error of 613.4 ohm is not reproduced (756 ohm with the stated settings; lowest found about 650 ohm).

### E-07: +M signature

**Check.** Direct solution with uniform k: 4.7e-7 at k = 0.1, equal to k^6/(1.1)^8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Summary:** Direct solution gives k^6/(1+k)^8, so k^6 is the correct leading order.

### E-08: -M signature

**Check.** Direct solution of the Sec. III.C matrix for N = 8 with uniform k (source and drain 1 and 8, no current elsewhere, R = (V2 - V1)/I, -M taken as the transposed matrix): 0.980 RK at k = 0.01, 0.826 at k = 0.1, 0.592 at k = 0.3, equal to 1/(1+k)^2. The formula omits the change in source current. The asymmetry argument becomes stronger, not weaker.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.C transmission matrix, Sec. IV
- **Would settle it:** Correct the expression.
- **Summary:** The exact result is RK/(1+k)^2, so the leading deviation is 2k, not k.

### E-09: Measured offsets

**Check.** Marker coordinates from the vector graphics of Fig. 2(c), scaled by its gridlines and averaged over |B| >= 0.3 T, give 0.0761 (+M) and 1 - 0.9286 = 0.0714 (-M), with up and down sweeps agreeing to 0.001. The difference from 0.077 is about 2 dR. The offsets are still similar in size.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** Check the value and give the data.
- **Summary:** Fig. 2(c) gives +0.076 and -0.071 RK; the second quoted value differs by 0.006 RK.

### E-10: Offset argument

**Claim (verbatim).** "The near equality of the observed offsets therefore provides immediate evidence that dissipation from non-chiral edge states is negligible." (Sec. IV)

**Internal evidence.** The paper states this for the chiral+non-chiral model. There the argument holds: a direct solution never gives a +M offset above about 0.02 for any k (0.076 is observed), and a k that gives the -M offset (a few percent) gives almost none at +M. With bulk conduction present, the bulk sets both offsets and they need not be equal: the reviewer's bulk model at the Table I parameters gives about +0.08 and -0.04 (refit: +0.08 and -0.07). For a coexisting channel an offset bounds k only once the bulk part is computed.

**Alternatives.** Geometry-dependent bulk asymmetry can compensate a non-chiral contribution.

**Authors' best reply.** The coexisting case is tested separately, by the combined fit (Sec. IV.1, Table I: k = 0.0016 +- 0.0017, F = 0.11). That answers the gap for the paper's conclusions, so this is a caveat on one argument.

**Strongest reading.** Non-chiral edge transport alone cannot explain the offsets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV, Fig. 2(c), Sec. IV.1, Table I
- **Would settle it:** Quote the bulk-model prediction for both offsets.
- **Summary:** The offsets exclude non-chiral states as the main source of the deviations; for a channel coexisting with bulk conduction the limit comes from the combined fit, which the paper reports.

### E-11: F-test threshold

**Check.** F(0.95; 1, 12) = 4.75 and F(0.95; 1, 15) = 4.54. The text also states nA - nB = 1 although nB > nA, a sign slip in Eq. 13. With only 8 independent quantities (C-05) the threshold would be near 6.6. The conclusion is unchanged because F is 0.11.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 13
- **Would settle it:** Use (1, N_eff - 3).
- **Summary:** Eq. 13 has 1 and N - 3 = 12 degrees of freedom, whose 95% threshold is 4.75; 4.54 belongs to (1, 15).

### E-12: F value

**Check.** (64.8^2 - 64.5^2)/(64.5^2/12) = 0.112. The test's assumption of random residuals is not met when the misfit is systematic, so it is indicative only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.1
- **Summary:** Recomputes to 0.11 (0.07 to 0.15 allowing for rounding); the F test assumes an adequate model, which E-01 questions.

### E-13: No strong evidence for non-chiral states

**Claim (verbatim).** "The addition of non-chiral edge states into the model does not significantly improve the fitting, and we conclude that there is not strong evidence for these states." (Abstract)

**Internal evidence.** Errors 64.8 and 64.5 ohm, k consistent with zero. The reviewer refit agrees; over the geometry variations F reaches about 4 only where k is negative.

**Alternatives.** A non-chiral channel strongly coupled to the bulk, or one whose effect is absorbed by a wrong geometry or by sigma_xx, would not be detected.

**Standard practice.** The test is run on a model that misses the data by many dR (E-01), and with the wrong degrees of freedom (E-11); neither reverses the sign of the result.

**Strongest reading.** These data at 2 K, analysed with these models, give no evidence for non-chiral states. The claim is worded that way.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Summary:** Within the models used, no geometry tried gives a significant, physical non-chiral term.

## Group E summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05, E-13
- Registry changes made in this phase: none
