# Extraction

## 1. Bibliographic header

- Title: Excess noise and electron-phonon energy transfer in Au wires: Length and temperature effects
- Authors (as printed): Yuxin Wan, Dale T. Lowder, Liyang Chen, Manasi Mandal, Gavin Joyce, Douglas Natelson
- Server and identifier: arXiv:2611.31519v1 [cond-mat.mes-hall], submitted 23 Nov 2026; 29 pages, 10 figures
- Publicly available: yes
- Notices: none on the arXiv abstract page (fetched in this run); no ancillary files listed.

## 2. Abstract (verbatim)

"As a mesoscopic diffusive wire at low temperatures is driven out of equilibrium by a current, excess noise is observed compared to the equilibrium Johnson-Nyquist fluctuations. The expected form of the excess noise varies depending on the relative rates of wire traversal, electron-electron inelastic energy transfer, and electron-phonon inelastic energy transfer. We measure noise as a function of bias current in diffusive Au nanowires on SiO₂/Si with lengths ranging from sub-μm to 30 μm and temperatures from 3 K to 50 K, to map out the interplay between charge shot noise and the crossover to electron self-heating and phonon-dominated noise suppression. As expected qualitatively, shot noise is suppressed with increasing wire length and substrate temperature, as electron-phonon scattering is of increasing importance. In long wires, the simple model of electron-phonon energy loss known to be quantitatively effective below a few Kelvin underpredicts the excess noise in the high bias, high temperature limit. This issue is more severe in wires on SiO₂/Si than on bare Si, implying that interfacial thermal conduction must be considered in the thermal path even at comparatively high temperatures."

The listing abstract is the same.

## 3. Figures, tables and equations

- Fig. 1 (p. 9): measurement schematic; bias through two large resistors, stated 220 kΩ each (p. 8).
- Fig. 2 (p. 10): 100 Ω resistor calibration. A = 7.768e8, S_bg = 1.012e-11 V²/Hz (p. 10).
- Fig. 3 (p. 11): dV/dI vs I, wire 1-4; zero-bias 28.25 to 29.3 Ω from 3.3 to 40 K; bias change about 0.1 Ω.
- Eqs. (1)-(4) (pp. 5-8): L_ee, T_e(x) heat equation with Γ(T_e^5 - T_ph^5), Nagaev integral.
- Eqs. (5)-(8) (pp. 9-12): calibration; Fano-factor form; excess noise; thermal-noise excess.
- Table 1 (p. 13): wire, length, width, R at 3 K: 1-4 449 nm, 101 nm, 28.24 Ω; 1-12 1.623 µm, 101 nm, 54.99 Ω; 3-8 768 nm, 79 nm, 30.46 Ω; 3-11 2.752 µm, 86 nm, 69.43 Ω; SiO2/Si 29.8 µm, 100 nm, 635 Ω; bare Si [26] 30.0 µm, 100 nm, 525 Ω.
- Fig. 4 (p. 14): SEM images; effective F vs T. Read at 130 dpi, ±0.005: (1-4, 3-8, 1-12, 3-11) at 3 K 0.32, 0.265, 0.19, hidden; 5 K 0.27, 0.245, 0.163, 0.180; 10 K 0.212, 0.225, 0.112, 0.113; 20 K 0.145, 0.167, 0.052, 0.090; 40 K 0.062, 0.133, 0.034, 0.038.
- Fig. 5 (p. 15): wire 1-4 S_V(I) at 3-40 K. F = 0.322, 0.269, 0.241, 0.212, 0.145, 0.062.
- Fig. 6 (p. 16): wire 1-12. F = 0.190, 0.163, 0.140, 0.112, 0.054, 0.034.
- Fig. 7 (p. 18): 30 µm wires, excess noise, two temperatures each. F = 0.0218 (SiO2, 3 K), 0.0160 (Si, 3 K).
- Fig. 8 (p. 20): SiO2 wire, 3-30 K, with Eq. (3) curves. Largest-bias points (±0.05e-19): 3 K 4.75, 5 K 4.23, 10 K 3.04, 20 K 1.68, 30 K 1.14 (units 1e-19 V²/Hz). Best Γ: 2e9, 2e9, 1e9, 1e9, 3e8, 1.2e8.
- Fig. 9 (p. 21): Si wire, 3-40 K. Largest-bias points (±0.01e-19): 3 K 2.23, 5 K 1.85, 7 K 1.43, 10 K 0.89, 20 K 0.248, 40 K about 0.08. Best Γ: 7e9, 6e9, 5e9, 4e9, 2e9, 5e8.
- Fig. 10 (p. 23): SiO2 wire, toy model at 5 K (a = 1.5e7 K²/W) and 30 K (a = 1.02e7 K²/W), Γ = 4, 5, 6e9 (curves overlap).

## 4. Methods

- Samples (p. 12): four short wires plus one long wire on 300 nm SiO2/Si in two depositions (1-4 and 1-12; 3-8, 3-11 and long); one long wire on bare Si, cited to [26]. Abstract: "Au nanowires on SiO₂/Si with lengths ranging from sub-μm to 30 μm". Results and conclusion use the same five SiO2 wires and add the Si wire.
- Fabrication: e-beam lithography, 1 nm Ti / 18 nm Au, 2/200 nm Ti/Au pads.
- Noise: cross-correlation of two chains, 2e6 points at 10 MHz, 300 spectra, three repeats; band 80-300 kHz, "narrower regions within this band are sometimes used".
- dV/dI: lock-in at 7.7 Hz.
- Fits: F by fitting Eq. (7); error bars from chi-square. Γ by comparing Eq. (3) solutions for a set of values.
- Unstated: which narrower bands and data cuts were used for which data set; fit weights and chi-square values; how the best Γ was chosen; fabrication and history of the bare-Si wire; whether the zero-bias noise equals 4k_B T R; T_ph used; how a was chosen.

## 5. Supplementary material

None referred to. Data and analysis code are deposited at doi:10.5281/zenodo.21282886 (ref. [39]); parts were downloaded and read in this run.

## 6. Data and code availability

"The data for this study are available via public archive. [39]"

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| F close to 1/3 in the shortest wires at 3 K | p. 3 | 2 |
| Shot noise suppressed with length | abstract | 1 |
| Shot noise suppressed with temperature | abstract | 1 |
| Eq. (3) model underpredicts high-bias, high-T noise | abstract | 2 |
| Effect more severe on SiO2 than on Si | abstract | 2 |
| Interfacial thermal conduction must be considered | abstract | 2 |
| Toy model with phonon heating fits the SiO2 data | conclusions | 2 |

## 8. Open questions

- Q-1: Do the Table 1 resistances agree with "Ohm-level" contact resistance? (p. 13)
- Q-2: Is the promised explanation of the higher resistance of 1-4 and 1-12 given? (p. 13)
- Q-3: Does a contact resistance of "several Ohms" really give F > 1? (p. 13)
- Q-4: Can 172 µA be driven through 2 x 220 kΩ from a DAQ? (p. 8)
- Q-5: Is Fig. 4(b) monotonic in length? (p. 14)
- Q-6: Where are the 50 K data named in the abstract? (abstract)
- Q-7: Does Ref. [26] contain the 30 µm bare-Si Au wire? (p. 13)
- Q-8: Do the ratios 2.5x and 9x follow from Figs. 8 and 9? (p. 22)
- Q-9: Is the zero-bias noise equal to the Johnson value? (p. 12)
- Q-10: Does the toy model constrain Γ? (p. 23)
- Q-11: Is novelty of the length and temperature trend claimed against [10, 11]? (p. 24)
- Q-12: Is the Au electron-phonon scaling checked against an independent thermometer? (pp. 17-22)
