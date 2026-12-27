# Phase 5: Methods deep-dive

## Topic 1: Helicity-resolved Raman measurement and its calibration

**What the paper does.** Backscattering through an objective with polarizer, HWP and QWP on excitation and an analyzer on detection, notch filters for low-frequency access (Fig. 2b). The helicity convention is defined in the lab x-y plane, independent of propagation (p. 3). The set-up is validated on the 1LG G mode (Fig. S1, not supplied). Stokes and anti-Stokes C peaks are both recorded and behave the same way (Figs. 2c, 3c). Several laser lines are used (1.58, 2.18, 2.28, 2.33, 2.41, 2.47 eV and further points in Fig. 5b1).

**What standard practice requires.** The PAM selection rule [C-004] makes a cross/co-circular test and a zero-DoCP reference the natural calibration; at resonance apparent violations can occur [C-006]. A careful demonstration shows the helicity purity at each wavelength and all four configurations for representative spectra.

**Assessment.** Sound in design, with strong internal controls: the t(2+2)LG null (B-02), the sign reversal between mirror-related samples measured with the same optics (B-04), Stokes/anti-Stokes agreement. Gap: the calibration (Fig. S1) is not visible, co-circular spectra are not shown (B-01), and whether calibration was repeated at each laser line, including the energies of Fig. 5b1 whose source is not named, is not stated. Laser power, spot size, acquisition time and spectral resolution are not given (P-24, P-25).

**Claims affected.** A-01, B-01; indirectly the absolute DoCP values in B-03, D-09.

**What would close it.** Fig. S1 at each wavelength; all four configurations for t(2+1)LG and t(2+2)LG; laser parameters.

## Topic 2: Sample preparation and characterization

**What the paper does.** Twisted stacks t(2+2), t(2+1)/t(1+2) CW and CCW, t(3+1), t(4+1), at 8.0–13.2°; one gated hBN-covered device. Everything about fabrication, how layer numbers, twist angles and twist senses were determined and with what uncertainty, homogeneity, and images of the samples is deferred to the Supplementary Materials (not supplied).

**What standard practice requires.** T-VAN-DER-WAALS items 1–4: layer number and twist angle measured in the finished stack, with uncertainty; homogeneity over the probed spot; images showing the probed region is clean.

**Assessment.** Gap (in the material supplied). The argument for sign reversal and for twist-angle tuning rests on the labels. Internal consistency of the labels is good (the three 12.5° t(2+1)-type samples give ±0.70 with the signs predicted; the 12.5° profile lies between the 12.0° and 13.2° profiles, D-07). The CW/CCW deviations in Fig. 4d (D-04) are what a small twist-angle mismatch between pairs would produce; the paper does not discuss it.

**Claims affected.** A-06, B-04 (meaning), B-05, B-08, D-04, D-06, D-07.

**What would close it.** The Methods: angle determination (for example from R/R′ modes or resonance profiles), sense determination, uncertainties and maps.

## Topic 3: Data processing for the DoCP

**What the paper does.** DoCP by Eq. 1, shown both as point-by-point spectra (Figs. 2d, 3d, 4c, 5a) and as single values (Figs. 4d, 5b, 5f). Raw spectra are shown for Figs. 2 and 3. The intensity definition (peak height, area, fit), the background treatment and the normalization of the gate maps are not stated.

**What standard practice requires.** C-PROCESSING 1–3: every step described; raw data shown; robustness to choices.

**Assessment.** Largely sound: DoCP spectra show the noise level away from the peaks (about ±0.05), which makes the values' significance visible, and raw spectra accompany the key figures. Gap: the intensity definition and baseline are not stated; for the narrow, near-identical C lineshapes in the two configurations the effect on DoCP is likely small, but this is not demonstrated.

**Claims affected.** B-03, E-03 (numbers, not trends).

**What would close it.** A sentence on the intensity definition and baseline, and the values from both peak height and area.

## Topic 4: Replication and uncertainty

**What the paper does.** Error bars from two sites per sample (Fig. 4d) and three sites per sample (Fig. 5b1), "propagated combined uncertainty ... due to sample inhomogeneity and measurement error". Values in the text carry no uncertainty. One sample per configuration and angle, as far as the main text shows; one gated device; one gate sweep.

**What standard practice requires.** C-STATISTICS 1, 4; T-REPRODUCIBILITY-ACROSS-SAMPLES 1, 2: number of independent samples; scatter consistent with stated uncertainties.

**Assessment.** Gap, partly compensated. The error bars capture within-sample variation only; the CW/CCW deviations in Fig. 4d exceed them (D-04), which shows that sample-to-sample variation is larger than the bars suggest. Against this, the main effects (DoCP ≈ 0 vs ≈ ±0.7; ±0.9 swings; systematic blueshift) are far larger than any plausible sample-to-sample scatter and are reproduced across several samples in different figures.

**Claims affected.** D-04, B-05; E-03, E-06 (one device, one sweep).

**What would close it.** Number of samples made and measured per configuration; a second device; between-sample uncertainty.

## Topic 5: Calculations used as evidence

**What the paper does.** Linear chain model for C-mode displacements (Fig. 1b); first-principles phonons at 13.2° for G-mode circular-motion maps (Fig. 2e) and band structure (Fig. 4b); tight-binding/Wannier Raman calculations of DoCP vs Eex (Fig. 5b2) and vs a Stark-term gate potential (Fig. 5d, 5f2). Methods, parameters, codes and any adjustments are in the Supplementary Materials (not supplied).

**What standard practice requires.** T-FIRST-PRINCIPLES-EVIDENCE 3, 6, 7: the model should match the measured structure, comparisons should report disagreements, and the calculation should be able to disagree with the interpretation.

**Assessment.** Mixed. The DoCP–Eex calculation for 13.2° is a genuine test that could have failed and reproduces the main extremum positions, with disagreements at the edges (D-08). The gate calculation is for a different angle and energy from the measured device and is matched only by zero-field DoCP (E-05), which does not establish equivalence. The G-mode argument (C-06) is not backed by a computed tensor. The 13.2° structure used for Figs. 2e and 4b differs from the 12.5° samples in Figs. 2–4; minor for illustrative use.

**Claims affected.** C-05, C-06, D-08, E-02, E-05, E-06.

**What would close it.** Methods; the gate calculation for 8.0° and 1.58 eV; computed G-mode tensor elements.

## Topic 6: Gated device and sweep protocol

**What the paper does.** hBN / t(1+2)LG-CCW on Au electrodes on 90 nm SiO2/Si back gate, Vg from −40 to +40 V, ~40 points, one trace (Fig. 5c,e,f1).

**What standard practice requires.** T-FIELD-EFFECT-DEVICES 3, 4; T-SAMPLE-ENVIRONMENT 3: forward and backward sweeps, sweep rate, hold time, leakage; a statement of the doping produced.

**Assessment.** Gap for the reversibility and mechanism parts of the headline (E-06); sound for the observation that the DoCP depends strongly and smoothly on Vg in this device (E-03).

**Claims affected.** E-03, E-04, E-06.

**What would close it.** Forward and backward sweeps; gate leakage; carrier density estimate; ideally dual gating.

## Topic 7: Availability

**What the paper does.** No data or code statement; all Methods and nine supplementary figures and four notes are not in the PDF, and the arXiv page has no ancillary files.

**What standard practice requires.** C-AVAILABILITY 1, 2.

**Assessment.** Gap. Four claims could not be evaluated for this reason (A-01, A-06, C-05, D-01), and several others are judged without their supplementary support.

**Claims affected.** A-01, A-06, C-05, D-01, D-08, E-02, E-05.

**What would close it.** Post the Supplementary Materials; deposit spectra and calculation inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or analysis detail | departs | Topics 5, 7; D-08, E-02 |
| P-3 | Same value everywhere | complies | B-03 (0.70 in Figs. 2d, 3d, 4d1); D-06 |
| P-4 | Derived numbers recomputable | complies | C-01 (Eq. 3 recomputed) |
| P-5 | Figures match text | departs | D-03 (C4,3 sign), D-04 |
| P-6 | Separate panels are separate data | complies | B-04 |
| P-7 | Null control shown | complies | B-02 (t(2+2)LG); 1LG in Fig. S1 not seen |
| P-8 | Protection against expectation | not applicable | no blinding customary in Raman spectroscopy |
| P-9 | Alternatives tested by measurement | complies | B-02, C-04 (null stack, mirror samples, energy dependence) |
| P-10 | Evidence vs claim size | complies | no tier-3 claims |
| P-11 | Independent lines of evidence | complies | B-08, C-04 |
| P-12 | Conclusions no stronger than results | departs | E-06 ("reversible"), F-01, F-02 |
| P-13 | Values beyond limits | complies | D-09 (|DoCP| ≤ 1) |
| P-14 | Processing steps described | not enough detail to tell | Topic 3 |
| P-15 | Raw data shown | complies | Figs. 2c, 3c |
| P-16 | Robustness to processing | not enough detail to tell | Topic 3 |
| P-17 | Number of independent samples | departs | Topic 4 |
| P-18 | Effect sizes with uncertainties | departs | D-04; text values without uncertainty |
| P-19 | Analysis choices disclosed | not enough detail to tell | Topic 4 (which sites shown) |
| P-20 | Scatter vs quoted uncertainty | departs | D-04 |
| P-21 | Uncertainties stated | departs | B-03, A-06 (twist angle) |
| P-22 | Uncertainties propagated | complies | Figs. 4d, 5b1 captions (within-sample only) |
| P-23 | Instrument calibration | not enough detail to tell | Topic 1 |
| P-24 | Laser power and heating | not enough detail to tell | Topic 1 |
| P-25 | Spectral calibration and resolution | not enough detail to tell | Topic 1 |
| P-26 | Background and band fitting | not enough detail to tell | Topic 3 |
| P-27 | Band assignment | complies | A-03 |
| P-28 | Polarization geometry and dependence | departs | B-01 (co-circular not shown) |
| P-29 | One cause or several | departs | C-06, E-04, E-06 |
| P-30 | Layer number and twist angle determination | not enough detail to tell | A-06, Topic 2 |
| P-31 | Twist and strain homogeneity | not enough detail to tell | Topic 2 |
| P-32 | Bubbles and clean probed spot | not enough detail to tell | Topic 2 |
| P-33 | Dielectric environment | departs | E-05 (device vs calculation) |
| P-34 | Gate sweeps, hysteresis, leakage | departs | E-03, E-06, Topic 6 |
| P-35 | Calculations match structure and test interpretation | departs | D-08 (partly complies), E-05, C-06, Topic 5 |
| P-36 | Helicity purity calibration | not enough detail to tell | A-01, Topic 1 |
| P-37 | Co-circular spectra shown | departs | B-01 |
| P-38 | Zero-DoCP reference per energy | not enough detail to tell | A-01; t(2+2)LG at 2.33 eV only |
| P-39 | Samples per configuration | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
