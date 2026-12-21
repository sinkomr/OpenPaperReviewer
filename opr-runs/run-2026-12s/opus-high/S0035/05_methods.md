# Phase 5: Methods deep-dive

## Topic 1: Current-source DC characterisation of thyristor quantities

**What the paper does.** All I–V curves are taken in current-source mode with a Keithley 4200/26xx SMU, "current source sweeps ranging from 1nA to 100 µA in steps of ~99 nA", in a probe station in air (Methods p. 12). VBO, VH, ΔV, IL, IH are read from these curves (Figs. 1d, 2, 3, 4); latching is tested with a 2 ms gate pulse and a 4 ms anode current pulse (Fig. 2c inset).

**What standard practice requires.** Current-source tracing is the safe and usual way to see the full S-curve of an NDR device, and the paper does this correctly. Bistability and latching, however, are properties under voltage bias with a load: a thyristor latches when, triggered at an anode bias below its untriggered VBO, it stays on after the gate signal is removed (thyristor textbooks, refs [18], [19]; not opened, unverified judgement). Extraction criteria (where VBO and VH are read; how IH is determined) should be stated.

**Assessment.** Gap. (a) The latching test forces 0.2 µA, above the ≈ 0.1 µA breakover current of the Fig. 2c device, so the ON state is imposed by the source, not latched (B-03). (b) No voltage-source or load-line measurement shows switching between the two states; the current-source S-curve itself shows blocking and ON branches overlapping in voltage, which establishes the bistable characteristic (B-02, a note). (c) The stated 99 nA step is larger than the full current range of Figs. 1g (≤ 50 nA), 2h (≤ 10 nA) and 3c (≤ 2.5 nA), so the sweep settings for most data are not stated. (d) Extraction criteria for VBO, VH, IL, IH are not given. (e) The state of the Si+ substrate under 285 nm SiO2 is not stated, while anode voltages up to 183 V correspond to ≈ 6.4 MV/cm across the oxide if the substrate sits at cathode potential (calculation), and no leakage path to the substrate or across the surface is excluded.

**Claims affected.** B-02, B-03, B-04, B-08, B-09, C-01, G-02.

**What would close it.** Voltage-biased switching through a load resistor with gate pulses below VBO(CG = 0); the actual sweep step and dwell for each figure; extraction criteria; substrate potential and gate/substrate currents during high-voltage sweeps.

## Topic 2: Multiplication analysis (Miller fit)

**What the paper does.** Fig. 1f plots ln(1−1/M) vs ln VAK, fits a line, and reports n = 32 (p. 5), citing the method of ref. [36].

**What standard practice requires.** The cited method defines M = IDS/Isat from a saturation (unmultiplied) current and fits over a stated range [C-001]. The fit should be made on the data whose breakdown is quoted, with the range and the sensitivity of n to it.

**Assessment.** Gap. M's definition and reference current are not stated; under current drive it is not obvious what the unmultiplied current is. The fitted data span 17–24 V and saturate near 20 V, so they are not from the 183 V device the caption names (C-04). n has no uncertainty; seven points carry the slope. n is then read as an efficiency measure and compared with "conventional semiconductors" without a comparison (C-05).

**Claims affected.** C-03, C-04, C-05, C-09, F-05.

**What would close it.** The raw I–V for Fig. 1f with device identity, M's definition, the fit range and n's sensitivity; ionization coefficients vs field if efficiency is to be compared.

## Topic 3: Temperature-dependent measurements

**What the paper does.** Linkam stage with PID control, in ambient air (Methods p. 12); one device at CG = 0 V from 21 to 120 °C (Fig. 1g); one device and device statistics at CG = +2 V from RT to 160 °C (Fig. 3).

**What standard practice requires.** A temperature coefficient used to identify avalanche should be compared with an avalanche expectation; Si avalanche junctions near 31 V change by ≈ 0.10 %/K [C-003], with the sign predicted by theory [C-002]. Measurements in vacuum, up and down in temperature, separate intrinsic from adsorbate effects in TMDs.

**Assessment.** Sound in showing device statistics at CG > 0 (Fig. 3e) and the sign reversal between CG = 0 and CG > 0. Gap: the CG = 0 coefficient (≈ 1.5 %/K, one device) is about 14 times the Si benchmark and is not compared with any model; measurements are in air with no thermal cycling; the CG for Fig. 3e is not stated in its caption; stage calibration is not described.

**Claims affected.** C-06, C-07, E-02, E-05.

**What would close it.** VBO(T) at CG = 0 for several devices, in vacuum, heating and cooling, compared with an avalanche model.

## Topic 4: Optical and photocurrent measurements

**What the paper does.** 532 nm CW laser through the Raman microscope; spot "~ 1µm" with 0.1 µm steps (Methods), "0.1µm" spot in the Fig. 4a caption; powers 0.74, 6.04, 70 µW; photocurrent map at VAK ≤ 3.8 V (Fig. 1e).

**What standard practice requires.** Power at the sample calibrated; spot size measured; an off-junction control spot; for gain claims, photocurrent vs bias up to near breakdown.

**Assessment.** Sound: device statistics under illumination (Fig. 4c) show a monotonic, reproducible VBO reduction, and the photocurrent map localises J2. Gap: the two spot sizes disagree and 0.1 µm is below the diffraction limit (F-07); power calibration is not described; no off-junction control; no multiplication under light is measured (F-03). Heating is a possible confound at ≈ 9 kW/cm² (70 µW in a ~1 µm spot), but Fig. 1g's positive coefficient at CG = 0 argues that heating would raise VBO, not lower it.

**Claims affected.** C-02, C-08, F-01, F-03, F-04, F-07.

**What would close it.** Measured spot size and power at the sample, an off-junction control, and photocurrent gain vs bias.

## Topic 5: Independence of panels presented as separate measurements

**What the paper does.** Fig. 2a (CG = 0–8 V), Fig. 2f (dIAK/dt = 1E-3 to 1E-1 µA/s) and Fig. 3a (RT–160 °C at CG = +2 V) each show five or more S-curves on the same axes (0–0.5 µA), presented as dependences on three different variables.

**What standard practice requires.** Separate measurements differ in their noise and fine detail; a trace reused under a different label should be stated (checklist C-CONSISTENCY 4).

**Assessment.** Gap. Voltages read from the panels (400 dpi crops; axis calibration from tick marks; reading resolution ≈ 0.06–0.11 V per pixel), for the five corresponding curves at eight currents:

| IAK (µA) | Curve 1: 2a CG=0 / 2f 1E-3 / 3a RT | Curve 2: CG=2 / 2E-3 / 40 °C | Curve 3: CG=4 / 1E-2 / 60 °C | Curve 4: CG=6 / 2E-2 / 80 °C | Curve 5: CG=8 / 1E-1 / 100 °C |
|---|---|---|---|---|---|
| 0.45 | 19.19 / 19.28 / 19.12 | 15.81 / 15.87 / 15.84 | 10.93 / 10.94 / 10.85 | 7.56 / 7.58 / 7.54 | 5.61 / 5.69 / 5.54 |
| 0.35 | 19.19 / 19.28 / 19.18 | 15.93 / 16.03 / 15.87 | 10.93 / 10.94 / 10.91 | 7.68 / 7.69 / 7.60 | 5.61 / 5.69 / 5.60 |
| 0.25 | 19.27 / 19.28 / 19.24 | 15.93 / 16.03 / 15.93 | 11.02 / 11.11 / 11.00 | 7.76 / 7.75 / 7.69 | 5.69 / 5.85 / 5.69 |
| 0.15 | 19.47 / 19.56 / 19.47 | 16.18 / 16.25 / 16.16 | 11.34 / 11.38 / 11.29 | 8.01 / 8.07 / 7.98 | 6.02 / 6.07 / 6.01 |
| 0.10 | 19.88 / 19.93 / 19.85 | 16.59 / 16.68 / 16.57 | 11.75 / 11.81 / 11.69 | 8.46 / 8.50 / 8.42 | 6.42 / 6.50 / 6.41 |
| 0.07 | 20.45 / 20.48 / 20.43 | 17.15 / 17.23 / 17.15 | 12.36 / 12.41 / 12.33 | 9.07 / 9.10 / 9.02 | 7.03 / 7.10 / 7.05 |
| 0.05 | 21.30 / 21.29 / 21.21 | 18.01 / 18.04 / 17.90 | 13.46 / 13.49 / 13.35 | 10.16 / 10.18 / 10.07 | 8.17 / 8.23 / 8.07 |
| 0.04 | 22.11 / 22.26 / 22.05 | 18.82 / 18.96 / 18.78 | 14.47 / 14.46 / 14.57 | 10.81 / – / 10.91 | 8.86 / 8.83 / 8.94 |

The 39 complete triplets and the one pair (curve 4 at 0.04 µA) agree within ≤ 0.21 V, and within ≤ 0.16 V at every current above 0.04 µA (largest pairwise differences: Fig. 2a vs 2f 0.16 V, 2a vs 3a 0.11 V, 2f vs 3a 0.21 V; spreads recomputed in Phase 7), including through the knee, where voltage changes by 2–3 V over 0.04–0.10 µA. The blocking branches do differ (first-curve VBO ≈ 54, 58, 61 V). Independent measurements of one device under three different variables would not reproduce the same five ON branches to this precision; and Fig. 3a's RT curve (labelled CG = +2 V) matches Fig. 2a's CG = 0 V curve, not its CG = 2 V curve. The review draws no conclusion about how this came about; it concludes only that the ON-state dependences on CG, slew rate and temperature are not shown by independent single-device data, and that the device statistics (Figs. 2e, 2g, 3d, 3e) are the independent evidence.

**Claims affected.** D-01, D-04, E-01 (and the VH statements that rest on these panels).

**What would close it.** Raw data files for Figs. 2a, 2f and 3a with device identity and measurement date, or a statement of which panels are replotted.

## Topic 6: Statistics, sample size and choice of representative data

**What the paper does.** Box plots over "different devices" (Figs. 2d, 2e, 2g, 3e, 4c) and a mean-with-error-bar plot (Fig. 3d); single-device panels elsewhere.

**What standard practice requires.** The number of devices per box and the rule for choosing the single devices shown (P-20, P-22).

**Assessment.** Sound in providing device-to-device statistics for VBO under gate, slew rate, temperature and light, which carry the trends independently of the single-device panels. Gap: device counts are not stated (≈ 5–20 points per box by eye); the headline 183 V device lies far above the CG = 0 V distribution (45–86 V) with no statement of how it was chosen or whether it is included; whether the box plots for different conditions are the same devices is not stated; no VH statistics vs CG or slew rate.

**Claims affected.** B-04, B-06, D-01, D-04, E-03, F-01.

**What would close it.** Device counts per box, a table of all devices with geometry and layer number, and the selection rule.

## Topic 7: Controls and alternative current paths

**What the paper does.** No control devices are shown; the comparison with single-junction diodes is asserted (abstract, p. 3).

**What standard practice requires.** A control in which thyristor action should be absent: single-junction diode and single-domain resistor from the same crystal, swept identically; exclusion of substrate and surface leakage at high voltage (P-6, P-29).

**Assessment.** Gap. Without controls, the attribution of the S-curve to PNPN regeneration rests on the gate dependence and the structure alone; avalanche-plus-trap or contact mechanisms in single junctions are not excluded (B-07, C-01).

**Claims affected.** B-07, C-01, B-04.

**What would close it.** Control devices from the same crystals measured to ≥ 200 V; substrate current recorded.

## Topic 8: Material characterisation

**What the paper does.** Optical micrograph, HAADF-STEM with SAED (Fig. 1a,b); KPFM, Raman/PL and FET data mentioned but not shown.

**What standard practice requires.** Identification of domains and layer number in the measured devices (Raman/PL, AFM).

**Assessment.** Sound for the existence of lateral MoSe2/WSe2 junctions (Fig. 1b; established route [C-004]). Gap: layer number per device and the KPFM data on which the depletion width depends are not shown.

**Claims affected.** A-01, A-03, A-06, B-05.

**What would close it.** Raman/PL maps and AFM of measured devices; KPFM profiles vs bias.

## Topic 9: Availability of data and supplementary material

**What the paper does.** "Supplementary files available online" (p. 12), with no location; no data or code statement; arXiv has no ancillary files.

**What standard practice requires.** Data for the main results in a repository or a stated reason (P-1).

**Assessment.** Gap. Eleven claims depend partly or wholly on material not supplied (A-03–A-06, B-07, D-07, E-06, F-05, G-04, C-05 comparison, C-08).

**Claims affected.** A-03, A-04, A-05, A-06, B-07, D-07, E-06, F-05, G-04.

**What would close it.** Posting the supplementary information and raw I–V data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Extraction of VBO, VH, M, n repeatable | departs | Topics 1, 2; B-08, C-03 |
| P-3 | Uncertainties on reported quantities | departs | B-04, B-05, C-03 |
| P-4 | Uncertainty carried into E and n | departs | B-05, C-03 |
| P-5 | Instrument calibration | not enough detail to tell | Topics 3, 4 |
| P-6 | Control without thyristor action | departs | Topic 7; B-07 |
| P-7 | Blinding / selection of representative curves | departs | Topic 6 (selection not stated; blinding not expected) |
| P-8 | Alternatives tested by measurement | departs | C-01, D-05, F-03 |
| P-9 | Processing steps described | departs | Topic 2 |
| P-10 | Unprocessed data shown | not enough detail to tell | Topic 2; C-03 |
| P-11 | Robustness of n to fit range | departs | C-03 |
| P-12 | Evidence proportionate for tier-3 claims | departs | C-05, G-01 |
| P-13 | Independent lines of evidence | complies | B-01 (many panels and statistics); departs for C-01 |
| P-14 | Conclusions matched to results | departs | B-06, E-05, F-06, G-02, G-03 |
| P-15 | Values beyond established limits | departs | B-05 (1.2 nm), F-07 (spot), C-07 (coefficient) |
| P-16 | Same samples and values everywhere | departs | B-04, B-05, C-04, E-04, F-07 |
| P-17 | Derived numbers recompute | complies | F-02 (≈ 76%), B-05 (1.83 MV/cm vs ~1) partly; C-03 slope |
| P-18 | Figures show what text says | departs | C-02, C-04, B-09 |
| P-19 | Separate panels show separate data | departs | Topic 5; D-01, D-04, E-01 |
| P-20 | Number of devices stated | departs | Topic 6 |
| P-21 | Effect sizes with uncertainties | not enough detail to tell | box plots give spreads; no stated uncertainties |
| P-22 | Choice of representative data disclosed | departs | B-04; Topic 6 |
| P-23 | Scatter consistent with measurement | complies | box plots show wide device scatter; see Topic 5 for the exception |
| P-24 | Latching under non-forced conditions | departs | B-03; Topic 1 |
| P-25 | Extraction criteria and bias mode; bistability | departs | B-02, B-08; Topic 1 |
| P-26 | Miller fit: M defined, same data, n as exponent | departs | C-03, C-04, C-05 |
| P-27 | Size of temperature coefficient vs avalanche | departs | C-07; Topic 3 |
| P-28 | Optical controls (heating, spot, off-junction) | departs | F-01, F-07; Topic 4 |
| P-29 | Substrate and surface current paths | departs | B-04; Topic 1 |

## Effect on verdicts

No verdict changed.
