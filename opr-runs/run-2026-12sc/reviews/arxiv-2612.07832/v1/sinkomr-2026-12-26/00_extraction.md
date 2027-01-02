# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Three-Wave-Mixing Kinetic-Inductance Traveling-Wave Parametric Amplifier with Integrated Diplexers and Bias Tees
- **Authors (as printed):** Linus Hektor, Thomas Descamps, Vittorio Buccheri, Robert Rehammar, Andrea Giachero, Simone Gasparinetti
- **Server:** arXiv:2612.07832v1 [quant-ph], 4 Dec 2026; 18 pages, 14 figures. Public: yes.
- **Notices:** none found on the arXiv abstract page (https://arxiv.org/abs/2612.07832v1, fetched 2026-12-26). No ancillary files listed. No published version found.

## 2. Abstract (verbatim)

"Kinetic-inductance traveling-wave parametric amplifiers (KI-TWPAs) enable broadband, near-quantum-limited amplification of microwave signals. However, three-wave-mixing operation requires a strong pump tone and an additional dc bias, typically combined with the signal using off-chip diplexers and bias tees, limiting performance and scalability. Here, we demonstrate a three-wave-mixing KI-TWPA based on a dispersion-engineered artificial transmission line with fully integrated on-chip diplexers and bias tees. Using calibrated on-chip scattering-parameter measurements at 4 K, we independently characterize the circuit components and transmission-line properties, extracting key material parameters and separating the device response from the surrounding cryogenic measurement chain. At 10 mK and an estimated input pump power of −47.5 dBm, we measure a mean true gain of 13.4 dB over a 1.63 GHz bandwidth and a mean signal-to-noise ratio improvement of 6.1 dB across the same band. A qubit-based power calibration yields an added noise of 1.3 ± 0.1 photons near 5.5 GHz. Our analysis identifies two-level-system-dominated dielectric loss as the primary limitation to the performance of our device. These results demonstrate an integrated KI-TWPA architecture and highlight the value of calibrated component-level characterization for the development of superconducting traveling-wave amplifiers."

The listing abstract is the same.

## 3. Figures, tables, equations

- **Fig. 1 (p. 2):** material stack, unit cell and supercell, chip photo (7 × 7 mm), SEM of line, diplexer/bias-tee circuit, layout, micrograph.
- **Fig. 2 (p. 3):** (a,b) shunt inductors, L□ = 9.5 ± 0.2 pH/□; (c,d) series capacitors, εr = 6.2 ± 0.3.
- **Fig. 3 (p. 4):** low-pass, high-pass, dc-block test structures (data and EM); (d) diplexer, EM simulation only.
- **Fig. 4 (p. 6):** (a–d) L, C, Z, vp of nine uniform lines against finger length with EM; (e,f) short TWPA S21, S11; (g) dispersive wavenumber with models. Read from (a): L from 14.66 pH (2 µm) to 14.20 pH (18 µm), ± 0.02; EM 15.5–15.7 pH.
- **Fig. 5 (p. 7):** (a,b) measured and simulated on–off gain maps; (c) on–off and true gain at 11 GHz pump; (d) ΔSNR against frequency; (e) G and ΔSNR at 5.489 GHz against pump power, maxima 14.8 and 7.5 dB; (f) I-quadrature histograms. Read from 900 dpi crops: smoothed true gain 11.4 ± 0.3 dB at 4.56 and 6.18 GHz, peak 14.4 ± 0.3 dB, 14.2 ± 0.3 dB at 5.49 GHz; smoothed on–off 25.3 ± 0.5 dB at 4.56, 31.2 ± 0.5 dB at 5.49, 31.5 ± 0.5 dB at 6.18 GHz; smoothed ΔSNR 6.47 dB at 5.49 GHz, 6.2 dB at 4.56, 5.0 dB at 6.18; raw ΔSNR near 5.49 GHz spans about 4.7–7.5 dB. Phase 7 re-read the smoothed traces from the vector paths: true gain 11.5, 14.25 and 11.5 dB (peak 14.5) and on–off 25.2, 31.25 and 31.2 dB at 4.56, 5.489 and 6.18 GHz.
- **Fig. 6 (p. 9):** (a) unpumped transmission relative to through line with loss-tangent model; (b) transmission against signal power at zero bias, pump off and at −61, −51, −41 dBm; (c) true gain against signal power at 220 µA, pump −48.5, −48.0, −47.5 dBm with TLS model. Small-signal gains read from (c): about 10.1, 12–13 and 15.2 dB (± 0.3); peaks about 21.3, 21.9, 22.5 dB.
- **Fig. 7 (p. 11):** 4 K probe station. **Fig. 8 (p. 12):** L□(T), Tc = 15.1 K. **Fig. 9 (p. 12):** uniform-line fits. **Fig. 10 (p. 13):** phase matching against χf. **Fig. 11 (p. 13):** dc phase shift, I2*, I4*. **Fig. 12 (p. 14):** 10 mK wiring. **Fig. 13 (p. 15):** transmon calibration. **Fig. 14 (p. 16):** resonator loss.
- **Table I (p. 14):** all material, cell, bias, pump and simulation parameters (source power 3.5 dBm, Ap = 51 ± 2 dB, Ip = 29.5 µA, Idc = 220 µA, L scale 1.055, χf 0.50 in simulation against 0.66 fitted, tan δeff 1.38e-3).
- **Equations:** (1)–(5) parameter extraction; (6)–(9) cell model; (10)–(13) SNR and added noise; (14)–(18) TLS saturation and gain expansion; (C1), (D1), (E1)–(E5), (F1), (J1)–(J5).

## 4. Methods

- **Fabrication (App. A, p. 10–11):** sapphire; 12 nm NbTiN sputtered at 660 °C; e-beam patterned ATL; 120 nm PECVD SiNx; Nb 180 nm ground; Al contacts.
- **4 K measurements (App. B):** Lake Shore CRX-4K, TRM calibration at probe tips, ZVA 67.
- **Samples:** abstract: one "three-wave-mixing KI-TWPA". Methods and results: shunt inductors (3 lengths × 3 copies), series capacitors (5 sizes × 5 copies), low-pass, high-pass, dc-block test structures (count not stated), nine uniform 630-cell lines (2–18 µm), one short TWPA (16 supercells), one full TWPA (1420 supercells, 145 mm), two lumped resonators from an earlier fabrication run (App. K). Conclusion: "a NbTiN kinetic-inductance TWPA". Figures show data for: representative inductors and means, capacitor means, one of each filter, two uniform lines in Fig. 9 (nine in Fig. 4), one short TWPA, one TWPA, two resonators.
- **10 mK (App. H–J):** switches route to TWPA, through line or transmon; HEMT; VNA noise measurement, blocks of M = 1000, Beff = 2.145 kHz.
- **Processing:** 200 MHz moving average on gain, ΔSNR and insertion loss; fits as listed.
- **Unstated:** number of TWPA chips measured or cooled; number K of repeats in the band ΔSNR sweep; signal power used for Fig. 5(a–d); VNA point spacing; whether Fig. 5(d) and 5(e) were taken in the same session; uncertainty of thickness d; switching current at 10 mK.

## 5. Supplementary material

None referred to; appendices A–K are in the PDF. Nothing missing.

## 6. Data and code availability

No data or code availability statement. The simulation package is cited (Ref. [40], Zenodo).

## 7. Headline claims

1. A 3WM KI-TWPA with fully integrated on-chip diplexers and bias tees is demonstrated (abstract, Sec. V). Tier 2.
2. Calibrated on-chip 4 K measurements characterize components and separate them from the measurement chain (abstract). Tier 1.
3. Mean true gain 13.4 dB over 1.63 GHz (abstract, IV A, V). Tier 2.
4. Mean SNR improvement 6.1 dB over that band (abstract, IV B, V). Tier 2.
5. Added noise 1.3 ± 0.1 photons near 5.5 GHz (abstract, IV C, V). Tier 2.
6. TLS-dominated dielectric loss is the primary limitation (abstract, IV D, V). Tier 2.
7. First 3WM gain in a KI-TWPA with on-chip diplexers and bias tees (Sec. I). Tier 2.

## 8. Open questions

- Q-1 (p. 7–8): Is the added noise measured at one frequency consistent with the swept ΔSNR at the same frequency?
- Q-2 (p. 7): Does the on–off minus true gain stay at 16.81 dB across the band?
- Q-3 (p. 1–2): Which of the on-chip elements did earlier 3WM KI-TWPAs already integrate?
- Q-4 (p. 5–6): Why is the measured cell inductance 8 % below EM; is the etched line width measured?
- Q-5 (p. 6–7): What supports attributing the 1.055 and χf = 0.5 adjustments to device-to-device variation?
- Q-6 (p. 9): Is a pump-induced TLS temperature rise the only account of the reduced loss under pump?
- Q-7 (p. 14): Is Ip = 29.5 µA consistent with Pp = −47.5 dBm? (I²Z/2 with Z ≈ 50 Ω gives about −46.6 dBm.)
- Q-8 (p. 6–8): How large is the gain ripple, which the headline averages over 200 MHz?
- Q-9 (all): No data availability statement.
- Q-10 (p. 5): Is pump leakage at the signal ports measured? (The introduction raises it as a concern.)

No text addressed to a reviewer or AI system was found.
