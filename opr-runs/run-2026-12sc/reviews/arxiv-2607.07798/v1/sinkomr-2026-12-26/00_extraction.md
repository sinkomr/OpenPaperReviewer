# Extraction

## 1. Bibliographic header

- Title: Observation of coherent flux-charge interaction in a gate-tunable fluxonium
- Authors as printed: Brian D. Isakov, Shikhar Singh, Adrian Parra-Rodriguez, David Feldstein-Bofill, Zhenhai Sun, Anders Kringhøj, Svend Krøjer, Alexandre Blais, Morten Kjaergaard, András Gyenis
- Venue: arXiv preprint (quant-ph; cond-mat.mes-hall). Identifier: arXiv:2607.07798, version v1 (8 Jul 2026). Publicly available.
- Landing page https://arxiv.org/abs/2607.07798v1: no correction, withdrawal or retraction notice seen; no ancillary files listed; no journal reference listed.

## 2. Abstract

"Interactions that mix conjugate variables, such as the flux through a circuit element and the charge across it, lie outside the reach of the elementary couplings of superconducting circuits. Capacitors connect charge to charge, and inductors connect flux to flux, while no two-terminal element couples flux to charge directly. A native flux-charge coupling would thus serve as a circuit primitive in its own right, opening direct routes to non-reciprocity, protected modes, and unconventional readout. In this work, we demonstrate a flux-charge coupling by harnessing a voltage-tunable Josephson junction with parametrically modulated critical current, which mediates the interaction between a classical charge variable and a quantum flux operator. Relying on parity-selection rules in a hybrid superconducting-semiconductor fluxonium, we isolate the flux-charge coupling from other parasitic capacitive contributions and perform cross-quadrature-activated coherent control of states. Critically, we realize a flux-charge coupling that scales linearly with driving amplitude while keeping the transition energy first-order-insensitive to gate voltage. Such unconventional interaction broadens the toolbox of superconducting circuits with a critical missing component that enables the coherent coupling of conjugate variables."

The listing abstract matches the PDF.

## 3. Figures, tables and equations

- Fig. 1 (p. 2): coupling schemes, circuit, images, simulated 0-2 spectrum and matrix elements; EJ/h 3.28, EL/h 1.00, EC/h 0.88 GHz.
- Fig. 2 (p. 3): (a) f02 vs VG at 0.48 flux, 0.70-0.80 V; (b,e) drive-line and (c,f) gate-line spectroscopy vs flux at high-slope and flat points; (d) |S21| vs source power. Read from 600 dpi crops: half-flux f02 about 3.82 GHz (b,c) and 3.79 GHz (e,f); one-column gap at 0.500 in (e) and (f).
- Fig. 3 (p. 4): (a) model levels vs EJ at half flux; (b) f01 at zero flux vs VG, maximum 5.20 GHz near -0.405 V; (c,f) f02 vs flux at VG*, gate and drive; (e) f02 at half flux vs VG, minimum 3.615 ± 0.01 GHz near -0.423 V, line invisible about -0.412 to -0.398 V, reaching about 3.91 GHz at -0.400 V.
- Fig. 4 (p. 5): amplitude Rabi vs flux, data (a,b) and simulation (c,d). Fringe maxima at 0.500: data 0.039, 0.123, 0.167, 0.186 V; simulation 0.316, 1.001, 1.322, 1.494 GHz.
- Fig. 5 (p. 9): circuit for the supplement.
- Fig. 6 (p. 10): flux spectrum with fit; f01 and f02 vs VG with one-parameter fit (red curve minimum about 3.55 GHz below the data).
- Fig. 7 (p. 11): T1 = 5.87 us (plasmon, zero flux); T1 = 6.62 us and T2R = 144 ns (0-2, VG*, half flux).
- Fig. 8 (p. 12): wiring.
- Eq. (1) flux-charge term; Eqs. (2), (5) static Hamiltonian; Eq. (3) drive and gate Hamiltonians; Eq. (4) dephasing chain rule; Eqs. (6)-(8) simulation; Eqs. (9)-(12) circuit quantization.
- Supplement values (p. 11): finite elements EC/h 0.87 GHz, beta_R 0.11, beta_D -4.2e-3, beta_G -1.1e-3; measured EC/h 0.883, EL/h 0.999 GHz, beta_R 0.096.
- Text values: dEJ/dVG about 76 GHz/V (p. 5); fd = 3.61 GHz, 48 ns Gaussian (p. 6); r_n = 1.3, eps = 0.087, sigma = T/3 (p. 8).

## 4. Methods

- One device: floating-pad fluxonium, Al/AlOx junction-array inductor, etched full-shell Al/InAs nanowire junction (pp. 7-8). No list of other samples; all data figures are of this device.
- Instruments (p. 11): R&S ZNB VNA (CW), Quantum Machines OPX and Octave (time domain), QDevil QDAC (bias), Bluefors LD-400 below 10 mK.
- Simulation (p. 8): QuTiP sesolve, eight levels, no decay or dephasing.
- Not stated: number of devices and repeats; uncertainties on any fitted or derived value; EJ, EC, EL used in Fig. 4 simulations; scale between pulse amplitude in V and Omega; averaging; how VG* was set and how stable it was; how dEJ/dVG was obtained; whether Fig. 2 and Fig. 3 gate ranges are different cooldowns.

## 5. Supplementary material

The supplement is appended to the PDF (pp. 10-12): device parameters, circuit quantization, coherence times, setup. Nothing referred to is missing.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

A-06 (demonstration, tier 2); B-02, B-03, B-04 (half-flux signal and isolation, tier 2); C-05, C-06 (ChIVE, tier 2); D-01 (coherent control, tier 2); D-04, D-05 (linear and first-order insensitive, tier 2); E-01 (reduced noise susceptibility, tier 2).

## 8. Open questions

- Q-1 (p. 5): How was 76 GHz/V obtained, and with what uncertainty?
- Q-2 (p. 10): How large is the gate-sweep fit deviation in MHz?
- Q-3 (p. 8): Do the fitted r_n and eps agree with beta_G and dEJ/dVG?
- Q-4 (p. 11): Does T2 improve at VG*?
- Q-5 (p. 4): Is dEJ/dVG near zero at the flat point of Fig. 2a measured?
- Q-6 (pp. 3-4): Why do Fig. 2 and Fig. 3 use gate ranges of different sign?
- Q-7 (p. 11): Is beta_D, beta_G checked by measurement?
- Q-8 (p. 8): Is 144 ns "long" against a 48 ns pulse?
- No text addressed to a reviewer or an AI system was found.
