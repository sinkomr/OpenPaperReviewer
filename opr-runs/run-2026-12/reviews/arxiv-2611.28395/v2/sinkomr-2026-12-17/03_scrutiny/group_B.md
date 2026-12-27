# Group B: Static magnetic order from resonant X-ray diffraction

Citation ids used: C-001 Vale et al. 2015 [25]; C-002 Fujiyama et al. 2012 [24]; C-005 Ye et al. 2013 [18]; C-010 record of Vale et al. 2019 [32] (metadata only: Sr3Ir2O7).

### B-01: intensity proportional to the square of the staggered moment

**Check.** Standard for resonant magnetic Bragg scattering, with no polarization analysis described; the relation is not tested here but is not in dispute.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** a standard relation, used as such.

### B-02: two components in the (1 2 0) rocking curve

**Check.** Fig. 1(g) (110 K) shows two overlapping peaks near 6.32 and 6.41 deg, separation about 0.09 deg (± 0.01), fitted with two pseudo-Voigt functions. SM Fig. 4a (110 to 243 K) shows the shoulder structure at 110 to 190 K and a single narrow peak at the high-angle position above 225 K. The observation holds as an observation of the profile. What the two peaks are (two orders, two domain populations or two crystal blocks) is a separate question.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the two-peak profile and the survival of one peak above 225 K are visible in the data and the SM.

### B-03: TN and T3D

**Claim (verbatim).** "yielding TN ≈ 240 K and T3D ≈ 225 K" (Sec. IV A 1, p. 4)

**Internal evidence.** Table I gives TN = 244 ± 0.8 K and T3D = 225 ± 0.03 K for (1 2 0), and T3D = 227 ± 0.03 K for (3 2 4̄). The text uses TN ≈ 240 K and T3D ≈ 225 K, or 226 K (p. 3); Table II gives 243.26 ± 2.26 K and 240.38 ± 1.87 K; the Fig. 3(b) caption calls 210 K "T3D". The spread of TN across the paper (240 to 244 K) is several times the stated uncertainty of ± 0.8 K. The uncertainties of ± 0.03 K on T3D are about 1/170 of the 5 K temperature spacing and come from a 7-parameter fit to about 20 points; 225 and 227 K differ by 67 times the stated error.

**Literature.** Single crystals measured elsewhere give a 3D ordering temperature of 224(2) K (C-005), 226.8 K (C-001) and 228.5 K (C-002), in line with T3D here. A component to about 240 K matches the quoted TN of this compound in older work, which the paper cites but I did not open.

**Alternatives.** None needed for the values; the issue is their uncertainty.

**Standard practice.** Quote one TN per analysis with a fit uncertainty that matches the data spacing (P-3, P-16).

**Strongest reading.** T3D lies between 225 and 227 K and the TN of the surviving component between 240 and 244 K, depending on the fit; the stated uncertainties are not credible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Table II; p. 3; Fig. 3b caption; C-001; C-002; C-005
- **Would settle it:** the confidence intervals of the Eq. (3) fit, with TN and T3D profiled one at a time.
- **Summary:** values agree to about 4 K; the quoted uncertainties are far too small.

### B-04: the composite fit separates 2D-like and 3D-like correlations

**Claim (verbatim).** "accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system [25]" (Sec. IV A 1, p. 4)

**Internal evidence.** Eq. (3) has seven free parameters (C, A, B, TN, T3D, β1, β2) for about 20 points in Fig. 2(a). Above 225 K only about 8 points remain, at 3 to 11 % of the 110 K intensity, and they alone fix the "2D" term. Before fitting, the intensity at the highest temperature is subtracted from all points, while TN is a fit parameter (p. 4). The two-peak decomposition of the rocking curve exists (Fig. 1g, Fig. 2b), so the integrated intensities of Pk1 and Pk2 could be fitted separately; they are not shown. No alternative (a single power law, or a power law plus a temperature-independent term) is tested.

**Literature.** [25] (C-001) writes that near and above TN a "sharper, second component appeared to develop, presumably due to extrinsic, defect mediated scattering", and the paper itself says a narrow temperature-independent component was "attributed to extrinsic structural defects". C-001 does not fit a composite 2D-plus-3D model of the order parameter.

**Alternatives.** (a) The narrow Pk1 is defect-related scattering or a second crystal block; the paper offers speculation only (B-11). (b) A different functional form describes the same total intensity equally well. Nothing in the paper excludes either.

**Standard practice.** Show the peak-resolved intensities, the parameter correlations and a comparison with simpler models (P-9, P-11, P-24).

**Strongest reading.** The profile has two components and the total intensity can be described by two power laws with the parameters of Table I; the labels "2D-like" and "3D-like" are assignments that the fit does not itself demonstrate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (3); Fig. 2a; Fig. 1g; p. 4; C-001
- **Would settle it:** fit Pk1 and Pk2 integrated intensities separately, with TN and T3D as free parameters, and report the confidence intervals.
- **Summary:** a seven-parameter description with eight points in the 2D-only region does not by itself separate 2D from 3D correlations.

### B-05: the exponent β1 of the persisting component

**Claim (verbatim).** "Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) that persists above T3D is well described by an exponent of β1 ≈ 0.25." (Sec. IV A 1, p. 4)

**Internal evidence.** Table I: β1 = 0.25 ± 0.06, a 24 % uncertainty. The value comes from the fit of B-04 and depends on the same eight points and the background subtraction.

**Literature.** Not needed for the value.

**Alternatives.** Not a matter of interpretation here.

**Standard practice.** Show how β1 changes with the fitting window and the reference temperature (P-22, P-24).

**Strongest reading.** The fit returns β1 = 0.25 ± 0.06 for this component under the stated assumptions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2a
- **Would settle it:** a profile of the fit χ2 against β1 with TN free.
- **Summary:** the fitted value is what the fit gives, with a 24 % error and no stated sensitivity.

### B-06: the persisting component is "2D XY-like" and two-dimensional

**Claim (verbatim).** "This value is close to the 2D XY (β ≈ 0.26) universality class … the observed 2D XY -like behavior indicates that the effective dimensionality of magnetic interactions is predominantly twodimensional (d = 2)" (Sec. IV A 1, p. 4)

**Internal evidence.** β1 = 0.25 ± 0.06 lies 0.3σ from 0.231, 0.2σ from the 0.26 the paper uses, 0.9σ from 0.195 (the 2D XY h4 value measured in C-001), and 1.6σ from the 3D XY value 0.345 that the paper uses on the same page. It does not choose between these. The narrow width of Pk1 (0.05 to 0.08 deg at all temperatures, Fig. 2b) and its persistence above T3D are consistent with a component that is two-dimensional in its in-plane correlation but are also what a defect-related component would show (C-001). The paper's own 3D value from the other fit term, β2 = 0.36 ± 0.08, is about 1.1σ from β1 (combined error), so the data do not separate the two terms either.

**Literature.** Above TN the correlations are quasi-2D in C-002 and C-001. XY anisotropy is established in C-001, with β = 0.195(4) for the main order parameter. The value 0.26 for "2D XY" is not in an opened source (A-04).

**Alternatives.** 3D XY order with a defect-related central component; 2D XY with fourfold anisotropy (the paper itself uses this on p. 6); finite-size effects. The paper rules none out by measurement.

**Standard practice.** An exponent with a 24 % error supports a class only if the competing classes lie several σ away; here they do not (P-25).

**Strongest reading.** A component of the (1 2 0) intensity persists between T3D and about 240 K with an effective exponent 0.25 ± 0.06, consistent with 2D XY and 2D XY h4 behaviour, not separable from 3D XY on this evidence; its extrinsic origin is not excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2a, 2b; C-001
- **Would settle it:** a peak-resolved exponent on at least two crystals of different defect content, or the critical scattering above TN, with the exponent uncertainty below 0.02.
- **Summary:** the exponent cannot separate 2D XY from 3D XY, and the defect alternative is not tested.

### B-07: the 3D exponent confirms 3D criticality

**Claim (verbatim).** "The critical exponent β2 extracted from this analysis falls within the standard limits of 3D XY (β ≈ 0.345), and 3D Heisenberg (β ≈ 0.365) behaviors, essentially confirming 3D criticality [30, 32]." (Sec. IV A 1, p. 4)

**Internal evidence.** Table I: β2 = 0.36 ± 0.08 for (1 2 0) (1.4σ from 0.25 and 2σ from 0.195, so not distinguishing) and 0.334 ± 0.007 for (3 2 4̄), which is 1.6σ below 0.345, 4.4σ below 0.365, i.e. outside the quoted "limits". The (3 2 4̄) fit has 12 points between 100 and 227 K (Fig. 2a inset), far from the critical region, and the 150 K and 175 K points lie about 0.14 and 0.15 below the curve (read from the figure, ± 0.03) on a scale where the error bars are below 0.03; ± 0.007 cannot describe that scatter.

**Literature.** C-005 fits β = 0.18(1) to the (1,0,2) magnetic Bragg intensity (the 3D order) and C-001 β = 0.195(4) to the same quantity near TN with a χ2 scan in TN; both lie near the 2D XY h4 value and far from 0.345. The paper cites both but does not compare. [32] (C-010) concerns Sr3Ir2O7.

**Alternatives.** Different fit windows or sample quality could shift the effective exponent; a fit over 100 to 227 K is not an asymptotic exponent.

**Standard practice.** Fit near the transition with TN scanned (P-24), and compare with the published exponents for the same quantity.

**Strongest reading.** The effective exponents from Eq. (3) are 0.36 ± 0.08 and 0.334 ± 0.007 over a wide window; they are not shown to be critical exponents, and earlier measurements of the same order parameter found lower values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2a inset; C-001; C-005
- **Would settle it:** the (3 2 4̄) intensity within 10 % of T3D, with T3D scanned, on the same crystal.
- **Summary:** the effective exponents are wide-window fits that differ from the 0.18 to 0.195 found by others for the same order parameter.

### B-08: the 2D-3D crossover temperature

**Claim (verbatim).** "Our analysis identifies a crossover temperature (T2D−3D ≈ 210 K), below which enhanced interlayer magnetic coupling favors predominantly 3D correlations" (Sec. IV A 1, p. 4)

**Internal evidence.** In Fig. 2(a) the dashed line at 210 K is where the two fitted component curves are equal (about 0.16), so 210 K follows from the fitted weights and exponents. In Fig. 2(b) the Pk2 width has no point between 200 and 210 K and jumps by a factor of two across it (B-10). In Fig. 3(b) one derivative point has a minimum at 210 K, and the caption calls it "T3D".

**Literature.** None opened on this value.

**Alternatives.** A different decomposition would move the crossing point.

**Standard practice.** A crossover temperature needs an independent observable that changes there.

**Strongest reading.** The fitted 3D term exceeds the fitted 2D term below about 210 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 2b; Fig. 3b caption
- **Would settle it:** a measurement with 1 to 2 K spacing in 195 to 225 K.
- **Summary:** 210 K is a property of the fit, not an independently observed crossover.

### B-09: Pk1 width is temperature independent

**Check.** Fig. 2(b): Pk1 FWHM 0.05 to 0.08 deg (± 0.01) from 110 to 237 K. SM Fig. 4a shows the narrow peak at the same position, with unchanged width, up to 243 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the narrow component keeps its width up to TN in the figure and the SM.

### B-10: the exponent ν ≈ 0.69

**Claim (verbatim).** "The power-law critical exponent ν ≈ 0.69, extracted from the temperature-dependent FWHM of the fluctuating magnetic domains near the critical temperature TN (Fig. 2(b)), lies between the theoretical 3D XY (ν ≈ 0.67) and 3D Heisenberg (ν ≈ 0.71) values." (Sec. V, p. 9)

**Internal evidence.** The fit in Fig. 2(b) covers 7 points (210 to 237 K) with no stated uncertainty and no stated TN. The plotted Pk2 widths above 210 K are 0.68 to 0.97 deg. In SM Fig. 4a, every (1 2 0) profile from 110 to 243 K lies within ω ≈ -6.50 to -6.25 deg (about 0.25 deg), and the profiles at 215 and 220 K have a width near 0.1 deg; a FWHM of 0.7 to 0.97 deg cannot belong to those profiles. The text says Pk2 "disappears above 225 K" (p. 3), yet Pk2 widths are plotted to 237 K. The width also jumps from 0.35 to 0.68 deg between 200 and 210 K. A rocking-curve width at fixed Q also depends on mosaic and domain orientation, as the paper says (p. 4), so it is not a plain measure of the correlation length.

**Literature.** No source opened on this exponent.

**Alternatives.** The widths above 210 K may refer to a broad pedestal not visible in the SM scan range, but then it is not the "Pk2" of Fig. 1g.

**Standard practice.** An exponent needs an uncertainty and a fit over several decades of reduced temperature (P-3, P-24).

**Strongest reading.** A power law can be drawn through 7 points; its meaning as ν is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; p. 3; SM Fig. 4a
- **Would settle it:** the plotted widths, with the fitted profiles at 210 to 237 K, and the fit uncertainty with TN fixed or free.
- **Summary:** seven points, no uncertainty, widths larger than the SM profiles; the exponent is not established.

### B-11: speculation on an extrinsic origin of the narrow component

**Claim (verbatim).** "We speculate that the persistence of 2D XY domain behavior even below 210 K may be associated with local strain, local structural distortions, or interstitial defects that modify the interlayer exchange pathways by altering local bond lengths." (Sec. IV A 1, p. 4)

**Check.** The paper labels this speculation and offers no test. It matters because it is the paper's own route to the alternative explanation that the 2D component is extrinsic, which C-001 names as the likely origin of a sharp component. Testable form: compare the Pk1 fraction in crystals with different defect content or after annealing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4 ("We speculate")
- **Would settle it:** the Pk1 weight against defect content (for example annealed against as-grown crystals).
- **Summary:** stated as speculation, no evidence offered.

## Group B summary

- Verdicts: 3 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04, B-06, B-08
- Registry changes made in this phase: none
