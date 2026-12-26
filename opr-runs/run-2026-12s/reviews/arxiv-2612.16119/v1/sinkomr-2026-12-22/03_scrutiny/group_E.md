# Group E

### E-01: Fit quality

**Claim (verbatim).** "The model captures all of the salient features in temperature and field dependence, with good quantitative agreement (reduced χ2 = 1.18)" (Sec. VI, p. 4)

**Internal evidence.** Methods X weights Γ1 by error bars and all Γ2 points equally, so the minimized sum is not a χ². Table IV's J = 231.7 with 353 points and 22 parameters gives 231.7/331 = 0.70, and 1.18 would need J ≈ 390. No definition of 1.18 is given. Visible misfits: 129 G and the 40 G peak in Fig. 4c.

**Literature.** Standard uncertainty practice (JCGM 100) was not opened.

**Alternatives.** 1.18 may be a Γ1-only or differently weighted statistic; the paper does not say.

**Standard practice.** Weight both data sets by their errors and report residuals per data set (P-16, P-25).

**Strongest reading.** The model follows the main features by eye at most fields (Figs. 3c,d, 4c); that narrower statement stands, the quoted reduced χ² does not follow from the paper's numbers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Methods X; Table II; Table IV
- **Would settle it:** State the χ² definition and give it separately for Γ1 and Γ2 with error weighting.
- **Summary:** Reduced chi-squared cannot be reproduced and Γ2 is unweighted.

### E-02: Quantitative multiparameter estimation

**Claim (verbatim).** "illuminate complex superconducting dynamics in cuprates with quantitative multiparameter estimation" (Abstract)

**Internal evidence.** Table II gives 22 parameters with covariance errors. With Γ2 residuals unweighted, those errors have no statistical scale for parameters set by Γ2. λ0 = 200 nm, df = 500 nm, z0 = 100 nm and α are fixed and their uncertainty is not propagated; d and the amplitudes depend directly on them. Γ0/2π has no error.

**Literature.** None.

**Alternatives.** Parameter correlations (not shown) may be large in a 22-parameter fit.

**Standard practice.** A correlation matrix and a fixed-input sensitivity study would be expected (P-4).

**Strongest reading.** A parameter set that reproduces the data under the stated assumptions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Methods VII, X; Table II
- **Would settle it:** Publish data and code, weight all points, and propagate λ0, df and z0.
- **Summary:** Values are conditional on fixed inputs; errors are not meaningful for Γ2.

### E-03: Hop distance

**Claim (verbatim).** "The inferred average hop distance d = 6.18 ± 0.15 nm is comparable to the spacing of defects imaged using scanning tunneling microscopy of BSCCO [53]" (Sec. VI, p. 4)

**Internal evidence.** In the amplitude d² multiplies a free scale C (Eq. S16), so d is fixed by the interaction energy Kcage d²/2, which depends on the assumed λ0 and df.

**Literature.** The abstract of [53] reports mapping of oxygen dopants and vacancies but no spacing [C-023].

**Alternatives.** Other (λ0, df) pairs would give other d.

**Standard practice.** Propagate the fixed inputs (P-4).

**Strongest reading.** d is of order nanometres within this model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods VII, Eqs. S11, S16
- **Would settle it:** Sensitivity of d to λ0 and df, and the defect spacing quoted from [53].
- **Summary:** The 0.15 nm error omits the fixed inputs that set d.

### E-04: Attempt rate

**Claim (verbatim).** "To the best of our knowledge, the fitted hop attempt rate Γ0 = 1.6 × 109 Hz has not been measured before, but its value is consistent with theoretical predictions [7]." (Sec. VI, p. 4)

**Internal evidence.** Table II and Methods VII give Γ0/2π = 1.6 × 10⁹ Hz; the main text gives Γ0 = 1.6 × 10⁹ Hz. No uncertainty is given.

**Literature.** [7] and [34] were reachable only as abstract or record, so the predicted range is unverified.

**Alternatives.** Not applicable.

**Standard practice.** State which quantity is meant and its error (P-15).

**Strongest reading.** The fit returns an attempt frequency of order 10⁹–10¹⁰ s⁻¹.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI; Table II; Methods VII
- **Would settle it:** Correct the 2π and quote the predicted range.
- **Summary:** Text and table differ by 2π; novelty is not shown.

### E-05: Agreement with independent measurements

**Claim (verbatim).** "Other parameters agree with independent measurements on BSCCO: the field scale of melting B0 = 1044 ± 21 G finds excellent agreement with Hall sensor measurements [8], and transport measurements under field report pinning barrier energy scales that are broadly consistent with our values" (Sec. VI, p. 4–5)

**Internal evidence.** The sentence sends the reader to Methods Table II, which lists fit parameters only. No literature value is quoted anywhere.

**Literature.** [8] was reachable only as a record [C-002] and [13] only as an abstract [C-003], so neither agreement is confirmed. The cited flux-noise study [35] reports a pinning-energy distribution peaking near 0.2 eV in Bi2Sr2CaCu2O8 (about 2300 K) [C-010], 3.7 times U0 = 624 K; it probes a different frequency and field window, which the paper does not discuss.

**Alternatives.** Barrier values depend strongly on field and temperature window, so agreement and disagreement both need stated conditions.

**Standard practice.** Quote the literature values with their conditions (P-14).

**Strongest reading.** The fitted scales are compared with named works; whether they agree cannot be judged without those works. Methods VII and VIII repeat the agreement without values. Nothing else in the paper rests on it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VI; Table II; C-010
- **Would settle it:** A comparison table with values, fields and temperatures from [8], [13] and [35].
- **Summary:** The cited table holds no comparison and the compared sources were not reached.

### E-06: Optimally doped

**Claim (verbatim).** "we fully exploit the multimodal capabilities of NV sensing to study superconducting vortex dynamics in optimally doped BSCCO" (Sec. I, p. 1)

**Internal evidence.** The noise flake has Tc = 95.4 K. The imaging flake has Tc = 86.4 K, and Methods XI says it might be slightly over-doped.

**Literature.** None.

**Alternatives.** Exfoliation or surface degradation can lower Tc.

**Standard practice.** State doping per flake (P-15).

**Strongest reading.** The noise-study flake has Tc typical of optimal doping.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I; Methods V, XI
- **Would settle it:** State doping for each flake.
- **Summary:** One flake is 86.4 K and possibly over-doped.

### E-07: Ageing attributed to oxygen

**Claim (verbatim).** "We believe that the change in sample properties is consistent with a change in oxygen doping in BSCCO." (Methods XI, p. 19)

**Internal evidence.** ED Fig. 13 shows Tc rising 86.4 to 87.5 K and fewer lattice defects. No doping measurement is made. Dates and intervals disagree between text and caption (7, 10 and 11 months; September against October).

**Literature.** Oxygen diffusion into and out of Bi2212 crystals is reported as significant only above about 600 and 750 K [C-025, abstract], so storage at 77 K would not be the route.

**Alternatives.** Changes during warm-up and transfer, surface reaction, or a different strain or contact state after re-cooling.

**Standard practice.** A doping-sensitive measurement would be needed.

**Strongest reading.** Tc and vortex order of this flake changed between the two dates.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods XI, ED Fig. 13; C-025
- **Would settle it:** Raman or c-axis measurement of doping, and a log of the flake's thermal history.
- **Summary:** No doping measurement, and no route for oxygen loss at 77 K.

### E-08: Broad applicability

**Claim (verbatim).** "This framework can be immediately applied to probing other phases in BSCCO [3, 4, 14], and will find broad applications in studying a variety of quantum materials [15, 16]." (Abstract)

**Check.** A prediction with no test in the paper; the rubric counts an untestable statement as Unsupported. It would be testable as a demonstration on a named second phase or material.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Abstract
- **Would settle it:** A demonstration on another phase or material.
- **Summary:** A forward-looking statement that cannot be tested.

## Group E summary

- Verdicts: 0 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
