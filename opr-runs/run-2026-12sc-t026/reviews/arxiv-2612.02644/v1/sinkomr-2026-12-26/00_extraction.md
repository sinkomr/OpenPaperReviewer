# Phase 0: extraction

## 1. Bibliographic header

- Title: First continuous-wave superconducting accelerator-based X-ray free-electron laser
- Authors as printed: Y. Ding, S. Aderhold, G. Adhikari, C. Adolphsen, L. Alsberg, A. Benwell, T. Beukers, D. Bohler, A. Brachmann, D. Cesar, W. Colocho, J. Cryan, G. Dakovski, F.-J. Decker, D. Dowell, A. Edelen, M. Ehrlichman, A. S. Fisher, E. Fauve, D. Gonnella, P. Heimann, S. Hoobler, X. Huang, Z. Huang, B. Jacobson, G. Just, T. Kabana, P. Krejcik, A. Lutman, D. Magana, A. Marinelli, C. B. Mattison, T. Maxwell, J. May, J. Mock, S. Moeller, J. Morgan, J. Nelson, N. Neveu, H.-D. Nuhn, A. Osman, R. Porter, J. Qiang, T. Raubenheimer, V. Ravindranath, R. Roussel, M. Seaberg, W. Schlotter, S. Shrishrimal, T. Smith, N. Sudar, Y. Sun, J. Tang, T. Vecchione, M. Woodley, L. Zacarias, Z. Zhang, F. Zhou, D. Zhu, Z. Zhu, C. Zimmer
- Server: arXiv, physics.acc-ph. Identifier: arXiv:2612.02644, version v1 (submitted 1 Dec 2026). 14 pages. Publicly available.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2612.02644v1) on 2026-12-26. No ancillary files listed.

## 2. Abstract (verbatim)

"The first continuous-wave superconducting accelerator-based X-ray free-electron laser has been commissioned at the SLAC National Accelerator Laboratory, with evenly spaced pulses at 100% accelerator duty cycle. First lasing was achieved in the summer of 2023 at 1 kHz, with pulse rate and performance steadily ramping up in the following years. In 2025, bunch rates up to 93 kHz were demonstrated, and up to 71 kHz of soft X-ray pulses were delivered to experimental stations, producing average X-ray power up to 20 W. We report the electron beam and X-ray free-electron laser commissioning performance with the continuous-wave superconducting accelerator. An exceptional linac electron beam energy stability (< 5 × 10−5 at 3.75 GeV) at high repetition rate has been routinely achieved, enabling stable X-ray photon energies for user experiments."

The abstract on the arXiv listing matches.

## 3. Figures and tables

- Fig. 1 (p.2): pulse patterns of 120 Hz NC linac, EuXFEL burst mode (600 µs, 220 ns spacing, 10 Hz) and CW at 1.08 µs spacing.
- Fig. 2 (p.4): layout. 35 standard cryomodules plus 3.9 GHz section; 75 MeV, 235 MeV, 1550 MeV, "L3B End E=4 GeV"; 23 CMs for HE upgrade.
- Fig. 3 (p.5): XTCAV lasing off/on and reconstructed power profile, 3.5 GeV, 400 eV. Power peak ≈ 8.8 ± 0.2 GW, FWHM printed 26.8 fs; peak current ≈ 1.1 ± 0.05 kA.
- Table 1 (p.6): design vs achieved 2025. Energy 3.75 GeV; charge 50, 75 pC; 92.9 kHz; ~1 kA; ~30 fs rms; injector emittance 0.5–0.7 (design 0.4) mm-mrad; SXR 200–1300 eV; HXR 1000–3500 eV; electron beam power ~20 kW; X-ray power ~20 W.
- Fig. 4 (p.6): SXR pulse energy vs photon energy, 75 pC, 3.75 GeV, 33 kHz, two shifts in May 2025, with start-to-end simulation. Read from the embedded figure (±5 µJ, ±5 eV): data 646 µJ at 409 eV, 596 at 500, 411 at 750, 316 at 932 (16 May); 359 at 800, 250 at 1100, 111 at 1300, about 12 at 1490 (25 May). Simulation: about 730 at 400 eV, 155 at 1300, 75 at 1490.
- Fig. 5 (p.7): 6 h at 66 kHz, sampled at 1 Hz, from "12/11/2025 20:00". (a) linac ΔE/E, σ = 4.5×10^-5, and pulse rate; (b) pulse energy, σ/µ = 11.2%, and X-ray power (~18 W). Photon energy changed 440 → 380 eV at 22:40.
- Fig. 6 (p.7): 20,000 shots over 0.6 s at 33 kHz. (a) centroid vs linac ΔE/E: σ_centroid = 3.1×10^-4, σ_ΔE/E = 3.5×10^-5, R = 0.44; the drawn line runs from about (−1.35, −5.15) to (1.28, 4.9) in units of 10^-4, slope 3.8 ± 0.2. (b) 20 spectra, 531–539 eV.

## 4. Methods

- Injector: 185.7 MHz NC VHF gun, ~700 keV, Cs2Te cathode; 2-cell 1.3 GHz buncher; laser heater in third-harmonic mode at 75 MeV, gap 31 mm (p.3, 8–9).
- Linac: 280 1.3 GHz and 16 3.9 GHz cavities, 2.0 K; 4 kW solid-state amplifier per cavity; FPGA LLRF; Q0 ~3×10^10 (p.3, 9).
- Diagnostics: DIAG0 line (≤120 Hz), XTCAV, gas monitor detector (SXR), power meter (HXR), BPM in a dispersive area (energy), beam-synchronized acquisition (p.3–4, 7).
- Simulation: Astra, Elegant, Genesis 1.3, IMPACT; injector beam scaled to 0.7 mm-mrad, slice energy spread varied (p.5).
- Feedback: slow (few-second) loops on bunch charge and beam energy (p.6).
- Sample sizes: one 6 h record (1 Hz); one 0.6 s record of 20,000 shots; two shifts for Fig. 4; one XTCAV example; one multiplexing test (Sept 2025).
- Unstated: BPM dispersion value and calibration, BPM resolution; shot selection or cuts for σ in Figs. 5 and 6; bunch charge and beam energy for the Fig. 6 record; X-ray spectrometer and its resolution; gas-detector calibration uncertainty; how peak current and the 0.5 mm-mrad emittance were measured and their uncertainties; data behind the 93 kHz, 71 kHz and 20 W figures.

## 5. Supplementary material

None supplied; the text refers to none. Ref. [55] is "under review".

## 6. Data and code availability

"All data in this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

1. First CW superconducting-accelerator XFEL, at SLAC (abstract; tier 2).
2. Evenly spaced pulses at 100% accelerator duty cycle (abstract; tier 1).
3. First lasing summer 2023 at 1 kHz (abstract; tier 1).
4. Up to 93 kHz bunch rate demonstrated (abstract, summary; tier 2).
5. Up to 71 kHz soft X-ray pulses delivered, up to 20 W average (abstract, summary; tier 2).
6. Linac energy stability < 5×10^-5 at 3.75 GeV routinely achieved (abstract; tier 2).
7. This enables stable X-ray photon energies for users (abstract; tier 2).

## 8. Open questions

- Q-1 (p.7): Why is the Fig. 6a slope about 3.8 when the resonance condition gives 2 for centroid against beam energy?
- Q-2 (p.7): Can the 19% + 14% variance shares be added if charge and linac energy are correlated?
- Q-3 (p.2): 929 kHz / 120 Hz = 7,740; why "over 8,000 times"?
- Q-4 (p.1, 6): How often is < 5×10^-5 met beyond the two records shown?
- Q-5 (p.5): Where are the data for 93 kHz, 71 kHz and 20 W?
- Q-6 (p.6): Does the simulation match Fig. 4 at 1490 eV?
- Q-7 (p.9): Do the 3.9 GHz cavities have 4 kW amplifiers?
- Q-8 (p.8): Do refs [54, 55] show sub-fs pulses above 10 kHz?
- Q-9 (p.6): Table 1 lists SXR 200–1300 eV achieved; no data below ~390 eV is shown.
- Q-10 (p.3, 9): "two buncher cavities" (p.3) and "a 2-cell ... buncher cavity" (Methods).
- Q-11 (p.9): Methods give 4.3 GeV after L3B as planned; Fig. 2 labels L3B end 4 GeV.
- Q-12: Typos "Linac Coherence Light Source" (p.1), "delievered" (p.8).

No text addressed to a reviewer or AI system was found.
