# Group B: Resonant X-ray diffraction, magnetic order parameter and its 2D/3D decomposition

### B-01: Two components in the (1 2 0) rocking curve

**Check.** Fig. 1(g) (110 K) shows two overlapping peaks about 0.09 degrees apart in omega, and SM Fig. 4(a) shows the low-angle peak losing intensity on warming while a narrower high-angle peak remains to 243 K. The statement as an observation (two components; one gone by about 225 K; one persists to about 240 K) is supported by those panels. How the peaks are to be interpreted is dealt with in B-09.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Eq. 3 "accurately decouples" the 2D-like and 3D-like correlations

**Claim (verbatim).** "Fitting the (1 2 0) integrated intensity profile (Fig. 2(a)) via Eq. 3 accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system [25]" (Sec. IV.A.1)

**Internal evidence.** Eq. 3 has seven free parameters (C, A, B, TN, T3D, beta1, beta2) fitted to one curve of roughly two dozen points between 100 and 250 K (Fig. 2a); Table I gives beta1 = 0.25 +/- 0.06 and beta2 = 0.36 +/- 0.08. No residuals, correlations or one-term fit are shown (P-38, P-39, P-41, P-42). The two terms are not matched to the two rocking-curve peaks: the integrated intensities of Pk1 and Pk2 are never plotted separately, although the text says the narrow component "follows a scaling form". The window (reduced temperature up to 0.59) is mostly non-critical, without correction terms (P-28).

**Literature.** Vale et al. fit one power law over 1 - T/TN of about 10^-3 to 10^-1 and obtain beta = 0.195(4), showing that beta varies from about 0.16 to 0.24 with the chosen TN [C-001]; Ye et al. obtain 0.18(1) [C-002]. Neither decomposes it.

**Alternatives.** A single order parameter with a small exponent plus a defect-related narrow peak; or two crystal blocks with slightly different TN (the peaks differ in omega). In a sum of two free power laws the parameters are strongly correlated, so a good fit does not identify them. 

**Standard practice.** Fit within a stated critical window, scan TN, report correlations and compare a one-term with a two-term model by a criterion (P-28, P-39, P-42). None is shown.

**Strongest reading.** The (1 2 0) intensity is described by a two-power-law model with exponents compatible with 2D XY-like and 3D-like values within their uncertainties; the fit does not show that the terms are separate physical populations.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 3, Fig. 2(a), Table I; C-001; C-002
- **Would settle it:** Pk1 and Pk2 intensities fitted separately at each temperature, with residuals, scanned TN and window, and a test against a single power law.
### B-03: TN of about 240 K and T3D of about 225 K

**Claim (verbatim).** "yielding TN ≈ 240 K and T3D ≈ 225 K." (Sec. IV.A.1)

**Internal evidence.** Table I gives TN = 244 +/- 0.8 K, T3D = 225 +/- 0.03 K for (1 2 0) and T3D = 227 +/- 0.03 K for (3 2 4̄). Table II gives TN = 243.26 +/- 2.26 K and 240.38 +/- 1.87 K for the structural fits. The text uses 240 K throughout. The (1 2 0) TN of 244 K differs from the stated 240 K by 5 standard errors of its own table; the two T3D values differ by 2 K, which is about 47 combined standard errors of the quoted 0.03 K. Uncertainties of 0.03 K are not credible for a fit to data on a 5 K temperature grid and with a free background, and the paper says nothing about how they were obtained (P-21, P-44). Values near 240 K for the weak-ferromagnet transition and 224-227 K for the 3D order are the established values [C-001, C-002].

**Literature.** TN = 224(2) K for the Bragg intensity in [18] and 226.80(6) K in [25]; the 240 K transition is the weak-ferromagnet onset and is the value quoted in the literature on the compound [C-001, C-002, C-007].

**Alternatives.** The 3D ordering temperature is reproduced; the 240 K onset belongs to the persistent narrow component, which [25] ascribes to defect scattering near the transition [C-001].

**Standard practice.** One value per quantity with a realistic uncertainty (P-3, P-21).

**Strongest reading.** T3D is about 225-227 K (in line with the literature); the upper temperature at which a narrow (1 2 0) component survives is about 240-244 K; the quoted uncertainties are not reliable.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Tables I and II; text of Sec. IV.A.1; C-001; C-002
- **Would settle it:** a statement of how the uncertainties were obtained and one consistent value of TN.

### B-04: beta2 within the 3D XY and Heisenberg values, "essentially confirming 3D criticality"

**Claim (verbatim).** "The critical exponent β2 extracted from this analysis falls within the standard limits of 3D XY (β ≈ 0.345), and 3D Heisenberg (β ≈ 0.365) behaviors, essentially confirming 3D criticality [30, 32]." (Sec. IV.A.1)

**Internal evidence.** Table I: beta2 = 0.36 +/- 0.08 from (1 2 0) and 0.334 +/- 0.007 from (3 2 4̄). An uncertainty of 0.08 separates nothing: the 3D values lie within 0.2 sigma, the paper's 2D XY value (0.26) is 1.25 sigma away, and beta1 = 0.25 +/- 0.06 is only 1.6 sigma from 0.345. The (3 2 4̄) value is precise but its window, TN and T3D correlation and residuals are not reported; it is 4.4 sigma from the Heisenberg value, 1.6 from 3D XY and 1.1 from 3D Ising (0.326), so it does not choose a class.

**Literature.** The same order parameter in other crystals gives much lower exponents: 0.195(4) in [25] (window of reduced temperature below 0.1) and 0.18(1) in [18] [C-001, C-002], both described as inconsistent with 3D values. The paper does not compare with them. Reference [32] is, by its record, on Sr3Ir2O7.

**Alternatives.** An exponent fitted over 100-250 K measures the curvature of the whole curve, not the critical regime; Vale's TN scan moves beta from about 0.16 to 0.24 over about 1.2 K. Nothing excludes this.

**Standard practice.** Report and scan the window and TN; compare with other measurements of the compound (P-28, P-13, P-18).

**Strongest reading.** beta2 = 0.36 +/- 0.08 is compatible with 3D exponents but also with others; the (3 2 4̄) value 0.334 +/- 0.007 over an undefined window disagrees with the 0.18-0.195 found elsewhere. 3D criticality is not confirmed.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Table I, Fig. 2(a) and inset; C-001; C-002
- **Would settle it:** the (3 2 4̄) intensity fitted in windows down to reduced temperature 0.05-0.1, TN scanned and chi-squared shown, as in [25].
### B-05: beta1 of about 0.25 close to 2D XY

**Claim (verbatim).** "Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) that persists above T3D is well described by an exponent of β1 ≈ 0.25. This value is close to the 2D XY (β ≈ 0.26) universality class [24, 30, 33]." (Sec. IV.A.1)

**Internal evidence.** beta1 = 0.25 +/- 0.06 (Table I) is the exponent of the term A (TN - T)^(2 beta1), a component of a seven-parameter model (B-02). The text says "well described", but no component is fitted by itself. The uncertainty includes 0.195 (the 2D XY h4 value in [25]), 0.231 (2D XY in [25]) and 0.26, and also reaches 0.31, 1.6 sigma below the 3D XY value of 0.345. The 2D XY value used by the paper (0.26) differs from the 0.231 quoted in [25] for 2D XY [C-001]; the origin of 0.26 in [33] was not checked (that source was not opened) and is unverified. Reference [24], cited alongside, reports an isotropic Heisenberg correlation in its abstract [C-005].

**Literature.** [25] finds beta = 0.195(4) for the whole order parameter and describes it as the 2D XY h4 range, which is consistent in value with beta1 but not tied to a separate narrow component [C-001]. [25] also attributes a sharp central component near TN to defects [C-001].

**Alternatives.** (i) beta1 is an effective exponent of a defect-mediated narrow component. (ii) The two-term model absorbs a low exponent of the whole order parameter into the 2D term. (iii) 3D exponents are within 1.6 sigma. Nothing excludes these.

**Standard practice.** An exponent used to assign a universality class should come with a stated reduced-temperature window, scan of TN and an uncertainty that can separate the candidates (P-28, P-18).

**Strongest reading.** One term of the fitted model has an exponent of 0.25 +/- 0.06, compatible with 2D XY (and 2D XY h4) but not excluding a 3D value at 1.6 sigma.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Table I, Fig. 2(a); C-001; C-005
- **Would settle it:** a single-component fit of the integrated intensity of Pk1 alone (peak fits at each temperature), with TN scanned, a reduced-temperature window stated and the uncertainty determined by a profile of chi-squared.

### B-06: A 2D-3D crossover at 210 K

**Claim (verbatim).** "Our analysis identifies a crossover temperature (T2D−3D ≈ 210 K), below which enhanced interlayer magnetic coupling favors predominantly 3D correlations [14, 24]." (Sec. IV.A.1)

**Internal evidence.** The value 210 K comes from a change of the temperature dependence of the Pk2 FWHM (an exponential below, a power law above; Fig. 2b) and from a dip in the derivative of the Ir-O1 distance (Fig. 3b, inset, see C-03). It is not a parameter of Eq. 3, so "our analysis" refers to the FWHM; it is quoted without an uncertainty and Table I lists it as "210 K". The change in FWHM behaviour is visible in Fig. 2(b), but the exponential and power-law forms are fitted over a few points and the boundary is chosen by eye.

**Literature.** [14, 24] are cited for a crossover; [14] is a theory paper and [24] reports diffuse scattering above TN. I did not use them to check the 210 K value.

**Alternatives.** A temperature at which a given block of the crystal loses intensity faster; nothing in the paper separates a crossover from a change in sample mosaic, as Pk2 intensity declines.

**Standard practice.** A crossover temperature is a soft quantity; it needs an objective definition and a stated width (P-25, P-21).

**Strongest reading.** The FWHM of Pk2 changes its temperature dependence near 210 K; whether this marks a 2D to 3D crossover is an interpretation.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Table I
- **Would settle it:** the intensity-weighted longitudinal (L) width of a reflection sensitive to the interlayer correlation, as a function of temperature.

### B-07: The quasi-2D component has a nearly temperature-independent narrow FWHM

**Check.** Fig. 2(b) (open orange squares) shows a nearly flat FWHM up to the highest temperature. The observation is supported for the narrow peak. The instrumental resolution is not stated, so "sharp" and "negligible broadening" cannot be compared with it (P-48): a width limited by resolution, together with an intensity that falls smoothly, is the signature of a static ordered block, not of a critical 2D correlation, whose width would grow toward TN. That bears on interpretation (B-09), not on this observation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-08: nu of about 0.69

**Claim (verbatim).** "The power-law critical exponent ν ≈ 0.69, extracted from the temperature-dependent FWHM of the fluctuating magnetic domains near the critical temperature TN (Fig. 2(b)), lies between the theoretical 3D XY (ν ≈ 0.67) and 3D Heisenberg (ν ≈ 0.71) values." (Sec. V)

**Internal evidence.** The value appears only as an annotation in Fig. 2(b) ("ν=0.691"), with no uncertainty, fit window or reference temperature in the text or in Table I. The fitted points are a handful of Pk2 FWHM values above about 210 K, a component that vanishes at about 225 K (B-01) while the exponent is said to belong to TN (about 240 K). The exponents 0.67 and 0.71 differ by 0.04; without an uncertainty (and with so few points) the "intermediate" position carries no information (P-21, P-28).

**Literature.** None opened for the theoretical values; the 3D XY value of about 0.67 is standard, and I take it as such.

**Alternatives.** Any ν between 0.5 and 0.9 would be as consistent with the few points shown.

**Standard practice.** Quote an exponent with uncertainty and window (P-28).

**Strongest reading.** A power law with exponent 0.69 passes through the Pk2 FWHM points above 210 K; no uncertainty is given and the value cannot be used to choose a universality class.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Sec. V
- **Would settle it:** the fit with uncertainty and reference temperature given, from an FWHM series with a denser temperature grid near 210-225 K.

### B-09: Pk1 is the quasi-2D and Pk2 the 3D component

**Claim (verbatim).** "we plot the temperature evolution of the FWHM for the quasi-2D (Pk1) and 3D (Pk2) effective magnetic interaction components of the (1 2 0) reflection (Fig. 2(b)) as obtained from the scaling analysis." (Sec. IV.A.1)

**Internal evidence.** The identification rests on Pk1 surviving to higher temperature, being narrow with a width that does not change, while Pk2 vanishes at T3D (Figs. 1g, 2b; SM Fig. 4a). The peaks sit at different rocking angles (about 6.40 and 6.31 degrees, Fig. 1g). The paper itself says the offset "suggests a possible coexistence of distinct orientational textures" and that a similar narrow component was "attributed to extrinsic structural defects" in [25]. A 2D-correlated component is a rod along L at the same omega and broadens toward the transition; a displaced peak of constant, resolution-limited width behaves like a block with its own orientation. Pk1 and Pk2 come from peak fits that are not described (line shapes, constraints, fit quality: P-38, P-41), not from the "scaling analysis".

**Literature.** [25] reports a sharp central peak "believed to be an extrinsic feature due to the presence of defects" between TN and TN + 5.5 K, and a broader intrinsic component [C-001].

**Alternatives.** (i) Two mosaic blocks or twin domains, Pk1 in a block with a higher TN (P-29, P-31, P-55); (ii) a defect-induced central peak; (iii) one texture with two correlation lengths. Nothing in the paper separates these.

**Standard practice.** An L-independent profile, a position scan, a width tied to a correlation length (P-9, P-30, P-31, P-55).

**Strongest reading.** The (1 2 0) rocking curve has a narrow component that persists above T3D and a broader one that vanishes at T3D; identifying the first with quasi-2D correlations is a hypothesis the data do not test.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Figs. 1(g), 2(b), Sec. IV.A.1; C-001
- **Would settle it:** L scans through (1 2 0) at several temperatures, and a position scan across the crystal.