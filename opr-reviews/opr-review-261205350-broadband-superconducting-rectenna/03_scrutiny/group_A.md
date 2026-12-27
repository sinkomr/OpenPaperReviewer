# Group A: Film growth and superconducting characterization

Re-read before this group: Sec. 2.1 (pp. 3–4), Sec. 4.1, Fig. 1 (rendered at 220 dpi).

### A-01: XRD identifies the infinite-layer phase

**Check.** Fig. 1c shows the precursor (001)/(002) film peaks shifting to higher 2θ (shorter c axis) after reduction, with the LSAT (001)/(002) peaks as reference; this is the standard identification of the infinite-layer phase in such films. Only a symmetric 2θ scan is shown; the amount of undetected partially reduced or secondary phase is not stated (P-37, P-38), and the rocking curves are in the missing Fig. S1. These gaps are optional for this routine claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Crystalline quality shown in Supplementary Fig. S1

**Claim (verbatim).** "The optical image of the nickelate thin film and the X-ray diffraction rocking curves of the Nd0.8Sr0.2NiO3 precursor and reduced Nd0.8Sr0.2NiO2 film are shown in Supplementary Fig. S1, further demonstrating the good crystalline quality of the film." (Sec. 2.1, p. 3)

**Internal evidence.** The evidence is only in Supplementary Fig. S1, which was not supplied and is not among arXiv ancillary files. No rocking-curve width is quoted in the main text.

**Literature.** None needed.

**Alternatives.** Not assessable without the data.

**Standard practice.** Rocking-curve widths for precursor and reduced film are the usual quality evidence (P-38). They are said to exist but cannot be read.

**Strongest reading.** Nothing beyond the main-text XRD of Fig. 1c (A-01).

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, p. 3 (reference to Supplementary Fig. S1, not supplied)
- **Would settle it:** the supplementary file with Fig. S1 and the quoted rocking-curve widths.

### A-03: Onset Tc of 12.1 K

**Check.** Fig. 1d shows two dashed extrapolations crossing near 12 K and the label "Tonset = 12.1 K"; the criterion is stated (P-25), and resistance reaches zero on the linear scale near 4 K (P-24). No uncertainty is given (P-21), which is a note, not a reason to lower the verdict.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Cusp in Bc2(α) indicates 2D superconductivity

**Claim (verbatim).** "The sharp peak around 90° fits well with the Tinkham model, indicating the two-dimensional nature of superconductivity." (Sec. 2.1, p. 3; Fig. 1e)

**Internal evidence.** Fig. 1e (5 K, 50% criterion) shows a cusp at α = 90° rising from about 5.5 T to about 8.5 T. The 2D Tinkham curve follows the cusp; the 3D mass-model curve is rounded at 90° and lies above the data from about 20° to 80° (for example about 6.3 T against about 5.9 T at 40°, read from the plot). Data cover only 0–110°. Fit parameters and residuals are not given (P-51), and no criterion compares the two models beyond the eye (P-52).

**Literature.** The 2D Tinkham and 3D anisotropic-mass forms are the textbook comparison [37] (not opened; book). A cusp of this kind is the standard signature of a thin superconducting layer.

**Alternatives.** A cusp can also come from a layered (Lawrence–Doniach) 3D superconductor in the decoupled regime, which is still quasi-2D; nothing changes for the paper's argument.

**Standard practice.** Showing both models on the same data, as done, is the usual practice. Reporting fitted Bc⊥ and Bc∥ with uncertainties would be good to have.

**Strongest reading.** The angular dependence of Bc2 at 5 K is cusp-like and better described by the 2D Tinkham form than by the 3D mass model, consistent with quasi-2D superconductivity in a film about 10 nm thick.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-05: 2D Ginzburg–Landau fits of Bc2∥(T)

**Claim (verbatim).** "The consistency between the G-L formula fitting and the experimental data further confirmed the 2D superconductivity of the Nd0.8Sr0.2NiO2 thin film." (Sec. 2.1, pp. 3–4; Fig. 1f)

**Internal evidence.** Fig. 1f plots B∥/BP against T/Tc for three criteria with dashed 2D GL curves. Near T/Tc ≥ 0.6 the points lie on the curves; at lower T/Tc the 10% points fall below the dashed curve (about 0.65 against about 0.75 at T/Tc ≈ 0.3, read from the plot), as expected when the GL form is used away from Tc. The fitted ξGL(0) and dSC, the quantities that make the 2D test meaningful (dSC compared with film thickness and with ξGL), are not reported. The Tc used to normalize each criterion and the value of BP are not given numerically, so the normalization cannot be checked (P-53).

**Literature.** The (1 − T/Tc)^1/2 form for a thin film in parallel field is the standard Harper–Tinkham result [38] (record checked, text not opened). It applies near Tc.

**Alternatives.** A square-root-like Bc∥(T) near Tc is also seen in layered bulk superconductors with small c-axis coherence length; without dSC from the fit, the "2D" reading rests on A-04.

**Standard practice.** Report fitted dSC and ξGL(0) with uncertainties and compare dSC with the measured thickness (P-50, P-54). Missing here.

**Strongest reading.** Bc∥(T) near Tc follows the 2D GL form, consistent with A-04; the fit adds no independent test because its parameters are not reported.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; Sec. 2.1, pp. 3–4 (fit parameters not given)
- **Would settle it:** the fitted dSC and ξGL(0) with uncertainties, compared with the measured film thickness.

### A-06: Transport properties "consistent with previous reports"

**Claim (verbatim).** "The basic transport properties of the Nd0.8Sr0.2NiO2 thin film are consistent with previous reports, confirming the high quality of the superconducting sample." (Sec. 2.1, p. 4)

**Internal evidence.** No previous report is cited at this sentence and no value (Tc, normal-state resistivity, residual resistance ratio, transition width) is set against published values. The film thickness is "about 10 nm" without a measurement (P-32), so a resistivity cannot be formed. The transition in Fig. 1d is broad: from onset 12.1 K to zero near 4 K.

**Literature.** None cited at this point.

**Alternatives.** Not applicable; the statement is untested as written.

**Standard practice.** A quality claim normally sets Tc, ρ(300 K), ρ just above Tc and the transition width against those of the cited films (P-12, P-58).

**Strongest reading.** The film superconducts with Tonset = 12.1 K and zero resistance below about 4 K.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, p. 4 (no comparison or citation); Fig. 1d
- **Would settle it:** a table of Tc, resistivity and transition width set against values from the cited Nd0.8Sr0.2NiO2 film reports.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-04 (the superconducting film whose transition all later claims refer to)
- Registry changes made in this phase: none
