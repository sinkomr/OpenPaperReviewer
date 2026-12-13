# Phase 5: Methods deep-dive

## Topic 1: Tip-height-dependent decay-rate spectroscopy as used

**What the paper does.** Spectra at 0.3 K over 140 pm of approach (Fig. 2a), exponential fit of dI/dV(z) per bias (Fig. S6), normalization to κ at −25 mV (Fig. 2b). Fit interval, number of z points, uncertainty method, the setpoint at z = 0 and the absolute κN are not stated (p. 6, Methods).

**What standard practice requires.** The method's own source papers work in the tunnelling regime and document what changes near contact: κ/κ0 above 2 mid-gap and below 1 at gap edges [C-002]; higher-order processes above about 0.1 G0 [C-003]; κ/κN within a gap ranging from about 0 to 3 [C-001]. A careful use reports G/G0 for each fitted interval, an apparent barrier height as a vacuum-tunnelling check (T-STM-STS item 2), the fit residuals and the uncertainty of κ.

**Assessment.** Gap. The method is applied in a meaningful way: a clean κ/κN ≈ 2 inside the hard gap is a strong Andreev signature, and the normalization to a high-bias reference is sound. But Fig. 2(a) reaches about 0.25–0.35 G0 (19–27 µS against 77.48 µS), Fig. 2(b) shows values above 2 and a dip toward 1 just inside the gap, and the fit interval is unstated, so the weak-transmission reading of the regions is not secured. The κ/κN excess defining Region II (≤15%) is of the same size as the unexplained spread in Region III (0.85–1.0), and no uncertainty is given.

**Claims affected.** C-06, C-08, C-09, C-10, E-01, E-03.

**What would close it.** κ/κN for fit windows binned by G/G0, with uncertainties and residuals; the apparent barrier height; the same analysis above Tc or on Au(111) with the same tip.

## Topic 2: Spectral lineshape, energy resolution and temperature

**What the paper does.** 0.3 K base, 100 µV peak modulation for Figs. 1–2, 50 µV for Fig. 3; electron temperature calibrated on Pb(111) with a Dynes fit (Fig. S4); thermal-broadening simulation (Fig. S3); noise floor on Au(111) (Fig. S5).

**What standard practice requires.** Temperature and modulation stated and small compared with the features (T-STM-STS item 5); the calibrated electron temperature reported.

**Assessment.** Sound in design; the resolution (3.5 kBT ≈ 0.09 meV plus 0.1 mV modulation) is ample for features 1 mV apart. The calibration result itself and the thermal-broadening comparison are only in the missing supplement.

**Claims affected.** B-03, B-04, B-05, B-06.

**What would close it.** The electron temperature value and Figs. S3–S5.

## Topic 3: Extraction of the gap bounds

**What the paper does.** The 6 and 13 meV values are read from where κ/κN changes regime (Fig. 2b) and where maps change character (Fig. 3b). No criterion, uncertainty or spread over locations is given; the drawn boundary is ±14 mV while the caption says ±13 mV.

**What standard practice requires.** A defined procedure for gap values, an uncertainty and the spread over positions (T-STM-STS item 7). For a multiband superconductor, a model of what κ/κN looks like for candidate gap structures, since quasiparticle current from small-gap sheets dominates κ above the smallest gap.

**Assessment.** Gap. The spectra themselves show zero conductance only to about ±4 mV and a peak at ±4.5–5 mV, which sit below the stated 6 meV lower bound. The upper bound is not tied to the largest gap by any argument in the paper.

**Claims affected.** C-05, C-07, C-09, D-03, E-03.

**What would close it.** A stated onset criterion with uncertainty applied to several locations; a κ/κN model calculation for candidate gap structures.

## Topic 4: Conductance maps, set point and correlation statistics

**What the paper does.** dI/dV maps with a topography setpoint of 25 mV, 5 nA (Fig. 3a); grid acquisition mode not stated; Pearson coefficient for all bias pairs (Fig. 3d). Pixel count, grid spacing and drift handling not stated.

**What standard practice requires.** Mode and setpoint for every map, and evidence that interpreted features persist at another stabilization bias, in constant-height mode or in ratio maps (T-STM-STS item 4) [C-009]. For correlations: the number of pixels and allowance for spatial autocorrelation.

**Assessment.** Gap. With per-pixel stabilization at 25 mV, the integrated conductance to 25 mV is fixed at each pixel, which by itself makes low-bias and higher-bias maps anticorrelated. The paper does not test this. The defect localization of low-bias weight (D-01) is robust to it.

**Claims affected.** D-05, D-07.

**What would close it.** Correlation analysis on a constant-height grid, or on a grid stabilized well outside ±25 mV.

## Topic 5: Samples and their characterization

**What the paper does.** MBE growth recipe on Nb:STO, Se capping and decapping for transfer, RHEED, RT-STM and ARPES (Figs. S1, S2). Decapping anneal parameters not stated.

**What standard practice requires.** Growth conditions in full (T-THIN-FILM-GROWTH item 1), coverage on the measured film (item 2), RHEED patterns shown (item 3).

**Assessment.** Sound in description, apart from the decapping step; the characterization cannot be checked without Figs. S1, S2. Fig. 1(a) shows a well-ordered surface.

**Claims affected.** A-04, A-05.

**What would close it.** Figs. S1, S2 and the decapping parameters.

## Topic 6: Replication and representativeness

**What the paper does.** One κ/κN curve (Fig. 2b), one map field (Fig. 3); "different surface locations" in Fig. S8 without a number; one film, apparently one tip.

**What standard practice requires.** The number of locations, tips and films behind each result, and how the shown data were chosen (C-STATISTICS item 1, T-REPRODUCIBILITY item 1).

**Assessment.** Gap: the replication claimed in C-10 may close it, but its extent is not stated and the figures are missing.

**Claims affected.** C-10, E-01, E-03, E-05.

**What would close it.** Number of locations and tips; κ/κN overlays from all of them.

## Topic 7: Internal consistency and availability

**What the paper does.** The abstract says Tc is "nearly ten times" bulk, the text "more than an order of magnitude" with bulk ~6 K, while ref. [2] gives 8 K [C-008]. Fig. 2(b) dashed lines at ±14 mV against ±13 mV in the caption and text. No data or code statement; the Supporting Information is mentioned but not supplied, and arXiv lists no ancillary files.

**What standard practice requires.** One value per quantity (C-CONSISTENCY item 1); data and analysis available (C-AVAILABILITY).

**Assessment.** Gap, minor in effect except for the supplement, whose absence leaves five claims unevaluable.

**Claims affected.** A-01, C-02, C-10, B-03–B-05.

**What would close it.** Correct the Tc wording; align caption and figure; post the Supporting Information and the raw Fig. 2 and Fig. 3 data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topics 1, 4 |
| P-3 | Uncertainties on κ/κN and bounds | departs | C-02, C-08, Topic 3 |
| P-4 | Uncertainty carried to bounds | departs | E-03, Topic 3 |
| P-5 | Temperature and z calibration | not enough detail to tell | B-04, Topic 2 |
| P-6 | Control without Andreev reflection | departs | C-04, Topic 1 |
| P-7 | Analysis choices fixed independently | not enough detail to tell | E-04, Topic 3 |
| P-8 | Alternatives tested by measurement | departs | C-08, D-05 |
| P-9 | Processing steps described | departs | Topics 1, 4 |
| P-10 | Unprocessed data shown | complies | Fig. 2(a) next to 2(b) |
| P-11 | Robust to processing choices | not enough detail to tell | C-10 |
| P-12 | Evidence proportional to claim | departs | E-03, E-05 |
| P-13 | Independent lines of evidence | complies | Figs. 2 and 3 both used; D-03 |
| P-14 | Abstract matches body | departs | E-01, E-03, E-05 |
| P-15 | Values beyond limits commented | departs | κ/κN > 2, C-06 |
| P-16 | Same quantity, same value | departs | A-01; 13 vs 14 mV, C-02 |
| P-17 | Numbers recomputable | complies | A-01 ratio recomputed; G/G0 in group C |
| P-18 | Figures show what text says | departs | C-05, C-06 |
| P-19 | Separate panels, separate data | complies | Fig. 1(b) traces and Fig. 3(b) maps differ in noise and detail |
| P-20 | Number of locations stated | departs | C-10, Topic 6 |
| P-21 | Effect sizes with uncertainty | departs | C-08, D-04 |
| P-22 | Choice of representative data disclosed | departs | Topic 6 |
| P-23 | Scatter fits noise | not enough detail to tell | B-05, D-04 |
| P-24 | Growth conditions complete | complies | A-04 (decapping parameters missing) |
| P-25 | Thickness on measured film | not enough detail to tell | A-05 |
| P-26 | RHEED shown | not enough detail to tell | A-05 |
| P-27 | Signal from film not substrate | not applicable | STM probes the top layer |
| P-28 | DOS assumptions stated | complies | p. 6 "weighted by the tunneling matrix elements" |
| P-29 | Tip condition, barrier height | departs | Topic 1 |
| P-30 | Surface identified | complies | A-06 |
| P-31 | Setpoint for every dataset | departs | D-05, Topic 4 |
| P-32 | Temperature and modulation stated | complies | Topic 2 |
| P-33 | Gap-extraction procedure | departs | Topic 3 |
| P-34 | Scanner calibration and map processing | not enough detail to tell | Topic 4 |
| P-35 | Exponential model over range | not enough detail to tell | C-01, Topic 1 |
| P-36 | Residuals shown | not enough detail to tell | Fig. S6 missing |
| P-37 | Fixed choices varied | not enough detail to tell | C-10 |
| P-38 | Uncertainty method for κ | departs | C-02 |
| P-39 | Thermometer and calibration | not enough detail to tell | Topic 2 |
| P-40 | Electron temperature measured | not enough detail to tell | B-04 |
| P-41 | Typical versus best location | departs | Topic 6 |
| P-42 | Independent preparations | not enough detail to tell | Topic 6 |
| P-43 | Comparison with other labs | departs | A-02, A-03; the gap from ARPES (8 meV minimum) is not reconciled with the 6 meV bound, C-07 |

## Effect on verdicts

No verdict changed.
