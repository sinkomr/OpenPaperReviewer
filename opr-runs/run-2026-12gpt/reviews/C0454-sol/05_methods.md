# Methods audit

Checks below are independent calculations and static inspection of deposited material [C-054]. External papers set comparison questions. Algebraic consistency is assessed from the displayed assumptions.

## Topic 1: Device geometry and operating point

**What the paper does.** A1–3, Figs. 2, 5, 9 and 10 distinguish the fabricated SQUID from three simulated resonators. Shielding, gain, net coupling and bare lifetimes are specified.

**What standard practice requires.** Use independent parity in the symmetric limit and check extra modes and junction imbalance [C-024] [C-029]. The frequency ratio should be stated numerically for comparison with [C-028].

**Assessment.** Gap. The coupling product gives a consistent shift, though its geometric factors have a normalization ambiguity. C7 with the total inductance inferred from Table II gives about .116 rad. The printed product uses .09 rad. The squared discrepancy matters for inferred occupation if a different convention is used. At 8.054/1.972≈4.08 the line mode is well separated from the first transition, yet the calculated package mode near 16 GHz lies near twice the drive. No coupling to that mode has been established. Junction asymmetry is bounded at .03 while C4 uses ideal symmetry and examples through .02.

**Claims affected.** A-08, A-09, A-10, A-11, A-12, A-18, C-05, C-23.

**What would close it.** Publish the field normalization, measured mode survey and leakage sensitivity through the asymmetry bound.

## Topic 2: Effective potential and charge gaps

**What the paper does.** B1–B13 average the phase drive. C4 compares the zero-bias model with periodic evolution, including a higher-order term. Figs. 2 and 13 expose charge and finite-frequency corrections.

**What standard practice requires.** Track cycle means separately from the exact generator [C-030]. Keep offset charge in the kinetic term [C-033]. Check what freezes when a linear inductance remains [C-034].

**Assessment.** Gap. In the charge basis the off-diagonal elements are −EJ J0/2. Multiplication by (−1)^N maps one sign into the other. At the leading root the charging parabola gives gaps of 412, 206 and 0 MHz at offset 0, .25 and .5. The average over uniform charge is 206 MHz. At zero charge the first excited pair is degenerate in this limit. The residual term in C12 connects them by EJ2/2 each way. Inserting J2≈.43175 and J4≈.06475 gives a weighted square sum .18746 and coefficient 8.11 MHz. The reported 17 MHz resembles twice this quantity. Even a correctly normalized pair term leaves a deep-well condition unsatisfied. B3/B7 should use sine for odd harmonics with the specified sinusoidal drive. For example the linear term of −EJ cos(dc+a sin t) is +EJ a sin(dc) sin t. This leaves the symmetric sweet-spot mean intact. In C3 the static solution survives the erroneous restoring signs. Check both arms directly in C2 before using the fast equation for dynamics.

**Claims affected.** B-02, B-05, B-08, B-14, B-20, B-22, D-07, F-15.

**What would close it.** State the effective-Hamiltonian convention and compare signed Fourier coefficients, rather than just splittings, against the one-period propagator for controlled charge.

**Sign and units check.** Write the oscillatory voltage in energy units as f(t) cos φ with f(t)=−2 EJ Σ J₂ₙ(a) cos(2nωt). A periodic charge shift by the zero-mean primitive of f divided by ℏ, times sin φ, removes the oscillatory potential. Its squared contribution to the charging energy averages to 2 EC (EJ/ℏω)² Σ[J₂ₙ(a)/n]² sin²φ. Thus the leading correction in this gauge has the form K(1−cos 2φ), with K the positive coefficient from C12. The sign follows from the identity for sin² and the choice of phase origin. The energy difference between the two extrema of this term is 2K. A gap alone only tests the magnitude. In B4, B8 and B13 compare absolute energies with ℏ times angular frequencies, or use a single frequency convention throughout.

## Topic 3: Floquet convergence and branch assignment

**What the paper does.** C4 resolves replicas and two small gaps. D2 uses dressed moments in a conditional resonator trajectory. The deposited Figure 4 dressed-state source selects a one-point time grid. Its branch helper stores modes for those times. The array construction selects expectation entry zero [C-054].

**What standard practice requires.** Separate branch tracking from periodic averaging and verify truncation in energy, charge mesh and time [C-018]. A Floquet mode can have periodic micromotion even when its quasienergy is stationary [C-031].

**Assessment.** Gap. C14 integrates over a period. One phase sample cannot test that identity. A model discrepancy of order a few MHz may be invisible on the large plot. I independently propagated the symmetric C11 model at θ=2.4048255577 with EC/h=.103, EJ/h=5.22 and drive 8.054 GHz. I used the instantaneous real tridiagonal matrix on integer charges −K through K and multiplied exact midpoint exponential steps over one cycle. I selected modes with the largest total weight in charges within 1.5 of the offset. At g=0, increasing K and steps from (8,256) through (12,512) to (16,1024) gave 12 gaps of 8.1141, 8.1153 and 8.1156 MHz. The last 01 gaps were 408.021, 206.008 and .00658 MHz at g=0,.25,.5. These are finite-model checks at a specified amplitude. The very small last value cannot establish a measured residual or exclude a shifted exact crossing. The comparison tested low states at the root only.

**Claims affected.** B-12, B-13, B-14, B-15, C-07, E-08, E-17.

**What would close it.** Provide branch-overlap diagnostics and recompute the phase integrals at successively doubled time grids, retaining the near-resonant charge points.

## Topic 4: Microwave transfer and absolute scale

**What the paper does.** E1–4 correct off-resonance power compression and detuning independently before fitting the frequency. Figure 17d converts the corrected variable linearly. The notebook uses the integer-charge result from Fig. 3. Figure 4 uses another spectroscopy acquisition (2066), fixes half charge and refits its scale [C-054].

**What standard practice requires.** Separate the observable frequency from the model used to infer the excitation amplitude. This follows directly from the dependence of E4 on the product of the phase factor and inverse square root of the power conversion. The freezing model in [C-034] supplies an example of that amplitude dependence.

**Assessment.** Gap. The polynomial and measured detuning are useful corrections. At .5 MHz detuning, ν2=1/(1+(.5/1.55)²)=.906. This is large enough to matter. The statement in Fig. 4 source that occupation comes from a separate Stark measurement is consistent with the distinct acquisition. That measurement fits the same J0 form, so it shares model uncertainty. Figure 17 source forces the first nine transfer factors to unity, while the readout notebook interpolates the low end. Inferred coupling uses the low-field shift. At fixed root, a 1% coupling uncertainty alone gives about 2% in photon count. The operations share a Bessel law and device parameters even though the raw measurements differ. The relative position of two features remains informative. A common model error can shift both abscissae.

**Claims affected.** D-02, D-03, D-16, D-17, E-08, E-19, E-22.

**What would close it.** Compare both features in hardware power, repeat with a power meter referenced to the resonator output, and jointly propagate transfer, linewidth, coupling and charge uncertainty.

## Topic 5: Two-tone ridge and missing band

**What the paper does.** Figures 3 and 18 compare digitizer maps with spectra for two charges and a uniform charge mean. In Figure 3 source the amplitude mean is subtracted and a per-block frequency baseline removed. Row minima are taken below .49 and above .61 mW with rolling frequency widths one and three. The readout-axis procedure uses .46 and .67 mW and one and five bins [C-054].

**What standard practice requires.** Check endpoint and charge-mean lines in the charging model [C-033]. Test whether a ridge can be recovered after identical background removal and selection, including the excluded region.

**Assessment.** Gap. A nonmonotone ridge is clear on both sides. The fitted minima are selected outside the very interval needed for a direct zero-frequency inference. Using the Fig. 17 correction near .95, .53 mW corresponds to about 12200 photons. This places the expected minimum inside the exclusion. Subtraction of the amplitude mean can also attenuate a broad, slowly moving feature. Figure 18 replots the same measurement. No independent low-frequency resonance, frequency-dependent noise floor, linewidth model or residual trace is supplied. The manuscript acknowledges sign insensitivity explicitly on p4.

**Archive cross-check.** I obtained the 1317 spectroscopy file from the Figure 3 directory by byte range and verified the ZIP CRC. The file contains averaged signals at 125 powers and 2045 frequencies from 100 to 2144 MHz. I formed the phase from the complex voltages, subtracted each frequency’s mean over amplitude, and then removed each trace’s mean within the eight local-oscillator bands. I repeated with medians, testing centered windows of 1, 3 and 5 bins in each case. The pure frequency index is accurate to one 1 MHz bin for a fixed procedure. Changes with filtering are a larger uncertainty.

| Nominal drive setting in mW | Frequency of minimum, MHz | Interpretation |
|---|---|---|
| .006 | 1954–1955 | low-field line |
| .404 | 742–757 | descending limb |
| .504–.604 | six rows outside the published fit | unstable minima, no continuous track to zero |
| .803 | 856–858 | restored peak |
| 1.300 | 1189–1191 | higher recovered frequency |
| 1.579 | 366, 1207 and 1205 with mean subtraction | individual peak choices depend on smoothing |
| 2.475 | 983–984 | later fall |

The code-equivalent amplitude variable is 10 A² mW for voltage A in volts. A spectroscopic turn survives this test entirely before occupation calibration. At .544 mW the mean-background minima are 1062, 1287 and 1285 MHz for widths 1, 3 and 5. The next row at .564 mW gives 202, 281 and 1238 MHz. These are diagnostic selections inside the mask. No peak significance follows from selecting the most negative bin of a noisy row. These sensitivity checks reuse a single sweep and test processing dependence. They do not provide repeat-measurement uncertainties.

**Claims affected.** D-04, D-05, D-06, D-07, D-10, D-14, D-17, D-18, D-20.

**What would close it.** Release fit masks with physical selection criteria and synthetic peak recovery. Fit only the falling limb and predict the raw-power revival. Probe the center at fixed charge with an independent detector.

**Observable versus fitted scales.** The conversion to photon number in the Fig. 3 cells uses only one of the two fitted offset charges. Archive acquisition 2066 is listed in the Figure 4 tree separately from 1317. A separate input file reduces direct reuse of response noise, while both calibrations infer the root from a common spectral law. The probe range and drive masks above provide a check in instrument units.

## Topic 6: Conditional quadrature and branch identification

**What the paper does.** Figure 14 and D1–2 use a common power-dependent reference. Figure 4 code postselects the preparations, smooths 400-bin IQ maps with width 15 bins and interpolates the ground maxima. Both preparations undergo the same rotation [C-054]. Fig. 15 shows the simulated field during the acquisition window.

**What standard practice requires.** Keep a physical sign reference and distinguish conditional displacement from the state distribution, as required by C15 and the possibility of leakage [C-026] [C-031].

**Assessment.** Gap. For ground mode G and a point Z, the assigned real coordinate after rotation is −Im(ZG*)/abs(G). A common phase cancels algebraically. Conjugating both clouds reverses every signed point while preserving the crossing. A power-dependent shift of the reference mode changes the projection. With an unresolved mixture the measured mode can move between physical branches. The algorithm takes maxima every second amplitude and spline knots every other maximum, so rapid shifts deserve a sensitivity test. The four modeled simulation branches use charge averaging excluding the last grid point, scale 1/450, and a different choice of real axis is acknowledged. The observed relative ordering remains visible on both sides. Resolving a difference of cosine moments is insufficient for phase tomography.

**Scale and timing.** At κ/2π=3.1 MHz the cavity amplitude settling time is 103 ns. The 1400 ns delay is long enough for a linear cavity. The excited-state readout uses a 2.2 µs pulse, while G measures populations after 752 ns and depletion. The projected contrasts before and after the zero use distributions at distinct powers. Absolute phase localization also depends on state identity during the intervening drive.

**Claims affected.** E-04, E-05, E-06, E-07, E-08, E-10, E-13, E-14, E-15.

**What would close it.** Fit all complex shots jointly under both preparations, sweep smoothing and knot spacing, calibrate signed port gain, and validate the branch labels with independent preparation and return.

**Estimator check.** The postselection code chooses ground and excited thresholds near the low-amplitude overlap boundary, targeting a fitted overlap of .002. It conditions on the preparation pulse. Figure 4 uses histograms with a log count floor of 20 and half the global peak as upper limit. These choices help follow faint branches. Report lost fractions versus drive and inspect the tails before the log cutoff. The 29 sampled charges entering the display average cover all except the terminal point of a 30-point grid through .5. The implementation rotates a mean trajectory. Rotation by each charge's reference followed by averaging would yield a different nonlinear statistic. The conditional equation in D5 assumes a fixed branch during the pulse. The full histogram needs separate population dynamics to compare ridge weights.

## Topic 7: Transitions and return probability

**What the paper does.** G compares two thermal cycles with a common rectangular stimulus but differing preparation/readout protocols. Figure 19 groups high-angle outcomes above 3. Figure 12 estimates isolated diabatic passages. D3 discusses background transfers.

**What standard practice requires.** Use local slopes and consistent frequency units [C-045], distinguish bath-mediated and direct pathways [C-016], and characterize parity lifetimes in the actual regime [C-032].

**Assessment.** Gap. At .01 GHz/ns the sweep rate is 10¹⁶ Hz/s. With a gap in Hz the exponent is π² gap²/slope. A .2 MHz gap gives 3.95×10⁻⁵, while a .015 MHz gap gives 2.22×10⁻⁷. Small single-pass mixing is credible despite the cyclic/angular convention in Fig. 12. The 752 ns pulse, return passage and depletion can hide intermediate excitations. Transition 3 is compatible with a defect, but cooling also changes calibration and the bath. Pulse and drive differences confound a pure cooldown effect. Comparison of rectangular-drive final occupation and an integrated shaped-pulse histogram is qualitative.

**Claims affected.** C-04, C-08, C-10, C-13, C-17, F-05, F-07.

**What would close it.** At matched amplitude and charge, independently vary ramp speed and hold time. Add drive-frequency scans and an immediate state probe to identify resonant pathways.

**Comparison specificity.** The external calculation [C-032, p8 and Fig. 4] uses EJ/h=81.6 GHz, EC/h=10 MHz and a 10 GHz drive in its displayed flux example. The charging ratio there is 8160 versus 50.7 here. Attributing population oscillations to parity jumps needs a measured quasiparticle rate. A fixed lifetime of 100 ns over the whole 752 ns drive would yield about 7.5 opportunities for a switch, while a short residence in a narrow power interval gives a much smaller exposure. The drive profile is central to that distinction.

## Topic 8: Assignment, statistics and replication

**What the paper does.** E1 gives thresholding, shot count, optimization and an explicit error decomposition. CD1 and CD2 in G use distinct drives and shot totals. The readout optimization operates at about 5000 photons, far below the crossing.

**What standard practice requires.** Define independent units and distinguish assignment, repeatability, and preservation [C-026]. A frequency sweep on one chip measures within-device behavior.

**Assessment.** Gap. At 50000 independent shots and .011 error the binomial standard deviation is .00047. A nominal 95% interval is about ±.09 percentage points before threshold training or selecting the optimum. With 40000 or 25000 shots even the worst case independent standard error is .0025 or .0032. The large changes in Fig. 19 exceed counting fluctuations. Temporal correlations, classification and slow charge sampling can dominate that precision. Table I implies a thermal excitation fraction 1/(1+exp(94.6/35))=.063. No comparable error budget for the selected population near the crossing is provided.

**Claims affected.** C-06, C-19, F-01, F-02, F-03, F-23, F-24, F-29.

**What would close it.** Repeat with held-out thresholds, block bootstrap by acquisition time and independent devices. Report a final-state check conditioned on each assignment.

**Revision trace.** The independent reduction in Topic 5 strengthens the already positive ridge verdicts D-04 and D-06. It tightens the basis for D-07 without changing that verdict. The Floquet check similarly distinguishes the specific frequency error in B-14 from the qualitative residual gap in B-20.

## Topic 9: Access and reproducibility

**What the paper does.** The public record [C-054] contains the spectroscopy, readout, calibration and leakage notebooks alongside analysis utilities and experimental folders. Appendices A–G describe the procedures in the PDF.

**What standard practice requires.** Link each axis to acquisition identifiers and distinguish the archived branch conventions from equations. P-1 and P-2 require a traceable reconstruction.

**Assessment.** Gap. A public identifier and source access materially improve reproducibility. The Fig. 3 and Fig. 4 single-parameter choices can be inspected. The code also shows choices hidden by the compact presentation, including detector phase processing, spline grids and different power windows. The archive was sampled via byte ranges. The dependency environment, every acquisition script, complete calibration history and integrity of all raw shots remain unaudited. Direct inspection covered the 1317 two-tone file in addition to the software.

**Claims affected.** F-17, D-03, E-04, E-17.

**What would close it.** Supply a run manifest with software versions, expected intermediate arrays, file hashes, fit diagnostics and a single command for each panel.


## Reproduction notes

The independent spectrum script and the charge-propagator check are available as [spectral reduction](../work/raw.py) and [one-period evolution](../work/check_model.py). Inputs are in the working directory. The spectroscopy member retains the HDF5-looking extension used by the archive but has a classic NetCDF version 2 signature, so the independent reader uses scipy.io.netcdf_file. These two checks use fresh code without evaluating archive instructions. The assembled spectroscopy and IQ displays use different records on the same chip. The cross-check on the archive does not constitute a second device replicate.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and script location | departs | claim F-17, Topic 9 |
| P-2 | Notebook end to end traceability | not enough detail to tell | claim F-17, Topic 9 |
| P-3 | Measurement error source disclosure | departs | claim A-10, Topic 1 |
| P-4 | Crossing uncertainty propagation | departs | claim D-02, Topic 4 |
| P-5 | Reference plane and IQ sign | departs | claim E-10, Topic 6 |
| P-6 | Preparation and ground references | complies | claim E-04, Topic 6 |
| P-7 | Sweep masking and order | not enough detail to tell | claim D-17, Topic 5 |
| P-8 | Exclusion of competing mechanisms | departs | claim C-08, Topic 7 |
| P-9 | Software choices reconstructible locally | complies | claim D-03, Topic 5 |
| P-10 | Underlying distributions and records | complies | claim E-04, Topic 9 |
| P-11 | Ground tracking and mask sensitivity | departs | claim E-05, Topic 6 |
| P-12 | Direct evidence for exceptional claims | departs | claim E-14, Topic 6 |
| P-13 | Two probes share amplitude model | departs | claim D-16, Topic 4 |
| P-14 | Conclusion to result traceability | departs | claim F-12, Topic 8 |
| P-15 | Model bounds and reported limits | departs | claim B-14, Topic 2 |
| P-16 | Device identity and cooldown bookkeeping | complies | claim F-05, Topic 8 |
| P-17 | Signs and derived values | departs | claim D-12, Topic 2 |
| P-18 | Axes and reported observations | departs | claim D-07, Topic 5 |
| P-19 | Replots versus independent acquisitions | complies | claim D-10, Topic 5 |
| P-20 | Replication count and sampling unit | not enough detail to tell | claim F-05, Topic 8 |
| P-21 | Intervals on effects and errors | departs | claim F-01, Topic 8 |
| P-22 | Mask and stopping disclosure | not enough detail to tell | claim D-17, Topic 5 |
| P-23 | Scatter against noise floors | not enough detail to tell | claim C-06, Topic 8 |
| P-24 | Basis and cycle convergence | departs | claim E-17, Topic 3 |
| P-25 | Imbalance and auxiliary pathways | departs | claim C-05, Topic 1 |
| P-26 | Offset dependent surviving gaps | complies | claim B-22, Topic 2 |
| P-27 | Independent amplitude axis check | departs | claim D-02, Topic 4 |
| P-28 | Assignment versus state preservation | departs | claim F-02, Topic 8 |
| P-29 | Sign and well translation | departs | claim E-14, Topic 6 |
| P-30 | Local speed and return | departs | claim C-04, Topic 7 |
| P-31 | Leakage pathway identification | departs | claim C-13, Topic 7 |
| P-32 | Drive convention and correction | departs | claim B-14, Topic 2 |
| P-33 | Protection depth and leakage | departs | claim F-16, Topic 2 |

## Effect on verdicts

No verdict changed.
