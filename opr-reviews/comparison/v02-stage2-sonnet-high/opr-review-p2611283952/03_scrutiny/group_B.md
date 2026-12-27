# Phase 3: Group B, resonant X-ray diffraction, magnetic order and criticality

### B-01: The (3 2 -4) reflection vanishes above T3D

**Check.** Fig. 2(a) inset shows the (3 2 4̄) integrated intensity falling to zero near 225-227 K, and SM Fig. 4(b) shows a flat rocking curve at 227 K, so the vanishing is seen directly in the raw rocking curve and does not depend on the background subtraction. The temperature agrees with the loss of three-dimensional Bragg order reported at 228-229 K in the earlier x-ray study [C-002]. The wording that "the bulk 3D long-range order collapses" is an interpretation, but it is the standard one for loss of a stacking-sensitive reflection.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The 3D-sensitive reflection is seen to vanish at about 226 K in the raw rocking curves and agrees with earlier work.

### B-02: Pk2 disappears above 225 K, Pk1 survives to 240 K

**Internal evidence.** Figs. 1(g), 2(a,b) and SM Fig. 4(a) show two rocking-curve components in (1 2 0). The high-angle peak Pk1 is visible to about 240 K. Pk2 is described as vanishing above 225 K, yet the Pk2 FWHM in Fig. 2(b) is plotted at temperatures up to about 237 K, and the Pk2 FWHM rises from about 0.35 deg at 200 K to about 0.69 deg at 210 K. Either Pk2 persists above 225 K at some strength, or the plotted widths above 225 K describe something else. The text does not say.

**Literature.** Not applicable beyond B-01.

**Alternatives.** A peak that is broad and weak close to its disappearance is hard to fit, so widths just below the transition carry large uncertainty that is not shown.

**Standard practice.** Fits near a vanishing peak should carry error bars and a stated criterion for "disappears" (P-9, P-15, P-18). None is given.

**Strongest reading.** Pk1 is observed to about 240 K and Pk2 weakens strongly between about 210 K and 225-237 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,b); SM Fig. 4(a)
- **Would settle it:** The Pk2 amplitude and width with fit uncertainties from 200 to 240 K, and the criterion for calling it absent.
- **Summary:** The text says Pk2 is gone above 225 K while Fig. 2(b) plots its width to about 237 K.

### B-03: Two rocking-curve components from distinct magnetic correlations

**Claim (verbatim).** "Rocking curve of the (1 2 0) AFM reflection revealing two components driven by distinct magnetic correlations." (Fig. 1(g) caption)

**Internal evidence.** Two peaks are resolved in the (1 2 0) rocking curve, separated by about 0.09 deg in omega, with different temperature dependences (Fig. 2(a,b)). That the two peaks differ is shown. That they are "driven by distinct magnetic correlations" is asserted. No q-resolved measurement along L, no polarisation analysis and no second crystal are shown that would tie one peak to in-plane and the other to three-dimensional correlations. The 0.09 deg separation is about thirty times a detector pixel (about 0.003 deg), so it is a real splitting of the signal in angle and not a resolution artefact. The narrow peak has a temperature-independent width (B-11) that is the signature of a resolution-limited, long-range-ordered component.

**Literature.** The cited work [C-001] finds, in a flux-grown crystal, an intrinsic Lorentzian critical component plus a narrower "central peak" component that it attributes to defects, visible up to about TN + 5.5 K. A sharp component that survives above the 3D transition is therefore known in this material, but the cited authors regard it as extrinsic, not as intrinsic 2D critical scattering.

**Alternatives.** (1) Two crystal grains or mosaic domains of slightly different orientation, each with its own ordering temperature, which gives two omega peaks with different temperature dependences. (2) Defect-pinned order, as in [C-001]. (3) Primary extinction on the sharpest part of a high-quality crystal. The paper shows no mosaic scan of a structural reflection, which would test (1) and (3), and no second crystal.

**Standard practice.** A structural-reflection rocking curve at the same temperatures and a second sample are normal for a two-peak claim (P-7, P-12). Neither is shown.

**Strongest reading.** The (1 2 0) rocking curve has two components with different temperature dependences, one persisting to about 240 K. Their identification with 2D and 3D correlations is a plausible but untested reading.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(g), Fig. 2(a,b); C-001
- **Would settle it:** The (1 2 0) rocking curve and an L-scan for the two peaks on a second crystal, with a structural-reflection mosaic scan taken at the same temperatures.
- **Summary:** Two peaks are shown, but their assignment to distinct 2D and 3D correlations is untested against grains or defects.

### B-04: Eq. 3 fit decouples quasi-2D and 3D correlations, TN about 240 K, T3D about 225 K

**Claim (verbatim).** "Fitting the (1 2 0) integrated intensity profile (Fig. 2(a)) via Eq. 3 accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system [25], yielding TN ≈ 240 K and T3D ≈ 225 K." (Sec. IV.A.1)

**Internal evidence.** Eq. 3 has seven free parameters for about 21 temperature points. Table I gives TN = 244 ± 0.8 K for this fit, not the 240 K stated in the text (5 sigma on the stated error). The integrated intensity is background-subtracted by removing the value at the highest measured temperature (243 K for (1 2 0); 227 K for (3 2 4̄)), so the fitted TN = 244 K sits at the point used to define zero. The T3D of 225 ± 0.03 K from this fit and 227 ± 0.03 K from the (3 2 4̄) reflection differ by about 50 sigma on the stated errors, and 0.03 K is far smaller than the 2-5 K temperature steps. 

**Literature.** [C-001] obtains TN = 226.8 K, β = 0.195(4). The present 244 K is 17 K higher and above the known sample range (225-240 K).

**Alternatives.** A single power law plus a defect-broadened tail also gives a foot above T3D.

**Standard practice.** Fit range, parameter correlations and sensitivity to the background choice should be reported (P-3, P-8, P-10). None is.

**Strongest reading.** A two-component power-law form describes the intensity, but TN (244 K in Table I against 240 K in the text) and the 0.03 K uncertainties are not reliable as quoted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Eq. 3, Fig. 2(a), Table I, SM Fig. 4(a); C-001
- **Would settle it:** A refit with the background offset free, uncertainties from the covariance matrix, and the fit range varied.
- **Summary:** The seven-parameter fit returns TN = 244 K, not the 240 K quoted, with errors of 0.03 K that cannot be right.

### B-05: The persisting (1 2 0) component has an exponent of about 0.25

**Claim (verbatim).** "Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) that persists above T3D is well described by an exponent of β1 ≈ 0.25." (Sec. IV.A.1)

**Internal evidence.** Table I gives β1 = 0.25 ± 0.06 with TN = 244 ± 0.8 K. Two things limit what this number can carry. First, the fitted TN of 244 K sits next to the 243 K point whose intensity was subtracted as background, so TN is effectively pinned and is strongly correlated with the exponent. Second, the fit is a seven-parameter form on about 21 points, and the exponent that enters the intensity is 2β1 = 0.50 ± 0.12, a 24% uncertainty.

**Literature.** The cited authors measure the magnetic order parameter and obtain β = 0.195(4), with TN = 226.8 K, in the window for a 2D XY model with fourfold anisotropy [C-001]. A neutron study obtains 0.18(1), TN = 224(2) K [C-007]. The paper cites both works ([25] and, for the reflection assignment, [18]) but does not compare its exponent with their values. Both are below 0.25 (by about one sigma) and give TN near 225 K, not 244 K.

**Alternatives.** A 3D XY exponent of 0.349 lies 1.65 sigma above 0.25, so the value does not exclude three-dimensional behaviour, and a distribution of transition temperatures (defects, domains) would produce an apparently reduced exponent.

**Standard practice.** An exponent used to name a universality class needs a stated fit window, free background, and a sensitivity test (P-3, P-8, P-10, P-20, P-23). Those are missing.

**Strongest reading.** The persisting component is fitted by an exponent near 0.25 with a large uncertainty that does not separate 2D from 3D XY behaviour.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Fig. 2(a), Table I; C-001; C-007; C-009
- **Would settle it:** A refit with background and TN free, a stated fit window and a profile-likelihood interval for β1.
- **Summary:** The exponent 0.25 ± 0.06 with TN pinned by the background choice cannot tell 2D from 3D XY.

### B-06: The value is close to 2D XY, beta about 0.26

**Claim (verbatim).** "This value is close to the 2D XY (β ≈ 0.26) universality class [24, 30, 33]." (Sec. IV.A.1)

**Internal evidence.** The value 0.25 ± 0.06 agrees with 0.26, but the paper's own comparison shows nothing else. The same value is within 1.65 sigma of 3D XY (0.349), so it is "close" to both.

**Literature.** The opened sources give 0.23 for the 2D XY exponent [C-008] and 0.3485 for 3D XY [C-009]. The 2D XY-with-fourfold-anisotropy window is 0.125-0.23 [C-008], and experimental values for such systems span about 0.1-0.25. No opened source gives 0.26. The cited experimental paper [C-002] describes the paramagnetic-state correlations as predominantly isotropic (2D Heisenberg) and argues that a strong XY or Ising anisotropy does not drive the transition, noting only a finite anisotropy, so it does not support an XY identification.

**Alternatives.** Not needed; the issue is the reference value and its sources.

**Standard practice.** Class identification needs the exponent set (β, ν, γ) or a distinguishing observable (P-14, P-24). Only β is given.

**Strongest reading.** 0.25 is compatible with values for 2D XY models, but not distinguishable from 3D XY at the stated error.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Sec. IV.A.1, Table I; C-002; C-008; C-009
- **Would settle it:** A second exponent (ν or γ) from critical diffuse scattering measured on the same crystal.
- **Summary:** The 0.26 reference value is not found in the sources opened, and 0.25 ± 0.06 also fits 3D XY.

### B-07: The effective dimensionality is two, with XY pseudospins

**Claim (verbatim).** "Near TN ≈ 240 K, the observed 2D XY -like behavior indicates that the effective dimensionality of magnetic interactions is predominantly …(d = 2), with pseudospins exhibiting …" (Sec. IV.A.1)

**Internal evidence.** The inference rests on β1 = 0.25 ± 0.06 (B-05) and on the two-peak assignment (B-03). The data shown contain no second exponent, no anisotropy measurement (no in-plane versus out-of-plane spin-wave gap), and no measurement of the in-plane versus out-of-plane correlation length. The interpretation of "XY" for a canted antiferromagnet with a fourfold in-plane anisotropy (h4) is a modelling choice, and the paper does not examine the Heisenberg case.

**Literature.** The cited experimental work [C-002] found predominantly isotropic 2D Heisenberg behaviour and argues against a strong XY anisotropy (a finite one is suggested), so it points away from the paper's reading. The other source [C-001] supports a 2D anisotropic Heisenberg description with XY anisotropy and an order-parameter exponent in the XY-h4 window, 0.195, but a different TN. The conclusions of the two cited authors differ from each other, and the paper cites both in support.

**Alternatives.** A 3D XY transition with a smaller-than-ideal fit exponent; a Heisenberg-like system with weak XY anisotropy; a distribution of ordering temperatures from defects.

**Standard practice.** Naming a universality class normally needs at least two independent exponents and a fit range (P-7, P-12). One exponent with a 24% uncertainty was shown.

**Strongest reading.** A fit exponent near 0.25 is compatible with the quasi-two-dimensional behaviour reported for this material, but "predominantly two-dimensional (d = 2)" with "easy-plane anisotropy (XY)" is more than one exponent can establish.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03, B-05
- **Basis:** paper: Sec. IV.A.1, Fig. 2(a), Table I; C-001; C-002; C-009
- **Would settle it:** Measurement of a second critical exponent (for instance ν from the in-plane diffuse width above TN) and of the spin gap on the same crystal.
- **Summary:** One loosely constrained exponent cannot fix both the dimensionality and the XY symmetry, and a cited source argues against strong XY anisotropy.

### B-08: The (3 2 -4) exponent is consistent with 3D XY

**Check.** Table I gives β2 = 0.334 ± 0.007 and T3D = 227 ± 0.03 K for the (3 2 4̄) intensity. The distance to 3D XY (0.3485) is about 2 sigma on the stated error, and to 3D Ising (0.3265) about 1 sigma, so "consistent with the 3D XY universality class" is no better than with 3D Ising. T3D = 227 K is also the temperature used to subtract the background, and the inset points scatter by about 0.13 from the curve near 150 K against error bars of about 0.02. An uncertainty of 0.007 on a fit of about 10 points with that constraint is probably an underestimate. The earlier literature gives much smaller β for the main reflection (0.18-0.195) [C-001, C-007].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a) inset, Table I; C-001; C-007; C-009
- **Would settle it:** The fit repeated with the background free and the transition temperature unconstrained.
- **Summary:** Consistent with 3D XY only to 2 sigma, equally with 3D Ising, with an exponent that is pinned by the background choice.

### B-09: beta2 within 3D XY and 3D Heisenberg limits

**Check.** The relevant Table I entry is β2 = 0.36 ± 0.08 from the (1 2 0) fit, not the 0.334 of B-08. An uncertainty of 0.08 spans 0.28-0.44, which includes the 3D XY (0.345), 3D Heisenberg (0.365), 3D Ising and also the 2D XY-h4 exponent range at the upper end. "Essentially confirming 3D criticality" is therefore not supported by this number alone. The sentence also mixes the two different fits under one symbol.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A.1, Table I; C-009
- **Would settle it:** Reporting which fit the sentence refers to, and a tighter exponent from the 3D reflection alone.
- **Summary:** An exponent of 0.36 ± 0.08 fits many classes and does not confirm 3D criticality.

### B-10: A crossover temperature of about 210 K

**Check.** The 210 K is a vertical line near 211 K in Fig. 2(a), not a fit parameter, and Table I does not list it. It coincides with the jump in the Pk2 width (about 0.35 to 0.69 deg between 200 and 210 K) and with the dip in the lattice-expansion derivative (C-06). A crossover scale needs a defined criterion; none is given, and the intensity ratio of the two components is not plotted. Earlier work found a stacking-related change at lower temperature [C-002], but no 210 K value that was read in the sources opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-04
- **Basis:** paper: Fig. 2(a,b), Table I
- **Would settle it:** A stated criterion, such as the temperature at which the two component amplitudes are equal, with its uncertainty.
- **Summary:** The 210 K value is drawn on the figure without a criterion or an uncertainty.

### B-11: Pk1 has a sharp, temperature-independent width

**Check.** Fig. 2(b) squares show the Pk1 FWHM flat to TN, which is an observation as plotted. A width that does not change may also mean that the peak is resolution-limited; the paper gives no instrumental width. The insets of Fig. 2(b) show Pk1 correlation lengths that change by a factor of about 3-7 while the FWHM is flat, which is hard to reconcile and is raised under B-14 and in Phase 5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The flat Pk1 width is what Fig. 2(b) plots; whether it is resolution-limited is not stated.

### B-12: nu about 0.69 between 3D XY and 3D Heisenberg

**Claim (verbatim).** "The power-law critical exponent ν ≈ 0.69, extracted from the temperature-dependent FWHM of the fluctuating magnetic domains near the critical temperature TN (Fig. 2(b)), lies between the theoretical 3D XY (ν ≈ 0.67) and 3D Heisenberg (ν ≈ 0.71) values." (Sec. V)

**Internal evidence.** Fig. 2(b) gives ν = 0.691 from a curve through 7 points between 210 and 237 K. The fit has no uncertainty, no stated Tc and no fit range. The exponent could shift by much more than 0.02 with Tc free, and 0.67 and 0.71 differ by only 0.04. The width is that of the rocking curve of the component Pk2, which the text says is gone above 225 K (B-02), and the correlation-length exponent applies to a length that diverges toward TN, whereas the paper puts TN at 240-244 K.

**Literature.** 3D XY has ν of about 0.67 and 3D Heisenberg about 0.71 [C-009]. Distinguishing them needs an uncertainty well below 0.02.

**Alternatives.** Resolution broadening, mosaic and a distribution of Tc from sample inhomogeneity all make a width grow as a power law.

**Standard practice.** An exponent from a fit needs its error and range (P-3, P-8, P-10, P-23, P-24).

**Strongest reading.** A power law was drawn through 7 widths. No exponent value follows from it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 2(b), Sec. V; C-009
- **Would settle it:** The fit with Tc free, the range and the error stated.
- **Summary:** A seven-point fit without uncertainty cannot place nu between two values 0.04 apart.

### B-13: Power-law broadening signifies scale-invariant critical disorder

**Check.** The statement turns a width increase into a mechanism, "scale-invariant critical disorder due to the collapse of the 3D interlayer staggered AFM stacking order". The only evidence is the power-law curve of B-12 over seven points. A power law over about one decade in reduced temperature, with no uncertainty, does not show scale invariance, and the width increase is step-like between 200 and 210 K (about 0.35 to 0.69 deg). Gradual defect broadening or growth of a second domain population gives the same shape. The cited works [19], [24], [30], [34]-[36] were not opened for this claim.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-12
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** Critical diffuse scattering lineshapes above TN with a fit of the correlation length to a power law with error bars.
- **Summary:** A width that grows as a seven-point power law does not by itself show scale-invariant critical disorder.

### B-14: Pk2 correlation length drops above 180 K with the FWHM broadening

**Check.** The lower inset of Fig. 2(b) shows the Pk2 correlation length decreasing above about 180 K as the FWHM begins to broaden, which is the same measurement viewed as an inverse width. The statement is a restatement of the width trend. The correlation length is derived from the FWHM, so the coincidence is not independent evidence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** It restates the width increase, as plotted in the Fig. 2(b) inset.

### B-15: Speculation on local strain, distortions or interstitial defects

**Check.** The sentence is flagged as speculation. No measurement of strain, local structure or defect density is shown, so nothing in the paper supports it. The cited work [C-001] attributes a similar narrow component to extrinsic defects, which gives the idea a literature precedent but also undercuts the intrinsic 2D XY reading of the same component (B-07).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Sec. IV.A.1; C-001
- **Would settle it:** A comparison of the narrow component across crystals of known defect density.
- **Summary:** A hedged speculation with no data behind it, which sits uneasily with the intrinsic-2D reading of B-07.

## Group B summary

- Verdicts: 3 Supported, 9 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (E-03, E-04), B-05 (D-04, D-05), B-07 (D-05), B-04 (B-05, B-09, B-10)
- Registry changes made in this phase: none
