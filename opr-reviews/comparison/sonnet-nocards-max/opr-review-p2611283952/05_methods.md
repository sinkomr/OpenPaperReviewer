# Phase 5: Methods deep-dive

Eight topics were chosen. They cover the two techniques that carry the headline claims (resonant X-ray diffraction and XPCS), the critical-scaling analysis that interprets the first, the powder diffraction that supplies the lattice quantities, the magnetoelastic argument that links the two, the XPCS processing and fitting, the theory section, and cross-cutting consistency and availability. Processing steps that interact are treated together. Recomputed numbers are labelled "my recomputation under stated assumptions". Citation ids refer to `citations.json`. The Rietveld benchmark (C-050) was not opened, so statements that lean on it, or on my own judgement, are marked unverified.

## Topic 1: Resonant X-ray diffraction, background subtraction and the two-component (1 2 0) profile

**What the paper does.** Resonant X-ray diffraction near the Ir L3 edge on one flux-grown single crystal at CHX (11-ID), with an unfocused beam of about 200 micrometres between 100 and 300 K (Sec. II). Rocking curves of (1 2 0) and (3 2 -4) are integrated (Fig. 2(a); raw curves in SM Fig. 4). The intensity at "the highest measured temperature" is used as the reference background (Sec. IV.A.1), and the (1 2 0) intensity is fitted with the seven-parameter Eq. 3, two power laws with exponents beta1 and beta2 and transition temperatures TN and T3D. The (1 2 0) profile is split into a narrow component Pk1 and a broad component Pk2 whose widths are plotted in Fig. 2(b). No sample characterisation (magnetometry, stoichiometry, mosaic, crystal size) is reported.

**What standard practice requires.** The assignment of a component to two-dimensional or three-dimensional correlations is tested by scans along L at fixed in-plane wave vector (rod-like against point-like scattering; general practice, no source). The closest prior study found a sharp component just above TN and attributed it to extrinsic defects [C-001], so an intrinsic origin has to be shown. The background should be taken at a temperature where the signal is absent and stated, and fitted quantities should survive changes of the reference and the fit window.

**Assessment.** Gap, with sound parts. Sound: two reflections with different L are followed through many temperatures, raw rocking curves are shown for 100-243 K (SM Fig. 4), the (3 2 -4) intensity falls to near zero at 226 K in line with the published three-dimensional ordering of undoped crystals (224-228.5 K, C-001, C-002, C-003), and the narrow component has a constant width of 0.05-0.08 degrees (about 200 nm by my conversion at Q = 2.56 per Angstrom, under stated assumptions), unlike critical diffuse scattering, which broadens. Gaps: no L scan separates rod-like from point-like scattering, so the in-plane character of Pk1 is inferred from its persistence above 226 K; Pk1 is not shown to be intrinsic against the defect reading of [C-001]; Eq. 3 has seven free parameters (one of them a free constant) for about 19 points, yet the reference temperature is not given (the Methods give the measured range 100-300 K, Fig. 2(a) plots 110-243 K, the fit uses 100-250 K) and the sentence describing the subtraction reverses its direction; and after subtraction the points above T3D lie at only 0.03-0.11 of the low-temperature value, so the narrow-component result rests on a small tail where a background error of a few percent matters.

**Claims affected.** A-04, B-03, B-04, C-02, C-03, C-04, C-07, C-09, C-11.

**What would close it.** L scans through (1 2 L) above and below 226 K; repeats on more than one crystal and after thermal cycling to test the defect reading; fits with the reference temperature and window varied and the free constant reported; the integrated areas of Pk1 and Pk2 fitted separately; deposition of the raw integrated intensities.

## Topic 2: Critical-scaling analysis and the comparison with universality classes

**What the paper does.** Exponents are taken from Eq. 3 and from the lattice quantities (Tables I and II): beta1 = 0.25 +/- 0.06 and beta2 = 0.36 +/- 0.08 for (1 2 0), 0.334 +/- 0.007 for (3 2 -4), 0.186 +/- 0.022 for the octahedral rotation and 0.258 +/- 0.11 for the c-axis strain, with statements that the (3 2 -4) exponent is "consistent with the 3D XY universality class" and that beta1 is close to the 2D XY value (about 0.26). The exponent nu of about 0.69 comes from the width of the broad component (Fig. 2(b)).

**What standard practice requires.** Exponents are extracted from a window shown to be asymptotic, with the transition temperature free and corrections to scaling or window sensitivity tested [C-015]; they are compared with the benchmark values of the competing classes (3D XY 0.3486 [C-012], 3D Heisenberg 0.3689 [C-013], 3D Ising 0.3265 [C-015]; 2D XY about 0.23 and, with fourfold anisotropy, a window of 0.125-0.23 [C-014]) and with published values for the same compound (0.195(4) [C-001], 0.18(1) [C-003], 0.18(2) [C-004]).

**Assessment.** Gap, with sound parts. Sound: exponents are reported with uncertainties, the transition temperature is a free parameter, and the class values quoted (0.345, 0.365) agree with the benchmarks. Gaps: the discriminating power is small for the weak component. beta1 = 0.25 +/- 0.06 lies 0.3 standard errors from 2D XY (0.231), 1.3 from 3D Ising, 1.6 from 3D XY, 2.0 from 3D Heisenberg and 2.1 from 2D Ising; only mean field (4.2) is excluded (my recomputation under stated assumptions). No window or correction-to-scaling test is shown; the (3 2 -4) fit spans about 11 points out to T/T3D = 0.44, far outside a critical region, and its value of 0.334(7) is 17, 12.6 and about 7 combined standard errors above the published 0.195(4), 0.18(1) and 0.18(2), which the paper does not mention (2.1 from 3D XY, 5.0 from 3D Heisenberg). The two quoted T3D (225 and 227 K, each +/- 0.03 K) are 47 of their own uncertainties apart, and TN appears as 244 +/- 0.8 K (Table I), 243.26 +/- 2.26 K and 240.38 +/- 1.87 K (Table II). The exponent nu has no function, range or uncertainty, and the widths grow toward TN whereas an inverse width (a correlation length) should grow as the transition is approached; the static correlation lengths in the Fig. 2(b) inset fall on warming.

**Claims affected.** C-04, C-05, C-06, C-07, C-08, C-09, C-10, C-12, C-13, E-04, E-05.

**What would close it.** Fits close to the transition with and without a correction-to-scaling term and a scan of the lower and upper limits in reduced temperature; chi-squared against each candidate class; an explicit comparison with the published exponents for Sr2IrO4; a stated model and uncertainty for nu.

## Topic 3: Powder X-ray diffraction, Rietveld refinement and the lattice quantities

**What the paper does.** The structural data come from finely ground powder (particle size below 20 micrometres) from the same growth batch, measured at 75 keV at the PDF beamline in a liquid-helium cryostat from 15 to 375 K in 5 K steps (Sec. II). Lattice parameters, the Ir-O1 basal bond length, the Ir-O1-Ir angle and the octahedral rotation come from Rietveld refinement (Figs. 2(c, d), 3); SM Table I lists the refinement at five temperatures. The abstract says "total scattering", but no pair distribution function is shown.

**What standard practice requires.** The refinement protocol (software, profile and background model, constraints, definitions of goodness of fit) is reported, refined displacement parameters are physical, and refinement uncertainties accompany the quantities that are interpreted [C-050; not opened, unverified judgement]. Oxygen positions next to a heavy atom are weakly fixed by X-ray powder data (my judgement, unverified); neutron results give the benchmark (rotation 11.8(1) degrees at 4 K, in-plane Ir-O 1.981 Angstrom, apical 2.055 Angstrom [C-003]).

**Assessment.** Gap, with a sound part. Sound: a and c vary smoothly from 375 to 15 K with no step on the 5 K grid (D-01). Gaps: SM Table I gives a goodness of fit of 61.8-66.4 (definition not given) with Rwp of 14.2-15.5 percent, a negative Sr displacement parameter at 15 K, one shared value for the two oxygen sites from 100 K, an oxygen value that drops by a factor of four between 100 and 200 K, and no uncertainty on any position; no refinement fit is shown. From the SM positions I obtain rotation angles of 10.8, 10.8, 10.6, 9.4 and 9.6 degrees at 15, 100, 200, 300 and 375 K, an Ir-O1 distance of about 1.973 Angstrom and an apical Ir-O2 distance of 2.165 Angstrom at 15 K falling to 2.068 Angstrom at 375 K (my recomputation under stated assumptions). The angles do not reproduce the plateau near 8.3 degrees above 245 K and the 9.2 degrees at 150 K of Fig. 3(a), and the low-temperature apical distance lies 0.11 Angstrom above the neutron value of 2.055 Angstrom [C-003]. The basal bond in Fig. 3(b) changes by about 0.002 Angstrom with point-to-point scatter of 0.0003-0.0005, and the derivative alpha(Ir-O1) has scatter of about 1.5e-5 per K with an isolated one-point dip at 210 K. Structure and magnetism are measured on different specimens, cryostats and temperature scales, with no cross-calibration stated.

**Claims affected.** B-01, D-02, D-03, D-04, D-05, D-06, D-07, E-01.

**What would close it.** The full refinement protocol; uncertainties on every refined parameter and the fits shown; physically constrained displacement parameters; a neutron or single-crystal check of the rotation; a stated temperature calibration between the two cryostats.

## Topic 4: The magnetoelastic argument for quadratic coupling

**What the paper does.** A Landau minimisation (Sec. III, SM Sec. II) gives strain proportional to M squared and M with exponent 1/2. In Sec. IV.B.2 the rotation change is fitted as (TN - T) to the power 2 beta, the result beta = 0.186 is said to support "a quadratic coupling" "as expected from minimizing the magnetoelastic free energy within Ginzburg–Landau theory [25, 41, 42]", and the c-axis anomaly is fitted in Fig. 3(c) and tied to the magnetic specific heat through an Ehrenfest argument.

**What standard practice requires.** The coupling order is tested by plotting the lattice quantity against the independently measured order-parameter intensity on the same sample with a straight-line test through zero; the Landau form is the expectation to be tested, as the cited Wilson et al. do [C-020]; for a quantity tied to the energy-like operator the singular part follows |t| to the power (1 - alpha) [C-015] (the extension to strain is my reasoning, flagged as such).

**Assessment.** Gap, with a sound part. Sound: the SM derivation is the standard Landau result (strain proportional to M squared, B-02), and the onset of the rotation and c-axis anomalies near 243 and 240 K matches the narrow component's TN of 244 +/- 0.8 K rather than T3D, which is the best evidence for a link to the in-plane order (E-04). Gap: the fit parametrises the exponent as twice a beta, so the coupling order is assumed. If the rotation scales as M to the power n, the exponents give n = 1.49 +/- 0.40 against the narrow component (compatible with 1 and with 2, at 1.2 and 1.3 standard errors) and 1.1 +/- 0.13 against the bulk beta of 0.334; against the (3 2 -4) intensity exponent of 0.668 +/- 0.014 the rotation's 0.372 +/- 0.044 is 6.4 standard errors away from quadratic scaling, and the paper's own SM derivation implies a strain exponent of 1, 14 standard errors from 0.372 (my recomputation under stated assumptions). In Fig. 3(c) the fit is made to a normalised slope ratio, not to the strain, and the cited Wilson et al. [C-020] found in their own material the opposite of the expected form. The rotation exponent of 0.186 agrees with the published bulk exponent for this compound (0.18-0.195 [C-001, C-003, C-004]) and not with the paper's own bulk value of 0.334. No plot of rotation against measured intensity is given.

**Claims affected.** D-04, D-07, E-02, E-03, E-04, E-05, E-06, E-08, H-02.

**What would close it.** Rotation and c-axis strain against the measured magnetic intensity on one crystal over the same temperatures, with TN fixed, and a stated singular form for each coupling order.

## Topic 5: XPCS acquisition, background subtraction, contrast and baseline

**What the paper does.** Resonant XPCS at the Ir L3 edge with a focused beam of about 50 micrometres, an Eiger 1M detector (75 micrometre pixels) at 150 cm, a closed-cycle cryostat with one hour of equilibration at each temperature, and 30 minutes at 1 Hz (Sec. II). Regions of interest are set by intensity percentiles (85th-98th) and g2 is computed with the multi-tau routine of scikit-beam (SM Sec. I). An averaged image, estimated with a Savitzky-Golay high-pass filter, is subtracted from the stack and the intensities are shifted by their minimum; for curves without a plateau g-infinity is "taken to be unity for simplicity" (Sec. IV.C).

**What standard practice requires.** A static reference measured under identical conditions shows that beam, optics, cryostat and sample are stable [C-005: lattice Bragg speckle static over 5 h; C-006: a specular reflection used as the static reference]; g2 is computed from the full intensity when the signal is weak because background-subtracted intensities can be unreliable [C-006]; contrast and baseline are left free or established independently.

**Assessment.** Gap, with sound features. Sound: a standard multi-tau implementation, ROI selection by percentile with the same definition kept across temperatures, raw g2 shown in SM Figs. 7 and 9, and (3 2 -4) curves at 170 and 180 K that stay near 0.95-1.0 (190 K ends near 0.85), which shows the setup was stable there. Gaps: no static reference, attenuation series, repeat run or two-time map is reported, so equilibrium thermal evolution of the speckle (F-01) is assumed, and a stationary mean intensity does not show a stationary speckle pattern. At 100 K the (1 2 0) curves run from about 1.005 to 1.002, so about 40 percent of the contrast is left at the longest delay; for the 200-220 K (3 2 -4) data the baselines printed in SM Fig. 9 lie 9.6, 6.2, 1.5 and 0.4 contrasts above 1 (my recomputation under stated assumptions), yet the Fig. 4(h) curves are plotted to zero with the baseline fixed at 0 (SM Fig. 11) and g-infinity = 1 is used where no plateau is reached. The measured contrasts are 0.3-1.2 percent (a 3.3 micrometre speckle on a 75 micrometre pixel gives about 0.2 percent in my one-line estimate, which ignores partial coherence and binning), so the number of independent speckles per ROI, which is not stated, controls the statistics.

**Claims affected.** B-05, F-01, F-02, F-03, F-04, F-05, F-06, F-07, F-09.

**What would close it.** A static reference (structural Bragg peak or specular reflection) in the same runs; an attenuation series and repeat runs; two-time maps; correlations from the full intensity; fits with free baseline and contrast; the number of independent speckles per ROI.

## Topic 6: Fitting the ISF; exponents, time scales and the temperature dependence

**What the paper does.** A double compressed exponential for (1 2 0) at 100 K in three Q regions (Fig. 4(e-g)) and a single compressed exponential for (3 2 -4) at 200-220 K (Fig. 4(h)); fast times of about 12-15 s with weights of 0.2, 0.5 and 0.6 and slow times of about 3000, 1500 and 950 s at 100 K; gamma values (Fig. 4(j)); times rising from 217 to 658 s between 200 and 220 K (Fig. 4(i)), described as critical slowing down; fits at 200 and 205 K in SM Fig. 6.

**What standard practice requires.** Fit uncertainties that reflect the free parameters and the counting statistics (about 20 percent on tau in [C-005]); time scales inside the record; a fit of tau(T) with explicit models over a range with data on both sides of the transition ([C-005] fits thermal activation and tunnelling); exponents compared with the stated predictions of the model invoked, including regimes and the q dependence [C-007, C-008].

**Assessment.** Gap, with sound parts. Sound: the (3 2 -4) decays are complete within the record at 200-220 K and static at 170-180 K, the printed fits are tight (SM Fig. 11: gamma 1.946 +/- 0.027, 1.967 +/- 0.019, 1.716 +/- 0.018, 2.090 +/- 0.020) and the relation between g2 and the ISF is the standard one (F-05, F-06). Gaps: at 100 K the slow times are 0.5, 0.8 and 1.7 times the 1800 s record and the decay is complete only in the last decade; the fast step carries 0.2-0.6 of the decay where the benchmark carries 0.03-0.10 [C-005], so its identification as a separate process rather than beam or instrument fluctuation rests on the missing static reference; the SM Fig. 6 fits at 200-205 K return 1.88 +/- 1.88, 3.0 +/- 14.5 and times pinned at round values (35.000 and 2000.000 s), and the ISF in SM Fig. 6(c-e) starts near 0.6 in Q1 and near 1.1 in Q2 and Q3 (my reading of the figure); the SM Fig. 11 uncertainties of 0.3-0.5 percent on tau are conditional on a baseline fixed at 0 and an amplitude near 1 and do not include the baseline, contrast and normalisation choices; the four-point tau(T) cannot separate a power law (log residuals 0.065-0.089 for T3D between 222 and 240 K, exponent from -0.43 to -1.52) from an Arrhenius form (0.094), and tau is non-monotonic (static at 170-190 K, shortest near 200 K); no q dependence of tau is shown, so the gamma = 3/2 argument [C-007] is untested.

**Claims affected.** F-02, F-04, F-06, F-07, F-08, F-09, G-01, G-03, G-07.

**What would close it.** More temperatures on both sides of T3D with repeats; fits with free baseline and bounded parameters reported with their covariance; tau against q at fixed temperature; a model comparison between critical, activated and drift-driven decay.

## Topic 7: The theory section and the proposed mechanism

**What the paper does.** Sec. V.1 and SM Sec. III set up an interaction Hamiltonian between pseudospin and lattice deviations and use linear response and the fluctuation-dissipation theorem to reach Eq. 4, a first-order cross-correlator. The text then states that g = 0 restricts the decay to gamma = 1, that g > 0 gives elastic dipoles and "a jammed, collective network", and that the Cipelletti-Bouchaud model forces a compressed exponential profile with gamma of about 1.5.

**What standard practice requires.** A model should deliver the quantity that is measured (an intensity autocorrelation, which is a spin-spin correlation) and be compared with data through predictions of gamma, tau or their temperature and q dependence; the 3/2 exponent of the cited gel model holds only in a regime of that model [C-007], and a related experiment finds a relaxation time proportional to 1/q [C-008].

**Assessment.** Gap. Eq. 4 is internally consistent as a first-order frequency-domain result, but it is a spin-lattice cross-correlator, contains no relaxation function, tau or gamma, and is not mapped to the XPCS observable; no fit or comparison with the data is made. The gamma = 1 limit and the elastic-dipole network are asserted, not derived, and the data average 1.8 with (3 2 -4) values 1.72-2.09, well above 1.5.

**Claims affected.** A-03, G-04, G-05, G-06, G-07, G-08, G-09, H-02.

**What would close it.** A derivation of a relaxation function from the model with its parameters constrained by the static data, and a comparison of its predictions with the measured gamma, tau and their dependence on Q and temperature.

## Topic 8: Consistency, uncertainty reporting, availability and presentation

**What the paper does.** Values appear in the text, Tables I and II, Figs. 2-4 and the SM captions; the SM supplies processing details and some raw curves; there is no data or code availability statement (only Acknowledgments).

**What standard practice requires.** The same quantity has the same value and units wherever it appears; each reported number carries an uncertainty and its origin; panels and cross-references match the text; data and analysis needed to repeat the result are available (general practice; no source).

**Assessment.** Gap, with sound parts. Sound: the SM Table I positions allow recomputation, raw rocking curves and g2 are shown for some conditions, panels presented in two places show the same measurement at different processing stages (Fig. 4(h) and SM Fig. 11; Fig. 4(e-g) and SM Fig. 7; Fig. 2(a) and SM Fig. 4) and are not offered as independent evidence, and the onset temperatures of the rotation and c-axis anomalies agree with the narrow component's TN to within a few kelvin. Gaps: TN appears as about 240, 243, 244 and 240.4 K and T3D as 225, 226 and 227 K; Table I's 244 +/- 0.8 K is 5 standard errors from 240; the Fig. 3 caption names the 210 K crossover "T3D"; the Fig. 3(c) ordinate is labelled as a derivative in Angstrom per K while its values (0.84-1.33) are a normalised ratio; Fig. 2(b) labels points at 230-237 K as Pk2 although the text says Pk2 disappears above 225 K; the main text cites "SM Fig. S6" for a 100 K static profile that SM Fig. 6 does not show and one SM caption reads "Fig. ??"; the Conclusions speak of "static and time-resolved measurements" although the XPCS is a steady-state measurement; the reference list gives [13] and [40] as the same paper and [62] and [63] do not resolve to the cited papers (C-029, C-030).

**Claims affected.** B-01, C-10, C-12, C-13, D-03, D-05, D-06, G-09, H-02.

**What would close it.** A consistent table of transition temperatures with their origins, corrected figure labels and cross-references, a data availability statement with the integrated intensities, g2 stacks and refinement files, and the analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability and location | departs | Topic 8; no availability statement |
| P-2 | Analysis repeatable from description | departs | Topics 1, 3, 5; XPCS workflow described in SM Sec. I, but Eq. 3 reference, Rietveld model and fit bounds are not (B-04, D-03) |
| P-3 | Uncertainty on every quantity | departs | Topics 2, 3, 6; nu, T2D-3D, rotation, bond length have none (C-10, C-12, D-02, D-03) |
| P-4 | Uncertainty carried to derived quantities | departs | Topics 1, 3, 4; xi, strain, alpha(Ir-O1), rotation (C-10, D-04, D-07) |
| P-5 | Calibration and temperature described | departs | Topics 3, 5; two cryostats, no cross-calibration or sensor description (B-01) |
| P-6 | Control where effect should vanish | departs | Topic 5; no static reference or structural-peak XPCS (F-01, G-01, G-09) |
| P-7 | Ordinary alternatives tested by measurement | departs | Topics 1, 4, 5; defects, drift, thermal expansion (A-04, C-09, F-01, G-08) |
| P-8 | Every processing step described | departs | Topics 1, 3, 5; subtraction wording, c-axis baseline, g2 baseline choice (B-04, D-07, B-05) |
| P-9 | Raw data shown beside processed | departs | Topics 1, 3, 5; raw curves in SM only for some conditions, no refinement fits (B-04, D-06) |
| P-10 | Robustness to processing choices | departs | Topics 1, 2, 5, 6; no window, reference or baseline tests (B-05, C-07, E-05, F-07) |
| P-11 | More than one independent measurement | departs | Topics 4, 5, 7; each headline rests on one technique, not stated (C-09, E-03, F-09, G-08) |
| P-12 | Conclusions no stronger than results | departs | Topics 4, 7; (E-03, E-04, G-08, G-09, H-02) |
| P-13 | Values far from published values acknowledged | departs | Topics 2, 3; (3 2 -4) exponent, rotation angle, thermal parameters (C-05, D-06, E-04) |
| P-14 | Same value and units everywhere | departs | Topic 8; TN, T3D, T2D-3D, Fig. 3 against SM Table I (C-10, D-03, D-05, D-06) |
| P-15 | Derived numbers recomputable | departs | Topics 3, 5; SM Table I against Fig. 3(a, b), SM Fig. 9 baselines (D-03, D-06, B-05) |
| P-16 | Figures match text, axes labelled | departs | Topic 8; Fig. 3(c) ordinate, Fig. 2(b) labels, "SM Fig. S6", "Fig. ??" (C-12, D-07) |
| P-17 | Separate panels show different data | complies | Topic 8; the pairs named in P-17 were compared on the rendered pages: the same runs shown at different processing stages and not presented as separate measurements; no duplicated panel found |
| P-18 | Number of independent samples stated | departs | Topics 1, 5; one crystal, one sweep, speckles per ROI not stated (F-09, A-04) |
| P-19 | Effect sizes with uncertainties | departs | Topic 2; "consistent with" without exponent differences (C-06, C-08, E-05) |
| P-20 | Analysis choices fixed or disclosed | departs | Topics 1, 2, 5; windows, ROI percentile range, 100 K and 170-220 K selection (C-04, F-04) |
| P-21 | Scatter as expected | departs | Topics 2, 3, 6; one-point dip in alpha, pinned SM Fig. 6 parameters, Table I values (D-04, D-05, F-02, F-04) |
| P-22 | Asymptotic window and corrections | departs | Topic 2; window to 0.44 T3D, no corrections (C-05, E-05) |
| P-23 | Exponents against classes and published values | departs | Topic 2; classes compared, published Sr2IrO4 values not (C-05, E-04) |
| P-24 | Quadratic coupling tested against intensity | departs | Topic 4; (E-03, E-06, E-08) |
| P-25 | Narrow component shown intrinsic | departs | Topic 1; (A-04, C-07, C-09) |
| P-26 | Rietveld protocol, physical parameters | departs | Topic 3; GOF 61.8-66.4, negative Uiso (D-03) |
| P-27 | Changes larger than refinement uncertainty | not enough detail to tell | Topic 3; no refinement uncertainties given (D-03, D-06) |
| P-28 | Compared with published diffraction results | departs | Topic 3; neutron rotation 11.8 degrees not discussed (D-06) |
| P-29 | Static reference for XPCS | departs | Topic 5; (F-01) |
| P-30 | Contrast, baseline, subtraction effects shown | departs | Topics 5, 6; (B-05, F-04) |
| P-31 | Exponent against model predictions and q scaling | departs | Topics 6, 7; (G-07) |
| P-32 | Critical slowing fitted on both sides | departs | Topic 6; four points on one side (F-07) |
| P-33 | Realistic ISF-fit uncertainties | departs | Topic 6; pinned parameters, conditional errors (F-02, F-04) |
| P-34 | Model yields a quantity compared with data | departs | Topic 7; Eq. 4 is not mapped to the observable (G-04, G-06) |

## Effect on verdicts

No verdict changed. The cross-cutting review reaches the same assessments as the Phase 3 claim blocks, and Phase 4 changed no verdict either. Two corrections to numbers in the Phase 3 text were made after re-reading the SM (the uncertainty on the (3 2 -4) gamma values, now 0.02-0.03 as printed in SM Fig. 11, in F-04, F-06 and G-07); they do not alter any verdict.
