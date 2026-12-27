# Group B: Critical scaling of the magnetic order (resonant X-ray diffraction)

### B-01: TN and T3D

**Claim (verbatim).** "yielding TN ≈ 240 K and T3D ≈ 225 K" (Sec. IV.A.1)

**Internal evidence.** Table I lists TN = 244 +/- 0.8 K, T3D = 225 +/- 0.03 K for the (1 2 0) and T3D = 227 +/- 0.03 K for the (3 2 -4). The text uses TN about 240 K and, in the first paragraph of IV.A.1, "T3D ≈ 226 K"; the Fig. 3 caption says the bond-length derivative has a minimum "at T3D ≈ 210 K and TN ≈ 240 K". The two fitted T3D values differ by 2 K, which is about 47 times their combined stated uncertainty (2 K / 0.042 K, recomputed), so the +/-0.03 K cannot be an uncertainty of the transition temperature. Data were taken in steps of several kelvin (Fig. 2a). The values themselves are in the usual range for Sr2IrO4 (about 225-240 K), see [C-002] (TN = 228.5 K in that crystal).

**Literature.** [C-002] reports TN = 228.5 K for its crystal; [C-001] reports TN near 240 K by a different crystal. Sample dependence of a few kelvin is normal.

**Alternatives.** Not applicable.

**Standard practice.** Transition temperatures are given with an uncertainty reflecting data spacing and fit sensitivity; the label T3D should be used for one quantity (P-3, P-16).

**Strongest reading.** TN is about 240-244 K and the 3D order sets in at about 225-227 K in this crystal; the quoted precision and the inconsistent labels are not reliable.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Sec. IV.A.1, Fig. 3 caption; C-002
- **Would settle it:** TN and T3D with uncertainties from fits whose sensitivity to range and model is shown, and one consistent labelling.

### B-02: The composite fit "accurately decouples" 2D-like and 3D-like correlations

**Claim (verbatim).** "Fitting the (1 2 0) integrated intensity profile (Fig. 2(a)) via Eq. 3 accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system [25]" (Sec. IV.A.1)

**Internal evidence.** Eq. 3 has seven free parameters (C, A, TN, beta1, B, T3D, beta2). Fig. 2a shows roughly 25-30 points between 100 and 243 K, so about four data points per parameter; the fitted range is stated as 100-250 K although no data are plotted above 243 K. The fitted variable is built by a stated procedure: "The integrated intensity variation with temperature as plotted in Fig. 2(a) is subtracted from the integrated intensity at the highest measured temperature ... thereby establishing a clear reference background for the nearly vanished order parameter at the transition temperature". This sets the plotted intensity to zero at the highest measured temperature (about 243 K) by construction, while Pk1 is said to "survive to 240 K" and the 2D component is said to persist above T3D; the fitted TN of 244 K lies within a kelvin of that point. No residuals, chi-square, parameter correlations or alternative models are shown, and the per-component integrated intensities from the peak decomposition (Pk1, Pk2), which could be compared with the two fitted terms directly, are not shown. The fit extends to reduced temperature t = (240 - 100)/240 = 0.58 (recomputed), far outside any asymptotic critical regime.

**Literature.** [C-001] (opened) fits a single power law of the magnetic Bragg intensity and scans beta against the assumed TN to show the sensitivity, finding beta = 0.195(4); it does not fit a sum of two critical terms. The cited work therefore supports the idea of fitting intensity to a power law but not this decomposition.

**Alternatives.** A sum of two power laws with free exponents and transition temperatures is flexible enough to describe a smooth, concave curve whatever its origin (a single order parameter with a crossover, a distribution of TN across domains, or a rounded transition from sample inhomogeneity). The paper does not test a competing parameterisation.

**Standard practice.** Fits for critical exponents are normally restricted to a narrow reduced-temperature window, give TN independently or show the dependence of beta on TN and window, and report goodness of fit (P-24, P-22, P-11).

**Strongest reading.** The (1 2 0) intensity can be described by a two-term power-law sum, with the first term persisting to about 244 K and the second vanishing near 225 K. Whether the terms are separable physical components has not been demonstrated.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 3, Sec. IV.A.1 (subtraction at the highest measured temperature; fit range 100-250 K; data to 243 K), Fig. 2a; C-001
- **Would settle it:** the fit repeated with the highest-temperature subtraction removed, with a restricted window, with the Pk1 and Pk2 integrated intensities fitted separately, and with residuals and parameter correlations reported.

### B-03: beta1 about 0.25 for the persistent component

**Claim (verbatim).** "Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) that persists above T3D is well described by an exponent of β1 ≈ 0.25." (Sec. IV.A.1)

**Internal evidence.** Table I gives beta1 = 0.25 +/- 0.06. The exponent depends on the construction examined in B-02: it is the first of seven parameters, fitted over a wide window to data forced to zero near the top of the range. Recomputed distances from benchmark values: 0.25 is 0.3 sigma from 2D XY (0.231, from [C-001]) and 1.6 sigma from 3D XY (0.345): the exponent does not exclude a 3D-like value, nor, at the lower end, the 2D XY h4 window of 0.125-0.231.

**Literature.** [C-001] obtains 0.195(4) for the full ordered-phase intensity and calls it "in the range of the 2D XY h4 universality class" (full text, Fig. 1 and text).

**Alternatives.** See B-02. The mixture of two terms trades off exponent against amplitude and transition temperature.

**Standard practice.** An exponent used to select a universality class needs an uncertainty small enough to exclude the alternatives, with sensitivity to range and TN (P-3, P-24).

**Strongest reading.** The component of the (1 2 0) intensity that persists to about 244 K is described by an exponent of 0.25 with a +/-0.06 fit uncertainty, which does not separate the 2D XY, 2D XY h4 and 3D XY classes.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Table I, Fig. 2a, Sec. IV.A.1; C-001
- **Would settle it:** beta from a single-component power law over a restricted window just below TN, with its dependence on TN shown, as done in C-001.

### B-04: Closeness to "2D XY (beta about 0.26)"

**Claim (verbatim).** "This value is close to the 2D XY (β ≈ 0.26) universality class [24, 30, 33]." (Sec. IV.A.1)

**Internal evidence.** The benchmark of 0.26 is stated without a source value. [C-001] (opened) writes "a 4-fold in-plane anisotropy pushes β from 0.231 for 2D XY towards β = 1/8 for 2D Ising". So the benchmark quoted here differs from the one in the principal cited work on this very compound by 0.03. [24] (opened as C-002) does not give an order-parameter exponent.

**Literature.** Value 0.231 for the 2D XY model and a range down to 0.125 with fourfold anisotropy in [C-001]. [33] and [30] were not opened.

**Alternatives.** The correct reference is the 2D XY h4 window rather than a single number; beta1 = 0.25 lies at its upper end or above it.

**Standard practice.** Benchmarks should be quoted with their source value (P-25).

**Strongest reading.** beta1 = 0.25 +/- 0.06 is compatible with the 2D XY value of 0.231 and with the h4 window, and not distinguishable from 3D values at about 1.6 sigma.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Sec. IV.A.1, Table I; C-001
- **Would settle it:** the exact benchmark exponents with sources, and an uncertainty on beta1 that excludes the alternatives.

### B-05: beta2 within 3D XY and 3D Heisenberg limits

**Claim (verbatim).** "The critical exponent β2 extracted from this analysis falls within the standard limits of 3D XY (β ≈ 0.345), and 3D Heisenberg (β ≈ 0.365) behaviors, essentially confirming 3D criticality [30, 32]." (Sec. IV.A.1)

**Internal evidence.** Table I gives beta2 = 0.36 +/- 0.08 (from the two-term fit of the (1 2 0)) and 0.334 +/- 0.007 (from the (3 2 -4) alone, inset of Fig. 2a). The first is compatible with many exponents from 0.28 to 0.44 and does not separate XY from Heisenberg, or either from beta1 (0.25 +/- 0.06, a difference of 0.11 against a combined 0.10). The second is 1.6 sigma below 3D XY (recomputed (0.345 - 0.334)/0.007). Both are obtained from fits across 100-227 K, i.e. t up to 0.56. "Standard limits" is the authors' phrase; 3D XY and Heisenberg are not "limits".

**Literature.** [32] is, per its Crossref record, a paper on critical fluctuations in Sr3Ir2O7 [C-009, metadata only], not Sr2IrO4; it was not opened. [30] is a textbook (not opened).

**Alternatives.** An effective exponent from a wide window; background and mosaic effects on the (3 2 -4) intensity.

**Standard practice.** As B-03 (P-24, P-25).

**Strongest reading.** The 3D-ordered part of the intensity follows an effective power law with exponent about 0.33-0.36, as expected for a 3D-like transition with large uncertainty; 3D XY versus Heisenberg is not resolved.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 2a inset, Sec. IV.A.1; C-009 (metadata only)
- **Would settle it:** a restricted-range single-component fit of the (3 2 -4) with sensitivity to TN.

### B-06: The 2D-3D crossover temperature

**Claim (verbatim).** "Our analysis identifies a crossover temperature (T2D−3D ≈ 210 K), below which enhanced interlayer magnetic coupling favors predominantly 3D correlations [14, 24]." (Sec. IV.A.1)

**Internal evidence.** Table I lists T2D-3D = 210 K with no uncertainty and no stated definition. It is read from a change in the temperature dependence of the Pk2 FWHM (Fig. 2b, green squares), from a dip in a numerical derivative (Fig. 3b inset) and from the 3D fit. The text elsewhere says the two components share a "crossover" and that "Peak 2 shows a pronounced reduction in the Qx correlation length above ∼ 180 K", a different temperature. No fit locates the crossover.

**Literature.** [14], [24] are cited; [C-002] (opened) says only that the correlations stay two-dimensional near and above TN and gives no crossover temperature.

**Alternatives.** A smooth crossover has no unique temperature; 180 K, 210 K and 225 K are each given a role in the text.

**Standard practice.** A derived temperature needs a definition and an uncertainty (P-3).

**Strongest reading.** Features in several quantities cluster between 180 and 225 K; a single crossover temperature of 210 K is a reading of those features.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 2b, Fig. 3b inset, Sec. IV.A.1
- **Would settle it:** a defined criterion with an uncertainty, applied to the FWHM and correlation lengths.

### B-07: 2D XY-like behaviour with dimensionality d = 2 near TN

**Claim (verbatim).** "Near TN ≈ 240 K, the observed 2D XY -like behavior indicates that the effective dimensionality of magnetic interactions is predominantly two-dimensional (d = 2), with pseudospins exhibiting easy-plane anisotropy (XY ) within the IrO2 layers." (Sec. IV.A.1)

**Internal evidence.** The paper's own basis is beta1 = 0.25 +/- 0.06 (B-03) and the persistence of Pk1 above T3D with a nearly constant width (B-10). The exponent alone does not exclude 3D XY at 1.6 sigma. The width and persistence are equally consistent with an extrinsic defect-related component (A-03).

**Literature.** [C-001] (opened) finds beta = 0.195(4), in the 2D XY h4 window, an XY-anisotropic 2D Heisenberg description of the correlation length up to TN + 73 K, and concludes that XY anisotropy matters in Sr2IrO4; [C-002] (opened) shows strongly two-dimensional correlations above TN. So the physical statement, that critical behaviour near TN in Sr2IrO4 is 2D XY-like with easy-plane anisotropy, is supported by cited, opened literature. The present data add a consistent but weakly discriminating exponent, and the separation into a distinct 2D component is the paper's own addition.

**Alternatives.** 3D XY with a wide window; defect-related narrow scattering (A-03).

**Standard practice.** Identification of a universality class uses a restricted-window exponent plus the correlation-length exponent or the shape of the critical scattering (P-24, P-25).

**Strongest reading.** Near TN the ordered-phase magnetic intensity is described by a small exponent (about 0.2-0.25) consistent with 2D XY-like behaviour with in-plane anisotropy, as already established in [C-001].

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Table I, Sec. IV.A.1, Fig. 2a,b; C-001; C-002
- **Would settle it:** beta and the correlation-length exponent from restricted-window fits of the same data, with sensitivity to TN.

### B-08: 3D XY-like behaviour below T3D

**Claim (verbatim).** "Below T3D ≈ 225 K, the emergence of 3D XY -like behavior suggests that interlayer coupling extends the effective dimensionality of magnetic correlations across all three spatial directions (d = 3), while preserving the easy-plane pseudospin anisotropy." (Sec. IV.A.1)

**Internal evidence.** The only evidence for XY (as against Heisenberg) character in 3D is that beta2 falls between 0.345 and 0.365 (B-05); with 0.36 +/- 0.08 and 0.334 +/- 0.007, the two classes are not separable. A 3D ordered phase with easy-plane anisotropy is established independently by the magnetic structure [C-006] (moments in the basal plane).

**Literature.** [C-006] (opened): the refined magnetic structure has in-plane moments. That supports "easy-plane" without the exponent.

**Alternatives.** 3D Heisenberg or 3D XY with cubic-anisotropy crossover; the data cannot tell.

**Standard practice.** As B-05.

**Strongest reading.** Below about 225 K the magnetic order is three-dimensional with in-plane moments; its exponent is 3D-like but does not identify XY.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Table I, Sec. IV.A.1; C-006
- **Would settle it:** an exponent with an uncertainty small enough to separate 0.345 from 0.365 (about +/-0.005 in a restricted window).

### B-09: nu = 0.69 from the FWHM

**Claim (verbatim).** "The power-law critical exponent ν ≈ 0.69, extracted from the temperature-dependent FWHM of the fluctuating magnetic domains near the critical temperature TN (Fig. 2(b)), lies between the theoretical 3D XY (ν ≈ 0.67) and 3D Heisenberg (ν ≈ 0.71) values." (Sec. V, p. 9)

**Internal evidence.** In Fig. 2b the power-law curve is drawn through about six green points between 215 and 240 K and labelled nu = 0.691; no uncertainty, fitted range or critical temperature is given. The points belong to Pk2, which the paper says "disappears above 225 K", so it is unclear which temperature is the critical temperature or what is measured above 225 K. A rocking-scan FWHM reflects mosaic and domain misorientation as well as correlation length ("The rocking-curve width is sensitive to magnetic domain misorientation and spatial disorder"), and the correction applied is for the direct-beam width only. The number of fitted parameters is not stated. The gap between the two candidate values (0.67 and 0.71) is 0.04, so an exponent from about six points would need an uncertainty well below that to discriminate.

**Literature.** The 3D XY and Heisenberg values (0.67, 0.71) are standard (not opened).

**Alternatives.** Rounding of the transition by sample inhomogeneity; defect broadening; mosaic.

**Standard practice.** An exponent claim needs its uncertainty, the critical temperature used, and the fit window (P-3, P-22).

**Strongest reading.** A power-law growth of the Pk2 width toward about 240 K is plotted; the exponent value has not been shown to be determined to better than the gap between candidate classes.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, Sec. IV.A.1 (Pk2 disappears above 225 K; FWHM sensitive to mosaic)
- **Would settle it:** the exponent with uncertainty and sensitivity to the chosen critical temperature and window.

### B-10: Pk1 width is nearly temperature independent

**Check.** Fig. 2b shows the orange Pk1 squares flat, at the bottom of the plotted range, across 100-240 K, with the green Pk2 points rising above about 210 K. This matches the statement. It also matches what [C-001] describes as an extrinsic defect-related narrow component (see A-03), which is a statement about interpretation, not about the observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 1 Supported, 7 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-07
- Registry changes made in this phase: none
