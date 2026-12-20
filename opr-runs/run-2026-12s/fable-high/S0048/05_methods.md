# Phase 5: Methods deep-dive

## Topic 1: Temperature-dependent Raman of bulk CrPS4: spectra, peak fits and baselines

**What the paper does.** Spectra at about 28 temperatures from 4 to 300 K (Fig. S4), every 20 K above 100 K and more densely below. Peaks are fitted with Lorentzians (p. 5). Frequencies and widths are compared with curves described as Eq. 1 and 2 (p. 5); the difference is fitted with Eq. 3 to give the constants of Table 1 (p. 6, Fig. S6). No fit parameter, range or uncertainty is reported.

**What standard practice requires.** A decay-model baseline with the phonon's own frequency in the Bose factor, the same for frequency and width, with parameters and fit range reported (P-22; form taken from the paper's Eq. 1–2, source [C-007] read as abstract). A subtraction of the shift caused by thermal expansion where the lattice is known to be anomalous: Fąs et al. compute Raman shifts from measured lattice parameters and find those above TN "primarily of structural origin" [C-002] (P-23). A test of magnetic origin, by field or against measured correlations [C-001] (P-24).

**Assessment.** Sound in part, with a gap. Sound: the raw spectra are shown; the temperature grid is dense below 100 K; the anomalies in B1, B2 and B3 are a softening on cooling, which no baseline can create; modes close in frequency behave differently, which rules out drift of the frequency scale; and the TN feature appears at the magnetometric TN, so the thermometry at the laser spot is good to a few kelvin. Gap: the baselines of the low-frequency modes are not the stated model (for B1 the curve needs ω ≈ 1360 cm⁻¹ in Eq. 1 while the width curve needs ω ≈ 86 cm⁻¹ and an added constant); the fits of Fig. S6 use a characteristic temperature near 100 K where Eq. 3 has TN; the lattice contribution is not subtracted; and no field is applied. The size and onset of every deviation, and hence Table 1, inherit these choices.

**Claims affected.** B-03, B-04, B-05, B-07, B-09, B-10, B-11.

**What would close it.** A table of fit parameters per mode with ω fixed; residuals for all 19 modes; the quasi-harmonic shift computed from lattice parameters measured on these crystals; spectra in a magnetic field between 50 and 150 K.

## Topic 2: Raman precision, resolution and calibration

**What the paper does.** Bulk: 632.8 nm, 1800 g/mm, "overall spectral resolution of ~1 cm-1", 3–4 mW (p. 3). Heterostructure: 532 nm, 2400 g/mm, power not stated. Error bars on positions are about ±0.02 cm⁻¹ (bulk B1) and ±0.05–0.2 cm⁻¹ (In2Se3). No calibration procedure or reference line is described.

**What standard practice requires.** A statement of how the frequency scale was fixed for each spectrum, the instrument function, and widths deconvolved where they approach the resolution (P-5, P-25; no benchmark source was opened for this item, so it is a judgement).

**Assessment.** Gap. For the bulk frequency anomalies the gap is harmless, for the reasons in Topic 1. It matters in two places. The B1, B3 and B4 widths (0.56–1.2 cm⁻¹) are at or below the stated resolution, so changes of 0.1–0.2 cm⁻¹ cannot be read as changes of phonon lifetime (B-07). And the In2Se3 effects are 0.1–0.3 cm⁻¹ differences between separate spots or between data and a curve, the regime where spot-to-spot repeatability, local heating and calibration decide the answer (E-04, E-06).

**Claims affected.** B-07, E-03, E-04, E-06.

**What would close it.** The measured instrument function; a reference line recorded with each spectrum; a laser-power series on the flake.

## Topic 3: Magnetometry and the Curie–Weiss analysis

**What the paper does.** χ(T) at 100 Oe (zero-field-cooled) and 2 T with H ⊥ c, 4–300 K, in emu g⁻¹ Oe⁻¹; a straight line through 1/χ at high temperature; T* is where the data leave the line (Fig. 1f, Fig. S3).

**What standard practice requires.** The fit range, Weiss temperature and effective moment, compared with the free ion and with earlier work (P-26): Pei et al. give C = 4.13–4.23 emu K mol⁻¹ and the spin-only 3.87 μB [C-004]; Fąs et al. give θ = 40.0 ± 0.3 K with Curie–Weiss behaviour above 60 K [C-002].

**Assessment.** Sound in part, with a gap. Sound: two fields that differ by a factor 200 give the same χ above TN, which excludes a ferromagnetic impurity; TN agrees with the literature. Gap: none of the fit quantities is reported; the plotted scale gives C = 0.11 emu K mol⁻¹ (μeff = 0.94 μB), about 17 times below the spin-only value, which suggests a normalisation problem that the paper does not mention; and the departure from the line is gradual, so T* from this figure is good to perhaps ±20 K and depends on the fit window.

**Claims affected.** A-05, A-06, A-07.

**What would close it.** Fit parameters, sample mass, and residuals for several fit windows.

## Topic 4: Resistance and photoconductivity

**What the paper does.** Four-probe resistance on cooling at 0.1 µA (Fig. 4a); two-probe I–V between ±10 V in the dark and under 2 mW of 632.8 nm light at 12 temperatures (Fig. S7), from which the difference at −10 V is plotted (Fig. 4b).

**What standard practice requires.** Evidence that the measured resistance is the sample's: ohmic contacts, geometry, the limits of the source and voltmeter, and agreement with earlier activated behaviour (P-28); Pei et al. report Ea ≈ 0.166 eV from 175 to 300 K [C-004]. For a feature at a given temperature: warming as well as cooling, a second device, and a grid that resolves it (P-18).

**Assessment.** Gap. The photocurrent bookkeeping is sound: Fig. 4(b) reproduces from Fig. S7 (1.16, 4.58 and 3.71 × 10⁻⁵ A at 5, 150 and 300 K). But the resistance changes sixteen times less between 270 and 175 K than the cited activation energy implies, saturates at 13.6 MΩ below 45 K, and the two-probe I–V curves are non-linear at every temperature. Nothing shows the plateau near 135 K or the low-temperature saturation to be intrinsic. The photocurrent series has no point between 100 and 150 K.

**Claims affected.** C-02, C-03, C-04, C-05, C-06, C-07.

**What would close it.** Contact geometry and I–V linearity at the measuring current, a warming sweep and a second sample, an Arrhenius plot, and a 5–10 K grid from 80 to 180 K.

## Topic 5: Photoluminescence and the Huang–Rhys analysis

**What the paper does.** PL at 11 or more temperatures between 4 and 300 K, detected "from 1.24 eV upwards"; spectra "fitted using a Gaussian function"; S taken as the intensity ratio of the "0-1" and "0-0" components (p. 10, Fig. 5). There is no methods paragraph for PL: excitation, power, detector, response correction and sample are not given.

**What standard practice requires.** That the emitting state be the same wherever S is compared, and that the detector response be corrected (P-27): Kim et al. show that the emission changes from phosphorescence to fluorescence between about 100 and 150 K and that a silicon detector distorts the band below about 1.3 eV [C-003]. One fit model at all temperatures (P-10, P-20).

**Assessment.** Gap. The raw spectra are shown (Fig. S11) and the low-temperature progression is clear. But the 300 K fit has two components 87 meV apart while the 120 K fit has four or more 29 meV apart, so S is not one quantity across the step at 140–170 K; the spectra are cut where the high-temperature band is still strong; and the known change of emitting state is not considered.

**Claims affected.** D-01, D-03, D-04, D-05, D-06, D-07.

**What would close it.** A PL methods paragraph; response-corrected spectra to 1.0 eV; one fit model with fixed spacing; lifetime-resolved spectra separating the two emitting states.

## Topic 6: The heterostructure and its control

**What the paper does.** One CrPS4 flake (~42 nm) with one In2Se3 flake (~96 nm) placed on it; Raman at one overlap spot and one isolated In2Se3 spot from 10 to 300 K; each data set fitted with its own baseline (Figs. 6–8, S9, S10).

**What standard practice requires.** A control that differs from the sample only in the variable of interest and is analysed identically; replication on more than one flake or spot; an argument that the probed volume includes the interface (P-6, P-29; logic, no benchmark source).

**Assessment.** Sound in design, with a gap in analysis. Measuring isolated In2Se3 on the same flake in the same cool-down is the right control, and the raw spectra are shown. The gap is that the baselines of the control and the heterostructure are placed differently and their fit ranges are not reported: the control curves pass through the low-temperature points while the heterostructure curves lie below every point under 110 K. Compared directly, the two sets of widths agree within error bars at and below T* (mean differences +0.05 ± 0.07 and +0.11 ± 0.23 cm⁻¹), for the 104 cm⁻¹ mode at all temperatures, and the low-temperature frequencies agree to 0.05 cm⁻¹ in the mean for two of three modes. The 90 cm⁻¹ mode is offset by 0.2–0.6 cm⁻¹ at all temperatures and is broader above 150 K in the heterostructure, with no feature at TN or T*. One flake pair and one spot were measured; the layer order and thickness leave open how much of the signal comes from near the interface; the laser power is not given.

**Claims affected.** E-04, E-06, E-07, E-08, E-09.

**What would close it.** Both data sets on common axes with one baseline procedure; a thickness series of In2Se3 including few-layer flakes; more than one heterostructure.

## Topic 7: Consistency between techniques: is T* one temperature?

**What the paper does.** It identifies T* in six observables and treats them as one temperature, "(~120 K)" in the abstract and "120–140 K" in the Introduction.

**What standard practice requires.** The same value, within stated uncertainties, wherever a characteristic temperature is invoked (P-14), and independent lines of evidence that fail in different ways (P-11).

**Assessment.** Gap. The markers are at 120 K (Raman, Figs. 2 and 3; grid 20 K), about 120 K (1/χ, gradual), 135 K (resistance plateau centre), 150 K (photocurrent, between points at 100 and 200 K), 140–170 K (step in S) and 110 K (Fig. 8). The spread is 110–170 K and no uncertainty is attached to any value. The samples are also not tied together: the paper does not say whether one crystal served for all measurements. The XAS comparison uses one temperature on each side of T* and so cannot locate anything (D-09). What is sound: the Raman and susceptibility features do fall in the range where independent work finds short-range correlations [C-001] and a b-axis minimum [C-002].

**Claims affected.** A-06, B-08, C-05, D-05, D-09, F-01, F-02.

**What would close it.** T* with an uncertainty from each probe on a common fine grid, on identified crystals, plus one thermodynamic measurement.

## Topic 8: Replication, uncertainties and statistics

**What the paper does.** One sample, device or flake per measurement, as far as can be told; error bars on fitted Raman positions and widths only; no uncertainty on TN, T*, Table 1, S, the 29 meV spacing or the thicknesses; deviations judged by eye against fitted curves.

**What standard practice requires.** The number of independent samples (P-18); uncertainties on quoted quantities and their propagation (P-3, P-4); conclusions from effect sizes with uncertainties (P-19).

**Assessment.** Gap. For the bulk frequency anomalies the effects (0.3–3.8 cm⁻¹) are many times the error bars and the missing statistics are a Minor matter. For the In2Se3 results the effects are the size of the error bars, and the conclusion depends on exactly the precision that is not analysed. The scatter of all data sets is in keeping with their error bars; no data set looks smoother than its measurement allows, and panels presented as separate measurements show different noise (P-17, P-21).

**Claims affected.** B-09, C-06, D-03, E-06, E-07.

**What would close it.** Residual plots with uncertainties, and a statement of how many crystals, devices and flakes were measured.

## Topic 9: Availability of data, code and analysis detail

**What the paper does.** No data or code statement. The supplementary information is in the PDF and is complete. Analysis parameters are not reported (Topics 1, 3, 5).

**What standard practice requires.** Data for the main results in a repository, or a reason they cannot be shared, and an analysis described well enough to repeat (P-1, P-2).

**Assessment.** Gap. Several findings of this review had to be obtained by digitising figures because fitted values are not tabulated.

**Claims affected.** B-04, B-09, D-05, E-07 (as limits on what a reader can check).

**What would close it.** The peak-fit tables behind Figs. 2, 3, 5(f), 7, 8, S5 and S6, and the fit parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Analysis repeatable from description | departs | claims A-06, B-04, B-09, D-05; Topics 1, 3, 5, 9 |
| P-3 | Uncertainties stated | departs | claims A-06, B-09, D-03, E-03; Topic 8 |
| P-4 | Uncertainties carried through | departs | claim B-09; Topic 8 |
| P-5 | Calibration described | not enough detail to tell | claims B-07, D-05, D-09; Topics 2, 5 |
| P-6 | Control comparison present and clean | departs | claims B-06, E-05, E-07; Topic 6 |
| P-7 | Alternatives tested by measurement | departs | claims A-07, B-11, B-16, C-03, D-06, E-04, E-08, F-02 |
| P-8 | Processing steps described | departs | claims B-04, D-05, D-09; Topics 1, 5 |
| P-9 | Unprocessed data shown | complies | Figs. S4, S7, S10, S11; Topics 1, 5, 6 |
| P-10 | Robust to processing choices | departs | claims A-06, D-05, E-06, E-07; Topics 3, 5, 6 |
| P-11 | Independent lines of evidence | departs | claims B-08, F-01, F-02, E-08; Topic 7 |
| P-12 | Conclusions match results | departs | claims B-15, E-09, F-01, F-02, F-03 |
| P-13 | Values beyond established limits | departs | claims A-06 (χ scale), B-07 (widths below resolution), C-03 (weak R(T)) |
| P-14 | Same values everywhere | departs | claims C-05, D-04, F-01; Topic 7 |
| P-15 | Numbers recomputable | complies | claims A-03, B-09, C-06 |
| P-16 | Figures show what the text says | departs | claims B-05, B-06, E-07 |
| P-17 | Separate measurements, separate data | complies | Topic 8 |
| P-18 | Number of independent samples | departs | claims C-02, C-05, E-04, E-08; Topic 8 |
| P-19 | Effect sizes with uncertainties | departs | claims C-06, D-09, E-06, E-07; Topic 8 |
| P-20 | Analysis choices disclosed | departs | claims B-05, B-06, D-05, E-07 |
| P-21 | Scatter fits the measurement | complies | claim E-06; Topic 8 |
| P-22 | Anharmonic baseline is the stated model | departs | claim B-04; Topic 1 |
| P-23 | Thermal-expansion shift separated | departs | claims B-08, B-11; Topic 1 |
| P-24 | Magnetic origin tested | departs | claims B-11, B-12; Topic 1 |
| P-25 | Shifts exceed resolution and repeatability | departs | claims B-03 (met), B-07, E-04, E-06 (not met); Topic 2 |
| P-26 | Curie–Weiss parameters reported and compared | departs | claim A-06; Topic 3 |
| P-27 | Same emitting state; detector response | departs | claims D-01, D-05, D-06; Topic 5 |
| P-28 | Resistance shown intrinsic | departs | claims C-03, C-05; Topic 4 |
| P-29 | Control analysed identically; replication; probed depth | departs | claims E-07, E-08; Topic 6 |

## Effect on verdicts

No verdict changed. The methods topics restate, as properties of the whole analysis, the findings already recorded in the Phase 3 blocks; none of them adds a problem that a claim block had not weighed, and none removes one.
