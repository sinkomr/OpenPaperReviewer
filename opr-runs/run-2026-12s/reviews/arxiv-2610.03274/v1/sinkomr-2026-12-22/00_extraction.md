# Extraction

## 1. Bibliographic header

- Title: Second-order Raman and anharmonic lattice dynamics in lead-halide perovskites
- Authors as printed: Chao Shen, Florian Kluibenschedl, Ayan A. Zhumekenov, Mikhail Lemeshko, Osman M. Bakr, Artem G. Volosniev, Zhanybek Alpichshev
- Server: arXiv:2610.03274v1 [cond-mat.mtrl-sci], submitted 2 October 2026 (paper dated 5 October 2026). Public.
- Notices on the abstract page (https://arxiv.org/abs/2610.03274v1): none found. No comments field, no ancillary files.

## 2. Abstract (verbatim)

"We explore the microscopic origin of THz-driven lattice dynamics in methylammonium lead bromide CH3NH3PbBr3 using two-dimensional THz Kerr-effect spectroscopy. The analysis of the experiment enables discrimination between competing nonlinear excitation mechanisms and reveals that the dominant pathway is phonon-mediated rather than purely photonic. In particular, we argue that the commonly observed 1.15 THz Raman-active Ag mode is not excited directly by the THz electric field. Instead, it emerges through cubic anharmonic coupling to an infrared-active phonon at 0.68 THz. Furthermore, a satellite feature at 1.36 THz is identified as a two-phonon Raman response of the same infrared-active mode. The observation of strong quadratic coupling involving the infrared-active phonon suggests an unconventional form of electron-phonon dressing present in lead-halide perovskites."

The listing abstract is the same apart from TeX markup.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): schematic of two-pump 2D THz Kerr setup.
- Fig. 2a (p. 2): sketch of the Ag octahedral twist.
- Fig. 2b (p. 2): single-pulse TKE vs delay, -3.5 to 15 ps, with |E|^2. Spike at 0; second maximum about 0.44 (spike = 1) near 3.3 ps.
- Fig. 2c (p. 2): spectrum of differentiated TKE, THz pump spectrum, eps2 from ref. 18. Read at 900 dpi: peak A 1.14 ± 0.02 THz, height 1.0, full width at half maximum about 0.05 THz; peak B 1.37 ± 0.02 THz, height about 0.31; noise spikes up to about 0.1. eps2 peaks near 0.68 (small, width about 0.05-0.06 THz), 1.05, 1.36 (about 5 times the 0.68 peak), 1.87, 2.1 THz. Pump spectrum maximum near 0.42 THz.
- Fig. 2d (p. 2): FFT amplitude of A and B vs field (0.36 to 1, arb.), log-log, with quadratic lines. Read (±10%): A 1.9e-3 to 1.2e-2; B 7.6e-4 to 5.4e-3. No error bars.
- Fig. 3a (p. 3): nonlinear signal over tau (-6 to 6 ps) and t (to 15 ps), 80 K.
- Fig. 3b (p. 3): 2D Fourier amplitude; strong feature at (0.68, 0); weak features A1, A2, B.
- Fig. 3c (p. 3): zoom of data and simulations IRS, IRRS, TPA. Data: A1 near (0.43, 1.15), strongest; A2 (0.68, 1.15); B (0.68, 1.36), faint but above background (about 0.15 on the colour scale; background median 0.03). IRS simulation: B is the most intense of the three. IRRS: A1, A2 only. TPA: a line along omega_t = 1.15 THz.
- Eq. (1) (p. 3): U = -Z* Q_IR E - a Q_IR^2 Q_R - b Q_IR Q_R E - c Q_R E^2. Eqs. (2)-(3): coupled oscillators. Eq. (4): signal proportional to Q_R,12 - Q_R,1 - Q_R,2.
- Eq. (5) (p. 4): H_el-ph = lambda tau1 (x) sigma.Q. Eq. (6): quadratic effective coupling. Fig. 4: quantum-polaron sketch.
- Eq. (7)-(8) (p. 5): Omega±^2 = Omega0^2 ± 2 lambda^2/(M Delta); with lambda ~ Delta/a and M = M_Br, sqrt(2 lambda^2/(M Delta)) "≈ 5 THz"; Omega- ≲ 3 THz gives Omega+ about 8 THz. Delta and a are not given.
- Fig. 5 (p. 5): simulated spectra for gamma_IR = 0.01, 0.006, 0.001, IRS and IRRS, gamma_R = 0.005.
- Eqs. (B1)-(B9) (pp. 5-7): analytic solutions. Eqs. (C1)-(C9) (pp. 7): basis, symmetry operators, derivation of Eq. (6).

## 4. Methods

- Sample: "The MAPbBr3 single crystals used for the study were grown by inverse temperature crystallization method" (p. 1); "one of the sample axes oriented at 45° to the THz electric fields" (pp. 1-2). Abstract: CH3NH3PbBr3. Results and summary: MAPbBr3, T = 80 K. All data figures are MAPbBr3 at 80 K.
- Pumps: two tilted-front LiNbO3 sources, 70 fs 800 nm drive; about 300 and 450 kV/cm; wire-grid combiner.
- Probe: 800 nm, polarization parallel to the sample axis; quarter-wave plate, Wollaston, balanced detector; transmission.
- Nonlinear signal eta_NL = eta_12 - eta_1 - eta_2 by differential chopping.
- Single-pulse: only THz 2, field aligned with the sample axis.
- Simulation: waveform fitted from 200 um (110) ZnTe electro-optic sampling; omega_R 1.15, omega_IR 0.68 THz; gamma_R 0.005; gamma_IR 0.006 (from 10 K data, ref. 18); M, Z* = 1.
- Not stated: sample thickness; crystallographic orientation (which axis is the "sample axis"); twinning; number of crystals and repeats; averaging; delay steps and scan windows; FFT windowing and padding; how Fig. 2d amplitudes were extracted; values or ratios of a, b, c; whether propagation in the sample is included in the simulation (the text mentions only the ZnTe waveform).

## 5. Supplementary material

None supplied and none referred to; Appendices A-C are in the PDF.

## 6. Data and code availability

Data "available from the corresponding author upon reasonable request"; code not mentioned.

## 7. Headline claims

| # | Claim | Where | Tier |
|---|---|---|---|
| 1 | Two spectral components, 1.15 and 1.36 THz, in the single-pulse response | Sec. III, Fig. 2c | 1 |
| 2 | Peaks A1, A2 in the 2D spectrum | Sec. III, Fig. 3 | 2 |
| 3 | Pathway is phonon-mediated, not purely photonic | Abstract; Sec. IV | 2 |
| 4 | 1.15 THz mode arises by cubic anharmonic coupling to the 0.68 THz IR phonon | Abstract; Sec. V | 3 |
| 5 | 1.36 THz feature is a two-phonon Raman response of that mode | Abstract; Sec. V | 3 |
| 6 | Strong quadratic coupling of the IR phonon is observed | Abstract; Sec. I | 3 |
| 7 | 2D structure distinguishes phonon from photonic pathways | Sec. V | 2 |
| 8 | Suggests unconventional electron-phonon dressing | Abstract; Sec. V.B | 3 |

## 8. Open questions

- Q-1: Is there a first-order Raman mode of MAPbBr3 near 1.36 THz? (p. 2)
- Q-2: Do IRS simulated peak heights match the measured ones? (p. 3)
- Q-3: Where is the single-pulse lifetime that fixes gamma_R = 0.005? (p. 3)
- Q-4: Is gamma_IR = 0.006 consistent with the width of the 0.68 THz eps2 peak in Fig. 2c? (pp. 2-3)
- Q-5: Why are IR modes at 1.05, 1.36 and 1.87 THz, stronger in eps2 than 0.68 THz, left out of the model? (p. 2)
- Q-6: Does the internal field (absorption, dispersion, propagation, birefringence) change the TPA prediction? (p. 3)
- Q-7: How can an Ag mode give ellipticity for a probe polarized along a sample axis; which axis is it? (p. 2)
- Q-8: Does Eq. (8) give 5 THz for any realistic gap and lattice constant? (p. 5)
- Q-9: Is Eq. (B7) consistent with Q_R(0) = 0? (p. 6)
- Q-10: Appendix C.1 says no term linear in Q is allowed; Eq. (5) is linear in Q. Which is meant? (pp. 4, 7)
- Q-11: Intro calls the 1.36 THz feature "previously unreported"; Sec. III says it was observed before. (pp. 1-2)
- Q-12: Refs. 6 and 15 are the same paper. (pp. 7-8)
- Q-13: Do "tens of picoseconds" of oscillation appear, when the trace shown ends at 15 ps? (p. 2)

No text addressed to a reviewer or an AI system was found.
