# Phase 5: Methods deep-dive

## Topic 1: Resonant diffraction and critical-scaling analysis of the (1 2 0) and (3 2 -4)

**What the paper does.** Integrated rocking-curve intensity of two magnetic reflections is plotted against temperature (Fig. 2a) after subtracting the value at the highest measured temperature, and fitted with a sum of two power laws with free TN, T3D, exponents, amplitudes and an offset over "100-250 K" (Sec. IV.A.1, Eq. 3); the (3 2 -4) is fitted with one power law. FWHM and correlation lengths are extracted from the rocking curves with a correction by the direct-beam profile; Pk1 and Pk2 are obtained by a two-peak decomposition (Fig. 1g, Fig. 2b).

**What standard practice requires.** Exponents from order-parameter intensity are fitted in a restricted window with TN either fixed independently or varied to show the sensitivity of beta, and report goodness of fit; the benchmark values of the classes are quoted with sources [C-001].

**Assessment.** Gap, with sound elements. Sound: two reflections that select different parts of the order are followed (Fig. 2a), resolution is corrected for the correlation lengths, and parameter uncertainties are tabulated (Table I). Gaps: seven free parameters for about 25-30 points; the subtraction forces the plotted intensity to zero near the top of the range, where TN is then fitted (244 K); a window of reduced temperature up to about 0.59; no residuals or sensitivity of beta; the Pk1/Pk2 separation is not checked against the fit terms; the benchmark for 2D XY is quoted as 0.26 where the cited work gives 0.231; uncertainties of +/-0.03 K on T3D are implausible next to a 2 K difference between two fits.

**Claims affected.** B-01, B-02, B-03, B-04, B-05, B-06, B-07, B-08, B-09, C-09.

**What would close it.** A restricted-window single-component fit with beta against TN (as in [C-001]); the fit without the subtraction; separate fits of Pk1 and Pk2 intensities; residuals and parameter correlations.

## Topic 2: Rietveld refinement of the octahedral rotation, bond length and lattice parameters

**What the paper does.** High-energy X-ray powder data at 75 keV, 15-375 K, are refined in I41/acd; lattice parameters (Fig. 2c,d), Ir-O1 bond length, Ir-O1-Ir angle and rotation (Fig. 3a,b) are presented. SM Table I lists five temperatures.

**What standard practice requires.** Oxygen positions next to heavy atoms are poorly determined by X-ray powder diffraction; rotation and bond length are quoted with uncertainties, from refinements with acceptable fit quality, and compared with neutron structures [C-006].

**Assessment.** Gap for the oxygen-dependent quantities; sound for lattice parameters. The lattice parameters (Fig. 2c,d) are well determined and smooth (SM Fig. 5). For the rotation and bond length: no error bars; Rwp 14-15.5 % with goodness of fit 62-66; a negative Uiso for Sr at 15 K; O1 and O2 Uiso identical at four temperatures and O1 Uiso changing five-fold between 100 and 200 K; absolute values differ from the neutron results [C-006] (8.3-9.2 deg and 1.9625-1.9645 A in Fig. 3 against 11.8 deg and 1.981 A); the table's coordinates give about 10.6-10.8 deg and 1.973 A under a site assumption (Phase 3, C-04, Low confidence), unlike Fig. 3. The refinement software, constraints and the definition of the rotation are not given. Total scattering was measured but not analysed, so local distortions are not examined, while a study cited by the paper reports local distortions beyond the average structure [C-007, abstract only].

**Claims affected.** C-04, C-06, C-08, C-09, C-10, E-07, A-06.

**What would close it.** Uncertainties from the refinements, refinement details, a comparison of the Table I coordinates with Fig. 3, and an independent (neutron) check.

## Topic 3: Consistency between the structural and the magnetic exponents

**What the paper does.** The rotation and c-axis strain are fitted with (TN - T)^(2 beta) and the exponents are compared with the magnetic exponent beta1 and universality classes (Tables I, II).

**What standard practice requires.** The proportionality of strain to M^2 is tested by plotting one against the other; the Landau relation holds at mean field and its extension to the critical region is an assumption [C-008].

**Assessment.** Gap. The comparison is of separately fitted exponents; the two datasets come from different samples (crystal, powder) and the direct plot is not shown. The c-axis result is too uncertain (+/-43 %) to discriminate classes, its baseline is an extrapolation (claim C-05), and the plotted quantity is a derivative or ratio in unspecified units (Fig. 3c). The rotation exponent (2 beta = 0.37 +/- 0.04) is distinguishable from 3D-like (0.69) and compatible with 2 beta1 within one sigma.

**Claims affected.** C-01, C-05, C-06, C-07, C-08, C-09.

**What would close it.** Rotation and strain against the measured intensity on one temperature scale; the c-axis baseline varied.

## Topic 4: XPCS acquisition, coherence and stability

**What the paper does.** Resonant XPCS at CHX near the Ir L3 edge, 50 um focused beam, Eiger 1M 150 cm from the sample, 1 h equilibration, 30 min at 1 Hz at each temperature (Sec. II).

**What standard practice requires.** Statement of flux, coherence, speckle size and contrast, tests of beam-induced heating or damage and of sample/instrument stability (for example XPCS on a charge Bragg peak under the same conditions), and a record long enough compared with the relaxation time (unverified judgement, P-28 to P-30; [C-004] defines contrast through the coherence factor).

**Assessment.** Gap. The speckle contrast is below 1.2 % (SM Fig. 9, beta = 0.003-0.012; raw g2 - 1 about 0.005 at 100 K), the slow times at 100 K (0.9-3 x 10^3 s) equal or exceed the 1800 s record, no flux, dose or heating estimate is given and no stability control is shown; the long equilibration time before acquisition is a sound practice. The set of temperatures with usable (1 2 0) dynamics is a single one (100 K).

**Claims affected.** D-02, D-03, D-05, D-08, D-10, E-01, E-06, E-07.

**What would close it.** A static-peak control, dose-dependence, a longer record, and contrast reported per temperature.

## Topic 5: XPCS data processing and fitting

**What the paper does.** SM Sec. I: scikit-beam multi-tau; high-pass filter of the time-averaged image to estimate and subtract an incoherent background, shift by the minimum, percentile ROIs (85-98); g2 converted to an ISF with a baseline set to 1 when no plateau is reached; double stretched exponential for the (1 2 0), single for the (3 2 -4).

**What standard practice requires.** Each step is described and its influence on the shape parameter is shown; raw and processed data side by side [P-9 to P-11].

**Assessment.** Mixed. Sound: raw g2 curves are shown for all temperatures and for the (1 2 0) at 100, 200 and 205 K (SM Figs. 7-9), and the fit parameters with uncertainties are printed in SM Fig. 11 and agree with Fig. 4i,j (217.5, 361.3, 399.7, 658.5 s and gamma 1.95, 1.97, 1.72, 2.09). Gaps: the baseline offsets of up to 0.09 in g2 (D-01) are unexplained, the main text's baseline statement does not match the values used for the (3 2 -4), the (1 2 0) fit with five free parameters is not compared with a one-channel fit and the ROIs (Q1-Q3) are adjacent windows across a profile whose components overlap. SM Fig. 9's caption contains "Fig. ??".

**Claims affected.** D-01, D-02, D-03, D-05, D-08.

**What would close it.** Re-extraction of gamma and tau_F across a range of baselines, ROI widths and fit models.

## Topic 6: Theoretical framework (Landau, linear response, soft-matter model)

**What the paper does.** Landau free energy (Sec. III, SM Sec. II), spin-lattice cross-correlation by linear response (Eq. 4, SM Sec. III), and a Cipelletti-Bouchaud-type compressed-exponential picture (Sec. V.1).

**What standard practice requires.** A model used to interpret a shape makes a prediction (exponent, timescale, q-dependence) to compare with data [C-005].

**Assessment.** Sound for the Landau derivation at mean field (SM Eqs. 2-14); gap for the rest. Eq. 4 is a generic cross-correlation result and does not connect to the ISF; the statement that g = 0 forces gamma = 1 is not derived; the soft-matter model predicts 3/2, 5/4 and 1 in different regimes with q-dependence [C-005], while the data show 1.3-2.4.

**Claims affected.** C-01, E-02, E-03, E-04, E-05, E-06, E-09.

**What would close it.** A quantitative prediction from the model, with the q-dependence of tau_F measured.

## Topic 7: Samples, replication and statistics

**What the paper does.** One flux-grown batch; one crystal (RXD/XPCS) and one ground powder; no replicate crystals, repeated temperature cycles or independent runs; fit uncertainties in two tables.

**What standard practice requires.** The sample (stoichiometry, mosaic, size, thermometry) is characterised, and reproducibility across crystals or cycles is shown for exponents (P-20, P-21).

**Assessment.** Gap. Crystal size, mosaic, Sr/Ir ratio, oxygen content and thermometry are not given; the rotation fit has no data uncertainties; the main exponent comparisons are between values whose uncertainties overlap several universality classes.

**Claims affected.** A-05, B-03, B-05, C-06, C-07.

**What would close it.** Characterisation of the crystal, a second crystal or a temperature cycle, and uncertainty-based comparisons.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** A 13-page supplementary file is available (ancillary file on arXiv). There is no data or code availability statement.

**What standard practice requires.** A repository or stated reason for the data behind the main results, and analysis described well enough to repeat (P-1, P-2).

**Assessment.** Gap with sound elements. The supplement provides derivations, raw g2 and a Rietveld table, which is valuable. The raw detector images and time series, the refinement files and the processing code are not available; a few cross-references in the SM are broken ("Fig. ??") or point to the wrong figure (SM Fig. S6 for the 100 K data; "relative to SM Fig. 3" in SM Fig. 3's own caption).

**Claims affected.** all (reproducibility).

**What would close it.** A data-availability statement and deposit of the speckle time series and refinements.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 2, 5, 8; B-02 |
| P-3 | Uncertainty on headline quantities | departs | B-01, B-06, B-09; C-04, C-07; Topic 7 |
| P-4 | Uncertainty carried into derived quantities | departs | C-04; D-01 |
| P-5 | Instrument calibration described | not enough detail to tell | Topic 4; SM Figs. 2-3 give Ir L3 edge energies of 11.218 and 11.229 keV and attribute the shift to monochromator calibration; no calibration detail is given |
| P-6 | Control where effect should be absent | departs | C-05, C-08, D-05, E-01, E-07 |
| P-7 | Protection against expectation | not applicable | single-sample physics; fit-window choices covered under P-22 |
| P-8 | Alternatives tested by measurement | departs | A-03, D-03, D-05, E-01, E-08 |
| P-9 | Processing steps described | departs | B-02, D-01; Topic 5 |
| P-10 | Unprocessed data shown | complies | SM Figs. 4, 7-9; D-02 |
| P-11 | Robustness to processing choices | departs | B-02, C-05, D-01 |
| P-12 | Evidence strong enough for tier-3 claims | departs | D-03, E-06, E-07, E-08, E-09 |
| P-13 | Independent lines of evidence | departs | C-08, D-03, E-07 (dynamics rest on one technique; structure on powder only) |
| P-14 | Conclusions match results | departs | E-07, E-08, E-09, D-10 |
| P-15 | Values beyond established limits | departs | gamma up to 2.4 and rotation values below the neutron value (C-04, D-05, E-05) |
| P-16 | Same quantity, same value | departs | B-01 (TN 240/244; T3D 225/226/227/210), D-01 (g infinity) |
| P-17 | Derived numbers recomputable | departs | C-04 (Table I against Fig. 3); B-01 |
| P-18 | Figures show what text says | departs | C-07 (Fig. 3c ordinate), C-10 (caption), B-09 |
| P-19 | Separate panels show separate data | complies | Fig. 4e-g against SM Fig. 7; Fig. 4h,i,j against SM Figs. 9, 11 (values agree); no duplicated panels found |
| P-20 | Sample size, unit of replication | departs | Topic 7; A-05 |
| P-21 | Effect sizes with uncertainties | departs | B-03, B-04, B-05, C-06, C-07 |
| P-22 | Analysis choices disclosed | departs | B-02 (window and subtraction), C-05, D-03 (ROIs) |
| P-23 | Scatter fits the measurement | departs | C-03, C-04, C-07, C-10 (Fig. 3 scatter against claims); the (3 2 -4) ISF are smooth |
| P-24 | Fits in the critical region, sensitivity to TN | departs | B-02, B-03, C-06 |
| P-25 | Universality benchmarks correct | departs | B-04 (0.26 against 0.231) |
| P-26 | Rotation from X-ray powder with uncertainty, neutron-compatible | departs | C-04 |
| P-27 | Rietveld quality | departs | A-01, C-04 (Rwp, GOF, Uiso) |
| P-28 | g2 contrast and baseline shown, sensitivity tested | departs | D-01 |
| P-29 | Relaxation times inside window | departs | D-02 (slow times 0.9-3 x 10^3 s), D-08 |
| P-30 | Set-up stability tested | departs | D-03, D-05, E-01 |
| P-31 | Two-channel fit justified | departs | D-02 |
| P-32 | Soft-matter model applied in its regime | departs | E-05 |

## Effect on verdicts

No verdict changed.
