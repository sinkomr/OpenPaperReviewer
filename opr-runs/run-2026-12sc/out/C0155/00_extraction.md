# Phase 0: Extraction

## 1. Bibliographic header

- Title: A superconducting LC resonator in a multi-tesla magnetic field for tabletop kHz gravitational-wave detection
- Authors as printed: D. Ahn, C. Braggio, G. Carugno, D. D'Agostino, R. Di Vora, P. Falferi, A. Ortolan, G. Ruoso, M. L. Ruggiero
- Server: arXiv, hep-ex (cross-list gr-qc). arXiv:2610.31430v1, submitted 22 October 2026; dated 23 October 2026 on the title page; 17 pages. Public.
- Landing page https://arxiv.org/abs/2610.31430v1, opened in this run: no comment, correction or withdrawal notice; no ancillary files listed.

## 2. Abstract (verbatim)

"We present a concept for a superconducting inductance–capacitance (LC) resonator immersed in a magnetic field for gravitational-wave detection in the kHz band. In the long-wavelength limit, a gravitational wave in a static magnetic field induces an oscillating magnetic-field perturbation proportional to the static magnetic field applied to the resonator and to the gravitational-wave strain. We show that a superconducting pickup circuit can convert this perturbation into a flux signal read out by a superconducting quantum interference device (SQUID)-based or quantum-limited amplifier chain. Inspired by resonant-mass detectors, we develop a three-loop coupled-circuit model and derive the equivalent strain-noise spectrum, including thermal noise, SQUID backaction, and measurement imprecision. Prototype measurements demonstrate a quality factor of Q ≃ 5 × 10^5, while Q = 10^7 is considered as a future development target. Under the assumed flux coupling and an idealized quantum-limited SQUID noise model, optimized circuits yield projected strain sensitivities of order 10^−21 Hz^−1/2 over 100 Hz bands in the 1–20 kHz range. Increasing the active high-field volume and improving quantum-limited readout could enable further sensitivity gains. This compact, tunable detector concept could complement interferometric gravitational-wave searches and motivate investigations of high-frequency astrophysical sources."

The listing abstract matches.

## 3. Figures, tables and equations

- Fig. 1 (p. 3): antenna pattern for h+ and h×.
- Fig. 2 (p. 5): three-loop circuit (detector, readout, SQUID).
- Fig. 3 (p. 8): (a) photo, (b) setup, (c) winding orientations; (d) ring-down with Pb shield via pickup, 0.20 V at 0 s to 0.058 ± 0.003 V at 125 s; (e) with shield, direct intermittent connection, fit 1.50 V at 0 s to 0.30 ± 0.02 V at 160 s; (f) no shield, fit 1.65 V at 10 s, about 1.0 V at 20 s, 0.40 V at 40 s, 0.17 V at 60 s (± 0.03 V).
- Fig. 4 (p. 10): projected strain ASD, 1–20 kHz, Q = 10^7, 10/1/0.1 mK.
- Fig. 5 (p. 11): noise components within ±100 Hz at 1, 3, 5 kHz; legend and caption include 0.01 mK.
- Table I (p. 10): optimization domain; L_Ain = 0.35 µH, k_in = 0.34 fixed; L_Aout up to 800 µH; L_s 0.10–1.0 µH; L_i 0.50–3.0 µH; k_SQ 0.10–0.60; η_n 10^-3–10^3; Δω_A ±2π×250 rad/s.
- Table II (p. 11): B = 14 T, N = 1000, d = 0.10 m, ℓ = 0.20 m, A_eff = 7.854e-3 m², L_d = 4.93e-2 H, NBA_eff = 1.10e2 Wb, Q_d = Q_A = 10^7, T = 10, 1, 0.1 mK.
- Table III (p. 12), 5 kHz, units 10^-21 Hz^-1/2 (S_d, S_A, S_ba, S_add, total): 10 mK 2.68, 1.12e-5, 3.43, 0.30, 4.36; 1 mK 0.85, 3.53e-6, 3.43, 0.30, 3.54; 0.1 mK 0.27, 1.12e-6, 3.43, 0.30, 3.45.
- Eqs. (10), (15): δΦ_h = N A_p B0 (F+ h+ + F× h×); δB_z/B0 = sin²θ (h+ cos2ψ − h× sin2ψ) (pp. 3–4).
- Eqs. (41)–(44): four noise terms (pp. 5–6). Eqs. (48)–(52): noise impedance and ε = ħ (p. 6). Eq. (56): S_d(ω0) = 4µ0 k_B T_d/(Q_d ω0 F² B² V_sol) (p. 7).
- Eqs. (57)–(59): Q_i = 5.0e5, R ≈ 88 MΩ, Q_a ≈ 5.7e5, expected Q ≈ 2.66e5 (p. 8).
- Eqs. (72)–(74): 5 kHz solution η_n = 11.34, Δω_A = −2π×3.92, Z_n = 0.53 Ω, minima −2π×33.30 and +2π×34.15, ripple 1.08789; (S_ba+S_add)^1/2 = 3.44e-21 (p. 11).
- Eqs. (79)–(84): magnet noise requirement, vibration estimate, mode response, persistent decay, feedback (pp. 12–14).

## 4. Methods

Measured (Sec. IV, pp. 7–9):
- One sample: one LC resonator. Inductor: four series solenoids, single layer Nb-47wt%Ti, 75 µm bare / 100 µm insulated, PVC formers, 88 mm long, 24 mm diameter, alternating orientation. Capacitor: four Eurofarad TA72 Teflon capacitors in parallel, 0.15 µF nominal each, 592 nF measured at room temperature. Teflon support.
- Operated in liquid helium (4.2 K). No applied magnetic field is mentioned.
- SR560 amplifier (100 MΩ input) to oscilloscope; excitation by second superconducting coil; pickup coil on one solenoid; cylindrical superconducting lead shield, used or removed.
- f0 = 1534 Hz with shield; L ≈ 18 mH inferred.
- Q: 5.0e5 (shield, pickup); 5.0e5 (shield, direct intermittent); 2.5e5 (amplifier continuously connected); about 1.0e5 (no shield).
Sample lists: abstract "Prototype measurements demonstrate a quality factor of Q ≃ 5 × 10^5"; Sec. IV "a low-loss LC resonator was built"; conclusion "Measurements of a prototype LC resonator demonstrated an intrinsic quality factor of Q ≃ 5 × 10^5 near 1.5 kHz". Fig. 3 shows that resonator.

Calculated (Secs. II, III, V): frequency grid 1.0–20.0 kHz in 0.5 kHz steps (39 circuits), minimax optimization of added noise within ±50 Hz at 10 mK, warm-start continuation.

Unstated: fit function and uncertainties of Q; number of repeated ring-downs; excitation amplitude; resonance frequency without shield and with amplifier connected; whether the direct-connection measurement used the same cooldown; optimized L_Aout, L_s, L_i, k_SQ for any circuit; θ, ψ (F) used in the projections; code.

## 5. Supplementary material

None supplied, none referred to.

## 6. Data and code availability

Data "not publicly available ... available from the authors upon reasonable request"; no code statement.

## 7. Headline claims

1. A GW in a static field induces, in the long-wavelength limit, an oscillating field perturbation ∝ B0 h (abstract; Eqs. 10, 15). Tier 2.
2. A superconducting pickup circuit converts it into a flux signal N A B0 F h, the dominant detector response (abstract; Sec. II). Tier 3.
3. A three-loop model gives the strain-noise spectrum (abstract; Sec. III). Tier 1.
4. Prototype Q ≃ 5e5 (abstract; Sec. IV; conclusions). Tier 1.
5. Q = 10^7 is a feasible development target (Sec. IV). Tier 2.
6. Optimized circuits give projected sensitivity of order 10^-21 Hz^-1/2 over 100 Hz bands, 1–20 kHz, under the stated assumptions (abstract; conclusions). Tier 3.
7. Further cooling gives only modest improvement (Sec. V; conclusions). Tier 2.
8. The concept is compact, tunable and could complement interferometers (abstract; conclusions). Tier 2.

## 8. Open questions

- Q-1 (pp. 3–4): What holds the pickup and magnet geometry fixed or free, and does Eq. (10) with unit coefficient follow for either case?
- Q-2 (p. 3): Do refs [23], [36] say the pickup Q makes this flux drive the dominant response?
- Q-3 (p. 7): Was any magnetic field applied to the prototype?
- Q-4 (pp. 7, 9): Can the lead shield, on which Q = 5e5 depends, work in 9–14 T?
- Q-5 (p. 9): Can NbTi serve as the pickup conductor at 14 T?
- Q-6 (p. 9): Do refs [44], [45], [46] support the statements they are cited for?
- Q-7 (pp. 9, 11): Fig. 5 and Sec. V.A include 0.01 mK; Eq. (62), Table II say three temperatures.
- Q-8 (p. 6): Eqs. (49)–(50) set a real Z_n equal to a complex ratio.
- Q-9 (p. 12): The 10^-23 Hz^-1/2 target differs from the projected 10^-21.
- Q-10 (p. 13): Is g_B = 10^-4 m^-1 realistic for the magnet considered?
- Q-11 (p. 10): Can the 5 kHz solution be reproduced from the stated parameters?
- Q-12 (p. 11): Which F is used in the projections?

No text addressed to a reviewer or AI system was found. The acknowledgments state that a generative AI tool assisted drafting.
