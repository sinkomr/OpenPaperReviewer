# Phase 5: Methods deep-dive

Ten topics. Sources cited by citation id: C-001 (Vale 2015, full text), C-002 (Fujiyama 2012, full text), C-003 (Shpyrko 2007, full text), C-004 (Bouchaud and Pitard 2001, full text), C-006 (Ye 2013), C-008 (Vale 2019). Where no source is cited the benchmark is the reviewer's judgement of standard practice and is marked as such.

## Topic 1: Availability of data, code and supplementary material

**What the paper does.** There is no data or code availability statement (Sec. VII and the end matter contain none). A 13-page supplement is available as an ancillary file on arXiv and contains the XPCS processing description, the Landau and linear-response derivations, five Rietveld tables and 11 figures. The refinement program, constraints and refinement strategy are not named in the main text.

**What standard practice requires.** Data behind the headline figures (rocking-curve integrals, c(T), theta(T), g2 curves) deposited or provided on request, and processing described so that it can be repeated (judgement; core availability card).

**Assessment.** Gap. The supplement is helpful (the XPCS background step is stated in SM Sec. I), but the numbers behind Table II, Fig. 3 and Fig. 4(i, j) cannot be re-fitted, and without the g2 curves the baseline question of D-02 cannot be settled by a reader.

**Claims affected.** C-02, C-04, D-02, D-05.

**What would close it.** Deposit the integrated intensities, refined lattice parameters with uncertainties, and the multi-tau g2 curves with the ROI masks; name the refinement software and constraints.

## Topic 2: Specimens

**What the paper does.** One flux-grown single crystal is used for RXD and XPCS; a powder (from crystals of the same growth, as described) is used for XPD (Sec. II). No second crystal or second powder batch is reported. TN and T3D values vary within the paper (240, 243.26, 244, 240.38 K for the magnetic scale; 225, 227, 226, 210 K for T3D) and are 224-228 K in the sources opened (C-006, C-002, C-001).

**What standard practice requires.** For a claim that two quantities share a critical behaviour, both measured on the same specimen with a stated transition temperature from an independent probe (judgement; C-001 gives TN = 226.80(6) K from the same type of scattering).

**Assessment.** Gap. The structural and magnetic data come from different specimens in different forms (powder against crystal), with no bulk magnetization or heat-capacity measurement shown to place TN. The scale offset between 240 K and 224-228 K is unresolved.

**Claims affected.** B-07, B-08, C-01, C-07.

**What would close it.** Magnetization or heat-capacity curves for both specimens, and the structural measurement on the same crystal or on a powder from it with a stated TN.

## Topic 3: Resonant x-ray diffraction and the two-component rocking-curve model

**What the paper does.** (1 2 0) rocking curves are fitted with two pseudo-Voigt components (Pk1 narrow, Pk2 broad, offset in omega) and the components are assigned to 2D and 3D correlations (Sec. IV.A, Fig. 2, SM Fig. 4). The (3 2 -4) reflection is fitted with one component. Energy scans in SM Figs. 2-3 identify the resonance, with a stated 10 eV monochromator calibration shift.

**What standard practice requires.** A second component should be tested against a one-component model and its origin identified by a measurement that separates 2D from 3D scattering, such as the out-of-plane (L) width; the source cited for the narrow component (C-001) attributes a sharp component to defect-mediated scattering, and C-002 finds a finite, not resolution-limited, in-plane correlation length above TN.

**Assessment.** Gap. The resonance identification is sound. The 2D/3D assignment is argued from angular offset and width trends only, no L scan is shown, and the fit uncertainties of the narrow component are large (beta1 = 0.25 +/- 0.06).

**Claims affected.** B-01, B-02, B-03, B-04, D-11, D-12.

**What would close it.** L scans through (1 2 0) at several temperatures and a model comparison with and without the second component.

## Topic 4: Critical-scaling fits

**What the paper does.** Eq. 3 is a composite of two power laws with 7 free parameters, fitted to the (1 2 0) intensity with TN free; Table I and Table II give exponents and TN. The fit window extends to a reduced temperature of about 0.34 for the rotation (Fig. 3a). The paper compares exponents with 2D XY (0.26 stated; 0.231 in C-001), 2D XY h4 (0.231-0.125) and 3D XY (0.345; C-008).

**What standard practice requires.** TN from a profile of the fit quality against the assumed TN, a window restricted to the critical region, and comparison with the class values on the stated uncertainties (C-001 shows chi-squared against TN in its Fig. 1; judgement for the window).

**Assessment.** Gap. Exponents are discriminated at the 1-2 sigma level against several classes (0.25 +/- 0.06 against 0.231 and 0.345 is 0.3 and 1.6 sigma), so the data do not select a class; the T3D discrepancy between Table I rows (225 against 227 K, +/-0.03 K, about 47 sigma) shows that the quoted uncertainties are fit-only. The exponent 0.334 +/- 0.007 for (3 2 -4) is close to 3D XY and 4.7 sigma below 3D Heisenberg.

**Claims affected.** B-03, B-04, B-05, B-06, B-09, C-02, C-07.

**What would close it.** Profiles of chi-squared against TN, fits over several windows, and uncertainties that include systematic choices.

## Topic 5: Powder diffraction and Rietveld refinement

**What the paper does.** Powder XPD at 75 keV on PDF beamline 28-ID-1 from 15 to 375 K in 5 K steps; only Rietveld results are shown (Fig. 2, Fig. 3a). SM Table I gives results at five temperatures: Rwp = 14-15.5 %, GOF = 62-66, a negative Uiso for Sr at 15 K, identical O1 and O2 Uiso values at four temperatures, and a typographical error ("0.0.547509").

**What standard practice requires.** A refinement quality that supports bond-length and angle uncertainties, physical displacement parameters, and uncertainties on the plotted theta_oct (judgement).

**Assessment.** Gap. Lattice parameters are consistent across temperature (smooth curves in Fig. 2c, 2d, SM Fig. 5), but the plotted octahedral rotation has no error bars, the identical Uiso values and the negative Uiso indicate constrained or poorly determined displacement parameters, and a GOF of about 65 means that the statistical errors are not reliable estimates of the real uncertainty.

**Claims affected.** A-01, A-02, A-05, A-07, C-01, C-02.

**What would close it.** Refinement uncertainties from the full covariance on theta_oct and the Ir-O distances, with constrained parameters stated.

## Topic 6: The c-axis baseline analysis

**What the paper does.** The c lattice parameter shows a change in slope between 200 and 245 K (Fig. 2d). A baseline is fitted linearly above 340 K and subtracted (Fig. 3b, 3c and inset), citing [37] for the method; the resulting quantity is fitted to (TN - T)^(2 beta) with the offset fixed at 1.0 (Table II, beta = 0.258 +/- 0.11). The Fig. 3(c) axis reads "Delta(dc/dT) (Å/K)" with values 0.84-1.33, whereas the text says Delta c_mag.

**What standard practice requires.** A baseline from a non-magnetic expansion model valid over the whole range, a plotted quantity whose label and units match the text, and fit parameters free unless justified (judgement). [37] is a nickelate charge-stripe paper (metadata only), not a source for the baseline in Sr2IrO4.

**Assessment.** Gap, and the main finding of this review in methods. The data depart from the extrapolated line already at 330-340 K, 100 K above TN, as expected for non-linear thermal expansion; the quantity actually plotted is unclear; the fitted exponent has a 43 % uncertainty.

**Claims affected.** A-04, A-06, A-07, C-04.

**What would close it.** Delta c in angstroms with uncertainties, a Grueneisen-type baseline fitted over the whole range, and free offset.

## Topic 7: XPCS acquisition and analysis

**What the paper does.** A focused beam of about 50 micrometres, an Eiger 1M detector, 1800 frames at 1 Hz at each temperature after a 1 h wait. Analysis (SM Sec. I): multi-tau with scikit-beam, subtraction of an averaged "incoherent" background and a shift by the minimum, ROIs from percentiles (85-98th) of the average image, ISF = (g2 - g_inf)/beta with g_inf = 1 when there is no plateau, and double stretched exponential fits. SM Fig. 9 gives g2 baselines of 1.0847, 1.0728, 1.0039, 1.0021 and contrasts of 0.0089, 0.0118, 0.0026, 0.0054 at 200-220 K.

**What standard practice requires.** A static-speckle control in the same run (C-003 shows lattice Bragg speckle static over 5 h), evidence of stationarity (two-time correlation), flux and attenuation with a dose test, the record length at least a few times the slowest time, a measured or free baseline, and a one-against-two-component comparison (judgement).

**Assessment.** Mixed. In the paper's favour: the (3 2 -4) speckle at 170-190 K stays correlated over the full window, which shows that the optics and sample are stable on the 30 min timescale; raw g2 are shown in SM Figs. 7-9; the Q-dependence at 100 K is visible in the plotted ISFs. Gaps: no stationarity test, no flux, attenuation or dose information, no 100 K control, a slow component not completed within the window, and baselines of 6 to 10 times the contrast at 200 and 210 K treated with g_inf = 1. The fit parameters in SM Fig. 6 and SM Fig. 11 (for example 35.000, 40.000, 36.000 s and 2000.000 s with the exponent 1.8800 and very large errors) look unconverged.

**Claims affected.** D-01, D-02, D-03, D-05, D-06, D-07, D-08, D-09, D-10, D-11.

**What would close it.** A two-time correlation map, a flux series, a charge-peak speckle in the same run, and fits with a free baseline.

## Topic 8: The interpretive framework (linear response and stress relaxation)

**What the paper does.** Eq. 4 is a linear-response cross-correlation between pseudospin and lattice; the Cipelletti-Bouchaud model is invoked to say that gamma > 1 and gamma near 1.5 follow (Sec. V). The measured gamma values have mean 1.81.

**What standard practice requires.** A model that predicts the quantity measured; the Bouchaud-Pitard calculation (C-004) gives exponents of 3/2 only at early times, 5/4 at intermediate times and a different law at long times for dipolar elastic sources in a gel, with an aging scenario. Equilibrium compressed exponentials need an inertial or ballistic term.

**Assessment.** Gap. Eq. 4 is correct as algebra (E-01) but makes no prediction for the shape or time of g2, and the XPCS observable has no lattice component. The stress-relaxation argument is an analogy with soft matter, and the paper's gamma is not at 1.5.

**Claims affected.** D-09, D-10, E-02, E-03, E-04, E-10.

**What would close it.** The q dependence of the relaxation time across several q values, and a statement of the regime of the model that applies.

## Topic 9: Consistency of numbers and figures

**What the paper does.** The same quantity is quoted with different values: TN = 240, 243.26, 244 and 240.38 K; T3D = 225 (text), 227 and about 226 K, and 210 K in the Fig. 3 caption; the transition between 2D and 3D regions T2D-3D is about 210 K. Fig. 2(b) plots the Pk2 width up to about 237 K whereas the text says Pk2 disappears above 225 K. The SM Fig. 9 caption contains "Fig. ??". Fig. 11 and Fig. 4(j) give the same gamma values (1.946, 1.967, 1.716, 2.090).

**What standard practice requires.** One value per quantity, or an explanation of why the values differ (the core consistency card).

**Assessment.** Gap in presentation: the multiple values indicate that different fits and definitions are mixed, and the 47 sigma discrepancy within Table I shows that the uncertainties do not cover these differences. The XPCS exponent numbers are consistent between figures, and the derived average (1.81) is correct.

**Claims affected.** B-07, B-08, C-02, D-05, E-05.

**What would close it.** A table of TN and T3D from each probe with a stated definition.

## Topic 10: Statistics, uncertainties and selection

**What the paper does.** Uncertainties are fit-only and in many places absent: Fig. 3(a) has no error bars; Fig. 4(i, j) error bars for the slow components are as large as the values; the number of independent specimens is one for RXD/XPCS. The three Q-regions and the ROI percentile were chosen by the authors, and one ISF per region is shown.

**What standard practice requires.** Effect sizes with uncertainties, a statement of selection steps, and a consistent treatment of the 2 sigma to 5 sigma distinctions that the argument uses (core statistics card).

**Assessment.** Gap. The comparisons that matter (0.186 against 0.334, 0.25 against 0.345) are of the order of 1 to 6 sigma and rest on fit uncertainties; with one specimen and ROI choices not tested for robustness, the stated agreements and disagreements cannot be ranked.

**Claims affected.** B-04, B-06, C-01, C-02, C-07, D-04, D-08, E-05.

**What would close it.** Repeat measurements on a second crystal, a systematic scan over ROI and window choices, and propagated uncertainties.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 1; claim C-02 |
| P-2 | Analysis repeatable | departs | Topics 1, 5, 7; claim D-02 |
| P-3 | Uncertainty on each quantity | departs | Topics 4, 10; claims C-02, C-04 |
| P-4 | Uncertainty propagation | departs | Topics 4, 10; claim C-01 |
| P-5 | Calibration described | departs | Topic 3; claim B-07 |
| P-6 | Control with absent effect | departs | Topic 7; claims D-09, E-08 |
| P-7 | Blinding or pre-fixed analysis | not enough detail to tell | Topics 3, 7, 10 |
| P-8 | Alternatives tested | departs | claims B-02, D-10, E-08 |
| P-9 | Raw to plotted steps | departs | Topics 5, 7; claim D-02 |
| P-10 | Raw data shown with processed | complies | Topic 7; claim D-03 |
| P-11 | Robustness to processing | departs | Topics 4, 7; claims C-02, D-02 |
| P-12 | Strong enough for tier-3 claims | departs | claims C-01, D-10, E-08 |
| P-13 | More than one independent measurement | departs | claims C-07, D-10, E-08, E-09 |
| P-14 | Conclusion matches result | departs | claims E-02, E-08, E-09 |
| P-15 | Values beyond established limits | departs | Topics 2, 9; claim B-07 |
| P-16 | Same value everywhere | departs | Topic 9; claims B-07, B-08 |
| P-17 | Statistics recomputable | complies | Topic 9; claims E-05, E-01 |
| P-18 | Figures match text, axes labelled | departs | Topics 6, 9; claim C-04 |
| P-19 | Panels show different data | complies | Topic 7; claim D-06 |
| P-20 | Number of independent samples | departs | Topic 2; claim C-01 |
| P-21 | Effect sizes with uncertainty | departs | Topic 10; claims C-01, D-05 |
| P-22 | Exclusions and selection disclosed | departs | Topic 10; claim D-11 |
| P-23 | Scatter consistent with measurement | departs | Topics 5, 6; claims C-02, C-04, D-04 |
| P-24 | Static-speckle control | departs | Topic 7; claims D-03, D-09 |
| P-25 | Stationarity shown | departs | Topic 7; claims D-09, E-02 |
| P-26 | Record length and baseline | departs | Topic 7; claim D-02 |
| P-27 | One against two channels | departs | Topic 7; claim D-06 |
| P-28 | Beam heating excluded | not enough detail to tell | Topic 7; claim D-09 |
| P-29 | TN from profile, window | departs | Topic 4; claims B-03, C-02 |
| P-30 | Class values and uncertainties | departs | Topic 4; claims B-04, B-05 |
| P-31 | One intrinsic population | departs | Topic 3; claims B-02, B-03 |
| P-32 | Refinement quality | departs | Topic 5; claims A-02, A-07 |
| P-33 | Baseline extrapolation | departs | Topic 6; claims A-04, C-04 |

## Effect on verdicts

No verdict changed. The methods review confirmed the Phase 3 verdicts and added two supporting observations (the lattice-Bragg speckle control in C-003, and the 6 to 10 fold baseline excess in SM Fig. 9) that were already used in D-02 and D-09.
