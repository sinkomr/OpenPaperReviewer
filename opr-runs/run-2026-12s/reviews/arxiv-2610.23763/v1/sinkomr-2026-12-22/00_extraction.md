# Phase 0: Extraction

## 1. Bibliographic header
- Title: Limits from nonlinear loss of spin-orbit-torque control of magnon transport
- Authors as printed: Lerato Takana, Katya Mikhailova, Charles Zheng, Sauviz Alaei, Xiangcheng Liu, Junwei Tong, Kwangyul Hu, Michael Flatté, Xiaoqin Li, Yuri Suzuki
- Server: arXiv (cond-mat.mes-hall), arXiv:2610.23763v1, submitted 16 October 2026. Publicly available: yes.
- Notices: none found on https://arxiv.org/abs/2610.23763v1 (opened in this run). No ancillary files are listed.
- 20 pages, read in full as text; pages with figures viewed as images and data panels cropped at 300 dpi or more.

## 2. Abstract (verbatim)
"Controlling magnon currents is central to the development of magnonic devices, which exploit spin excitations for information transport without charge flow. Here, we use the spin-orbit torque (SOT) from a Pt gate to control the effective magnon damping in three-terminal devices fabricated from low-damping lithium aluminum ferrite (LAFO) thin films and identify the nonlinear damping that ultimately limits the gate response. With increasing gate current, the nonlocal magnon signal initially increases, but saturates and subsequently decreases above a critical gate current density. Brillouin light scattering microscopy reveals that this turnover coincides with the emergence of an SOT-driven auto-oscillation mode localized beneath the gate, whose frequency continuously redshifts with increasing gate current, characteristic of large-amplitude nonlinear dynamics, and with a suppression of the propagating magnon population away from the gate. Micromagnetic simulations reproduce the observed nonmonotonic gate response only when an amplitude-dependent effective damping is included, indicating that nonlinear losses, rather than saturation of spin injection, limit the degree of magnon modulation. Our results show that SOT compensation of magnon damping is ultimately limited by nonlinear damping attributed to auto-oscillations, providing a framework for understanding the limits of magnon current modulation in magnetic insulators."

The listing abstract is the same text.

## 3. Figures, tables, equations
- **Fig. 1 (p. 6), two-terminal device.** d = 300 nm; Pt 4 nm x 300 nm x 40 um; 80 mT; 300 K; f = 9.8 Hz. (b) V vs angle for 0.1 to 0.6 mA with cos^2 fits; at 0.6 mA the 0 deg point is about 9.6 uV, the 180 deg fit maximum about 8.3 uV. (c) V_drain amplitude (read +-0.1 uV): 1.2, 2.35, 3.85, 5.3, 6.9, 8.4 uV at 0.1 to 0.6 mA.
- **Fig. 2 (p. 7), three-terminal device.** Pt wires separated edge to edge by 300 nm. (b) First harmonic vs angle at I_AC = 0.6 mA, gate currents -0.8 to +0.8 mA in 0.2 mA steps. Values at 180 deg (read +-0.05 uV): -0.8: 2.47; -0.6: 2.55; -0.4: 2.60; -0.2: 2.65; 0: 2.76; +0.2: 3.07; +0.4: 3.28; +0.6: 3.76; +0.8: 4.39. At 0 deg (-0.8, 0, +0.8): 4.15, 3.04, 2.78; at 360 deg: 3.81, 2.86, 2.56. (c) Percentage increase vs gate current, 0 to 1.25 mA in 0.05 mA steps (read +-1 %): 0, 3.9, 7, 7.9, 10.8, 14, 14.6, 16.7, 19.5, 20.9 (0 to 0.45 mA); 27, 32, 37, 44, 51.4 (0.70), 51.8 (0.75), 63, 66, 67, 66, 66.5, 67.8 (1.05), 66, 62, 52.6, 31 (1.25).
- **Fig. 3 (p. 8), BLS.** (a) spectra on the Pt bar, 0.4 to 1.0 mA in 0.025 mA steps; strong intensity near 6.7 GHz from about 0.53 mA, maximum near 0.6 mA; weak tail moving from about 6 GHz toward 5 GHz; dashed boxes drawn. (b) 1 um from the bar; band near 7 GHz. (c) AO amplitude (read +-0.2 a.u.) zero up to 0.625 mA, 1.1 at 0.65, peak 7.95 near 0.775 to 0.85, 5.4 at 1.0; AO FWHM (+-0.03 GHz) 0.31 (0.70), 0.40 (0.725), 0.48 (0.75), 0.62 (0.80), 0.87 (0.90), 1.08 (1.0). No frequency plot. (d) propagating amplitude 1.5 (0.4 to 0.55), 3.2 (0.60), 4.4 (0.65), 6.4 (0.75), 3.65 (1.0); FWHM 0.69 (0.40) falling to 0.52 (0.60), then 0.51 to 0.58 up to 1.0.
- **Eq. 1 (p. 10).** alpha_eff = alpha0 for I_g <= I_th; alpha0 + alpha1*z + alpha2*z^2 above, z = I_g - I_th; alpha0 = 0.0015, alpha1 = 0, alpha2 = 6e3 A^-2, I_th = 0.6 mA (Fig. 4 caption).
- **Eq. 2 (p. 15).** V_lock = [V(I_g; +0.6 mA) - V(I_g; -0.6 mA)]/2.
- **Fig. 4 (p. 12), simulations.** (a) m_perp,rms 1 um from the gate. Uniform alpha (right axis, 0 to 0.08): zero up to 0.75 mA, 0.004 at 0.80, 0.036 at 0.85, 0.08 at 1.5. Nonlinear alpha (left axis, x1e-7): 0.2 (0.35), 1.0 (0.6), 2.7 (0.75), 3.2 maximum (0.85), 2.05 (1.5). (b) simulated V_drain increase. Nonlinear (left axis): points up to about 17 +- 5 % at 0.8 to 0.9 mA, about -1 % at 1.2; fitted curve maximum about 13 % near 0.83 mA. Uniform (right axis): up to about 120 % at 1.2 mA.

## 4. Methods (pp. 14-15)
- Samples: "Epitaxial thin films of Li0.5 Al1 Fe1.5 O4 (LAFO) were grown on single-crystalline MgAl2 O4 (001)"; "Devices comprised of two and three 4 nm thick Pt electrodes on LAFO films". Abstract: "three-terminal devices fabricated from low-damping ... LAFO thin films". Figures show data for one two-terminal device (Fig. 1), one three-terminal device (Fig. 2) and "a Pt/LAFO bilayer" bar (Fig. 3). Number of films and devices not stated.
- Growth: PLD, 425 C, 15 mTorr O2, Li-rich target, 2.8 J/cm^2, 2 Hz; cooled in 150 Torr O2. Pt dc sputtered.
- Transport: e-beam lithography; SR-830 lock-in; Keithley 6221.
- BLS: TFP-1, backscattering, 488 nm, 2 mW, 100x objective, about 1 um spot, on the Pt bar or 1 um away.
- Simulations: MuMax3; T = 0 K for the BLS comparison, 6-8 GHz band-pass, averaging over a 1.5 um region 1 um from the gate; T_eff = 30 K for the nonlocal simulation; source +-0.6 mA; V from <[m x dm/dt]_y> under the drain.
- Not stated: film thickness; M_s, anisotropy, damping or FMR data of the films used; Pt resistance or device temperature under dc current; number of devices; uncertainty on transport data; BLS integration and fit function, instrument linewidth; whether the BLS bar is on the transport device; simulation cell size, exchange constant, M_s, anisotropy, thickness, spin Hall efficiency, excitation or seed at T = 0.

## 5. Supplementary material
The text refers to "Supplementary Information, Section II" (fits of the simulated responses, p. 11). It is not in the PDF, not in arXiv ancillary files (none listed), and there is no published version to search. Not supplied.

## 6. Data and code availability
No statement.

## 7. Headline claims
1. Nonlocal signal increases, saturates, decreases above a critical gate current density (abstract; Fig. 2c). Tier 2.
2. The turnover coincides with emergence of the auto-oscillation (AO) mode (abstract). Tier 2.
3. An SOT-driven AO mode, localized beneath the gate, emerges (abstract; Fig. 3). Tier 2.
4. Its frequency redshifts continuously with gate current (abstract; Fig. 3a). Tier 2.
5. Propagating magnon population away from the gate is suppressed (abstract; Fig. 3d). Tier 2.
6. Simulations reproduce the response only with amplitude-dependent damping (abstract; Fig. 4). Tier 2.
7. Nonlinear losses, rather than saturation of spin injection, limit modulation (abstract). Tier 3.
8. SOT compensation is ultimately limited by nonlinear damping attributed to AO (abstract). Tier 3.
9. Nonlinear damping is the fundamental bottleneck; suppressing it is the critical step (Conclusion). Tier 3.

## 8. Open questions
- Q-1 (p. 5, p. 7): Does the 51 % maximum at about 0.7 mA agree with Fig. 2c?
- Q-2 (p. 1, p. 8): At what current does transport turn over, and at what current does the AO mode appear?
- Q-3 (p. 5): Is the gate efficiency of 71 %/mA the low-current slope?
- Q-4 (p. 7): How large is the current-even (heating) part of the gate response?
- Q-5 (p. 9): Is the propagating-mode linewidth narrower than the AO linewidth at all currents?
- Q-6 (p. 8): Does the AO integrated intensity decrease above 0.8 mA?
- Q-7 (p. 9): Is there a figure of AO frequency against current?
- Q-8 (p. 10): Does the current-dependent model ever reach damping compensation?
- Q-9 (p. 12): What is the numerical floor of the simulated amplitude of order 1e-7?
- Q-10 (p. 14): What is the film thickness, damping and magnetization?
- Q-11 (p. 7): Is gamma = 180 deg parallel or antiparallel?
- Q-12 (p. 2): Do refs 7 and 8 report a factor-of-two enhancement?
- No text addressed to a reviewer or an AI system was found.
