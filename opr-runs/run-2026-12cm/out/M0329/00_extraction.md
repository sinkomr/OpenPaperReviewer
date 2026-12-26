# Extraction

## 1. Bibliographic header

- Title: Reprogrammable spin-wave filtering via S-state/vortex switching in a YIG/CoFeB nanodisk magnonic crystal
- Authors: Junyoung Hyun, Krzysztof Szulc, Mateusz Zelent, Lukáš Flajšman, Maciej Krawczyk, Aswani Gopakumar, Carsten Dubs, Paweł Gruszecki, Sebastiaan van Dijken
- Server and identifier: arXiv:2612.04253v1, dated 2 Dec 2026, 10 pages, 4 figures; public
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2612.04253v1); one version listed; no ancillary files

## 2. Abstract

Verbatim from the listing (it matches the paper's):

> Magnonic crystals whose band structure can be rewritten without changing their geometry are key building blocks for reprogrammable spin-wave circuits. Here, we show that the magnetic texture of CoFeB nanodisks dipolarly coupled to a 63-nm-thick yttrium iron garnet (YIG) film provides such a control parameter. Owing to hysteretic magnetization reversal, the nanodisks can be prepared in either an S state or a vortex state at the same bias field, and the selected state is retained as long as the field is held constant. Micromagnetic simulations show that, at 36 mT, the S state imprints a stray-field landscape onto the YIG film whose out-of-plane component is about nine times stronger than that of the vortex state, switching the magnonic crystal between a strongly and a weakly modulated regime. Broadband spin-wave spectroscopy reveals that this texture switching reconfigures the transmission gaps arising from hybridization between the fundamental magnonic-crystal mode and in-plane transverse standing modes. At 36 mT, the two states produce complementary transmission spectra, in which the passbands of one state coincide with the stop bands of the other, with an amplitude contrast close to one order of magnitude at 2.73 and 2.84 GHz. Super-Nyquist sampling magneto-optical Kerr effect microscopy directly visualizes this state-selective filtering, and band-structure calculations relate it to magnetic-texture-dependent mode hybridization. These results establish the internal spin texture of dipolarly coupled nanomagnets as a degree of freedom for programming spin-wave transport in low-damping magnonic films.

## 3. Figures and tables

Values marked "digitised" come from the vector paths of the figure or from its embedded images.

- **Fig. 1 (p. 3).** (a) device sketch, AFM (d = 180 nm, p = 630 nm, height scale 0-40 nm). (b) MOKE loop: at 36 mT, M/Ms ≈ 0.8 ± 0.1 downward, 0.0 ± 0.1 upward; downward branch leaves saturation near 37-40 mT and reads ≈ 0.5 at 25 mT, 0.2 at 18 mT. (c),(e) in-plane effective field, scale 0-80 mT: digitised S 0.3-80 mT, vortex 0.3-53 mT, far field 37-40 mT. (d),(f) out-of-plane, scale ±89 mT: digitised peaks S 89, vortex 10.3 mT.
- **Fig. 2 (p. 4).** (a)-(c) S21 maps, 0-60 mT. (d)-(f) spectra at 11, 21, 36 mT. (f), digitised, arb. units (bare / S / vortex): 2.60 GHz 3.13 / 1.14 / 2.17; 2.73 GHz 2.98 / 1.05 / 0.26; 2.84 GHz 2.42 / 0.15 / 1.77. Noise floor below 2.50 GHz ≈ 0.06-0.07. Measured onset ≈ 2.53 GHz.
- **Fig. 3 (p. 5).** SNS-MOKE maps at 2.62, 2.73, 2.84 GHz for both states; array at x ≈ 22.5-27.5 µm. Fitted incident wavenumbers (rad/µm, vortex/S): 0.30/0.30, 1.00/1.02, 1.82/1.83.
- **Fig. 4 (p. 6).** Band structures with measured spectra. Marked bands (GHz): S pass 2.67-2.79, stop 2.79-2.87, pass 2.87-3.05; vortex pass 2.57-2.68, stop 2.68-2.77, pass 2.77-3.00. Lowest band at kx = 0: S 2.71, vortex 2.57, bare film 2.53.
- No tables or numbered equations.

## 4. Methods

Samples, as listed: "A 63-nm-thick YIG film was grown on a (111)-oriented gadolinium gallium garnet substrate" (p. 2); "Ta(3 nm)/Ta2O5(1 nm)/CoFeB(34 nm)/Ta(3 nm)" disks, d = 180 nm, p = 630 nm, array 5 µm along x (p. 2). p. 4 calls the disks "33-nm-thick". One device; all figures show it.

- Antennas Ti/Au, 500 nm wide, 150 µm apart; VNA at −20 dBm; field 200 → 0 mT (downward) or 0 → up (upward); S21 recorded 0-60 mT (p. 2).
- SNS-MOKE, 80 MHz, 515 nm, polar (p. 2).
- MuMax3 unit cell, 2.5 × 2.5 × 2.1 nm cells (p. 2). AMUmax 17640 × 126 × 26 cells of 5 × 5 × 4.2 nm, 6 µm excitation region 13 µm before the array, sinc 50 µT, 5 GHz (p. 2-3). COMSOL Bloch calculation (p. 3).
- YIG Ms = 151.1 kA/m, α = 0.0006, Aex = 4.2 pJ/m (fitted); CoFeB Ms = 1150 kA/m, Aex = 16 pJ/m, α = 0.005 (p. 3).

Unstated: S21 background or reference subtraction, averaging and definition of "amplitude"; number of sweeps, devices or repeats; uncertainties; CoFeB composition; depth at which effective fields are evaluated; data fitted for Aex; gyromagnetic ratio or anisotropy; field calibration of each set-up; spatial profile of the simulated excitation; acquisition time of maps.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement in the paper.

## 7. Headline claims

A-01 (two states at one field, tier 2), B-01 (out-of-plane ratio, 2), B-02 (strong/weak regime, 2), B-03 (order-of-magnitude field depth, 2), C-04 (gap reconfiguration, 2), C-06 (complementary spectra, 2), C-07 and C-08 (contrast at 2.84 and 2.73 GHz, 2), C-14 (contrast confirmed three ways, 2), D-02 (imaging, 2), E-01 (band-structure explanation, 2), F-01 and F-02 (control parameter, 2). Locations are in the registry.

## 8. Open questions

- Q-1: Is the S21 amplitude ratio about 8 at 2.73 GHz in the plotted data? (p. 5)
- Q-2: Is the disk thickness 33 or 34 nm? (p. 2, 4)
- Q-3: Does the in-plane field modulation also differ by an order of magnitude? (p. 3-4)
- Q-4: What carries S-state transmission below the calculated S-state band edge? (p. 6)
- Q-5: Are the S21 spectra background-subtracted, and how? (p. 2)
- Q-6: At what depth are effective fields evaluated? (p. 3)
- Q-7: Which data fixed Aex = 4.2 pJ/m? (p. 3)
- Q-8: Do the map wavelengths agree with the dispersion at 36 mT? (p. 5)
- Q-9: Were the Ref. 26 disks always in the vortex state? (p. 2)
- Q-10: Was the state switching repeated? (p. 2)

No text addressed to a reviewer or an AI system was found.
