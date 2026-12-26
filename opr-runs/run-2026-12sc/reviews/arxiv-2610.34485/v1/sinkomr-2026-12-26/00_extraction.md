# Phase 0: Extraction

## 1. Bibliographic header

- Title: Real-Time Correlation of Relaxation, Dephasing, and Two-level System Dynamics in Transmon Qubits
- Authors as printed: Ambrose Yang, Alexander M. Young, Paal H. Prestegaard, Atharv Joshi, Matthew S. Ai, Q. Rumman Rahman, Faranak Bahrami, Matthew P. Bland, Jui-Lin Niu, Ourania-Maria Glezakou-Elbert, Ray D. Chang, Jocelyn Liu, Zhengyi Lu, Robert J. Cava, Nathalie P. de Leon, Andrew A. Houck
- Server: arXiv (quant-ph). Identifier arXiv:2610.34485, version v1, submitted 25 Oct 2026. Public: yes.
- Landing page https://arxiv.org/abs/2610.34485v1 (fetched 2026-12-26): one version; no withdrawal, correction, journal reference or ancillary files listed. Notices: none found.
- 24 pages: main text pp. 1-6, appendices A-I pp. 6-22, references pp. 23-24.

## 2. Abstract (verbatim, p. 1)

"Materials improvements in transmon qubits have yielded remarkable advances in qubit lifetimes (T1) and coherence times (T2). However, state-of-the-art superconducting qubits experience temporal fluctuations in their performance, which limit gate fidelities and quantum processor performance. We observe correlated increases in qubit relaxation and dephasing rates that last for minutes to hours, which we call T1 and T2 excursions. Using interleaved lifetime and coherence time measurements, noise spectroscopy, and two-level-system (TLS) spectroscopy, we find that these excursions are caused by single or few strongly-coupled TLS defects that spectrally diffuse into resonance with the qubit frequency. Our measurement protocol provides a powerful tool for understanding the noise sources that cause temporal fluctuations in superconducting qubit performance."

The arXiv listing abstract is the same text.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): (a) T1 vs time, dataset 3, 72 h, excursion at about 26-33 h; (b) T1-limited gate infidelity vs T1; (c) histogram. Threshold T1 = 667 us for 20 ns pulse; 45.5 % of points fail.
- Fig. 2 (p. 3): (a) interleaving scheme; (b,c) example decays, T1 = 747 us, T2E = 882 us, 500 shots; (d) T1, T2E vs time, dataset 1, 54 h; (e) Gamma_phi vs time; (f) Gamma_phi vs Gamma_1 with one-ReLU fit, breakpoint 1.47 kHz, slope 1.12. Text (p. 2): Spearman 0.51, linear slope 0.89 +/- 0.02, integrated autocorrelation time of T1 34 min.
- Fig. 3 (p. 4), dataset 2: (a) CPMG decay N = 3; (b) filter functions; (c) T1, T2(CPMG N=3) over 10 h, windows 3.5-4.5 h (inside) and 7-9 h (outside); (d) S(omega): inside about 4 kHz plateau, outside about 0.8-1 kHz; (e) difference with Lorentzian fit, corner 365 +/- 18 kHz.
- Eq. (1) filter function; Eq. (2) Lorentzian; Eq. (3) Stark shift; Eq. (4) Lorentzian-sum model of Gamma_1(f,t).
- Fig. 4 (p. 5), dataset 7: (a) T1 over 54 h, excursion about 26.8-27.9 h (about 400 to 210 us); (b) population at tau = 100 us vs detuning (-9 to +6 MHz) and time; (c) measured Gamma_1 and model decomposition; excursion reaches about 6 kHz from about 2.5 kHz; (d) linecut averaged 28.90-29.50 h.
- Text (pp. 5-6): r_c = 0.831; Pearson of Gamma_1 with TLS term 0.902, with broadband term -0.056; variance ratio TLS/broadband 10.8.
- Fig. S1 wiring; Fig. S2 readout calibration. Table I (p. 8): 9 datasets, qubits 1,1,1,2,3,4,5,1,1; AC Stark only in datasets 7, 8, 9. Table II time budget.
- Fig. S3 (p. 9): T1, T2E vs time for all datasets. Dataset 7 (panel 7): T2E about 50-70 us, T1 about 400 us. Dataset 8 (panel 8): deep T1 and T2E excursion at about 22-24 h.
- Fig. S4 histograms; Table III Gaussianity p-values; Fig. S5 autocorrelations; Table IV autocorrelation times vs window constant c (c = 5 column: 33.9, 34.4, 59.0, 66.3, 168.7, 51.3, 67.1, 95.2 min).
- Fig. S6 outlier removal (3069 points, 44 removed, including all with Gamma_1 > 3 kHz); Fig. S7 residuals; Fig. S8 (p. 13) piecewise fits, datasets 1, 3, 5, 6 (breakpoints in 1 and 5 inside the data).
- Fig. S9 (p. 16): S(omega) for datasets 6 (corner 454 +/- 36 kHz; readout linewidth quoted as 326 kHz) and 3 (no roll-off). Fig. S10: upward-sloping, discontinuous S(omega), dataset 3. Fig. S11: stretched exponent n drops to about 0.75 during the dataset 3 excursion. Fig. S12: telegraph-noise simulations; stationary n from about 0.97 to 2.9; non-stationary minimum 0.80.
- Fig. S13 Stark calibration (exponents 1.97, 2.12; detuning +/-50 MHz); Fig. S14 T1 fit parameters P0 = 0.095, A = 0.835; Fig. S15 background histogram; Fig. S16 B(f); Fig. S17 peak finding; Fig. S18, S19 fits at t = 29.04 h; Fig. S20 (p. 22) measured vs model Gamma_1.

## 4. Methods (as stated)

- Devices: fixed-frequency Ta-on-Si transmons, fabrication "identical to those in [14]" (p. 6). BlueFors XLD400, Quantum Machines OPX.
- Samples, by location: abstract: none given; main text: "multiple qubits" (p. 2); appendix: "9 datasets across 5 qubits" (p. 7); figures: Fig. 1 dataset 3, Fig. 2 dataset 1, Fig. 3 dataset 2, Fig. 4 dataset 7; conclusion: "state-of-the-art Ta-on-Si transmons" (p. 6). Every dataset appears in Fig. S3; TLS spectroscopy is shown for dataset 7 only.
- Protocol: shot-by-shot interleaving; measurement-based active reset; readout recalibration every 30 min; 300 shots (datasets 2-6) or 500 (1, 7, 8, 9); shotgun order for datasets 7-9.
- Analysis: exponential fits; density-based outlier removal; piecewise-linear (ReLU) fits with BIC; CPMG to S(omega) with delta-function filter approximation, cuts at tau < 0.24 T2 and tau > 2 T2; AC Stark map with peak finding and up to 8 extra BIC peaks.
- Unstated: qubit frequencies, anharmonicities, readout frequencies, chi, kappa per qubit, temperatures, device geometry and junction participation, fitted TLS g and Gamma_d values, which k (number of ReLUs) BIC selected for each dataset, how the uncertainties on 0.89 and on the roll-off frequencies were obtained.

## 5. Supplementary material

The appendices are in the PDF. No external supplement is referred to except that of [14].

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. Correlated increases in relaxation and dephasing lasting minutes to hours occur (abstract; Sec. II). Tier 2.
2. T1 excursions are caused by one or few strongly coupled TLS spectrally diffusing into resonance (abstract; Sec. IV). Tier 2.
3. The T2 (dephasing) excursions have the same cause (abstract; Secs. III-IV). Tier 2.
4. Temporal fluctuations of Gamma_1 are dominated by spectral diffusion of individual strongly coupled TLS (Sec. IV; conclusion). Tier 2.
5. The interleaved protocol is a powerful tool for identifying these noise sources (abstract). Tier 1.

## 8. Open questions

- Q-1 (p. 6, Table I): Why is TLS spectroscopy shown for no dataset with a correlated T1/T2E excursion, although datasets 8 and 9 have AC Stark data on qubit 1?
- Q-2 (p. 5, Fig. S3): Does T2E change during the dataset 7 excursion?
- Q-3 (p. 5, Fig. 4b): Is the excursion feature a Lorentzian that moves into resonance, or does the loss rise at all detunings?
- Q-4 (p. 2, App. D2): Can a one-ReLU fit have anything but a flat segment on one side?
- Q-5 (p. 2): Does the 0.02 uncertainty on the slope allow for the 34 min autocorrelation?
- Q-6 (pp. 3, 14): How does the excess-noise corner of 365 kHz compare with kappa of that qubit?
- Q-7 (p. 3 caption): The Fig. 2 caption gives the correlated and uncorrelated regimes opposite to the text.
- Q-8 (p. 2 vs Table I): 72 h vs 74 h; 54 h vs 53 h.
- Q-9 (p. 5): What are the fitted g values that justify "strongly coupled"?
- No text addressed to a reviewer or AI system was found.
