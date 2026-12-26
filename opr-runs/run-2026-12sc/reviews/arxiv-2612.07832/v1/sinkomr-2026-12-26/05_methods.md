# Phase 5: Methods

## Topic 1: On-wafer 4 K metrology and parameter extraction

**What the paper does.** TRM calibration at probe tips; fits of inductors, capacitors, filters and nine uniform lines (III, App. B–D).

**What standard practice requires.** Stated calibration and uncertainty on extracted values [C-009 as the field example].

**Assessment.** Sound. Values recompute (L□, εr, L and C percentages, stopband centre). Gaps: thickness uncertainty behind εr is not given; no verification standard.

**Claims affected.** A-02, A-04.

**What would close it.** Thickness metrology; a verification line.

## Topic 2: Gain referencing and data processing

**What the paper does.** True gain against a switched through line with matched cables; 200 MHz moving average; raw traces shown (Fig. 5).

**What standard practice requires.** Referred gain with ripple stated [C-009].

**Assessment.** Sound, with one gap: the abstract quotes smoothed means and omits that the raw ripple is several dB. One device, one bias point.

**Claims affected.** D-01, D-02, E-01.

**What would close it.** Peak-to-peak ripple in the text; a second chip or cooldown.

## Topic 3: Added-noise calibration

**What the paper does.** Transmon gives line attenuation; VNA time series give system noise on through and TWPA branches; Eq. (13).

**What standard practice requires.** Calibrated input power, chain-noise subtraction, and noise across the band [C-008, C-009].

**Assessment.** Gap. The calibration is sound at 5.489 GHz and recomputes. It is at one frequency, and the 200 MHz-averaged swept ΔSNR there is 1.0–1.25 dB lower than the single-frequency value.

**Claims affected.** E-03.

**What would close it.** Added noise against frequency and a repeat.

## Topic 4: Loss and TLS characterization

**What the paper does.** Power sweeps of TWPA transmission with and without pump; witness resonators (Figs. 6, 14).

**What standard practice requires.** Power and ideally temperature dependence, on comparable films [C-005].

**Assessment.** Sound for attribution to saturable loss. Gaps: witness resonators from another run; no temperature sweep of the TWPA loss; off-resonant saturation not considered.

**Claims affected.** F-02, F-04, F-05.

**What would close it.** Co-fabricated resonators; loss against temperature.

## Topic 5: Modelling and parameter adjustments

**What the paper does.** ABCD cell model, Bloch analysis, coupled-mode simulation with fitted χf, inductance scale, pump-branch network and pump power.

**What standard practice requires.** Separation of fitted from predicted quantities.

**Assessment.** Sound in disclosure: the adjustments are listed. Agreement on the amplifier is a tuned fit; the cause given for the adjustments is untested. This review's Bloch calculation reproduces the stopband centre (8.72 GHz), lower edge (8.18 GHz) and phase-matching frequencies (10.95 and about 11.1 GHz).

**Claims affected.** C-05, D-03, D-04, D-05, D-06.

**What would close it.** A blind prediction.

## Topic 6: Availability

**What the paper does.** No data or code availability statement; the simulator is cited.

**What standard practice requires.** A statement and, preferably, deposited data.

**Assessment.** Gap.

**Claims affected.** None directly.

**What would close it.** Deposit traces behind Figs. 5 and 6 and the analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Analysis repeatable from text | complies | Topics 1–5 |
| P-3 | Headline uncertainties | departs | D-01, E-01 |
| P-4 | Uncertainty propagation | departs | E-02, E-03 |
| P-5 | Calibrations described | complies | Topics 1, 3 |
| P-6 | Effect-absent controls | complies | B-05, F-01 |
| P-7 | Alternatives tested | departs | C-02, D-05, F-04 |
| P-8 | Processing and raw data shown | complies | Topic 2 |
| P-9 | Robustness to smoothing and band | not enough detail to tell | D-01, E-03 |
| P-10 | Evidence proportionate | complies | B-05, H-03 |
| P-11 | Conclusions match results | departs | C-05, H-06 |
| P-12 | Limits (quantum, saturation) | complies | E-03, G-04 |
| P-13 | Numbers consistent and recompute | departs | D-02, E-03 |
| P-14 | Figures match text | complies | D-04, G-01 |
| P-15 | Number of devices, scatter | departs | Topic 2 |
| P-16 | True-gain reference and ripple | departs | Topic 2 |
| P-17 | Noise calibration across band | departs | Topic 3 |
| P-18 | Saturation estimate within assumptions | departs | G-02 |
| P-19 | Loss attribution | complies | Topic 4 |

## Effect on verdicts

No verdict changed.
