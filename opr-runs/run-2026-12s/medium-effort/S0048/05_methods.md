# Phase 5: Methods deep-dive

## Topic 1: Raman baseline and the definition of T*

**What the paper does.** Fits Eq. 1 (frequency) and Eq. 2 (width) to the spectra and calls T* the temperature below which data depart from the fit (Sec. 3B, pp. 5-6; Figs. 2, 3, S5). Raman data: 632.8 nm, 3-4 mW, ~1 cm-1 resolution, Lorentzian fits (p. 3).

**What standard practice requires.** The baseline is fitted on a stated range above the onset and held fixed; the onset is found by an objective criterion with an uncertainty (ad hoc P-24; Balkanski model, C-006, record verified only).

**Assessment.** Gap. The fit range is not stated (the text says only that the fit "matches well up to 130 K", p. 5). The baselines in Figs. 2 and S5 are the same kind of curve, flat below ~40 K, so the baseline is a free curve through the points at T > ~120-130 K and a "departure" below that range is a property of the extrapolation. In Phase 7 the S5 modes A5, B6 and A7 were re-read as lying ~0.1-0.15 cm-1 below their baselines at 45-100 K, so they depart too (B-02). There is no uncertainty on T*, which is 120 K by decree in Raman and magnetisation and ~110-150 K in other figures. Good: temperature stepping is dense (~10 K), error bars are shown, the spectral resolution and power are stated.

**Claims affected.** B-02, B-03, B-07, F-04, F-05.

**What would close it.** Fit ranges and parameters for every mode and a change-point analysis giving T* with a confidence interval.

## Topic 2: Quantifying spin-phonon coupling

**What the paper does.** Eq. 3 with phi(T) = (1 - T/TN)^gamma, S = 3/2, fits shown in Fig. S6, values in Table 1 (pp. 6, 8-9, 21).

**What standard practice requires.** An order-parameter function that is non-zero over the fitted range, stated exponent, uncertainties and a comparison across all modes (P-26, Granado C-007, record verified only).

**Assessment.** Gap. phi(T) vanishes at TN = 38 K, yet the fitted curves extend to ~95-100 K for six modes and ~50 K for A8 and A9 (Fig. S6); no gamma, units or uncertainties; 12 of 19 modes; values from ~25% below to ~40% above what Delta omega(0) read from Fig. S6 implies (B-05). The constants apply, at best, to T < TN and say nothing about T* - TN.

**Claims affected.** B-03, B-05, B-06.

**What would close it.** The fit table with gamma, range and uncertainties for all modes, and a lattice (quasi-harmonic) term from measured lattice parameters (P-25).

## Topic 3: Transport and photoconductivity

**What the paper does.** Four-probe R(T) at 0.1 uA on cooling; two-probe I-V at 632.8 nm and 2 mW, current at -10 V (pp. 3, 9-10, 22).

**What standard practice requires.** Reproducible warming and cooling sweeps, contact characterisation, a linear-regime measurement, power dependence (P-5, P-6, P-20).

**Assessment.** Mixed. Good: raw I-V curves are shown in Fig. S7, and the OFF and ON values recompute to Fig. 4b. Gap: one run; data end at ~270 K; low-T saturation at 13.5 Mohm not discussed as an instrumental limit; photoconductivity is a two-probe non-linear (S-shaped) response, so contact effects mix in; 12 points joined by a smoothing curve; T* marked at 135 K and 150 K in the two panels.

**Claims affected.** C-01, C-02, C-04.

**What would close it.** Warming and cooling sweeps with several devices, linear-regime or four-probe photoconductivity, and a power series.

## Topic 4: Photoluminescence decomposition

**What the paper does.** Gaussian decomposition of PL at each temperature; S = I(0-1)/I(0-0) (p. 10; Fig. 5).

**What standard practice requires.** The same model across the temperature range, uncertainty on S, a stated set-up (P-9, P-28, P-29).

**Assessment.** Gap. The PL set-up is not in Methods. At 120 K the four-component fit is consistent with a Poisson progression (I2/I0 ~0.31 against 0.30 expected for S = 0.77, readings +/- 0.05), which is good practice; above T* the two components used are ~87 meV apart, so the S values for 170-300 K are not the same quantity. Error bars are mostly absent.

**Claims affected.** D-02, D-03, D-04, E-03.

**What would close it.** The set-up details, a common model and uncertainty on S, and the replication on other crystals.

## Topic 5: Heterostructure design and Raman analysis

**What the paper does.** One CrPS4 (~42 nm) / In2Se3 (~96 nm) flake; isolated and overlapped regions of In2Se3; 532 nm Raman 10-300 K (pp. 3, 11-14).

**What standard practice requires.** A non-magnetic partner control, several devices, a thickness series, identical fit protocols (P-31, P-32, P-33).

**Assessment.** Gap. No control layer, one device, the isolated region on SiO2 and the overlapped region on CrPS4; laser power and sample temperature not stated for the 532 nm measurements; fit ranges not stated; heterostructure fit baselines differ from isolated ones (F-05). Good: the isolated flake serves as a reasonable internal reference, and the isolated-flake data are smooth.

**Claims affected.** F-01 to F-08.

**What would close it.** A non-magnetic-partner control heterostructure, several devices and a common-parameter joint fit.

## Topic 6: Magnetometry and sample characterisation

**What the paper does.** SQUID-VSM at 100 Oe and 2 T; STEM, XRD, EDS (pp. 3-5, 18).

**What standard practice requires.** Stated Curie-Weiss fit range and parameters (P-30); sample quality metrics where relevant.

**Assessment.** Largely sound for what is needed (TN, orientation, structure), with the Curie-Weiss fit range and parameters unstated and the XRD quality not quantified.

**Claims affected.** A-02, A-04, A-05.

**What would close it.** CW parameters, fit-range stability, rocking curve.

## Topic 7: Replication, uncertainty and availability

**What the paper does.** Single crystal batch and single heterostructure; no replicate counts; no stated uncertainty on T*, S, lambda or shifts; no data and code availability statement; no PL methods.

**What standard practice requires.** Replicates, uncertainty on headline quantities, data availability (P-1, P-2, P-3, P-20).

**Assessment.** Gap. Methods omit PL, laser power for 532 nm Raman, temperature calibration under laser heating, and the number of samples.

**Claims affected.** All headline claims (E-04 specifically).

**What would close it.** Replicates, uncertainties, deposited raw spectra and fit tables.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 1, 2; B-03, B-05 |
| P-3 | Uncertainty on quantities | departs | Topics 2, 4, 7; B-05, B-06 |
| P-4 | Uncertainty propagation | departs | B-05; Topic 2 |
| P-5 | Calibration, sample temperature | departs | Topics 3, 7; C-01, C-03 |
| P-6 | Control where effect absent | departs | F-06; Topic 5 |
| P-7 | Objective T*, analysis fixed in advance | departs | Topic 1; B-03 |
| P-8 | Alternatives tested | departs | E-02, F-06, D-04 |
| P-9 | Processing steps described | departs | Topics 1, 4; D-02 |
| P-10 | Raw next to processed | complies | Figs. S4, S10, S11 show raw spectra; Topic 4 |
| P-11 | Robustness to processing | departs | Topic 1; B-03, F-05 |
| P-12 | Tier-3 evidence strength | departs | E-01, E-02, F-06 |
| P-13 | Independent lines of evidence | complies in part | E-01 (several probes, one sample) |
| P-14 | Conclusions match results | departs | E-04, F-07 |
| P-15 | Values beyond limits | not applicable | S ~0.8 and lambda values are unremarkable (no limit exceeded) |
| P-16 | Same values everywhere | departs | T* (110-150 K), TN (38, 40 K), A3 assignment; B-06 |
| P-17 | Numbers recomputable | complies in part | 29 meV = 234 cm-1 ok; lambda not reproducible (B-05); photocurrent recomputed ok (C-02) |
| P-18 | Figures show what text says | departs | Fig. S5 caption; Topic 1; B-02 |
| P-19 | Separate panels separate data | complies | no duplication found; Fig. 8 vs Fig. 7 are different quantities; F-05 compares 8a,b with 8c,d |
| P-20 | Number of independent samples | departs | Topic 7 |
| P-21 | Effect sizes with uncertainty | departs | B-03, F-08 |
| P-22 | Analysis choices disclosed | departs | B-02, B-06 |
| P-23 | Scatter fits measurement | complies in part | Fig. 3c A3 scatter beyond error bars; Fig. 4b smoothed; C-02 |
| P-24 | Baseline fit range fixed, objective onset | departs | Topic 1 |
| P-25 | Quasi-harmonic term separated | departs | B-03, E-02 |
| P-26 | Order-parameter function valid | departs | Topic 2; B-05 |
| P-27 | All modes shown or selection stated | departs | Table 1 12 of 19; Figs. 2, S5 |
| P-28 | Same vibronic model across T | departs | Topic 4; D-02 |
| P-29 | Uncertainty and replicates on S | departs | D-02, D-03 |
| P-30 | CW fit range, parameters | departs | A-04, A-05 |
| P-31 | Non-magnetic control layer | departs | F-06 |
| P-32 | Probed depth vs layer thickness | departs | F-06 |
| P-33 | Shifts vs resolution, common fit range | departs | F-01, F-04, F-05 |

## Effect on verdicts

No verdict changed.
