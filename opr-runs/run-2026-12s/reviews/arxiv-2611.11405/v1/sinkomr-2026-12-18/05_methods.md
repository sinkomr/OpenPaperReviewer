# Phase 5: Methods deep-dive

## Topic 1: Growth and isotopic composition (SIMS)

**What the paper does.** Grows an ≈ 83 nm 28Si layer and a 3 × 10 nm 28Si/2 × 10 nm natSi superlattice at 650 °C on FZ-Si, from 28SiH4 assayed at 99.99772 ± 0.00025 % (p. 2). SIMS depth profiles (Fig. 1) give 29Si and 30Si in the layer.

**What standard practice requires.** A ppm-level isotope claim comes with the SIMS conditions, calibration standards, detection limit and uncertainty, and with chemical impurity levels (C, O) since these set disorder; C-001 reports C and O detection limits of 4 × 10^17 and 1 × 10^18 cm^-3 and the 29Si level of its epilayer by SIMS.

**Assessment.** Gap. The precursor assay with uncertainties is good practice and the SIMS profile shows a strongly enriched layer; but the SIMS conditions, the detection limit and the uncertainty at the ≈ 30 ppm level are not given, the plotted 29Si trace reads ≈ 37 ± 5 ppm against a "29 ppm" label, the 30Si "1 ppm" sits on a floor, and no C/O/B/P profile is shown. A single profile on one wafer.

**Claims affected.** A-01, A-03, A-07, E-02.

**What would close it.** The SIMS report: conditions, standard, detection limit, uncertainty on 29Si, and C and O profiles, on more than one wafer or position.

## Topic 2: Structural characterisation (AFM, HRTEM)

**What the paper does.** AFM at 10 µm scans (RMS 0.07–0.08 nm); cross-section HRTEM with FFT at three places with 1 nm scale bars (Fig. 2).

**What standard practice requires.** Large-area cross-section TEM or defect-density methods to support "defect-free"; C-001 shows TEM of an epilayer with no dislocations or stacking faults visible.

**Assessment.** Sound for roughness (AFM is consistent across Fig. 1 and 3); gap for "strain-free, defect-free": three fields of view of a few nm, the imaged sample is ambiguous (Fig. 2a shows a single layer, the caption says heterostructure), and a dark band in Fig. 2b is not discussed.

**Claims affected.** A-05, A-06.

**What would close it.** Low-magnification cross-section TEM and an XRD rocking curve on the device wafer.

## Topic 3: Design of the annealing experiment

**What the paper does.** One vacuum anneal per condition (850, 950, 1050 °C for 5 min; 1150 °C for 15 and 30 s) of a native-oxide-capped superlattice, characterised by AFM and SIMS (Fig. 3, 4).

**What standard practice requires.** A thermal-budget window is given by a time and temperature series with a measurable criterion, replicates, and an interdiffusion analysis with the depth resolution of the profiling method (P-21, P-26); diffusion coefficients are normally extracted and compared with published values.

**Assessment.** Gap. The test is informative about the surface-oxide failure at ≥ 950 °C and about erasure of 10 nm periodicity at ≥ 1050 °C, but it has no point between 850 and 950 °C, no time series at the window temperatures, no diffusion length, a one-sample-per-condition design, and the 950 °C profile already differs from as-grown in the top layer (≈ 110× in the 29Si minimum). It tests a capped-by-native-oxide surface in vacuum, which differs from the device flow. SIMS smearing by surface roughness is not separated from bulk diffusion at 1050 °C.

**Claims affected.** B-02, B-03, B-04, B-05, B-06, B-07.

**What would close it.** Anneal series at 800–950 °C at several times with SIMS on oxide-capped samples; a vacancy-sensitive measurement if vacancy injection is to be claimed.

## Topic 4: Device fabrication and its thermal budget

**What the paper does.** Hall bar: thermal 10 nm SiO2, P implant 2 × 10^15 cm^-2 through it, BOE contacts, Ti/Au, ALD Al2O3 at 300 °C, Al gate (p. 4); the double dot is "fabricated … [40]".

**What standard practice requires.** The temperatures and times of oxidation and implant activation are stated, since they decide whether the epilayer composition survives (C-001's device flow includes a 1000 °C activation anneal, i.e. above the window of B-04).

**Assessment.** Gap. No temperatures for the thermal oxide or the implant anneal, no statement of which grown structure the Hall bar or the qubit are on, no SIMS of the device wafer after processing, and the 10 nm oxide consumes ≈ 4.5 nm of the layer.

**Claims affected.** B-04, C-01, D-01, E-01.

**What would close it.** Process traveller with temperatures and times; SIMS of the device wafer after fabrication.

## Topic 5: Magnetotransport analysis (Hall, SdH, LK, Dingle)

**What the paper does.** Hall mobility and density from gate sweeps (Fig. 5a–c), SdH to 3 T (Fig. 5d), LK mass 0.1872 m0, "Dingle analysis" τq = 0.659 ps, Γ from ħ/2τq, τt from µ.

**What standard practice requires.** C-001 shows the standard: temperature stated, density from Hall and from SdH compared, a Dingle plot with the maxima used, uncertainties.

**Assessment.** Mixed. Sound: the mobility curve in Fig. 5c is smooth and its peak matches the quoted value; m* = 0.1872 m0 agrees with the known 0.19 m0. Gaps: no temperature on any panel (abstract "∼1.5 K", text "10 mK–2.7 K"); Fig. 5d implies n ≈ 5.4 × 10^11 cm^-2 and ρ0 inconsistent with Fig. 5b,c at the stated Vg; the Dingle plot is absent and the plotted oscillation amplitude at 0.5 T is ≈ 100× larger than τq = 0.659 ps allows (fit from the figure gives τq ≳ 1.3 ps); τt = 1.48 ps is not what µ and m* give (1.37 ps); Γ is 498 or 499 µeV. The supplementary information on the power-law fit was not supplied.

**Claims affected.** C-01 to C-08.

**What would close it.** Traces with n, T and Dingle plot per C-02's "would settle it", and the supplementary fits.

## Topic 6: Qubit measurements and randomized benchmarking

**What the paper does.** Charge-stability map, Rabi chevron, Ramsey, Hahn echo with stretched-exponential fits, and RB with interleaved X and Y gates (Fig. 6).

**What standard practice requires.** Noise-source identification, uncertainty on RB fidelities with sequence counts (C-003 gives pC to 10^-5 and F to 0.002 %), and a comparison device (P-30, P-31).

**Assessment.** Sound for the raw measurements: the fits reproduce the plotted Ramsey and echo decays (Phase 7 re-fit of the Ramsey points: T2* = 0.620 µs against 0.617 µs), and the interleaved RB fidelities (99.91 and 99.90 %) follow from the plotted decays and the paper's formula (re-fitted in Phase 7: p_ref = 0.9886, p_X = 0.9868, p_Y = 0.9866; 95 % ranges ≈ ± 0.08 point). Gaps: no noise spectroscopy; no information on gate layout, field, micromagnet or readout; no error bars, sequence counts or confidence interval for RB, and the reference value 99.70 % is not what the same formula gives per Clifford (99.43 %; it matches a per-gate normalisation that the paper does not state); no natural-silicon or other reference device; T2* is at the natural-Si level quoted in the paper's introduction. (The Phase 3 text of this topic said that the interleaved values were not reproduced; that reading was wrong and was corrected in Phase 7.)

**Claims affected.** D-01 to D-06, E-01.

**What would close it.** RB data with error bars and fit results; noise spectroscopy; a natural-silicon control device.

## Topic 7: Statistics, replication and uncertainty

**What the paper does.** Fit standard errors on T2* and T2; no uncertainty on the SIMS values, mobility, τq, Γ or fidelities; one sample per condition; one Hall bar; one qubit.

**What standard practice requires.** Uncertainties with their origin for each headline number, and replication across samples or devices when a process window or a material route is claimed (P-3, P-20).

**Assessment.** Gap, expected of a first demonstration but material to the headline numbers (A-01, D-05) and to "window" and "route" claims (B-04, E-01); the paper's own text for the SIMS values acknowledges rising uncertainty near the detection limit without quantifying it.

**Claims affected.** A-01, B-04, C-01, D-05, E-01.

**What would close it.** Repeats on additional wafers/devices and propagated uncertainties.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** No data or code statement; the "supplementary information" referred to for the mobility power-law fits (p. 5) was not supplied, and no ancillary files exist.

**What standard practice requires.** Data for main results in an archive or a stated reason (P-1); analysis described well enough to repeat (P-2).

**Assessment.** Gap. Only one claim depends on the missing supplementary item and it is a detail (the power-law exponent range, "α from +0.87 to −0.45", in C-01's neighbourhood, not a claim in the registry). No verdict is Cannot Evaluate because of it.

**Claims affected.** none (the exponents are not a registry claim).

**What would close it.** A data/code statement and deposit of SIMS, SdH, Ramsey/echo and RB raw data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 8 |
| P-2 | analysis described for redo | departs | Topic 5, 6; C-02, D-05 |
| P-3 | uncertainty on each quantity | departs | Topic 7; A-01, C-01, D-05 |
| P-4 | uncertainty propagated | departs | C-05, D-05 |
| P-5 | calibration described | departs | Topic 1; A-01 |
| P-6 | comparison where effect absent | departs | D-04, E-01 (no natSi device); B-04 (as-grown reference present) |
| P-7 | protection against expectation | not enough detail to tell | D-05, B-04 |
| P-8 | alternatives tested | departs | B-02, B-03, B-05, D-04, A-04 |
| P-9 | processing steps described | departs | C-02, C-04, D-05 |
| P-10 | unprocessed data shown | departs | C-02, C-04 |
| P-11 | robustness to processing | not enough detail to tell | C-02, D-05 |
| P-12 | tier-3 evidence strength | not applicable | no tier-3 claims |
| P-13 | independent lines of evidence | departs | A-01, B-02, E-01 |
| P-14 | conclusions matched to results | departs | E-01, C-08, A-06 |
| P-15 | values beyond established limits | complies | no value beyond limits; mobility and Γ within the range of C-001 Table I |
| P-16 | same samples/values everywhere | departs | C-01 (temperature), C-03 (498/499), C-06, B-03 caption |
| P-17 | numbers recomputable | departs | C-05 (1.37 vs 1.48 ps), D-05 reference 99.70 % (99.43 % per Clifford by the paper's formula); complies for the ×46 echo ratio, Γ = ħ/2τq, 99.997 %, the interleaved RB values |
| P-18 | figures show what the text says | departs | A-04, C-06, B-04 |
| P-19 | separate measurements, separate data | complies | A-05 (Fig. 1b inset and Fig. 3a are different images) |
| P-20 | sample/device numbers stated | departs | Topic 7; B-04, D-01 |
| P-21 | effect sizes with uncertainties | departs | B-04 |
| P-22 | analysis choices disclosed | not enough detail to tell | C-02, D-05 |
| P-23 | scatter consistent with measurement | complies | D-03 (fits reproduce plotted decays); 29Si trace scatter large (A-01) |
| P-24 | SIMS detection limit, standard, uncertainty | departs | A-01 |
| P-25 | chemical impurities reported | departs | A-01, B-03 |
| P-26 | SIMS resolution vs interdiffusion | departs | A-03, A-04, B-04, B-05 |
| P-27 | anneal test matches device flow | departs | B-04, Topic 4 |
| P-28 | consistent density, Dingle plot, T | departs | C-01, C-02 |
| P-29 | mobility/τq compared with best values | departs | C-07 |
| P-30 | coherence vs reference 29Si content, noise source | departs | D-04, D-06, E-01 |
| P-31 | RB uncertainty, sequences | departs | D-05 |
| P-32 | qubit material is the characterised one | not enough detail to tell | D-01, E-01 |

## Effect on verdicts

No verdict changed in Phase 5. In Phase 7, D-05 changed from Partially Supported (Major) to Supported after the RB figure was re-read, and the severity of D-04 was lowered from Major to Minor (see `07_verification.md`).
