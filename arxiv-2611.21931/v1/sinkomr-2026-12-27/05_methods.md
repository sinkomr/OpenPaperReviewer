# Phase 5: Methods deep-dive

## Topic 1: Differential reflectivity and extraction of weights

**What the paper does.** (R_ML − R_ref)/R_ref with a white lamp; areas above a local baseline, normalized to unit sum; splitting from minima; Monte Carlo over baseline and limits (p. 7).

**What standard practice requires.** A resonance in a thin-film stack mixes absorptive and dispersive parts, so weights are usually taken from a line-shape or transfer-matrix fit, with repeatability (unverified judgement of this review).

**Assessment.** Sound for positions and splitting: two dips are clear at all temperatures. Gap for weights: the paper reports dispersive asymmetry (Note 4) and does not model it; the AP dip is shallow; Z_AP scatters far beyond its bars.

**Claims affected.** C-05, C-06, C-07.

**What would close it.** Repeated acquisitions, a transfer-matrix fit, and bars that include both.

## Topic 2: Density and trion energy from the model

**What the paper does.** Compares Z and splitting with the Fermi-polaron model for n = 0.8, 0.9 and εT = 24–28 meV (p. 4). No fit statistic.

**What standard practice requires.** A stated objective function, joint confidence region and list of fixed inputs (unverified judgement).

**Assessment.** Gap. The model itself is established [C-004]. This review solved Eq. (1) numerically at finite temperature with one-valley E_F = πħ²n/m_e, m_e = 0.6, m_X = 1.2 m0 (assumed), absorption at E + iη with η = 5 meV. At n = 0.8, εT = 26 it gives splitting 29.5 (8 K) and 30.75 meV (90 K) and Z_AP 0.195 and 0.158, against about 29.4, 31.5, 0.20 and 0.165 read from Fig. 2. Slopes at 8 K, εT = 26, n from 0.5 to 1.2: splitting 27.75→31.25 meV, Z_AP 0.142→0.258. Changing m_X from 1.0 to 1.4 or (m_e, m_X) to (0.5, 1.2) or (0.7, 1.3) moves the splitting by up to 0.75 meV and Z_AP by up to 0.018, of order ±0.1×10^12 in n. A joint fit to the twelve values read from Fig. 2b,c gives χ² ≈ 170 with the plotted bars; with the Z bars set to the observed scatter (0.07) it gives χ² ≈ 7, n ≈ 0.9 and a 95 % range of 0.8–1.1×10^12 cm^-2, εT 25.4–27.5 meV (threshold Δχ² = 4 on each profile).

**Claims affected.** C-06, C-07.

**What would close it.** The fit with correlation, m_e, m_X, η and the reflectance construction stated, and the code.

## Topic 3: PL calculation and comparison

**What the paper does.** Detailed balance on A(ω), convolution with a 10 meV Lorentzian (p. 7); per-temperature energy alignment (Supp. Fig. 7); each curve normalized.

**What standard practice requires.** The procedure of the source theory [C-004], with adjusted quantities listed.

**Assessment.** Gap. The plotted curves at 8.7 K are Gaussian of 10 meV FWHM, not Lorentzian (a correction to Methods: the data's high-energy side follows the Gaussian); width and energy are taken from data; RP intensity and low tail disagree. Sound: the log-scale comparison of Supp. Fig. 7 is shown openly and lets a reader see the disagreement.

**Claims affected.** E-02 to E-09, E-13.

**What would close it.** Code and recomputed figures.

## Topic 4: Samples, controls and replication

**What the paper does.** One nitride and one hBN stack; temperature, power, map and polarization data only for the nitride one. Maps cover several islands.

**What standard practice requires.** A comparison differing only in the factor tested, and replicates (C-CONTROLS 1, C-STATISTICS 1).

**Assessment.** Gap for attribution; maps are a sound test of uniformity within the stack.

**Claims affected.** D-01, D-02, F-05.

**What would close it.** Replicate stacks, a half-nitride half-hBN device, or gating.

## Topic 5: Power, heating and spatial checks

**What the paper does.** Power series 0.015–0.265 mW; maps at 0.14 mW.

**Assessment.** Sound: linear intensity and stable width argue against heating or photodoping changing the line shape at 8 K (B-10). Power for the temperature series is not stated.

**Claims affected.** B-09, B-10, B-11.

**What would close it.** State the power per series; tabulate map statistics.

## Topic 6: Availability

**What the paper does.** Data DOI is a placeholder; no code.

**Assessment.** Gap.

**Claims affected.** F-07.

**What would close it.** Deposit data and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code identifier | departs | F-07; Topic 6 |
| P-2 | Values agree across paper | departs | B-02, B-08; F-04 |
| P-3 | Derived numbers recompute | complies | E-11, E-10 |
| P-4 | Figures show the text | departs | B-09, E-04, E-05 |
| P-5 | Separate panels, separate data | complies | Figs. 1–3 show distinct noise |
| P-6 | Matched control | departs | D-01; Topic 4 |
| P-7 | Alternatives tested | departs | D-01, E-13 |
| P-8 | Independent density evidence | departs | C-06, E-08 |
| P-9 | Conclusions within results | departs | E-03, E-09 |
| P-10 | Values within established limits | complies | No value found outside limits |
| P-11 | Processing described and robust | departs | E-06, C-05 |
| P-12 | Independent samples | departs | D-01; Topic 4 |
| P-13 | Scatter matches bars | departs | C-05 |
| P-14 | Uncertainty includes assumptions | departs | C-06, F-06 |
| P-15 | Spectral and reference calibration | not enough detail to tell | No calibration stated; Topic 1 |
| P-16 | Dispersive line shape handled | departs | Topic 1 |
| P-17 | Carrier control for assignment | departs | B-03; assignment still accepted |
| P-18 | Ordinary broadening separated | departs | E-13 |
| P-19 | Stated broadening procedure used | departs | E-06 |
| P-20 | All model inputs and effects | departs | C-06; Topics 2, 3 |

## Effect on verdicts

No verdict changed.
