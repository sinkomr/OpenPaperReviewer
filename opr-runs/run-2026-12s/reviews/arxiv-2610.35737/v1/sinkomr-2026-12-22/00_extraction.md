# Phase 0: Extraction

## 1. Header

- Title: Local Broadband Gigahertz Spectroscopy via SQUID-on-Tip DC Readout
- Authors as printed: Senne Vervoort, Lukas Nulens, Julia Baumgarten, Daan B. Boltje, Jessalyn DeVine, Alejandro V. Silhanek, Joris Van de Vondel, Kaveh Lahabi
- Server and identifier: arXiv:2610.35737v1 [cond-mat.supr-con], submitted 26 Oct 2026 (paper dated 27 Oct 2026); publicly available
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2610.35737v1). No ancillary files and no published version seen.

## 2. Abstract (verbatim; the listing abstract matches)

"Superconducting microwave circuits are shaped by their local electromagnetic environment, yet standard microwave measurements do not resolve the local fields and device features that govern their behavior. Here, we combine microwave spectroscopy, nanoscale magnetic sensing, and topographic imaging in a single tapping-mode SQUID-on-tip microscope. The nonlinear Josephson response converts local GHz excitations into Shapiro steps, enabling quantitative measurements of microwave frequency signals and their excitation strength using only DC readout. Applied to a superconducting coplanar waveguide resonator, local spectroscopy reproduces the power-dependent resonance and nonlinear bifurcation observed in microwave transmission measurements. Spatially resolved measurements map the microwave response while simultaneously recording topography and static magnetic features, including vortices and Meissner screening currents. Electromagnetic simulations reveal how coupling through the superconducting probe leads limits spatial resolution and guides localized detector designs. Together, these capabilities establish a platform for correlating microwave circuit dynamics with the local structural and magnetic environment of superconducting devices."

## 3. Figures, tables, equations

- Fig. 1 (p. 4): a, probe sketch (tip tilted 66°); b, dV/dI vs I and By at -20 dBm, 2.873 GHz; period 28.3 mT (text p. 3); c, IV curves, none / -20.8 / -17 dBm, grey lines at nΦ0f (about 5.9, 11.9, 17.8 µV); d, dV/dI vs I and sqrt(power), experiment and RSJ. Ic = 76.5 µA, Rn = 2.6 Ω, Vc = 199 µV, fc = 96.2 GHz. Dashed threshold line labelled -31.8 dBm sits at (9.2 ± 0.3)e-4 sqrt(W) (read at 300 dpi), about -30.7 dBm.
- Fig. 2 (p. 6): a, layout; b, Sonnet field at 13 dBm; c, "S21·Pin (µW)" vs f at -40/-33/-26 dBm, minima about -0.34, -1.44, -6.1; d, ΔIc vs f, maxima about 0.7, 5.8, 13 µA; e, dV/dI vs I and f at -26 dBm. Minima read from c: 4.10241, 4.10197, 4.10074 GHz; from d: 4.10183, 4.10137, 4.10050 GHz (± 0.05 MHz, from pixel positions of ticks and lowest points).
- Fig. 3 (p. 9): a, topography (colour scale 0 to about 430 nm); b, ΔIc map; c, dV/dI map; d, e, line cuts of ΔIc, simulated field and probe flux, normalized; f, dV/dI strip about 10 µm × 50 µm near x = -2155 µm. Input power -29 dBm; minimum Ic 64.2 µA, ΔIc 12.3 µA, Iµw 13.9 µA (p. 7).
- Fig. 4 (p. 10): a, measured ΔIc at the 180° bend; b, simulated probe flux (13 dBm), six positions; c, flux distributions. Measurement power and frequency for a are not stated.
- Fig. 5 (p. 12): wiring and filters (about 1 kHz). Fig. 6: dV/dI behind Fig. 1c. Fig. 7 (p. 13): diode transmission, strong baseline oscillation. Fig. 8 (p. 14): dV/dI vs I and f, 2 to 6 GHz, 0 dBm supplied, over the feedline: Ic dips near 2.2, 2.37, 2.56, 2.87, 3.09 and 4.10 GHz only. Fig. 9 (p. 15): RSJ with current and flux drive. Fig. 10 (p. 16): probe model. Fig. 11 (p. 18): flux near resonator end. Fig. 12 (p. 19): field vs height, about 5.5 µT at z = 0.
- Table 1 (p. 17): Psamp = Pin - 23 dB; Bµw = 1 µT × sqrt(Psamp/3.2 µW): 2.5, 1.8, 1.6, 0.5 µT.
- Eqs. 1 to 6 (pp. 14, 15): RSJ and flux-modulated SQUID.

## 4. Methods

- Samples: one hanger-type λ/4 CPW resonator, 50 nm Nb on 4 nm Ti, high-resistivity Si, length 6.18 mm, designed 4.8 GHz (p. 11), measured 4.1024 GHz, loaded Q 5030 (p. 6). One SQUID-on-tip probe (Nb, Cu weak links). Abstract, results and conclusion name the same single device; the Fig. 1 data are described as taken over a "CPW transmission line".
- Instruments: QuantaMap tapping-mode SOT microscope; Zurich MFLI (123 Hz, 48 nA, 10.4 kΩ series); Signal Core SC5511A source; three 6 dB attenuators; Quantum Microwave QMC-CRYOBPF-3309 bandpass filters on input and output; diode detector; VNA; Bluefors cryostat (p. 6) / "closed-cycle helium refrigerator" (p. 11). Sample 870 mK, SQUID 2.9 K, 300 nm height (p. 5).
- Procedures: PID holds V at V1/2 and records the bias current as Ic (p. 5); Sonnet perfect-conductor model plus Biot-Savart; probe flux integrated over two planar arm surfaces at 100 nm tip height (p. 15).
- Statistics: no repeats, error bars or uncertainties.
- Unstated: filter passband; PID settings, pixel size, scan times; height of the maps; static field during Fig. 3f and whether microwaves were on; vortex cooling history; power and frequency of Fig. 4a; which measurements used which cryostat cooldown; where the tip was (or whether present) during the VNA traces of Fig. 2c; how ΔIc is referenced; how Ql was fitted.

## 5. Supplementary material

Supplied within the PDF (SI 7.1 to 7.8). Nothing missing.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. Shapiro steps measure the frequency (abstract; p. 3). Tier 1.
2. and the excitation strength, DC readout only (abstract). Tier 2.
3. SOT is a local broadband microwave probe (title; p. 6). Tier 2.
4. Local spectroscopy reproduces power-dependent resonance and bifurcation (abstract; p. 6). Tier 2.
5. Maps with simultaneous topography (abstract). Tier 2.
6. Static magnetic features: vortices and Meissner currents (abstract). Tier 2.
7. Simulations show lead coupling limits resolution and guides designs (abstract; conclusion). Tier 2.
8. A platform for correlating dynamics with structure and magnetism (abstract). Tier 2.

## 8. Open questions

- Q-1: Can S21·Pin in µW exceed the input power (Fig. 2c, p. 6)?
- Q-2: Why do the resonance positions of Fig. 2c and 2d differ (p. 6)?
- Q-3: How broadband is the response, given Fig. 8 (p. 14)?
- Q-4: Does Fig. 3a resolve the device (p. 9)?
- Q-5: What separates Meissner currents and vortices from microwave contrast in dV/dI (p. 8)?
- Q-6: Was electric-field sensitivity tested (p. 6, p. 7)?
- Q-7: Why is the measured resonance 4.10 GHz when the design and simulation give 4.8 GHz (p. 11, p. 15)?
- Q-8: Is the filter passband compatible with the 2.873 GHz power budget (p. 12, p. 16)?
- Q-9: Is Fig. 4a overlaid with AFM topography (text p. 9) or resonator edges (caption p. 10)?
- Q-10: How do refs [30], [31] compare, given they are GHz Josephson tip microscopy (p. 3)?
- Q-11: Reference [13]: does its DOI point to the cited paper (p. 19)?
