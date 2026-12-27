# Phase 5: Methods deep-dive

Paper: arXiv:2611.28395v2. Benchmarks are cited by the citation ids in `citations.json` (C-001 to C-013). Where a statement rests on judgement and not on a source, it is marked as such. SM (supplementary material) was not supplied.

## Topic 1: Resonant X-ray diffraction and the Eq. 3 decomposition

**What the paper does.** Rocking curves of the (1 2 0) and (3 2 -4) magnetic reflections at the Ir L3 edge (CHX, NSLS-II; Sec. II, IV A). Pseudo-Voigt fits give integrated intensity, width and position. Eq. 3, I = C + A(TN - T)^(2 beta1) + B(T3D - T)^(2 beta2), is fitted to the temperature dependence and assigns the two terms to 2D-like and 3D-like correlations (Fig. 2a, Table I). The correlation length is taken as xi = 2 pi / FWHM after an instrumental correction (Fig. 2b).

**What standard practice requires.** An order-parameter exponent is normally taken from a fit near the transition with T_N free and its uncertainty stated, and compared with the right reference values for each class (C-001; P-24, P-25). A sharp component close to a Bragg reflection needs independent evidence before it is assigned to intrinsic physics, because defect-related origins are common (C-001 describes a sharp component in the critical scattering just above T_N as presumably extrinsic, defect-mediated scattering; P-27). A single-crystal T_N should be tied to an independent measurement (P-28).

**Assessment.** Gap. The (1 2 0) and (3 2 -4) intensities and their qualitative behaviour (a (3 2 -4) intensity that vanishes near 226 K, a (1 2 0) tail to about 240 K) are plainly shown (A-05). The seven-parameter two-term fit describes the data, but the stated uncertainties cannot be right: T3D of 225 and 227 K, each with a 0.03 K error, differ by about 47 sigma, and the (3 2 -4) exponent of 0.334 +/- 0.007 is quoted to a precision that the nine or ten points of the Fig. 2a inset make hard to believe. No fit-range variation, parameter-correlation analysis or alternative decomposition is shown. The exponent of the rotation change, 0.372 +/- 0.044 (2 beta for beta = 0.186), is 1.0 sigma from the (1 2 0) 2D-term intensity exponent 0.50 +/- 0.12 and 2.1 sigma from the 3D term 0.72 +/- 0.16, but 6.4 sigma from the (3 2 -4) intensity exponent 0.668 +/- 0.014, so agreement depends on which row is used. The 2D XY reference quoted (0.26) differs from the 0.231 given by C-001, and C-002 reports isotropic Heisenberg behaviour for the paramagnetic fluctuations. The crossover at 210 K lies in a data gap (200 to 210 K) across which the Pk2 width jumps from 0.35 to 0.68 degrees, so the width-based argument rests on about five points.

**Claims affected.** A-03, A-06, A-07, A-08, A-09, A-10, A-11, A-13, A-14, A-15, C-04, C-08, C-09.

**What would close it.** Fit-range scans and a full covariance report for Eq. 3; an independent 2D/3D separation (for example a series of rocking curves with a mosaic or resolution reference, and a second reflection family); a measurement of T_N on the same crystal; and exponents compared with 0.231 and the h4 window using honest uncertainties.

## Topic 2: Powder diffraction, Rietveld refinement and the structural quantities

**What the paper does.** Ground crystals (particles under 20 micrometres) measured at 28-ID-1, 75 keV, 15 to 375 K in 5 K steps (Sec. II). Only Rietveld results are shown: a, c, octahedral rotation, Ir-O1 bond length and bond angle (Fig. 2c, d; Fig. 3a, b). The paper calls the data "total scattering"; no pair-distribution-function analysis is shown.

**What standard practice requires.** Refinement quality factors, parameter uncertainties and a stated model (constraints, number of oxygen sites) so that a change of 0.1 to 0.35 percent can be judged against them (P-29, judgement). Absolute values should be compared with neutron results on the same compound (C-005: rotation 11.8 degrees, in-plane Ir-O 1.981 Angstrom at 4 K) (P-30). A single average structure is a limited model if local distortions exist (C-007, abstract only) (P-31).

**Assessment.** Gap, with sound parts. Smooth lattice parameters (B-01) and the minimum of the thermal-expansion coefficient near T_N (B-04) are shown over a dense temperature series and are credible as qualitative features. Absolute rotation (8.3 to 9.2 degrees) and Ir-O1 (1.963 Angstrom) differ from the neutron values and the difference is not discussed. No R factors or uncertainties accompany the structural parameters, so the significance of the bond-length step and of the c-axis anomaly cannot be assessed (B-02, B-03). The powder is ground crystal, while the RXD and XPCS data are from a single crystal; the abstract's phrase "on single crystals" is therefore only partly accurate for the structure (A-01).

**Claims affected.** A-01, B-02, B-03, B-05, C-03, C-08.

**What would close it.** Refinement tables with R factors and standard uncertainties; the refinement model; a comparison with the neutron values; a PDF analysis if local distortions are to be invoked.

## Topic 3: Critical-scaling analysis of the structural response

**What the paper does.** A power law is fitted to the octahedral rotation (beta = 0.186 +/- 0.022, T_N = 243.26 K, Fig. 3a) and to the c-axis deviation (beta = 0.258 +/- 0.11, Fig. 3c). The rotation exponent is compared with the Landau relation epsilon proportional to M squared and with the 2D XY h4 window (C-001, C-005).

**What standard practice requires.** If a structural distortion scales with the square of the order parameter, the structural quantity should be plotted against the measured magnetic intensity on the same sample (P-26, judgement); the fit window and the high-temperature baseline should be varied to show stability (P-11, P-24); plotted quantities and units should match the text (P-18). Baseline-extrapolation methods exist and are used in other systems (C-008).

**Assessment.** Mixed. The rotation fit is reasonable: its exponent is compatible with published order-parameter exponents (0.195(4) in C-001, 0.18(1) in C-005, so 2 beta of about 0.39 and 0.36) and with the h4 window, and claim C-03 is Supported. The inference "quadratic coupling holds" is only an exponent match; the measured magnetic intensity of this crystal is not plotted against the structural quantity, and the T_N of 243.26 K from the rotation fit is consistent with the 244 K of Table I, but that agreement is not independent of the choice of free T_N in both fits. The c-axis analysis has problems: the plotted axis "Delta(dc/dT) (Angstrom per K)" has values 0.83 to 1.33 that cannot be slopes of a lattice parameter, the deviation starts about 100 K above T_N, and the high-temperature baseline fit range is not stated (C-05). With +/- 0.11 on 0.258, the exponent discriminates nothing.

**Claims affected.** C-01 to C-09, B-02, B-04.

**What would close it.** A plot of the structural quantity against I(1 2 0) or I(3 2 -4) measured on the same sample; fits with T_N fixed from RXD; baselines taken from several windows; a corrected Fig. 3c.

## Topic 4: XPCS data collection and the intermediate scattering function

**What the paper does.** Focused beam of about 50 micrometres, Eiger 1M, 30 minute series at 1 Hz after 1 hour of equilibration, ROIs in the (3 2 -4) peak by intensity percentile, g2 converted to |F|^2, a double stretched exponential with baseline fixed at 1 and a fast fraction a (Sec. II, IV C; Fig. 4).

**What standard practice requires.** Speckle contrast, photons per pixel per frame and normalisation should be stated, and the fit parameters shown to be stable against them (C-003; P-32). A decay used for fitting should complete inside the record, since a fixed baseline then fixes the result (P-33, judgement). Instrument and sample stability tests (a static reference, beam-heating and dose tests) are needed to attribute decorrelation to intrinsic dynamics (C-003; P-34).

**Assessment.** Gap, with sound parts. The data show a two-step decay at 100 K with a fast weight that increases from about 0.2 to 0.62 from Q1 to Q3 (D-03, D-04), a range of gamma between 1.3 and 2.4 (D-06), and, for the (3 2 -4) reflection, a static response at 170 to 180 K with full decays from 200 to 220 K (D-07). These are directly visible and in keeping with a two-timescale response. Equally, the slow time at Q1 of about 3000 s is longer than the 1800 s record, so tau and gamma for that channel are set by the baseline assumption (D-02). No static reference, drift, dose or beam-heating test is reported, and the number of repeat datasets is one (D-01). Fits with the baseline fixed at 1 and a double exponential have correlated parameters whose uncertainties are not given in full.

**Claims affected.** D-01 to D-08, D-11, E-06.

**What would close it.** Contrast and photon statistics per ROI; a static or low-temperature reference series; dose and beam-heating tests (different attenuation, different beam position on the same crystal); fits with baseline and contrast free and a compound error analysis; a record long enough to include the slow decays.

## Topic 5: Interpretation of compressed exponents and critical slowing down

**What the paper does.** gamma above 1 is read as correlated collective dynamics (Sec. IV C, V), tau at four temperatures from 200 to 220 K as critical slowing down, and gamma of about 1.5 as the signature of the Cipelletti-Bouchaud force-dipole model (Sec. V, [59-63]).

**What standard practice requires.** The interpretation of gamma needs the regime of the cited model to apply and non-intrinsic origins (drift, heating) to be considered (C-006; P-35). A critical-slowing-down claim needs a power-law or divergence analysis of tau against the reduced temperature with an independent T_c, over a range of reduced temperature (judgement).

**Assessment.** Gap. gamma above 1 does exclude independent diffusion if the decorrelation is intrinsic, but D-01 is untested. The exponent 3/2 in C-006 appears in an early-time regime for gels, with a different form at later times. No scaling of tau against (T - T3D) is given, and the tau values come from four temperatures with unquantified uncertainties. The times differ by about 13 orders of magnitude from those of C-004, so the "consistency" is limited to the ordering.

**Claims affected.** D-05, D-09, D-10, D-12, E-04, E-05, E-06, E-07, E-08.

**What would close it.** A tau(T) series with enough temperatures to test for divergence and with independent estimates of T_c; data at a second wave vector for the dispersion of tau (tau against Q); a dose test; and a calculation of the line shape expected from the proposed coupling.

## Topic 6: Consistency between techniques

**What the paper does.** RXD (single crystal, 100 to 300 K), powder diffraction (ground crystal, 15 to 375 K) and XPCS (one crystal, 100 to 220 K) are placed on a common temperature axis, with T_N from the power-law fit to the rotation at 243.26 K, T3D at 225 and 227 K from RXD, and a crossover near 210 K.

**What standard practice requires.** Quantities reported for the same physical object should agree or the difference should be discussed (P-16, P-17); the same temperature scale should be established for different cryostats and sample environments (P-5).

**Assessment.** Gap. A ground powder in a liquid-helium cryostat and the crystal(s) in a closed-cycle cryostat are combined without a stated temperature cross-calibration, while the features compared sit within 10 to 20 K of each other. T_N is 243.26 K from the rotation fit, 244 K from Table I, and 240.38 K from the c-axis fit; T3D is 225 K and 227 K for the two reflections; and the 210 K crossover is not tied to any measured feature (A-11, B-05). Table I and Table II values reproduce the curves in Figs. 2 and 3 where checked (A-07; C-03).

**Claims affected.** A-07, A-11, B-05, C-04, C-08, C-09, E-01, E-02.

**What would close it.** Magnetometry or a full order-parameter curve on the crystal; temperature calibration between setups; and a stated T_N used in all analyses.

## Topic 7: Statistics, replication and availability

**What the paper does.** One crystal for RXD and XPCS is implied, one powder batch, one series per measurement. Uncertainties in Tables I and II are quoted without a stated method. No data or code availability statement is given and the SM (Secs. II, III; SM Figs. 4, 5, 6) is cited but was not supplied (arXiv lists no ancillary files).

**What standard practice requires.** The number of independent samples should be stated and each uncertainty carry a method (P-3, P-20); exponent agreement should be judged by effect size with uncertainties (P-21); data and analysis choices should be available (P-1, P-2, P-22) (judgement for the last).

**Assessment.** Gap. Without replicate crystals, fit-window scans and covariance, agreement or disagreement with a universality class cannot be established at the precision quoted. Neither the data nor the analysis scripts are available.

**Claims affected.** A-06 to A-10, C-04, C-06, D-01, D-08.

**What would close it.** A data and code statement; deposition of the speckle series, rocking curves and refinement files; inclusion of SM.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Availability of the data | departs | Topic 7; no availability statement |
| P-2 | Analysis described well enough to rewrite | departs | Topics 1, 4; claims A-06, D-02 |
| P-3 | Uncertainty and method for each quantity | departs | Topics 1, 7; claim A-07 |
| P-4 | Uncertainties carried into derived quantities | departs | Topic 3; claims C-05, D-10 |
| P-5 | Calibration and temperature scale | not enough detail to tell | Topic 6 |
| P-6 | Comparison where the effect should be absent | departs | Topic 4; claim D-01 |
| P-7 | Analysis fixed in advance, fit ranges | not enough detail to tell | Topic 1; claim A-06 |
| P-8 | Ordinary alternatives tested | departs | claims A-03, A-15, D-05, E-01 |
| P-9 | Every processing step described | departs | Topics 3, 4; claims C-05, D-02 |
| P-10 | Unprocessed data shown or available | departs | Topic 7 |
| P-11 | Features survive changes in processing | departs | Topics 1, 3, 4; claims A-06, C-05, D-08 |
| P-12 | Tier-3 claims exclude ordinary explanations | departs | claims C-09, D-05, D-09, E-01, E-02 |
| P-13 | More than one independent kind of measurement per headline | departs | claims E-01, E-02, D-10 |
| P-14 | Conclusions match specific results | departs | claims E-01, E-02, E-03, F-02 |
| P-15 | Values beyond others' best values acknowledged | departs | Topics 1, 2; claims A-10, B-03 |
| P-16 | Same value wherever it appears | departs | Topic 6; claims A-07, A-11 |
| P-17 | Quoted numbers can be recomputed | departs | Topics 1, 3; claims A-07, A-09 |
| P-18 | Figures show what the text says, with units | departs | Topic 3; claim C-05 |
| P-19 | Panels presented as separate measurements show different data | complies | Fig. 2a and inset, Fig. 4e to g, checked by reading figure renders |
| P-20 | Number of independent samples stated | not enough detail to tell | Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | Topics 1, 7; claims A-08, A-09 |
| P-22 | Analysis choices disclosed | departs | Topic 7; claims D-08, A-06 |
| P-23 | Scatter fits stated uncertainties | departs | Topics 1, 3; claims A-07, C-05 |
| P-24 | Fit window and range varied | departs | Topics 1, 3; claims A-10, C-03 |
| P-25 | Exponents against the right reference values | departs | Topic 1; claims A-10, C-09 |
| P-26 | Structural against measured magnetic intensity | departs | Topic 3; claim C-04 |
| P-27 | 2D/3D split independently supported, extrinsic origin excluded | departs | Topic 1; claims A-06, A-15 |
| P-28 | Sample T_N independently established | departs | Topics 1, 6; claim A-07 |
| P-29 | Refinement factors and uncertainties given | departs | Topic 2; claims B-02, B-03 |
| P-30 | Absolute values against neutron results | departs | Topic 2; claim B-03 |
| P-31 | Single average structure adequate if local distortions exist | departs | Topic 2; claim E-01 |
| P-32 | Speckle contrast, counts, baseline stated | departs | Topic 4; claim D-02 |
| P-33 | Fitted delay a small fraction of the record | departs | Topic 4; claims D-02, D-08 |
| P-34 | Stability tests (static reference, drift, dose) | departs | Topic 4; claim D-01 |
| P-35 | Interpretation of gamma matched to the cited models | departs | Topic 5; claims D-09, E-06 |
| P-36 | Q-resolved analysis separates components and shows each | not enough detail to tell | Topic 4; claims D-05, D-11 |

## Effect on verdicts

No verdict changed.
