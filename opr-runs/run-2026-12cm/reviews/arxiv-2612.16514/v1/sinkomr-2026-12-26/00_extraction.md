# Phase 0: Extraction

## 1. Bibliographic header

- Title: Multifunctional Synaptic Learning and Neuromorphic Computing Using Sol-Gel-Derived VO2-Based Memristive Devices
- Authors as printed: Koushik Mondal, Pawan Kumar Ojha, Dip Manna, Subhajit Karmakar, Prasanta Karmakar, Supratic Chakraborty
- Server: arXiv (cond-mat.mtrl-sci), arXiv:2612.16514v1, submitted 10 December 2026. 28 pages. Publicly available.
- Notices: none found on https://arxiv.org/abs/2612.16514v1 (no withdrawal, no journal reference, no ancillary files).

## 2. Abstract (verbatim)

"Neuromorphic devices with the ability to mimic synaptic plasticity and associative learning of the human brain offer promising opportunities for design and fabrication of artificial intelligence-based hardware system. In this work, Ag/VO2/Si devices are investigated for resistive switching and neuromorphic applications where VO2 thin-films were grown using sol-gel route. The device exhibits bipolar analog resistive switching under consecutive voltage sweeps with SET and RESET transitions occurring under negative and positive bias, respectively. The switching characteristics remain reproducible over 200 cycles while retention measurements demonstrate stable high- and low-resistance states for 3000 s. Analysis of the conduction mechanism indicates a transition from ohmic to trap-controlled space-charge-limited conduction in the high-resistance state whereas the low-resistance state exhibits space-charge-limited and near-ohmic conduction regimes. Furthermore, the device emulates most of the important synaptic functionalities e.g. long-term potentiation and depression and paired-pulse facilitation (PPF). The PPF response exhibits a gradual decrease with increasing interpulse interval and follows a single exponential relaxation behaviour with a characteristic time constant of 173.34 ms. The device is also able to demonstrates Pavlovian associative conditioning property where repeated pairing of electrical stimuli enhances the response of the previously neutral stimulus. These results highlight the potential of the sol-gel-grown VO2 thin-film as the active layer in Ag/VO2/Si device to mimic different properties signal conduction in neurons in human brain in a single device platform offering prospects for neuromorphic computing systems."

The arXiv listing abstract matches.

## 3. Figures, tables, equations

- Fig. 1 (p. 19): (a) XPS V 2p and O 1s; (b) C 1s; (c) GIXRD with (011) 27.93°, "(220)" 55.5°, sharp peak labelled Si(113) near 51.9°, inset Gaussian fit; (d) SEM, 200 nm scale bar, grain histogram, mean 207 nm (bins sum to about 113 grains). In (c) the 55.5° feature is taller than the 27.9° peak (heights about 160 and 120 pixels on a 300 dpi render) and has a shoulder near 54°. In (a) the component labelled "O-Vacancy" peaks near 531.6 ± 0.2 eV.
- Fig. 2 (p. 20): (a) semilog I-V, cycles 1 to 200 (±5 V); (b) five sweeps, linear.
- Fig. 3 (p. 21): (a) HRS log-log, slopes 1.15, 1.75, 3.56; (b) LRS, three fitted segments labelled 1.22, 2.10, 2.10. At 0.065 V both states read about 2.4 to 2.6×10^-5 A; at 5 V both about 6×10^-2 A; at 1 V about 8×10^-4 A (HRS) and 2×10^-3 A (LRS), each ±20% from the log axis. (c) retention at 2.5 V, 3000 s, LRS 18 to 17 mA, HRS 7.9 mA; (d) LRS 14.5 to 22.5 mA, HRS about 7 to 10.5 mA over cycle index up to about 212; (e, f) histograms, each summing to about 212 counts.
- Fig. 4 (p. 22): (b) −2.5 V, 100 ms pulses, current 8.05 to 9.75 mA; (c) +2.5 V, 12.8 to 10.6 mA; (d) each branch normalised to its own maximum (start 0.83, end 0.83).
- Fig. 5 (p. 23): (a) pulse pair, first pulse current rises 4.73 to 4.92 mA within the pulse, second flat at 4.94 mA (±0.03 mA); (b) PPF at Δt = 40, 60, 80, 100, 200, 400, 600, 800 ms: 104.31, 104.12, 103.90, 103.60, 102.98, 102.27, 102.09, 102.07 % (±0.03 %); fit label τ = 173.3419 ms, Adj. R² = 0.99535.
- Fig. 6 (p. 24): (b) relaxation for N = 25, 75, 125, read values ≅39, 41, 45 µA at 30 s; (c, e, g) learning, 12.8 to 13.25, 13.35, 13.4 mA; (d, f) forgetting and re-forgetting, about 40 to 41 µA.
- Fig. 7 (p. 25): Pavlov pulse train and current. NS 2.72 mA; first −2 V segment of the paired block about 3.7 ± 0.1 mA; last about 4.15 mA; CS 4.04 mA; US 8.6 to 9.4 mA.
- Fig. 8 (p. 26): (b) pulse ramp, label V ≅ 1 V, I ≅ 0.14 mA; current about 2.7 mA at 2.5 V; (c) 7 V injury with 1, 3, 5 s; (d, e) no injury about 3 mA, after 7 V 116 mA, after 8 V 134 mA at 2.5 V.
- Fig. 9 (p. 27): Morse "SCIENCE"; dots at −2 V give 3.16 mA at first, 4.7 to 5.4 mA later; dashes at −3 V give 12.2 to 13.2 mA.
- Fig. 10 (p. 28): (a) network schematic; (b) accuracy vs epoch, "Dual Memristor STE" and "Baseline ANN"; (c) confusion matrix, diagonal sum 9608; (d) ROC, AUC 0.998 to 1.000.
- Eqs. 1, 2 (p. 4): precursor reactions. Eq. 3 (p. 8): PPF(%) = 100[1 + C exp(−Δt/τ)]. Eqs. 4 to 13 (p. 14): weight model, LTP fit τ = 12.369013042122612 pulses.
- No tables.

## 4. Methods as stated (pp. 4, 13, 14)

- 1.81 g V2O5, 2.5 g oxalic acid dihydrate, 15 mL water, 80 °C 60 min; 0.1 g PVP; filtered; spin 3500 rpm 40 s on plasma-cleaned n++ Si(100); 100 °C 5 min; 550 °C 3 h in Ar 300 sccm, 10 °C/min.
- GIXRR, GIXRD (incidence 1°, to 80°), XPS (Al Kα 1486.6 eV, pass energy 20 eV, C 1s 284.8 eV reference, CasaXPS), FE-SEM.
- Circular Ag top electrodes by e-beam evaporation; Keithley 2636B for DC and pulse.
- Samples: "Ag/VO2/n++-Si device" throughout (abstract, methods, results, conclusion). No count of devices or films is given anywhere.
- MNIST: 784-512-10 network, 60000 training and 10000 test images, straight-through estimator.

Not stated: film thickness (GIXRR is listed but no result is shown), electrode area, number of devices, compliance current, sweep rate, pulse rise time and sampling, read voltage for Figs. 4, 5, 6c-g, 7, 8, 9, which terminal is driven (only "Ag top electrode" in the mechanism paragraph), XRD wavelength, training pulse voltage for Fig. 6b beyond "−2.5 V, 300 ms", Nmax, α, batch size and learning rate of the network, any temperature-dependent transport.

## 5. Supplementary material

None supplied, none referred to, no arXiv ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Predominantly monoclinic VO2 confirmed | Conclusion | 2 |
| Bipolar analog switching | Abstract | 1 |
| Reproducible over 200 cycles | Abstract | 1 |
| Stable states for 3000 s | Abstract | 1 |
| Conduction regimes and mechanism | Abstract | 2 |
| LTP and LTD emulated | Abstract | 2 |
| Single-exponential PPF, τ = 173.34 ms | Abstract | 2 |
| Pavlovian associative conditioning | Abstract | 2 |
| Platform for neuromorphic computing | Abstract | 2 |
| Learn-forget-relearn memory dynamics | Conclusion | 2 |
| Morse-code pattern discrimination | Conclusion | 2 |
| MNIST about 96% | Sec. 4.4 and Conclusion | 2 |

## 8. Open questions

- Q-1 (p. 15): Why does the conclusion give 96% for a single-memristor configuration when Sec. 4.4 gives about 90% for single and about 96% for two?
- Q-2 (p. 24): Are Fig. 6b (N = 25) and Fig. 6d separate records?
- Q-3 (p. 25): How large is the −2 V response before any paired pulse, and where is the unpaired control?
- Q-4 (p. 8): How can Eq. 3, which tends to 100%, describe data that level at 102%?
- Q-5 (p. 4): Is Eq. 2 balanced?
- Q-6 (p. 5): Does d = 3.26 Å follow from 2θ = 27.93°?
- Q-7 (p. 19): Is the (011) reflection stronger than "(220)" in Fig. 1c, and can Si(113) lie at 51.9°?
- Q-8 (p. 22): Do the separately normalised LTP and LTD branches show reversal?
- Q-9 (p. 26): Is the 116 to 134 mA state after "injury" recoverable?
- Q-10 (p. 21): What are the states at a low read voltage?
- Q-11 (pp. 13-14): Broken cross-references ("Figure ??", "[?]").
- Q-12 (p. 7): Reference [41] is given as a study of Ag/VO2-x/Si devices; is it?
- No text addressed to a reviewer or an AI system was found.
