# Group E: Context, comparisons and significance

Passages re-read: Sec. I (p. 2); pp. 9–10; Conclusion; Fig. S5.

### E-01: R(φ) as a probe of rotational symmetry breaking

**Check.** Background. Two of the cited works were opened and use R(φ) this way: [12] on KTaO3 interfaces [C-005] and [15] on few-layer NbSe2 [C-003]. The others ([7], [9]–[11]) were not opened; the statement needs no more.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Slight misalignment can alter in-plane magnetoresistance

**Check.** Reference [13] cautions that "a very small misalignment (< 1°) between the plane of the sample and the magnetic field can easily result in a misleading artifact signal" [C-001]; [14] that "even a tiny canting from the precise in-plane alignment can significantly decrease the Bc2" [C-002]. The paper's own data (B-03, Fig. S4(a)) show the same. [16], [17] not opened.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-03: A previous study ascribed the anisotropy in FeSe/STO to an out-of-plane component

**Check.** Reference [13] (full text) concludes that the anisotropy "is more likely due to a small out-of-plane misalignment angle when mounting the sample rather than an intrinsic effect" [C-001]. Accurate. That study also used a remount with an in-plane rotation (45°) as its control, so the remounting control of this paper (B-03) repeats an approach already applied to this material; the paper's description of [13] does not say so.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-04: Earlier treatments were mainly qualitative or a simple projection

**Claim (verbatim).** "In previous studies, field misalignment was mainly discussed qualitatively or estimated using a simple projection model, in which the misalignment angle was estimated by projecting the magnetic field along the out-of-plane or in-plane orientation." (p. 9)

**Internal evidence.** No analysis in the paper; it is a characterization of the literature.

**Literature.** For [12] the statement fits: misalignment is excluded by equating a resistance ratio with the cosine of a putative angle ("a putative misalignment angle estimated up to 88.03° (cos 88.03° = 0.03)") [C-005]. For [15] it fits in part: a cone-precession picture is used to estimate an angle of about 2.44° and compare it with image analysis [C-003]. For [13] the misalignment enters a fit of the angle-dependent Hc2 to the 2D Tinkham formula with a fixed misalignment angle [C-001], which is more than a qualitative discussion. And [14], cited by the paper only for the two-axis procedure, gives in its Methods an analytic expression for the out-of-plane angle of a canted sample during azimuthal rotation and uses it to subtract a fitted canting angle of 0.78° [C-002]; that is a geometric model of the same kind as Eq. (1), without the field-tilt term.

**Alternatives.** Not applicable.

**Standard practice.** A novelty framing should acknowledge the closest prior treatment.

**Strongest reading.** Several earlier studies estimated misalignment qualitatively or by a projection; at least one cited study ([14]) already used a geometric θ(φ) model for a canted sample. The paper's model extends that by adding a tilt of the field relative to the rotation plane and combining it with an N-fold term.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002; C-003; C-005
- **Would settle it:** a comparison of Eq. (1) with the expression in [14], stating what Eq. (1) adds.

### E-05: Misalignment was ruled out when the required angle was too large

**Check.** [12]: a ratio of 0.03 "corresponds to a putative misalignment angle estimated up to 88.03°", "impossible" in their setup [C-005]. [15]: an angle of about 2.44° would be needed, "approximately one order of magnitude" above the estimated tilt [C-003]. [11] not opened. The characterization is accurate for the two read.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-06: Two-axis rotator alignment by polar scans at each azimuth

**Check.** [14]: "the polar angle θ dependence of magnetoresistance determines the θ = 0° orientation" and "to keep the B field parallel to the crystal plane at different ϕ, one must continuously tune the θ0" [C-002]. Accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-07: Two-axis procedure takes about 30 times as long

**Check.** No basis is given (no number of polar points per azimuth, no measurement times), and [14] does not state a time ratio in the parts read [C-002]. The number is plausible for a map of tens of polar points per azimuth, but it is asserted. It affects no conclusion.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 9–10; C-002
- **Would settle it:** the scan parameters (polar points per azimuth, time per point) behind the factor of 30.

### E-08: The model quantitatively reproduces single- and double-dip lineshapes and identifies misalignment conditions

**Claim (verbatim).** "By considering the geometric misalignment and the possible in-plane anisotropy, our model quantitatively reproduces the observed single-dip and double-dip R(φ) line shapes and identifies the corresponding misalignment conditions." (p. 10)

**Internal evidence.** A fit is shown for one sample in one mounting (sample 4, Fig. 4(a)), in the double-dip regime. The single-dip curves (sample 2, Fig. 2(c); sample 3 before remounting, Fig. 2(d); sample 4 after remounting, Fig. S4(c)) are matched only qualitatively to the simulated Fig. 3(f); no fit or angles are reported for them. The remounting pair of sample 3, the experiment the headline rests on, is not fitted (AH-4), so the model is not shown to account quantitatively for the change it is meant to explain. For sample 4 the fitted angles carry no uncertainty (D-07) and the fit procedure is not disclosed (D-04).

**Literature.** Not applicable.

**Alternatives.** As in D-04: the model's flexibility makes close agreement expected for smooth curves.

**Standard practice.** A claim of quantitative reproduction across lineshapes needs fits for each lineshape, ideally both mountings of one sample with shared intrinsic parameters (AH-4).

**Strongest reading.** The model explains the single- and double-dip shapes qualitatively and reproduces the double-dip curves of one sample quantitatively, with sub-degree angles; quantitative identification of the misalignment conditions is shown only for that sample, without uncertainties.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Fig. 4(a) (only fit shown); Figs. 2(c),(d), S4(c) (no fit); p. 9
- **Would settle it:** fits of sample 3 before and after remounting (and sample 4 after remounting) with the angles and their uncertainties, and the intrinsic term shared between mountings.

### E-09: Model broadly applicable to other device geometries

**Check.** Eq. (1) is pure geometry and holds for any device. The mapping from θ(φ) to R(φ) needs the R(θ) of that geometry, and a geometry-specific in-plane term (D-03); neither is shown for any geometry other than the four-probe bar. The Corbino data (Fig. S5) are not modelled.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1); Fig. S5 (not modelled)
- **Would settle it:** a fit of the Corbino data of Fig. S5(c) with the same model.

### E-10: Corbino measurements also affected by out-of-plane components

**Check.** Fig. S5(c) at 15 and 17 K shows a modulation with one maximum per 360° (near 180°–270°) and amplitude about 0.1–0.2 Ω. As argued in B-05, a large onefold component is not expected from an intrinsic in-plane response and is what a tilted field produces (C-03), so the observation supports the statement. No remount or fit of the Corbino sample is shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-11: A practical framework for disentangling misalignment and investigating rotational symmetry breaking

**Claim (verbatim).** "Our work provides a practical framework for disentangling the misalignment effect and investigating the in-plane rotational symmetry breaking in two-dimensional or layered superconductors." (Abstract)

**Internal evidence.** What the paper provides: a correct and general geometric expression (C-01); a clear qualitative account of when single and double dips arise (C-03, C-04); a demonstration that remounting changes the low-temperature lineshape (B-03, B-05); and one fit that separates a misalignment term from a twofold term (D-04). What limits it as a framework for identifying intrinsic rotational symmetry breaking:
- the residual twofold term that the framework isolates is not shown to be intrinsic; in the four-probe geometry used, field-to-current and field-to-crystal-axis dependences coincide, and a conducting FeTe capping layer is present (D-03);
- the fit procedure, the R(θ) input and the parameter uncertainties are not given (D-04, D-07, D-08), so another group could not apply the procedure as described (P-2);
- it is demonstrated on one fitted sample (P-17), and the misalignment angles are not checked independently (AH-1).

**Literature.** Two-axis mapping [14] removes the canting directly at higher cost [C-002]; the present route is offered as complementary (p. 9), which is a fair framing.

**Alternatives.** As in D-03.

**Standard practice.** A method paper's framework claim needs the procedure specified fully and a validation in which the answer is known (for example, a deliberately canted mounting with a measured tilt, as in [15] [C-003]) (AH-1, AH-2).

**Strongest reading.** The paper gives a useful geometric model and a demonstration that it can account for, and subtract, mounting-induced misalignment in single-axis R(φ) data on FeSe/STO; it does not yet supply a fully specified, validated procedure, and the residual term it isolates is not shown to be intrinsic.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); Fig. 4; p. 9 (fit details absent); Data availability statement; C-002; C-003
- **Would settle it:** a validation on one film in which the tilt is set deliberately and measured independently, the fitted angles recovered with uncertainties, and the twofold term measured with two current directions.

## Group E summary

- Verdicts: 6 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
