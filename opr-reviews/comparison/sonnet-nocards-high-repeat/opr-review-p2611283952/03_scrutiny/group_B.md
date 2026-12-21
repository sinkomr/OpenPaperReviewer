# Group B: Magnetic order from resonant x-ray diffraction

Passages re-read before judging: Sec. I, Sec. IV.A and IV.A.1, Sec. V, Fig. 1(g), Fig. 2(a, b), Table I, SM Fig. 4, and the Phase 4 files for [24] and [25] (C-002, C-001).

### B-01: Two (1 2 0) components, Pk2 vanishing above 225 K, Pk1 to 240 K

**Claim (verbatim).** "As illustrated in Fig. 1(g), the (1 2 0) rocking curve comprises two distinct components: a low-angle peak (Pk2) that disappears above 225 K and the high-angle peak (Pk1) that survives to 240 K." (Sec. IV.A.1, p. 3)

**Internal evidence.** Fig. 1(g) (110 K) shows a flat-topped rocking curve fitted by two peaks about 0.09 degrees apart in omega (Pk1 near 6.40, Pk2 near 6.31 degrees), amplitude about 0.7 and 1.0 of the maximum. Fig. 2(a) shows a green (3D-like) fit component that reaches zero at ~225 K. Fig. 2(b), however, plots Pk2 FWHM (green circles) up to ~237 K, with a power-law curve (nu = 0.691) drawn through the points from 210 to 237 K; a width cannot be extracted at temperatures where the peak is absent. The two statements in the paper cannot both describe the data. **Literature.** None needed for the description. **Alternatives.** The Pk2 width above 225 K comes from a fit with a vanished or very weak component. **Standard practice.** P-10, P-18: raw rocking curves at the relevant temperatures (SM Fig. 4 gives them for 110-243 K but at low resolution). **Strongest reading.** Two rocking-curve components are resolved at 110 K; the temperature at which Pk2 vanishes is inconsistent between the text/Fig. 2(a) and Fig. 2(b).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(g); Fig. 2(a); Fig. 2(b)
- **Would settle it:** the integrated intensity and width of each component with uncertainties at every temperature from 200 to 243 K.

### B-02: The two components reflect distinct magnetic correlations (2D and 3D)

**Claim (verbatim).** "Rocking curve of the (1 2 0) AFM reflection revealing two components driven by distinct magnetic correlations." (Fig. 1 caption (g), p. 2; Sec. IV.A.1)

**Internal evidence.** The assignment rests on three observations: the components are offset in omega; Pk1 has a nearly temperature-independent narrow width and survives to ~240 K; Pk2 broadens above ~210 K and vanishes (see B-01). Nothing probes the out-of-plane (L) dependence that would separate a 2D (rod-like) from a 3D (localized in L) component, and the (1 2 0) reflection is at one L. The authors themselves write that the angular offset "suggests a possible coexistence of distinct orientational textures within the domain matrix" and that "structurally tilted domains" may develop different sensitivities. **Literature.** The paper cites Vale et al. [25] for a "temperature-independent narrow FWHM component coexisting with a temperature-dependent broader component ... attributed to extrinsic structural defects"; the source (C-001, full text) says a second sharper component "appeared to develop, presumably due to extrinsic, defect mediated scattering" close to TN and that two-component critical scattering is "believed to be" a sharp central peak due to defects plus a broader intrinsic one. Fujiyama et al. (C-002) find the in-plane correlations above TN to be a Lorentzian of finite width (about 140 lattice spacings at 244 K), not a resolution-limited peak. **Alternatives.** (a) Two orientational domains (mosaic blocks) with different defect content and different order-parameter curves, separated in omega for structural reasons; (b) a defect-related central peak. The paper tests neither. **Standard practice.** P-8, P-13, P-31. **Strongest reading.** The (1 2 0) rocking curve contains two components with different temperature dependences; that one is 2D and the other 3D in magnetic correlations is an interpretation that other explanations fit equally well and that the paper itself calls speculative.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(g); Fig. 2(b); Sec. IV.A.1; C-001
- **Would settle it:** reciprocal-space maps in L at several temperatures, and the same measurement on a second crystal.

### B-03: Eq. 3 "accurately decouples" the 2D-like and 3D-like correlations and yields TN and T3D

**Claim (verbatim).** "Fitting the (1 2 0) integrated intensity profile (Fig. 2(a)) via Eq. 3 accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system [25], yielding TN ≈ 240 K and T3D ≈ 225 K." (Sec. IV.A.1, p. 4)

**Internal evidence.** Eq. 3 has seven free parameters (C, A, TN, beta1, B, T3D, beta2) and is fitted to the integrated intensity of the sum of both peaks over "100-250 K" (reduced temperature (TN - T)/TN up to ~0.6), with 30 or so points (Fig. 2a). The two peaks are resolved in the rocking curve (Fig. 1g), yet their integrated intensities are not fitted separately, which would test the decomposition directly. The data are first reduced by subtracting the intensity at the highest temperature, and then a constant C is fitted as well, so the background enters twice. No residuals or parameter correlations are shown. Table I gives TN = 244 +/- 0.8 K for the (1 2 0) fit, while the text, abstract and Introduction say "TN ≈ 240 K". **Literature.** Vale et al. (C-001) fitted a single power law to the order-parameter intensity with a chi-squared profile over TN (their Fig. 1b: beta and chi-squared as functions of the chosen TN) and restricted the fit to a window near TN; nothing similar is shown here. **Alternatives.** Many sets of (beta1, beta2, A, B) give similar sums of two power laws. **Standard practice.** P-3, P-9, P-11, P-29. **Strongest reading.** A sum of two power laws describes the total (1 2 0) intensity; the uniqueness of the decomposition and the physical meaning of its two terms are not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 3; Fig. 2(a); Table I; Sec. IV.A.1
- **Would settle it:** separate power-law fits of the Pk1 and Pk2 integrated intensities, with chi-squared against TN, and fits restricted to a reduced-temperature window near each transition.

### B-04: beta1 ≈ 0.25 for the component persisting above T3D

**Claim (verbatim).** "Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) that persists above T3D is well described by an exponent of β1 ≈ 0.25." (Sec. IV.A.1, p. 4)

**Internal evidence.** Table I: beta1 = 0.25 +/- 0.06, TN = 244 +/- 0.8 K. The 24 percent relative uncertainty on beta1 reflects a seven-parameter fit with correlated terms (B-03). Compare with class values (C-001: 2D XY 0.231, 2D XY h4 between 0.231 and 0.125; C-008: 3D XY 0.345): beta1 differs from 0.231 by 0.3 sigma, from 0.125 by 2.1 sigma and from 0.345 by 1.6 sigma. The data therefore do not separate the 2D XY class (and h4 variants) from the 3D XY class at the quoted uncertainty. **Alternatives.** Beta1 depends on TN, which is free and is 240 to 244 K in different places; a TN pushed lower or higher moves beta1 strongly. **Standard practice.** P-21, P-29, P-30. **Strongest reading.** beta1 = 0.25 +/- 0.06 for the narrow component is compatible with 2D XY-type values and, at 1.6 sigma, with 3D XY.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2(a); C-001; C-008
- **Would settle it:** a fit with TN determined from the profile of chi-squared against TN, restricted to the near-critical window, giving an exponent with an uncertainty small enough to separate the classes.

### B-05: beta1 "close to the 2D XY (β ≈ 0.26) universality class [24, 30, 33]"

**Claim (verbatim).** "This value is close to the 2D XY (β ≈ 0.26) universality class [24, 30, 33]." (Sec. IV.A.1, p. 4)

**Internal evidence.** The comparison value is 0.26. **Literature.** [24] Fujiyama et al. (C-002, full text) conclude that the in-plane correlations are "well described by the two-dimensional S = 1/2 quantum Heisenberg model" and that the divergences expected for a BKT (XY-type) or 2D Ising transition "show fatal contradictions" to the observed in-plane correlation length; the paper is therefore not a source for a 2D XY exponent and finds BKT-type divergences inconsistent with its data. Vale et al. (C-001) state that the 2D XY value is beta = 0.231 and that 2D XY h4 lies between 0.231 and 0.125. The value 0.26 is not given by the sources opened ([30] a textbook and [33] Kosterlitz were not opened). **Strongest reading.** 0.25 +/- 0.06 is close to the 2D XY value (0.231 in C-001); the cited support for 0.26, and for an XY interpretation in [24], is not borne out by the source that was opened.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; C-001; C-002
- **Would settle it:** quoting the exponent value from [33] with its derivation, and citing [25] for the XY anisotropy and [24] only for the 2D character.

### B-06: beta2 within 3D XY and 3D Heisenberg values, "essentially confirming 3D criticality"

**Claim (verbatim).** "The critical exponent β2 extracted from this analysis falls within the standard limits of 3D XY (β ≈ 0.345), and 3D Heisenberg (β ≈ 0.365) behaviors, essentially confirming 3D criticality [30, 32]." (Sec. IV.A.1, p. 4)

**Internal evidence.** Table I: beta2 = 0.36 +/- 0.08 from the (1 2 0) fit and 0.334 +/- 0.007 from the (3 2 -4) fit (Fig. 2a inset, fit over about 100-227 K). Taking C-008 for the class values (3D XY 0.345, 3D Heisenberg 0.367; the paper's 0.365 is close), 0.334 is 1.6 sigma below 3D XY and 4.7 sigma below 3D Heisenberg; 0.36 +/- 0.08 is also within 1.6 sigma of 2D XY 0.231 (difference 0.129 over 0.08). **Literature.** Vale et al. (C-001) obtain beta = 0.195(4) from the intensity of a 3D magnetic Bragg reflection of Sr2IrO4 and place it in the 2D XY h4 window; the paper does not mention that a 3D-ordered-phase exponent for this compound has been reported far from 0.334. [32] concerns Sr3Ir2O7 (C-008) and is a source for class values only. **Alternatives.** An exponent from a fit over a wide reduced-temperature window with free TN. **Strongest reading.** The (3 2 -4) intensity is described by an exponent near the 3D XY value; the (1 2 0) value has too large an uncertainty to discriminate; "essentially confirming 3D criticality" overstates it given a literature value of 0.195 for a 3D reflection of the same compound.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Fig. 2(a) inset; C-001; C-008
- **Would settle it:** a (3 2 -4) fit with TN and window chosen by chi-squared profile and compared directly with the Bragg-peak exponent of [25].

### B-07: Crossover temperature T2D-3D ≈ 210 K

**Claim (verbatim).** "Our analysis identifies a crossover temperature (T2D−3D ≈ 210 K), below which enhanced interlayer magnetic coupling favors predominantly 3D correlations [14, 24]." (Sec. IV.A.1, p. 4)

**Internal evidence.** The only observation behind 210 K is the change of behaviour of the Pk2 FWHM in Fig. 2(b): exponential below, power law above, with no data points between 200 and 210 K (the curves join at the dashed line at 210 K) and six points in the power-law branch. Table I lists "210 K" with no uncertainty and in the T3D column of the (1 2 0) row 225 K; the Fig. 3 caption calls 210 K "T3D"; the text says "Below T3D ≈ 225 K, the emergence of 3D XY-like behavior". The relation between T2D-3D (210 K) and T3D (225 or 227 K) is not explained. **Alternatives.** The break is placed where the fit functions meet; a different functional form moves it. **Standard practice.** P-3, P-16, P-18. **Strongest reading.** The Pk2 width changes behaviour between 200 and 210 K; calling this a 2D-3D crossover separate from T3D is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); Table I; Fig. 3 caption
- **Would settle it:** FWHM data with uncertainties between 200 and 215 K and one stated definition of each temperature.

### B-08: In-plane long-range order below TN ≈ 240 K, 3D order below T3D ≈ 225 K

**Claim (verbatim).** "Below TN ≈ 240 K, the system establishes long-range in-plane antiferromagnetic (AFM) order, while weak interlayer coupling drives a subsequent bulk 3D AFM order below T3D ≈ 225 K." (Sec. I, p. 2)

**Internal evidence.** What is observed is a (1 2 0) component (Pk1) with a narrow, temperature-independent rocking width whose integrated intensity falls to the background near 240-244 K (Fig. 2a, 2b); a fit gives TN = 244 +/- 0.8 K (Table I). **Literature.** In the sources opened, the 3D ordering and the vanishing of the magnetic Bragg intensity occur near 225-228 K: Ye et al. (C-006) find "an antiferromagnetic transition at 224(2) K"; Fujiyama et al. (C-002) define "TN = 228.5 ± 0.5 K" from the change of Bragg to diffuse scattering and find finite in-plane correlation lengths (about 140 lattice spacings at 15.5 K above TN); Vale et al. (C-001) find TN = 226.80(6) K, and describe an additional narrow component close to TN as "presumably due to extrinsic, defect mediated scattering". These crystals may differ from the one measured here, and the magnetization value 240 K is quoted in the literature [12] (not opened). Long-range order in a 2D XY system at finite temperature is not expected in the strict sense (a quasi-long-range BKT phase). **Alternatives.** A defect-mediated or finite-correlation-length component that is resolution-limited in the rocking scan. **Standard practice.** P-8, P-15, P-16. **Strongest reading.** A narrow (1 2 0) component with magnetic scattering persists to ~240 K in this crystal; that it is long-range in-plane order that sets in at 240 K, 15 K above the temperature at which other crystals lose their 3D Bragg peak, is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a, b); Table I; C-001; C-002; C-006
- **Would settle it:** magnetization or specific heat of the same crystal placing TN, and the in-plane Q-width of the narrow component against the resolution.

### B-09: Correlation length as 2π/FWHM from the rocking curves

**Claim (verbatim).** "The insets of Fig. 2(b) show the static correlation lengths, estimated as ξ = 2π/FWHM from the corresponding reciprocal-space peak profiles under specular conditions." (Sec. IV.A.1, p. 4)

**Internal evidence.** The insets are small and their axes cannot be read at the resolution in the PDF (no axis values legible for the lengths). The paper states that the rocking-curve width "is sensitive to magnetic domain misorientation and spatial disorder", so a width in omega contains mosaic contributions; the text does not define Qx and Qy beyond "detector-plane momentum-transfer directions", and the instrument-resolution correction uses "the direct-beam profile". **Standard practice.** P-3, P-5, P-9. **Strongest reading.** The values are effective length scales in two detector directions (probably lower bounds on ξ); their numerical content could not be checked.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 2(b) insets; Sec. IV.A.1
- **Would settle it:** the length values tabulated with uncertainty and a stated resolution correction.

### B-10: nu ≈ 0.69 between 3D XY and 3D Heisenberg

**Claim (verbatim).** "The power-law critical exponent ν ≈ 0.69, extracted from the temperature-dependent FWHM of the fluctuating magnetic domains near the critical temperature TN (Fig. 2(b)), lies between the theoretical 3D XY (ν ≈ 0.67) and 3D Heisenberg (ν ≈ 0.71) values." (Sec. V, p. 9)

**Internal evidence.** Fig. 2(b): a power-law curve through six Pk2 width points between 210 and ~237 K, no uncertainty on nu, and no stated value of the TN used in the fit (the figure and text give 240, 243, 244 K in other places). The two class values differ by 0.04, so without an uncertainty of about 0.01 the statement carries no discriminating power. The points above 225 K belong to a component the text says has vanished (B-01). The rocking-curve FWHM includes mosaic spread (B-09). **Literature.** Vale et al. (C-008) report nu between the 3D XY and 3D Heisenberg values for Sr3Ir2O7 from Q-space widths, so a similar statement has a precedent in a different compound. **Strongest reading.** A power law with exponent about 0.69 can be drawn through six width points; whether this is a correlation-length exponent is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); Sec. IV.A.1; Sec. V
- **Would settle it:** longitudinal or transverse Q-scan widths (resolution-deconvolved) with a fit uncertainty on nu.

### B-11: Speculation on defects and local strain

**Claim (verbatim).** "We speculate that the persistence of 2D XY domain behavior even below 210 K may be associated with local strain, local structural distortions, or interstitial defects that modify the interlayer exchange pathways by altering local bond lengths." (Sec. IV.A.1, pp. 4-5)

**Check.** The paper presents this as speculation and offers no measurement of strain, defects or interstitial content (no stoichiometry, no diffraction line-width analysis against temperature, no comparison of crystals). It is too unspecific to test as written: it lists three possible causes with no discriminating prediction. It would be testable by comparing crystals with different defect content, or by the powder diffraction peak widths. Since the claim is hedged, the verdict reflects that the paper establishes nothing here.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High

## Group B summary

- Verdicts: 0 Supported, 8 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02 (C-07, D-11, D-12), B-04 (C-01, C-07), B-07 (A-07)
- Registry changes made in this phase: none
