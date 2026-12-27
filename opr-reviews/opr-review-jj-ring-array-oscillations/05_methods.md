# Phase 5: Methods deep-dive

## Topic 1: Critical-current and period extraction

**What the paper does.** Ic(B) is extracted from averaged oscilloscope IV traces (Sec. IV; Fig. 3b; Fig. S7), or from a histogram recording for one device (Fig. S7c). dV/dI maps are numerically differentiated and smoothed over 5 points in current (App. H). ΔB per device is printed as an inset (Fig. S7) and plotted in Fig. 3(c).

**What standard practice requires.** The Ic criterion (voltage threshold), the averaging, and the method and uncertainty of the period extraction (peak spacing, Fourier transform or fit) should be stated so that the numbers can be repeated (C-PROCESSING 1, C-UNCERTAINTY 1).

**Assessment.** Gap. The Ic criterion and the period-extraction method are not stated, and no ΔB carries an uncertainty. For the clearest traces (Fig. S7h, S11a) the period can be read reliably by eye (≈0.44 G; 0.128 G recomputed from labelled positions), so the large effects (D-02) do not depend on the method. For the TI traces with few, low-contrast oscillations (Fig. S7a, b, d, e, i) the method matters, and the per-device values disagree between Fig. S7 and Fig. 3(c) (D-07).

**Claims affected.** D-02, D-07, D-08, F-01.

**What would close it.** The Ic threshold, the extraction method, the number of periods used and an uncertainty for each ΔB, in a per-device table.

## Topic 2: Magnetic field at the sample

**What the paper does.** The magnet is driven by a Keithley 2400 for resolution (Sec. IV). The plaquette features at f = 1 and 2 fall on the predicted Φ0/a² fields (Fig. 3a). Central maxima are offset from zero by up to ≈2 G (Fig. S11a: −1.67 G; Fig. S7 and S8 panels).

**What standard practice requires.** A field calibration and a statement on remanent field and sweep direction for near-zero-field data (T-SAMPLE-ENVIRONMENT 1, 3).

**Assessment.** Sound for the scale: the f = 1, 2 agreement (C-03) calibrates the field to a few percent, which is enough for every comparison in the paper. Gap for offsets: the remanent offset is not discussed and the sweep direction is not stated; this does not affect period values.

**Claims affected.** C-03 (supports it), D-02, D-10 (no effect on periods).

**What would close it.** A statement of the remanent offset and the sweep direction for each data set.

## Topic 3: RCSJ simulations as evidence

**What the paper does.** pyJJAsim (the package description lists placing vortices at chosen faces and maximising the stable current, [C-005]) with βL = 0 unless stated and identical junctions; exhaustive configurations for small arrays (Fig. 2) and hole-only configurations for large arrays (Figs. S1, S10, S11b). In Fig. 3(b) the simulation field axis is rescaled by an unstated factor.

**What standard practice requires.** A simulation used to interpret data should be validated where the inferred quantity does not matter and its approximations treated as systematic (T-MONTE-CARLO-INFERENCE 1); the rescaling of a model to fit data should be stated (T-MODEL-FITTING 6).

**Assessment.** Sound as a qualitative tool: the simulations reproduce the hole-related oscillations, their confinement to a field window, and the plaquette crossover in small arrays (Group A). Gap in use: the simulated periods for the measured geometries (Fig. S10: ≈1.3 M²; Fig. S11b: ≈1.0 M²) are not compared with the analytic Eq. 1 (≈2.2 M² and 1.5 M²), with which they disagree, and the rescaling factor in Fig. 3(b), which measures the size of the disagreement between simulation and experiment, is not given.

**Claims affected.** D-01, D-03, D-04, D-06.

**What would close it.** The rescaling factor of Fig. 3(b), and a table of simulated vs Eq. 1 vs measured periods for every geometry.

## Topic 4: Consistency between the analytic, numerical and geometric estimates of the area

**What the paper does.** Three independent routes to the period exist in the paper: the analytic Neff (App. D), the RCSJ simulations (App. B, J, K), and the geometric flux-focusing construction (App. E.2) plus the COMSOL field map (App. E.1).

**What standard practice requires.** Where several routes estimate the same quantity, they should agree or the difference should be explained (C-EVIDENCE 2, C-CONSISTENCY 1).

**Assessment.** Gap. The analytic Neff gives an effective area 1.5–2× the RCSJ result for the same model (D-04); the geometric Aff (implied ≈370 a² for M = 20) has unstated inputs (L, W, α) and is not compared with the COMSOL map, which is shown only as a colour scale. The agreement in Fig. 3(c) therefore rests on combining the analytic Aeff with an unreproducible Aff.

**Claims affected.** D-03, D-04, D-05, D-06, D-07, D-09.

**What would close it.** Aff from the COMSOL field integrated over the loop, compared with Eq. S3 for stated L, W, α; Aeff from the RCSJ simulation compared with Eq. 1.

## Topic 5: Device series, selection and reporting

**What the paper does.** "Many different devices" were measured (Sec. V); nine are shown in Figs. S6–S8 and one more in Fig. S11. Fig. 3(c) plots a series with R = 10.

**What standard practice requires.** The number made, measured and showing the effect; how shown devices were chosen; every plotted value traceable to a device (T-REPRODUCIBILITY-ACROSS-SAMPLES 1, C-STATISTICS 1, 3).

**Assessment.** Gap. Totals are not given, and Fig. 3(c) does not match Fig. S7: an M = 16 device is missing, the M = 18 and M = 24 values differ, and an M = 50 point appears although Fig. S7(g) reports no oscillations (D-07). The paper is open about disordered devices and shows SEM images for all of them, which is good practice.

**Claims affected.** D-07, D-08, D-11.

**What would close it.** A device table: film, N, M, SEM condition, T, Ic, ΔB (± uncertainty), predicted ΔB, and whether the device appears in each figure.

## Topic 6: Fabrication and disorder

**What the paper does.** Nb islands on BST (MBE, 10 nm) or Au (~110 nm) by e-beam lithography and lift-off (Sec. II); SEM of all devices (Fig. S6), noting two severely disordered devices.

**What standard practice requires.** Characterisation of the film and of the junction parameters (Ic spread, normal resistance) that enter the model.

**Assessment.** Sound for geometry (SEM for every device). Gap for junction parameters: no junction Ic, normal-state resistance or spread is given, which leaves βL (B-03) and the homogeneous-junction assumption of the simulations untested. The BST composition and surface-state character are deferred to Ref. [19] (record checked, not read).

**Claims affected.** B-03, E-04, E-09, F-01.

**What would close it.** Junction Ic and RN per device (or from test junctions on the same chip), and evidence that the BST surface under Nb is in the topological regime.

## Topic 7: Temperature and heating

**What the paper does.** TI devices at ~30 mK (base), Au devices at 0.5–1 K "to reduce the critical current of the devices to tolerable current bias limits based on the available cooling power and heating of the RC-filters" (Sec. IV). Bias is a 17 Hz sawtooth.

**What standard practice requires.** The sample temperature and evidence that self-heating at the bias used does not change the result (T-CRYOGENICS-THERMOMETRY 2, 3; T-TRANSPORT 6).

**Assessment.** Gap, minor for the periods (a period does not depend on modest heating) but relevant to the intermediate-regime switching features in the Au devices, where currents of 0.4–0.6 mA are switched (E-09). The paper itself mentions filter heating as a constraint.

**Claims affected.** E-06, E-09.

**What would close it.** IV curves in both sweep directions showing hysteresis or its absence, and a check of the intermediate-field features at a lower sweep rate or temperature.

## Topic 8: Availability of data and code

**What the paper does.** Code: pyJJAsim repositories (original and modified fork) are given [20], [S7]. Data: no statement. COMSOL model and analysis scripts: not provided.

**What standard practice requires.** Data for the main results in a repository; code sufficient to repeat the numbers (C-AVAILABILITY 1, 2).

**Assessment.** Sound for simulation code (named and public); gap for data and analysis (ΔB extraction, Aff inputs).

**Claims affected.** D-06, D-07.

**What would close it.** A data deposit with the Ic(B) traces and the scripts and parameters that produce Fig. 3(c).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Code / analysis detail | departs | Topic 8; D-06 |
| P-3 | Uncertainty stated | departs | Topic 1; D-02, D-06, D-07 |
| P-4 | Uncertainty propagated to prediction | departs | D-06; Topic 4 |
| P-5 | Field calibration | complies | Topic 2; C-03 |
| P-6 | Control where effect absent | complies | Au reference devices; F-01 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 5 |
| P-8 | Alternatives tested | departs | D-03, E-02, E-09 |
| P-9 | Processing steps described | departs | Topic 1 |
| P-10 | Unprocessed data shown | complies | Figs. S7, S8 show Ic(B) and maps per device |
| P-11 | Robustness to processing | not enough detail to tell | Topic 1 |
| P-12 | Evidence vs claim size | not applicable | no tier-3 claims |
| P-13 | Independent lines of evidence | departs | D-04; Topic 4 |
| P-14 | Conclusions matched to results | departs | F-01, F-02, E-09 |
| P-15 | Values beyond limits | not applicable | none found |
| P-16 | Same value throughout | departs | D-05, D-07, D-08; B-01 (digitiser name); App. I "2 pH" reference |
| P-17 | Recomputable numbers | departs | C-02, D-02 agree; D-05, B-03 do not |
| P-18 | Figures show what text says | departs | C-01, D-07 |
| P-19 | Separate measurements, separate data | complies | Fig. 4 and Fig. S8 repeat the same devices and are labelled so (S6–S8 captions) |
| P-20 | Number of devices stated | departs | Topic 5 |
| P-21 | Effect sizes with uncertainties | departs | D-06, D-07 |
| P-22 | Selection and exclusion disclosed | departs | D-07 (M = 16, M = 50), D-11 |
| P-23 | Scatter vs measurement | not enough detail to tell | D-07 (no error bars) |
| P-24 | Terminal configuration | complies | Fig. 1(b) labels I+, I−, V+, V− |
| P-25 | Excitation, heating | not enough detail to tell | Topic 7 |
| P-26 | Period vs enclosed area | departs | D-02 to D-07 |
| P-27 | Simulation validated | departs | Topic 3; D-04 |
| P-28 | Flux-focusing derivation consistent | departs | D-06, D-09; Topic 4 |
| P-29 | Fit/rescaling stated | departs | Fig. 3(b) rescaling; Fig. 3(c) guide described inconsistently in text and caption |
| P-30 | Yield and representativeness | departs | D-11; Topic 5 |
| P-31 | Variation related to sample properties | complies | SEM per device, disorder named (D-08, E-05) |
| P-32 | Field at sample, remanence | not enough detail to tell | Topic 2 |
| P-33 | Sweep direction, hysteresis | not enough detail to tell | Topic 7 |
| P-34 | Thermometry, electron temperature | not enough detail to tell | Topic 7; B-01 |

## Effect on verdicts

No verdict changed.
