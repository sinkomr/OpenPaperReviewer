# Phase 3: Scrutiny, group D: XPCS dynamics

### D-01: Decays are resolved for (3 2 -4) at four temperatures, but (1 2 0) has

**Claim (verbatim).** "XPCS measurements reveal heterogeneous and compressed nature of the underlying magnetic domain-wall dynamics." (Sec. I, p. 2; Abstract (multiscale, temperature- and wave-vector-dependent dynamics))

**Internal evidence.** Multiscale: at 100 K for (1 2 0) two decays (tau about 12-15 s and 900-2900 s) are fitted (Fig. 4i); for (3 2 -4) one decay at 200-220 K (tau = 217-658 s). Temperature dependence is therefore shown for (3 2 -4) at four temperatures and for (1 2 0) at one temperature; no (1 2 0) result is shown between 100 and 200 K, and the 200/205 K data are described as unreliable (SM Fig. 6, text). The raw g2 for (1 2 0) at 100 K (SM Fig. 7) shows total decay of about 0.002-0.012 with scatter of about 0.001, and no visible two-step structure, so the split into two channels comes from a six-parameter fit. Contrast is 0.2-1.2 percent at 200-220 K (beta = 0.0089, 0.0118, 0.0026, 0.0054, SM Fig. 9) with baselines up to 1.085. Wave-vector dependence rests on three adjacent pixel regions across one Bragg peak (Fig. 4c-d). All data are from one crystal, one cooling run per temperature, with no repeat.

**Literature.** [47] (Chen 2013) reports jamming of domain walls in a spiral antiferromagnet with a compressed exponent of 1.5 and arrest of fluctuations within 10 K of TN [C-008]; [48] (Shpyrko 2007) reports thermally activated domain-wall fluctuations in Cr by XPCS [C-015]. The use of XPCS for AFM domain dynamics is established; the Sr2IrO4 results are not compared with them quantitatively.

**Alternatives.** Instrumental or environmental decay of speckle correlation: slow drift of sample angle or position (the (3 2 -4) rocking peak moves by about 0.15-0.2 degrees between 100 and 215 K in SM Fig. 4b, more than the roughly 0.02 degrees expected from a 0.1 percent change in d-spacing); temperature drift near the transition (an intensity slope of (3 2 -4) with exponent 2 beta = 0.67 means a 0.1 K drift at 220 K changes intensity by about 1 percent, as large as the contrast); beam-induced heating at resonance; normalization artefacts from the background-subtraction scheme (SM Sec. I). The paper has no static reference reflection measured simultaneously, no off-resonance control and no temperature-stability figure.

**Standard practice.** XPCS of a weak magnetic reflection normally shows speckle contrast, a static reference such as a structural Bragg peak, repeated runs, and decays that exceed the instrumental stability (P-6, P-29, P-30).

**Strongest reading.** Decays in the correlation of the (3 2 -4) speckle at 200-220 K are clearly resolved in the plots (SM Fig. 11); a low-contrast, two-component decay at 100 K for (1 2 0) is reported with a fit that has not been tested against baseline or drift. Genuine sample dynamics is plausible but not distinguished from instability.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e-j; SM Fig. 7, Fig. 9, Fig. 11; C-008; C-015
- **Would settle it:** Repeat the measurements with a simultaneously recorded static structural reflection, a temperature stability log, off-resonance data, and longer acquisitions with the baseline free.

### D-02: A shift of weight from slow to fast across Q1-Q3 is visible by eye but

**Check.** The three ISF plots show a change from a mostly slow to a mixed to a fast-weighted decay, but the amplitude a of the fast term and its uncertainty are not tabulated for Q1-Q3, and the curves are noisy (scatter of order 0.1 in |F|^2 at Q3). Fig. 4i-j give times and exponents with error bars but not amplitudes. A change in fit weights across adjacent pixel regions is visible; its size and significance cannot be judged. The ROIs differ in intensity percentile and position on a peak profile where a small angular drift would change intensity differently on the flank than at the centre.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e-g; Fig. 4i
- **Would settle it:** A table of fitted amplitudes with uncertainties for each ROI.

### D-03: Channel assignment rests on pixel regions of one peak at 100 K, far be

**Claim (verbatim).** "A slow relaxation channel (∼ 103 s) predominantly associated with 3D magnetic correlations, whereas a faster channel (∼ 101 s) is likely associated with correlations exhibiting 2D XY -like critical behavior." (Sec. I, p. 2; Abstract (heterogeneous dynamics))

**Internal evidence.** The assignment rests on the position of three pixel regions on one (1 2 0) peak (Fig. 4c-d), which is a sum of two rocking components that the authors say 'overlap' (Pk1 and Pk2) and whose static decomposition at 100 K is the pseudo-Voigt fit in Fig. 4c. The fast channel is shown at one temperature, 100 K, about 140 K below TN, where no critical behaviour is expected, and no temperature dependence of its time or amplitude is given at any other temperature, so nothing in the data shows it is 'critical'. The authors themselves write that assigning the channels to the intrinsic correlation dimensionalities 'remains highly suggestive rather than definitive' (Sec. IV.C.1). The abstract and introduction nonetheless present it as a result.

**Literature.** [50] (Dean 2016) found 2D in-plane magnetic correlations recovering in a few picoseconds and 3D order over a few hundred picoseconds after photo-excitation [C-006]. The ratio of the two scales (about 100) happens to match that of 10 s and 1000 s, but the absolute times differ by about 12 to 13 orders of magnitude and refer to a non-equilibrium recovery, so the study gives no support for the assignment.

**Alternatives.** (i) Flank versus centre of the Bragg peak: a small angular or positional drift causes larger intensity changes on the flank (Q3) than at the centre (Q1) and gives a faster apparent decay there. (ii) Pk1 and Pk2 as separate crystal blocks with different mosaic or strain, each with different dynamics, not related to 2D or 3D character. (iii) Fit degeneracy of a six-parameter double stretched exponential (D-01). The paper excludes none of these by measurement.

**Standard practice.** An assignment of dynamical channels to 2D or 3D correlations needs the temperature dependence of each across the transition with a stated law, a check with an independent reflection (the paper has (3 2 -4), which is 3D only, but fits it at different temperatures), and a control for instability (P-30, P-31).

**Strongest reading.** The data show that the weight of a faster and a slower component in a low-contrast (1 2 0) correlation changes across the peak at 100 K. Whether these are 2D and 3D correlations, and whether the faster one is critical, is not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.C.1 (authors' caveat); Fig. 4i; C-006
- **Would settle it:** XPCS of (1 2 0) across TN with resolved Pk1 and Pk2 (rocking positions) at many temperatures, showing the two times against reduced temperature, with a static reflection as drift reference.

### D-04: Compressed decay is well resolved for (3 2 -4) at 200-220 K; for (1 2 

**Claim (verbatim).** "A common feature of all measured |F (q, τ )|2 curves is their compressed-exponential relaxation, quantitatively characterized by a relaxation exponent γ > 1." (Sec. IV.C.2, p. 8; Fig. 4j)

**Internal evidence.** For (3 2 -4) at 200-220 K the ISF curves are complete decays and the fitted exponents 1.7-2.1 are well constrained (SM Fig. 11, errors about 0.02). For (1 2 0) at 100 K the exponents are 1.2-2.4 with large errors (Fig. 4j, upper error near 3.1), the fast channel exponents of about 1.3 are within or near error of 1, the curves are incomplete and the baseline was set to 1 (A-03). Fig. 4h-j and SM Fig. 11 report different fit forms: the main text says all curves are fitted by a double stretched exponential, SM Fig. 11 shows a single stretched exponential with baseline fixed to 0 (Q-15).

**Literature.** Compressed exponents 1.3-2 are reported in many XPCS studies [C-008], [C-007], [C-014], [C-009]; [49] (Kukreja) is cited for the interpretation but its abstract does not mention compressed exponents [C-010].

**Alternatives.** A Gaussian-like (gamma near 2) decay of a speckle correlation is what uniform drift or ballistic motion of the sample or beam produces; the data (gamma = 1.7-2.1 for (3 2 -4)) are in that range. Not excluded by a control (D-01). Fit-form dependence (A-03).

**Standard practice.** Report the exponent with a free baseline and a test against the instrument's stability (P-29, P-30).

**Strongest reading.** For (3 2 -4) at 200-220 K a compressed shape (gamma about 1.7-2.1) is a robust description of the measured decays. For (1 2 0) at 100 K the exponents are poorly constrained and some are not clearly above 1.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4j; SM Fig. 11; C-010
- **Would settle it:** Free-baseline fits to all curves with covariance, and the same analysis on a static structural reflection.

### D-05: (3 2 -4) g2 is flat below 190 K and decays from 200 K, as stated

**Check.** SM Fig. 9a-c shows (3 2 -4) g2 curves that stay flat to within about 0.001-0.003 across the window at 170-190 K, and decays appear at 200 K, as stated. This is a clear observation of no measurable decay below 190 K and a decay above 200 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SM Fig. 9; Fig. 4h

### D-06: Four fitted times rise from 217 to 658 s between 200 and 220 K

**Check.** The four fitted values increase monotonically with temperature (217 to 658 s), as stated, with small fit errors. This is the whole data set behind the later interpretation (D-07).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4i; SM Fig. 11

### D-07: Four points, no divergence law, tiny contrast and vanishing signal do 

**Claim (verbatim).** "indicating a progressive slowing of magnetic fluctuations consistent with critical slowing down near the three-dimensional magnetic ordering transition." (Sec. IV.C.2, p. 8; Abstract)

**Internal evidence.** Four temperatures, no fit of tau against reduced temperature, no exponent z nu, and no divergence temperature. Below 200 K the correlation is static (no decay within 1800 s) and at 200 K the time is 217 s, so tau is not monotonic over the whole range: it is effectively infinite below 190 K, falls to 217 s at 200 K, then grows to 658 s at 220 K, which is not the pattern of a time diverging at T3D from below, and is shown at four points only. The Bragg intensity vanishes toward 227 K (SM Fig. 4b), the contrast is 0.3-1.2 percent (SM Fig. 9), and the authors state that for (1 2 0) 'above 200 K' reduced intensity lowers the reliability of the fit. The (1 2 0) 'critical' 2D channel has no temperature dependence at all (D-03).

**Literature.** Chen 2013 [C-008] fit relaxation times to a stated law (Vogel-Fulcher) across a transition; [C-015] reports thermally activated domain-wall motion. No such law and no critical law is fitted here.

**Alternatives.** (i) A slow temperature drift near T3D: with I proportional to (T3D - T)^(2 beta), beta = 0.334, a drift of 0.1 K at 220 K (T3D - T about 7 K) changes the (3 2 -4) intensity by about 1 percent, equal to the speckle contrast; this would generate slow decays that lengthen as the intensity falls. (ii) Beam heating or drift as the signal decreases. (iii) Ordinary Arrhenius or glassy slowing. None is excluded.

**Standard practice.** A claim of critical slowing down requires tau(T) over a decade of reduced temperature, fitted to a power law with an exponent, from both sides of the transition, with a control for temperature stability (P-12, P-31).

**Strongest reading.** The (3 2 -4) correlation time grows from 217 to 658 s between 200 and 220 K, while the 3D intensity is falling. That the growth is critical in nature is not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4i; Sec. IV.C.2; SM Fig. 9-11
- **Would settle it:** tau(T) at 10 or more temperatures between 200 and 227 K, with the temperature stability recorded, fitted to a power law in (T3D - T) with free T3D, and a repeat on a second crystal.

### D-08: A compressed shape occurs in many unrelated systems; no lattice dynami

**Claim (verbatim).** "The compressed nature of the intermediate scattering function (ISF) provides further evidence of this coupled, collective pseudospin dynamics." (Sec. I, p. 2; Sec. IV.C.1 (jamming); Conclusions)

**Internal evidence.** The step from gamma > 1 to 'correlated collective dynamics' and to 'coupled' spin-lattice dynamics is by citation. The XPCS probes only the magnetic Bragg intensity; no lattice quantity is measured dynamically. The Discussion offers an argument that g = 0 forces gamma = 1 and g > 0 gives gamma > 1 (E-03) that is not derived. The mean gamma of 1.8 and values up to 2.4 differ from the 1.5 the paper presents as characteristic (E-04).

**Literature.** Chen 2013 [C-008] found gamma = 1.5 for domain walls in a spiral antiferromagnet and explained it by stress release in a stressed network, without invoking a coupled lattice; Cipelletti 2000 [C-007] found 1.5 in colloidal gels from restructuring; Frey 2025 [C-009] discusses stress-driven ballistic-like motion in a glass. A compressed shape is therefore a common feature of many unrelated systems. Compressed shapes are reported in these sources for systems with no spin-lattice coupling, so the shape does not identify coupling.

**Alternatives.** Uniform drift or ballistic motion of sample or beam gives a Gaussian-like (gamma = 2) decay; spin-only stress release; intensity normalization artefacts (SM Sec. I). No control separates these from coupled spin-lattice dynamics.

**Standard practice.** Evidence for coupling needs a measurement sensitive to both subsystems (for example XPCS on a structural reflection, or a magnetic and a structural reflection at the same wave vector) and a decay shape that differs from that of the uncoupled model (P-8, P-13).

**Strongest reading.** The measured decays have a compressed shape that is similar to those in other jammed or stressed systems. They do not show that lattice degrees of freedom participate.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4j; Sec. IV.C; C-007; C-008; C-009
- **Would settle it:** XPCS on a structural (charge-scattering) reflection at the same temperatures, giving lattice correlation functions, and a stability reference.

### D-09: [47] supports the jamming interpretation of gamma = 1

**Check.** [47] (Chen) interprets a compressed exponent of 1.5 in a spiral antiferromagnet as jamming of domain walls explained by stress release in a stressed network [C-008]; this supports the statement. [48] (Shpyrko) reports thermally activated domain-wall fluctuations in Cr [C-015]; its abstract does not mention compressed exponents. Supported by [47]; [48] is not shown to support it.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-008; C-015
- **Would settle it:** A source reporting compressed exponents in [48].

### D-10: The values compared are from temperatures 100 K apart; 'comparable' do

**Check.** The (1 2 0) slow values are at 100 K and the (3 2 -4) values at 200-220 K; they differ in temperature by 100 K and in time by a factor of about 2-10. The exponents overlap in range. 'Comparable in magnitude' is a loose statement, and the inference of a shared mechanism from it is not supported because the (3 2 -4) time changes by a factor of 3 over 20 K.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4i-j
- **Would settle it:** A comparison at the same temperature, for example the (1 2 0) slow channel measured at 200-220 K.

### D-11: [50] reports faster 2D than 3D recovery, but at ps scales after photo-

**Check.** Dean et al. report that 2D in-plane Neel correlations recover in a few ps and 3D order in a few hundred ps after photo-doping [C-006]. The qualitative ordering (2D faster than 3D) is as cited. The measurement is a non-equilibrium recovery at ps scales; the XPCS channels are equilibrium fluctuations at tens to thousands of seconds at 100 K. A shared ratio of about 100 does not link the processes; the consistency is qualitative only.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006
- **Would settle it:** A measurement of equilibrium dynamics at times comparable to the XPCS windows.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04 (used by D-03, D-07, D-08)
- Registry changes made in this phase: none
