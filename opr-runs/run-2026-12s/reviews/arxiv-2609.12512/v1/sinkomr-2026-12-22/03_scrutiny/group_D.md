# Phase 3: Group D, Anisotropic pinning model

### D-01: The source of Eq. (6) applies it to Nb-Ti and only discusses

**Claim (verbatim).** "The anisotropic pinning model was tested on low-temperature Nb–Ti superconductors and had not been applied to HTS tapes before this work." (p.6)

**Check.** Guryev et al. 2021 [C-001, full text] applies the formula to Nb-Ti and discusses extension to HTS. No exhaustive search for other HTS applications was made.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.6; C-001
- **Summary:** The source of Eq. (6) applies it to Nb-Ti and only discusses extension to HTS.

### D-02: Eq. (6) is for θ from the tape normal; with θ from the plane, as

**Claim (verbatim).** "where … are dimensionless fitting parameters. The ratio … gives a rough estimate of the degree of anisotropy. The angle θ is measured from the plane of the sample." (p.6, after Eq. (6))

**Check.** The source [C-001, Eq. (4)] defines θ from the normal, with kU/kL = jc(90°)/jc(0°), in-plane over normal. The paper's sentence says θ is from the plane; Eq. (6) then gives Ic(0)/Ic(90) = kL/kU, which for YBCO at 0.1 T (kL = 1.33, kU = 3.71) is 0.36, whereas the data give 75/27 = 2.8. Table 4 values reproduce the YBCO data only with sine and cosine exchanged, i.e. with θ from the normal (R² ≥ 0.98; as stated, R² < 0). The plotted θ is from the plane. The paper's Introduction (pp.1-2) defines θ from the tape normal, so Eqs. (1), (6) and (7) are read correctly in that convention and only this sentence, and its use with the plotted angle, is wrong. Figs. 11, 13 and Table 4 are unaffected, so correcting it changes no conclusion.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Introduction (pp.1-2), Eq. (6), Table 4, Fig. 11; C-001
- **Would settle it:** Delete or correct the sentence: θ in Eqs. (1), (6), (7) is measured from the normal, while the figures plot it from the plane.
- **Summary:** Eq. (6) is for θ from the tape normal; with θ from the plane, as stated, it inverts the anisotropy.

### D-03: Eq. (7) as printed does not reproduce the GdBCO fits; the offset θ0

**Claim (verbatim).** "Thus, we obtain the following approximating dependence:" (p.16, Eq. (7))

**Check.** Digitized GdBCO data with Table 4 parameters (angle convention of D-02 corrected). θ0 in the denominator, as printed, gives R² = 0.97, 0.82, 0.75, 0.71, 0.74 at 0.1-1.5 T reading θ from the normal, and 0.82, 0.56, 0.56, 0.67, 0.74 with the opposite offset sign. θ0 moved to the kL (numerator) factor gives 0.996, 0.997, 0.995, 0.979, 0.984, and this curve lies on the plotted Fig. 13 curves (median offset about 0.05 A at all five fields; printed placement 0.6-5.8 A at 0.1-0.5 T under either sign). SmBCO also needs Ic0 to be the value at field normal, not in plane (D-04); its negative θ0 then enters with the opposite formula sign, so both tapes are offset the same way. The kL factor is the dimensional one (kL = Lz/Ly), yet the text and Fig. 12 say the energy ellipsoid is the tilted one. As fitted, the energy factor is aligned with the measured zero and the dimensional factor is offset. The two readings would agree only if the zero of θ were off the tape plane by θ0, which was not calibrated.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (7), Table 4, Figs. 13, 14
- **Would settle it:** Publication of the exact fitted expression for each tape, including θ0 sign and Ic0 definition.
- **Summary:** Eq. (7) as printed does not reproduce the GdBCO fits; the fitted curves put θ0 in the dimensional (kL) factor, not the energy factor the text says is tilted.

### D-04: The idea is described, but no formula says where k1L and k2L enter or

**Claim (verbatim).** "For the SmBCO tape … substituting the dimensional ellipsoid with an egg-shaped spatial figure. The section of this figure is an ellipse, the semi-axes of which exhibit differing magnitudes" (p.17)

**Check.** The section is called an ellipse with two different semi-axes, which is not an ellipse; no equation is given. This review recovered a working form by trial: Ic = Ic0 (kU/k) sqrt((k sin(θ+θ0))²+cos²(θ+θ0)) / sqrt((kU sin θ)²+cos²θ), θ from the plane, θ0 as tabulated, k = k1L for cos θ > 0, else k2L (k1L and k2L exchanged for the reversed current). It lies on the plotted Fig. 14 curves (median offset about 0.05 A), so the fitted curves are reproducible from Table 4 once the form is known. R² on digitized closed symbols is 0.97-0.99, but only 9 and 3 points were resolved at 1 and 1.5 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.17, Fig. 12, Table 4
- **Would settle it:** The equation actually fitted.
- **Summary:** The idea is described, but no formula says where k1L and k2L enter or what Ic0 is, so it cannot be applied from the text.

### D-05: The fits are accurate for single-peak data, but the refined model as

**Claim (verbatim).** "A refined version of the anisotropic pinning model is introduced to accurately depict certain observed phenomena." (Abstract)

**Check.** Once corrected (D-02 to D-04) the reconstructed forms lie on the plotted curves of Figs. 13 and 14, and match GdBCO and SmBCO data (R² ≥ 0.97 on digitized data; Table 4 ≥ 0.987). It fails for (Y+Sm)BCO (R = 0.525), which the paper states. The narrower established statement: a phenomenological fit with an offset angle (and two kL values for SmBCO) describes the asymmetric single-peak curves. The model as published does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 4, Figs. 13, 14, Eq. (7)
- **Would settle it:** The exact expressions, and a test of θ0 against an independent measurement.
- **Summary:** The fits are accurate for single-peak data, but the refined model as written cannot reproduce them and gives no independent physics for θ0.

### D-06: True from 0.3 T upward; the 0.1 T value (1.33) is lower, so the trend

**Claim (verbatim).** "With increasing field, a tendency for the kL parameter to decrease from 1.44 (at 0.3 T) to 1 (at 1.5 T) is observed." (p.15, YBCO)

**Check.** Table 4 YBCO kL: 1.33, 1.44, 1.31, 1.21, 1. The statement starts at 0.3 T. No parameter uncertainties (P-2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 4
- **Would settle it:** Parameter uncertainties and the 0.1 T value mentioned.
- **Summary:** True from 0.3 T upward; the 0.1 T value (1.33) is lower, so the trend is not monotonic over the measured range.

### D-07: The field-driven approach of kL to 1 is seen only in YBCO; GdBCO and

**Claim (verbatim).** "This scenario can be realized either in relatively strong magnetic fields, when the distance between two energetically equivalent positions is determined by the intervortex distance" (p.15)

**Check.** Table 4: GdBCO kL 1.33 → 2.38 and SmBCO k1L 1.44 → 2.82 from 0.1 to 1.5 T, the opposite of the proposed mechanism, and the paper does not discuss it. The intervortex spacing at 1.5 T is about 40 nm (sqrt(Φ0/B) = 37 nm) and no pin spacing is measured. The paragraph (p.15) is about the YBCO fits (Fig. 11) and offers strong field as one of several possibilities (sparse pinning or weak collective pinning are the others), so the finding calls for a caveat; the statement that the model reduces to scaling at kL = 1 stands. The link to structure is judged in E-05.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 4
- **Would settle it:** Microstructural pin spacings and discussion of the Gd/Sm trend.
- **Summary:** The field-driven approach of kL to 1 is seen only in YBCO; GdBCO and SmBCO kL rise with field.

### D-08: The paper's own tables show the vortex path model higher in 3 of 15

**Claim (verbatim).** "When modeling angular dependencies characterized by a single peak within the range of –90 º to +90º, this model yields the highest determination coefficient" (p.21, Conclusion)

**Check.** Tables 3 and 4 (vortex path vs APM). Vortex path is higher beyond Table 4's three-decimal rounding for GdBCO 0.3 T (0.99669 vs 0.996) and SmBCO 1 T (0.99226 vs 0.987) and 1.5 T (0.99431 vs 0.987). APM is higher beyond rounding in 9 cases (all YBCO, GdBCO 0.1 T, SmBCO 0.1-0.5 T). Three are ties to rounding (GdBCO 0.5, 1, 1.5 T). The abstract calls R adjusted for parameter number (the models differ in it), but the adjustment is not defined, and differences of 0.001-0.01 without uncertainties do not rank models (P-7). Narrower statement established: APM fits single-peak data about as well as the vortex path model, better in most cases here.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables 3, 4
- **Would settle it:** A defined information criterion with residual uncertainties for each model and data set.
- **Summary:** The paper's own tables show the vortex path model higher in 3 of 15 single-peak cases beyond rounding, with 3 more tied.

### D-09: No measurement separates the two interpretations; the two sources

**Claim (verbatim).** "Within this model, the asymmetry of the peaks is construed as a manifestation of this dualism, which is more plausible than the interpretation of the vortex path model." (p.21, Conclusion)

**Check.** θ0 is a fitted offset. No c-axis tilt, texture or angle-zero calibration is reported. It varies with field (4.5-7.0° in GdBCO), which a fixed structural tilt would not do by itself, and the fitted curves put it in the dimensional factor while the text attributes it to the energy ellipsoid (D-03). The table's opposite signs for GdBCO and SmBCO reflect the formula convention, not opposite offsets (D-04). Ref. [33] (Jiang et al.) reports coil measurements with asymmetric tape and contains no mention of the c axis, tilt or miscut [C-006]; ref. [34] (Wimbush and Long, arXiv and journal versions) contains no mention of demagnetisation [C-002]. Vortex-path fits with two offset components describe the same data. The preference is stated as a judgement ('more plausible'), not as a measured result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 12, Table 4; C-006; C-002
- **Would settle it:** X-ray measurement of c-axis tilt on these specimens compared with θ0, with a known zero of θ.
- **Summary:** No measurement separates the two interpretations; the two sources offered for the θ0 mechanism do not discuss it.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
