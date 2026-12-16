# Group A: Methods and magnetic order from resonant X-ray diffraction

### A-01: Sample and technique description

**Check.** Sec. II (p. 3) says the total-scattering sample was "finely ground Sr2IrO4 powder", and only Rietveld refinement of lattice parameters, a rotation angle and bond lengths is shown (Fig. 2c, d, Fig. 3); no pair-distribution-function analysis appears. RXD and XPCS were on a single crystal. So "single crystals" holds for RXD/XPCS only and "total scattering" is used for what is a Bragg-peak refinement of a powder.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. II p. 3; paper: Fig. 3
- **Would settle it:** state which data come from crystals and which from powder, and show or drop the total-scattering (PDF) analysis
- **Summary:** RXD and XPCS are on a crystal, but the structural data are Rietveld refinements of ground powder, not single-crystal total scattering.

### A-02: Intensity proportional to M squared

**Check.** For resonant magnetic Bragg scattering the integrated intensity scales with the square of the ordered moment, as used also in [18] (Ye et al.: "IB ∝ |Ms|^2", C-005) and [25] (C-001). Extinction and absorption corrections are not discussed, but they are minor for a weak resonant magnetic signal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard relation, used by the same literature.

### A-03: Sensitivity of (1 2 0) and (3 2 -4)

**Claim (verbatim).** "The (1 2 0) magnetic Bragg reflection is predominantly sensitive to in-plane antiferromagnetic (AFM) ordering ... the (3 2 4̄) magnetic reflection is sensitive to the three-dimensional antiferromagnetic ordering periodicity" (p. 3)

**Internal evidence.** The paper gives no structure-factor or stacking argument. What it shows is that the (3 2 -4) intensity reaches background near 226 K while a component of (1 2 0) persists to about 240 K (Fig. 2a), which is compatible with the stated assignment but is not an independent test of it.

**Literature.** Cited [18] and [31]. [18] (Ye et al., full text opened, C-005) lists (1,2,0) among the magnetic reflections measured and determines the magnetic structure, but I did not find in the parts read a statement that (1 2 0) is a purely in-plane probe; [31] was not opened. Other work in the paper's own list ([25], C-001) studies the 2D critical scattering at a different reflection.

**Alternatives.** A reflection that is "in-plane sensitive" can still contain 3D-order intensity (the 3D term of Eq. 3 is indeed fitted to (1 2 0)), so the sensitivity is not exclusive.

**Standard practice.** The assignment would normally be shown by the structure factor for the two stacking sequences or by the L dependence of the intensity (P-27).

**Strongest reading.** The two reflections show different temperature dependences, with (3 2 -4) vanishing near 226 K and (1 2 0) retaining a component to about 240 K. That the first is a measure of 3D order and the second also of 2D correlations is plausible and consistent with the literature the paper cites, but the paper does not demonstrate it and I could not confirm it from the sources opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Sec. IV A p. 3; paper: Fig. 2a; C-005
- **Would settle it:** the calculated magnetic structure factors of both reflections for the known magnetic structure, or L scans through (1 2 L)
- **Summary:** The temperature behaviour is compatible with the 2D/3D assignment but the assignment is asserted, not shown, and was not confirmed in sources opened.

### A-04: Quasi-2D critical fluctuations driven by XY anisotropy

**Claim (verbatim).** "Pronounced quasi2D critical fluctuations persist well into the paramagnetic (PM) regime (T > TN ), driven by strong XY anisotropy within the Jeff = 1/2 manifold (Fig. 1(e)) [24, 25]." (p. 1)

**Internal evidence.** Cited only.

**Literature.** [25] (Vale et al., full text, C-001) finds beta = 0.195(4) in the 2D XY h4 window and critical fluctuations above T_N "well described by the 2D Heisenberg model with XY anisotropy". [24] (Fujiyama et al., full text, C-002) finds 2D antiferromagnetic fluctuations with in-plane correlation length above 100 lattice spacings at 20 K above T_N, but "isotropic isospin correlation that is well described by the two-dimensional S = 1/2 quantum Heisenberg model", and notes only a small anisotropy; Vale et al. describe their own result as contrasting with that study. So [25] supports the statement and [24] supports persistence of 2D fluctuations but not XY anisotropy.

**Alternatives.** Not applicable (literature claim).

**Standard practice.** Citing both for one statement is acceptable if the difference is noted.

**Strongest reading.** Persistent quasi-2D critical fluctuations above T_N are established by both works; strong XY anisotropy is established by [25] and not by [24].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** cite [25] alone for the anisotropy and note that [24] reported isotropic behaviour
- **Summary:** Vale supports XY anisotropy; Fujiyama reports isotropic 2D Heisenberg behaviour and does not.

### A-05: Persistence of the (1 2 0) component and loss of (3 2 -4)

**Check.** Fig. 2a shows the (3 2 -4) inset reaching about zero near 226 K and the (1 2 0) integrated intensity retaining a tail of about 0.03 to 0.1 (units of the 110 K value near 1) between 225 and 243 K. Caveat on processing (P-9): the intensities are background-subtracted by removing the value at the highest temperature (p. 4), which makes the last point zero by construction, so the extent of the tail depends on that convention; the SM figure that would show the raw profile was not supplied. The observation itself is plain and agrees with earlier reports of critical scattering above the 3D ordering temperature (C-001, C-002).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2a shows the (3 2 -4) intensity vanishing near 226 K and a (1 2 0) tail to about 240 K; its extent depends on the subtraction convention.

### A-06: Eq. 3 decouples 2D-like and 3D-like correlations

**Claim (verbatim).** "Fitting the (1 2 0) integrated intensity profile (Fig. 2(a)) via Eq. 3 accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system [25], yielding TN ≈ 240 K and T3D ≈ 225 K." (p. 4)

**Internal evidence.** Eq. 3 has seven free parameters (C, A, B, T_N, T3D, beta1, beta2) and Fig. 2a has about 17 points between 110 and 243 K. The total fit curve passes through the points, but a sum of two power laws with free onset temperatures can follow a smooth, monotonic curve with many parameter sets. The "2D" term is constrained only by the points above about 225 K (about five). No fit statistics, parameter correlations or alternative fits (for instance with T_N and T3D fixed by independent data, or a single term) are shown. The paper also fits two rocking-curve peaks (Fig. 1g, 2b) and could plot the integrated intensity of each peak versus temperature, which would test the decomposition directly; it plots only their FWHM. T_N is 244 K in Table I, 243.26 K and 240.38 K in Table II and "approx. 240 K" in text (Q-1).

**Literature.** [25] (C-001) separates a sharp extrinsic "central" component from an intrinsic broad component in scattering above T_N, a different decomposition (in scans of the critical scattering above T_N). [25] does not use Eq. 3, and describes the sharp component as likely extrinsic and defect-mediated.

**Alternatives.** (i) Two crystal regions (grains, twin domains) with slightly different T_N or orientation, each with its own order parameter; (ii) a single order parameter with a crossover from a power law with small exponent near T_N to a different effective exponent at low T; (iii) a defect or surface contribution (the sharp component in [25] is regarded as extrinsic). Nothing in the paper excludes these.

**Standard practice.** Fit statistics and robustness to fit range; use of an independent determination of the transition temperatures (P-11, P-28).

**Strongest reading.** The (1 2 0) intensity can be fitted by two power-law terms with transition temperatures near 244 K and 225 K; that this is a separation into physically distinct 2D and 3D correlations is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 3, Fig. 2a, Table I; C-001
- **Would settle it:** the integrated intensity of each of the two rocking-curve peaks plotted versus temperature, and fits of Eq. 3 with stated parameter correlations and varied ranges
- **Summary:** A two-term fit with seven parameters describes the data; the physical 2D/3D separation is not independently shown.

### A-07: Table I values and uncertainties

**Claim (verbatim).** "0.25 ± 0.06 244 ± 0.8 K ... 0.36 ± 0.08 225 ± 0.03 K 210 K ... 0.334 ± 0.007 227 ± 0.03 K" (Table I, p. 4)

**Internal evidence.** The central values are consistent with the curves drawn in Fig. 2a. The stated uncertainties are not credible as they stand. (1) T3D is 225 ± 0.03 K from (1 2 0) and 227 ± 0.03 K from (3 2 -4): the two differ by 2 K, about 47 times the combined uncertainty (0.042 K). (2) T3D of 0.03 K is far below the temperature spacing of the data (several kelvin near 225 K in Fig. 2a). (3) The inset of Fig. 2a has about 10 points with visible scatter (for example near 150 K the point lies about 0.1 below the curve on a scale of 1.4), yet beta = 0.334 ± 0.007 is quoted, a 2 percent uncertainty from a three-parameter fit. (4) T_N = 244 ± 0.8 K disagrees with "approx. 240 K" in the text and with 243.26 and 240.38 K in Table II. How the uncertainties were obtained is not stated (P-3).

**Literature.** Not applicable.

**Alternatives.** The quoted errors may be formal least-squares errors that ignore parameter correlations and model uncertainty.

**Standard practice.** Report fit uncertainties together with the sensitivity to fit range and parameter correlations; quote T and exponent uncertainties that reflect the data spacing (P-23).

**Strongest reading.** The fitted values (beta1 about 0.25, beta2 about 0.33 to 0.36, T3D about 225 to 227 K, T_N about 240 to 244 K) describe the curves in Fig. 2a; the stated uncertainties, especially on T3D and on beta of (3 2 -4), understate the real ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; paper: Fig. 2a and inset; paper: Sec. IV A 1
- **Would settle it:** state how the errors were computed; report them from a fit with correlated parameters and varied ranges
- **Summary:** Central values match the plotted curves; the uncertainties on T3D and beta are implausibly small (two T3D values 47 sigma apart).

### A-08: beta2 of (1 2 0) and "3D criticality"

**Claim (verbatim).** "The critical exponent β2 extracted from this analysis falls within the standard limits of 3D XY (β ≈ 0.345), and 3D Heisenberg (β ≈ 0.365) behaviors, essentially confirming 3D criticality [30, 32]." (p. 4)

**Internal evidence.** beta2 = 0.36 ± 0.08 (Table I) lies between the two values quoted, so "falls within" is true. The uncertainty is large, so 3D Ising (0.327, 0.4 sigma away), 2D XY h4 values near 0.23 (1.6 sigma), and mean-field 0.5 (1.75 sigma) are also compatible. It is the exponent of one term of a seven-parameter fit (A-06).

**Literature.** Reference values for 3D XY and 3D Heisenberg are standard; of the two cited sources, [30] is a textbook and [32] a study of a different compound (Sr3Ir2O7); neither was opened.

**Alternatives.** The 3D term could equally describe a differently ordered or defective region (see A-06).

**Standard practice.** An exponent can be said to confirm a class only if its uncertainty excludes the alternatives (P-25).

**Strongest reading.** beta2 = 0.36 ± 0.08 is compatible with 3D exponents; it does not exclude other classes, so it does not "essentially confirm" 3D criticality.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** a fit with a stated uncertainty tight enough to separate the candidate classes, or an independent determination of the order-parameter exponent
- **Summary:** The value lies between the 3D XY and Heisenberg values, but its uncertainty (0.08) cannot confirm 3D criticality.

### A-09: (3 2 -4) exponent and 3D XY

**Claim (verbatim).** "The temperature-dependent (3 2 4̄) integrated intensity (Fig. 2(a)-inset) yields a critical exponent consistent with the 3D XY universality class." (p. 4)

**Internal evidence.** beta = 0.334 ± 0.007 differs from 3D XY (0.345) by 0.011, 1.6 sigma, so "consistent" holds numerically on the stated error. The error is not credible given the scatter of the 10 inset points (A-07). The value is closer to 3D Ising (0.327) than to 3D XY, and 4.4 sigma from 3D Heisenberg (0.365) on the stated error: the exponent distinguishes Heisenberg from XY only if the quoted error is right. The fit extends over 100 to 227 K, a reduced temperature range up to about 0.56.

**Literature.** Two other studies of the same compound report beta for the magnetic Bragg intensity of 0.195(4) ([25], C-001) and 0.18(1) ([18], C-005, T_N = 224(2) K), values in the 2D XY h4 range, not 0.33. [25] and [18] were measured on different crystals and at different reflections, so this is a tension, not a contradiction, but the paper does not discuss it.

**Alternatives.** The (3 2 -4) exponent may reflect the wide fit window or a sample-dependent character.

**Standard practice.** Compare with exponents measured on the same compound (P-25, P-28).

**Strongest reading.** The (3 2 -4) intensity follows a power law with exponent near 0.33, numerically compatible with 3D XY and with 3D Ising; the uncertainty is unreliable and the result is not reconciled with beta of 0.18 to 0.195 reported for the order parameter of Sr2IrO4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 2a inset; C-001; C-005
- **Would settle it:** a fit with credible uncertainties and varied ranges, and a direct comparison with the exponent from the same crystal at the strongest magnetic peak
- **Summary:** 0.334 is numerically near 3D XY, but its error is implausibly small and it differs from the 0.18 to 0.195 reported by two other studies.

### A-10: beta1 close to 2D XY

**Claim (verbatim).** "Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) that persists above T3D is well described by an exponent of β1 ≈ 0.25. This value is close to the 2D XY (β ≈ 0.26) universality class [24, 30, 33]." (p. 4)

**Internal evidence.** beta1 = 0.25 ± 0.06 with about five points above 225 K constraining the term (Fig. 2a). The quoted 2D XY value 0.26 differs from the value given in the paper's own reference [25] (C-001): "β from 0.231 for 2D XY towards β = 1/8 for 2D Ising" (the h4 window). With 0.25 ± 0.06 the candidates 0.231 (0.3 sigma), 0.125 (2.1 sigma), 0.345 (1.6 sigma) and 0.365 (1.9 sigma) cannot be told apart. The comparison therefore shows compatibility with 2D XY, not selection of it. Also, beta1 is correlated with T_N in the fit (T_N sits at the end of the data).

**Literature.** [25] describes a sharp central component above T_N as likely extrinsic, defect-mediated (C-001); the paper itself notes this (p. 5). [24] (C-002) reports isotropic Heisenberg behaviour and says nothing about a 2D XY exponent. 2D XY with beta 0.231 is stated in C-001; Kosterlitz [33] was not opened.

**Alternatives.** (i) A defect-related or second-crystal-region component with its own T_N; (ii) a critical tail of the 3D term; (iii) a different class compatible within the error. Nothing in the paper tests them.

**Standard practice.** Fit windows varied; exponent uncertainty small enough to discriminate (P-24, P-25, P-27).

**Strongest reading.** The residual (1 2 0) intensity above about 225 K follows a power law with exponent 0.25 ± 0.06, compatible with 2D XY (0.231) and with several other classes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 2a; C-001
- **Would settle it:** the order-parameter exponent measured on the narrow component alone, with fit-range variation and a stated uncertainty below about 0.03, and a test that the component is intrinsic (several crystals, positions on the sample)
- **Summary:** An exponent of 0.25 ± 0.06 is compatible with 2D XY (0.231, not 0.26) but cannot select it.

### A-11: Crossover temperature near 210 K

**Claim (verbatim).** "Our analysis identifies a crossover temperature (T2D−3D ≈ 210 K), below which enhanced interlayer magnetic coupling favors predominantly 3D correlations [14, 24]." (p. 4)

**Internal evidence.** No fit yields 210 K: it is a dashed line drawn in Figs. 2a, b. Fig. 2b shows Pk2 FWHM about 0.35 deg at 200 K, then no point until 210 K where it is about 0.68 deg, so the "crossover" lies in a gap of the data in which the width roughly doubles. The 3D term of Eq. 3 goes to zero at T3D = 225 K, not at 210 K. The Fig. 3 caption labels 210 K as "T3D", while the text uses 225 K for T3D (Q-1).

**Literature.** [24] (C-002) reports a rapidly narrowing out-of-plane profile in the ordered phase toward 3D correlations and a single magnetic transition at 228.5 K (this sample), not a crossover at 210 K.

**Alternatives.** A change in the Pk2 width between 200 and 210 K may reflect the fit of a weak overlapping peak near T3D.

**Standard practice.** A crossover temperature is normally derived from a fit or a marked change in slope with more than one point on each side (P-11).

**Strongest reading.** The width of Pk2 changes between 200 and 210 K; that this marks a 2D-to-3D crossover at 210 K is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b (gap between 200 and 210 K); paper: Eq. 3 and Table I (T3D = 225 K); paper: Fig. 3 caption
- **Would settle it:** FWHM measured at 2 K steps between 195 and 230 K
- **Summary:** 210 K is a drawn line in a data gap; no analysis locates a crossover there.

### A-12: Temperature-independent narrow Pk1

**Check.** Fig. 2b shows Pk1 FWHM of about 0.07 to 0.09 deg (+/- 0.01 deg) from 110 to 237 K. As the width is close to the resolution scale the temperature independence may in part reflect instrumental resolution (the paper corrects the correlation lengths for resolution but not the plotted FWHM). The observation as stated holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2b shows a flat Pk1 width, possibly near the resolution limit.

### A-13: Power-law width as scale-invariant critical disorder

**Claim (verbatim).** "Above ∼ 210 K, the FWHM increases sharply toward TN via a power-law scaling that signifies scale-invariant critical disorder due to the collapse of the 3D interlayer staggered AFM stacking order" (p. 4)

**Internal evidence.** The data are Pk2 FWHM at about five temperatures between 210 and 237 K (Fig. 2b) with the power law drawn through them. The paper says elsewhere that the 3D component (Pk2) vanishes above 225 K and that (3 2 -4) is gone above 226 K; the widths between 225 and 237 K then belong to a peak whose intensity has vanished from the 3D reading. Fits of a weak peak overlapping a stronger narrow one give widths that grow as the intensity falls, which does not require critical broadening.

**Literature.** The cited sources [19, 24, 30, 34-36] are general references on criticality and on a different problem (Bramwell et al. on universal fluctuations, Garst et al. on quantum critical metals), and none was opened; none is a measurement of this quantity.

**Alternatives.** Fit instability for a weak, overlapping peak; sample inhomogeneity; resolution effects.

**Standard practice.** A critical exponent from five points and a free T_c is not normally interpreted (P-11, P-24).

**Strongest reading.** The Pk2 rocking-curve width rises steeply between 210 and 237 K; its identification as scale-invariant critical disorder is not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: Sec. IV A 1 p. 3 to 4
- **Would settle it:** peak-by-peak fits with uncertainties, with Pk2 intensity shown alongside its width, at finer temperature steps
- **Summary:** About five widths drawn through a power law; the 3D peak is said to vanish in the same range.

### A-14: nu approximately 0.69

**Claim (verbatim).** "The power-law critical exponent ν ≈ 0.69, extracted from the temperature-dependent FWHM of the fluctuating magnetic domains near the critical temperature TN (Fig. 2(b)), lies between the theoretical 3D XY (ν ≈ 0.67) and 3D Heisenberg (ν ≈ 0.71) values." (p. 9)

**Internal evidence.** Fig. 2b labels nu = 0.691 for the fit through about five points (210 to 237 K); no uncertainty, T_c or number of free parameters is given. The two reference values differ by 0.04, which five points and a free critical temperature cannot resolve. The quantity is a rocking-curve width, which measures angular spread of domains, not a correlation length in the ordinary sense (the paper uses xi = 2 pi/FWHM from a different, in-plane analysis in the insets). The arithmetic statement, "lies between", is true.

**Literature.** Reference exponents are standard.

**Alternatives.** See A-13.

**Standard practice.** Exponent with an uncertainty and fit window (P-3, P-25).

**Strongest reading.** The fit returns 0.691 for the Pk2 width above 210 K; it carries no uncertainty and cannot separate 3D XY from 3D Heisenberg.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** the exponent with its uncertainty from a fit with free T_c and a stated number of points, on finer temperature steps
- **Summary:** The fitted 0.69 is shown but has no uncertainty and rests on about five points.

### A-15: Two rocking-curve components from distinct correlations

**Claim (verbatim).** "Rocking curve of the (1 2 0) AFM reflection revealing two components driven by distinct magnetic correlations." (Fig. 1g caption, p. 2)

**Internal evidence.** Fig. 1g shows two overlapping peaks at 110 K, about 0.09 deg apart; Fig. 2b shows that their widths behave differently with temperature (Pk1 flat, Pk2 rising). That is evidence for two components with different properties. That they are "driven by distinct magnetic correlations" is not shown: the text offers "a possible coexistence of distinct orientational textures" (p. 4).

**Literature.** In [25] (C-001) a sharp component coexisting with a broader one is described as "believed to be an extrinsic feature due to the presence of defects"; the paper itself recalls this (p. 5).

**Alternatives.** Two crystal domains or mosaic blocks with different orientation and different T_N (flux-grown crystals); twin domains; defect-related scattering. The paper does not exclude them: one crystal, no polarization analysis, no other reflections or sample positions.

**Standard practice.** Test on several crystals or positions, other reflections, polarization analysis (P-27, P-8).

**Strongest reading.** The (1 2 0) rocking curve has two angularly offset components with different temperature dependences of width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g, Fig. 2b; C-001
- **Would settle it:** the same decomposition on other reflections and at several beam positions or crystals, with polarization analysis of each component
- **Summary:** Two offset components with different width behaviour are seen; their assignment to distinct correlations is not tested.

### A-16: Speculation on strain, distortions or defects

**Check.** The statement is an explicit speculation ("We speculate... may be associated with") and no measurement addresses local strain, local distortions or interstitial defects at the beam position. It would become testable with local-structure data on the same crystal (diffuse scattering or PDF of the crystal) and a comparison of crystals with different defect content.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** A-15
- **Basis:** paper: Sec. IV A 1 p. 4 to 5
- **Would settle it:** local-structure and defect characterisation of the crystal, and crystals with different defect content
- **Summary:** Hedged hypothesis with no supporting measurement.

## Group A summary

- Verdicts: 3 Supported, 11 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06, A-07, A-10, A-11
- Registry changes made in this phase: none
