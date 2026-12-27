# Phase 3: Scrutiny, group B: Resonant diffraction: magnetic order and critical scaling

### B-01: Standard relation between Bragg intensity and squared order parameter

**Check.** For resonant magnetic Bragg scattering the integrated intensity is proportional to the squared staggered moment in the kinematic limit; the paper does not discuss extinction or absorption corrections, which matter little for weak magnetic reflections. Routine.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A, p. 3

### B-02: Two components are visible, but Fig

**Check.** SM Fig. 4a shows a double-humped (1 2 0) rocking curve whose higher-omega hump weakens first on warming and a lower-omega hump persisting to 243 K, which matches the statement. But Fig. 2b plots Pk2 FWHM values up to about 237 K, i.e. above the stated 225 K disappearance, and the (3 2 -4) intensity is given as vanishing at 226-227 K. The text and Fig. 2b do not agree on whether Pk2 exists above 225 K.

- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; SM Fig. 4a
- **Would settle it:** A corrected Fig. 2b or text that states the temperature range over which Pk2 is present.

### B-03: Eq

**Claim (verbatim).** "Fitting the (1 2 0) integrated intensity profile (Fig. 2(a)) via Eq. 3 accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system [25], yielding TN ≈ 240 K and T3D ≈ 225 K." (Sec. IV.A.1, p. 4; Fig. 2a; Table I)

**Internal evidence.** Seven free parameters are fitted to roughly 17 points over 100-250 K. The 2D term has weight 0.29 and the 3D term 0.71 (Fig. 2a legend). Reduced temperatures reach t = (TN-T)/TN of about 0.55, far outside a critical window. Table I gives TN = 244 +/- 0.8 K and T3D = 225 +/- 0.03 K while the text gives 'TN ≈ 240 K' and Table II gives 243.26 +/- 2.26 K; an uncertainty of 0.03 K on a floating transition temperature from 17 points is implausibly small. No fit-range test, no residuals and no alternative model (for example a single exponent) are shown. Vale et al. fitted the order parameter of Sr2IrO4 with a single exponent, beta = 0.195(4) [C-001].

**Literature.** [25] is cited for the decomposition; its abstract reports a single order-parameter exponent and attributes critical scattering above TN to 2D XY-anisotropic Heisenberg behaviour [C-001]. The two-term decomposition is the paper's own construction.

**Alternatives.** A single-component fit with a crossover, a distribution of transition temperatures from sample inhomogeneity, or two crystal blocks with different TN can each produce a curve that two power laws also fit.

**Standard practice.** Critical-exponent fits are normally confined to a reduced-temperature window, with TN fixed from an independent measurement or its covariance with beta shown (P-25).

**Strongest reading.** Eq. 3 describes the (1 2 0) intensity well over 100-243 K, and the two components behave differently (one vanishes near 225 K, one persists to 240 K). That the fit 'accurately decouples' two kinds of correlation is not demonstrated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Table I; Sec. IV.A.1; C-001
- **Would settle it:** Fit the same data with a single power law and with Eq. 3 over several reduced-temperature windows, fixing TN, and compare fit quality and exponents with their covariances.

### B-04: beta1 = 0

**Claim (verbatim).** "Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) that persists above T3D is well described by an exponent of β1 ≈ 0.25. This value is close to the 2D XY (β ≈ 0.26) universality class [24, 30, 33]." (Sec. IV.A.1, p. 4; Table I)

**Internal evidence.** beta1 = 0.25 +/- 0.06 is 1.6 sigma below the 3D XY value of 0.345 and 1.9 sigma below the 3D Heisenberg value of 0.365 that the paper itself quotes, and 0.17 sigma from 0.26. Because the uncertainty is 24 percent of the value, the exponent cannot choose between 2D XY, XY h4 (0.195(4) in [C-001]) and 3D classes. The component that gives this exponent is the 0.29-weight term of a seven-parameter fit (B-03). Later the paper uses a different 2D benchmark: for the octahedral rotation beta = 0.186 is called 'consistent with 2D XY h4', so two different benchmarks (0.26 and an unstated XY h4 value) are used for the same claim of '2D XY-like'.

**Literature.** [33] (Kosterlitz 1974): its abstract states that the mean magnetization is zero at all temperatures in the 2D XY model [C-003], so the value 0.26 for an order-parameter exponent is not what that source reports (only the abstract was read). [24] (Fujiyama) reports isotropic 2D Heisenberg behaviour, not XY [C-002]. [25] (Vale) finds beta = 0.195(4), assigned to the 2D XY h4 class, in the same material [C-001]; the paper does not compare with it.

**Alternatives.** The narrow component may belong to a separate crystal block or defect region; the authors note that a similar narrow component was attributed to extrinsic structural defects in [25] (Sec. IV.A.1). Fit-range dependence, covariance with TN and the offset handling (A-02) can each move an exponent of this size.

**Standard practice.** Claiming a universality class from an exponent needs an uncertainty small enough to exclude the neighbours, a stable fit range and a comparison with the established value for the same material (P-24 to P-26). None is shown.

**Strongest reading.** The 2D-like component's exponent is about 0.25 and is compatible with 2D XY or XY h4 values. It is equally compatible with several other classes at the 2 sigma level, so the data do not establish the class.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2a; C-001; C-002; C-003
- **Would settle it:** A measurement of the order parameter on an independent crystal with a dense temperature grid close to TN (t < 0.1), fitted with TN as a free parameter and its covariance shown.

### B-05: 0

**Check.** beta2 = 0.36 +/- 0.08 is within 0.2 sigma of 3D XY, but also 1.75 sigma from the mean-field value 0.5, so the (1 2 0) 3D term does not 'essentially confirm' a class. [32] is a study of Sr3Ir2O7, a different material, whose abstract describes diluted 3D Ising behaviour [C-011]; it is not a source for the 3D XY or Heisenberg values (source not opened beyond the abstract). The exponent is compatible with 3D values but weakly constraining.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; C-011
- **Would settle it:** Exponent fits in restricted temperature windows with uncertainties, compared with the mean-field value.

### B-06: Reported exponent is consistent with 3D XY, though fit range and error

**Check.** 0.334 +/- 0.007 is 1.6 sigma from 3D XY (0.345) and 4 sigma from 3D Heisenberg (0.365). The uncertainty seems small for ten points and a floating T3D, and the fit range and TN covariance are not given, but the statement 'consistent with 3D XY' is met by the reported numbers. T3D = 227 K here differs from 225 K for the (1 2 0) fit (Q-5).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2a inset

### B-07: The 210 K crossover is drawn on figures with no analysis, and the labe

**Check.** No analysis yielding 210 K is shown; the value appears as a vertical line in Figs. 2a-b and as a number in Table I. In Fig. 3 caption the same 210 K is called T3D, while the text and Table I give T3D = 225 K (Q-5), so the label for this temperature is not consistent. The abrupt FWHM change in Fig. 2b (about 0.35 to 0.7 degrees between 200 and 210 K) marks something at 210 K, but what it marks is not derived.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2b; Fig. 3 caption
- **Would settle it:** A defined criterion or fit for the crossover temperature, with an uncertainty.

### B-08: 2D XY-like behaviour is compatible with the data and [25], but the nar

**Claim (verbatim).** "Near TN ≈ 240 K, the observed 2D XY -like behavior indicates that the effective dimensionality of magnetic interactions is predominantly two-dimensional (d = 2), with pseudospins exhibiting easyplane anisotropy (XY ) within the IrO2 layers." (Sec. IV.A.1, p. 4)

**Internal evidence.** The inference runs from beta1 = 0.25 +/- 0.06 (B-04) to d = 2 and XY symmetry. In Sr2IrO4 the in-plane character of the order is already known; the paper adds no measurement of anisotropy. The component carrying the exponent is a narrow rocking peak (Pk1) whose FWHM is temperature independent (Fig. 2b).

**Literature.** [25] reports critical scattering described by a 2D Heisenberg model with XY anisotropy and an exponent in the XY h4 range, from a crystal measured over a wide range around TN [C-001]; [24] found isotropic 2D Heisenberg behaviour above TN [C-002]. So the 2D character above TN is established in the literature, with disagreement over the anisotropy.

**Alternatives.** Pk1 is 0.09 degrees from Pk2 and its width is constant, as expected for a separate block or defect-related region; [25] is cited by the authors as attributing a similar narrow component to extrinsic defects. Nothing in the paper rules this out (no second crystal, no mosaic map).

**Standard practice.** Attributing a universality class to a sub-component of a rocking curve calls for separating the blocks (for example by scanning the sample and measuring several crystals) and for a temperature grid dense near TN.

**Strongest reading.** The data show a narrow, temperature-independent-width component that persists to 240 K and that has an exponent near 0.25 +/- 0.06; this is in line with the quasi-2D XY-like behaviour reported in [25]. They do not show that this component is the intrinsic 2D critical order.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A.1; Fig. 2b; Fig. 1g; C-001; C-002
- **Would settle it:** Spatially resolved (microbeam) rocking curves to show whether Pk1 and Pk2 come from different regions, plus a second crystal.

### B-09: nu = 0

**Check.** No uncertainty is given, and the fit uses about six points in which the width jumps from about 0.35 to 0.7 degrees between 200 and 210 K. The width is a rocking-curve width, which the paper itself says reflects domain misorientation and spatial disorder (Sec. IV.A.1), so identifying it with a correlation length exponent is an additional step; TN used in the fit and the Pk2 behaviour above 225 K (B-02) are not stated. Without an error bar a value 'between 0.67 and 0.71' carries no information. The statement that it 'reflects the evolving effective magnetic anisotropy' is not tested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; Sec. V p. 9
- **Would settle it:** A fit with a stated TN and uncertainty, using a correlation length obtained from the lineshape in Q.

### B-10: The Pk2 length drop above 180 K is visible; the conversion to xi and i

**Check.** The inset of Fig. 2b shows the Pk2 Qx length falling above about 180 K, in step with the FWHM increase, so the observation is visible. The conversion xi = 2*pi/FWHM from rocking widths and the instrumental correction are not detailed, and uncertainties are not propagated. The interpretation (weaker interlayer coupling) is plausible but not tested.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b insets
- **Would settle it:** Propagated uncertainties and the stated conversion from rocking width to correlation length.

### B-11: A 3D-sensitive reflection vanishes near 227 K in this crystal; a separ

**Check.** In this crystal the (3 2 -4) magnetic reflection, which needs interlayer order, disappears near 226-227 K (SM Fig. 4b) while (1 2 0) persists to about 240 K, so a separate 3D onset about 15 K below TN is what these data show. The Vale et al. abstract [C-001] refers to a single three-dimensional ordering temperature TN for Sr2IrO4, so a distinct 'T3D' may be sample specific (disorder, blocks), which the paper does not discuss. The claim is supported for this sample, not for 'bulk' Sr2IrO4 generally.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: SM Fig. 4b; Fig. 2a inset; C-001
- **Would settle it:** A second crystal, with (3 2 -4) and (1 2 0) measured on the same dense temperature grid.

### B-12: [25] supports XY anisotropy above TN, but [24] reports isotropic 2D He

**Check.** [25] reports critical scattering above TN well described by a 2D Heisenberg model with XY anisotropy [C-001], so it supports the statement. [24] reports 2D antiferromagnetic fluctuations with a large correlation length above TN but 'an isotropic isospin correlation' described by the 2D S = 1/2 quantum Heisenberg model [C-002]; it supports the persistence of quasi-2D fluctuations but not XY anisotropy, and [25] says explicitly that it contrasts with that earlier study. Supported for [25]; not for [24] as cited. Both read at abstract level.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** Cite [25] alone for the XY-anisotropy statement.

## Group B summary

- Verdicts: 2 Supported, 8 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04 (used by B-08, C-07, C-09)
- Registry changes made in this phase: none
