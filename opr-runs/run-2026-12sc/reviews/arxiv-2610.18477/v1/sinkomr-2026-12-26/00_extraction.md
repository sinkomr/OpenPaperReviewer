# Phase 0: Extraction

## 1. Bibliographic header

- Title: Experimental Realization of a C-Shunt Flux-Qubit Coupler for Controlled-Z Gates between Transmons
- Authors as printed: Weiping Yuan, Silu Zhao, Li Li, Chenglin Deng, Zhenghe Liu, Yu Liu, Tianming Li, Mingchuan Wang, Bingjie Chen, Guihan Liang, Jiacheng Song, Jinming Guo, Shuaili Wang, Mingxuan Zhou, Xiaohui Song, Kai Xu, Heng Fan, Zhongcheng Xiang, Dongning Zheng
- Preprint server: arXiv:2610.18477v1 [quant-ph], submitted 13 Oct 2026 (paper dated October 14, 2026). Publicly available. 14 PDF pages.
- Landing page https://arxiv.org/abs/2610.18477v1 read on 2026-12-26: no correction, withdrawal or retraction notice; no journal reference; no ancillary files.
- Page numbers below are the PDF's printed page numbers (PDF page 1 has none printed).
- Scope check: the paper reports new measurements (spectroscopy, Ramsey, swap, randomized benchmarking), so it is in scope.

## 2. Abstract (verbatim)

"Fast entangling gates and low-interaction idling require distinct operating conditions in superconducting quantum processors. We experimentally realize a transmon-C-shunt-transmon (TCT) device in which a flux-tunable, three-junction capacitively shunted flux-qubit coupler connects two transmon data qubits. The C-shunt coupler provides a flux-tunable, positively anharmonic spectrum for tailoring the interactions between the data qubits. Conditional Ramsey and swap measurements identify an idle region with near-zero residual ZZ interaction strength and suppressed transverse exchange. At this bias, simultaneous single-qubit interleaved randomized benchmarking yields X-gate fidelities above 99.7%, consistent with individual operation. A 45 ns nonadiabatic controlled-Z (CZ) gate achieves an interleaved randomized benchmarking fidelity estimate of 99.23(15)%. Numerical simulations identify coupler energy relaxation as an important limitation on CZ-gate fidelity and indicate that extending the coupler lifetime can improve gate performance. These results demonstrate the experimental feasibility of C-shunt flux-qubit couplers for combining low-interaction idling with fast entangling operations between transmon qubits."

The arXiv listing's abstract is the same.

## 3. Figures, tables, equations

- Fig. 1(a–c) (p. 2): schematic, micrograph, circuit.
- Fig. 1(d) (p. 2): |g_eff| map at ω_c/2π = 6.5 GHz over g_c (100–200 MHz) and g12 (10–20 MHz), with the min-|ζ| trajectory (legend "~10^-1 MHz"). Fig. 1(f): |ζ| map at 5.8 GHz over the same ranges with the |g_eff| = 10 MHz contour. The measured g12/2π = 7.5 MHz lies outside the plotted g12 range. There is no panel (e).
- Fig. 2(b,c) (p. 4): coupler spectroscopy. Coupler branch read from 2(b): about 6.6 GHz at Φ/Φ0 = 0.439, 6.2 GHz at 0.446, 4.8 GHz at 0.478, 4.1 GHz at 0.492 (±0.15 GHz, ±0.002). Avoided crossings in 2(c) centred near 0.47.
- Fig. 2(e) (p. 4): Ramsey maps, spectator I and Xπ, vertical axis "φ/2π" from −2 to 2, horizontal Φ_C/Φ0 about 0 to 0.46. Fringe period in this review's sinusoid fit: 2.0 ± 0.1 axis units; I-to-Xπ offset at Φ ≤ 0.19: 0.22–0.26 of a period.
- Fig. 2(f) (p. 4): ζ/2π data and curves. Data: about 6.5 MHz at Φ ≈ 0, about 1.4 MHz at 0.43, minimum about −1 MHz near 0.46, up to about 10 MHz at 0.47 (±0.3 MHz). Inset (0.455–0.467): about −0.8 ± 0.2 MHz at 0.460, sign change at 0.464 ± 0.0005. Curves: ζ^(2) about 13 MHz (flat), ζ^(3) about −8.5 MHz and ζ^(4) about +1.4 MHz at Φ = 0.
- Fig. 2(h) (p. 4): swap chevrons; oscillation period diverges near Φ ≈ 0.43–0.44.
- Fig. 2(i) (p. 4): |g_eff|/2π. About 3.8 MHz at Φ = 0; zero near 0.43 (±0.005); inset: about 9.5 ± 1.5 MHz at 0.460 and 16 MHz at 0.4626, the last data point (model curve about 19 MHz at 0.464); large peaks near 0.47 and 0.53.
- Table I (p. 3): f10 = 5.334, 5.43, 4.03 GHz (Q1, Q2, coupler); α/2π = −256, −254, +703 MHz; T1 = 17.50, 25.17, 1.1 µs; g1c, g2c = 101, 105 MHz; g12 = 7.5 MHz.
- Table II (p. 9): design/measured: C1 9/8.335 fF; C_sh 40/36.666 fF; I_c 128.1/118.04 nA; α_J 0.435/0.443.
- Fig. 3(a–d) (p. 5): single-qubit RB and X-interleaved RB, simultaneous F_X = 99.711(32)%, 99.826(56)%; individual 99.759(26)%, 99.836(28)%.
- Fig. 3(e) (p. 5): CZ IRB, F = 99.23(15)%; p_ref = 0.9570(11), p_int = 0.9472(16) (p. 6). Both decays level off near 0.19–0.20 (±0.01) at m ≈ 120.
- Fig. 3(f) (p. 5): simulated RB, F_CZ = 99.5131(43), 99.6822(26), 99.7507(21), 99.7984(17)% for T1c = 0.5, 1.074, 2, 5 µs.
- Fig. 4(a–c) (p. 7): 3×3 lattice sketch; |020⟩–|101⟩ collision frequency vs coupler anharmonicity with gate band 5.55–6.10 GHz, markers TTT −370, −140, TCT +703 MHz, "432 MHz"; |Δζ| in a six-qubit chain: 3.97 MHz, 9.18 kHz, 20.3 Hz, <1 Hz.
- Fig. 5 (p. 8): wiring. Fig. 6 (p. 10): circuit.
- Eqs. (1) Hamiltonian, (2) g_eff, (3)–(6) ζ, (7) CZ unitary, (8) IRB, (9) T1 error, (10) Lindblad, (11) leakage-model fit; (C1)–(C21) circuit derivation and ζ orders; (D1)–(D5) coupler model and spectrum fit.
- The PDF's text layer at Fig. 3 also holds labels of panels that are not drawn on the page ("CZ-error cross-check", "Equivalent-error model", "Mean leakage, L (%)"). They are not part of the paper as displayed and are not used as evidence.

## 4. Methods

- One device: two transmons, one three-junction C-shunt coupler (pp. 2–3, 9).
- BlueFors XLD-1000, 10 mK; RFSoC DDS XY control; coupler flux by bias tee (pp. 8–9).
- Single-qubit gates: 20 ns Gaussian with DRAG; CZ: 45 ns square flux pulse, with qubit and coupler flux amplitudes and duration tuned (pp. 4, 6).
- Fits: RB A p^m + B; CZ IRB r = (3/4)(1 − p_int/p_ref) (pp. 4, 6). Stated uncertainties: one statistical standard deviation (p. 5).
- Simulation: three modes, four levels each, counter-rotating terms, Lindblad T1 only, fixed numerically optimised 45 ns pulse (p. 6).
- Sample list: one two-qubit device throughout (abstract, p. 2, conclusion p. 7); all measured figures are of it.

Left unstated: T2 or dephasing times of any mode; flux bias at which coupler T1 was measured; qubit frequencies during the Ramsey, swap and gate experiments and at the idle point; ζ and g_eff values at the chosen idle bias; gate-bias coupler flux and qubit flux amplitudes; population-return and conditional-phase data for the CZ gate; leakage measurement; number of random sequences and shots; readout fidelities; τ_eff of Eq. (6); frequency allocation and parameters used for Fig. 4; how flux crosstalk was calibrated; CZ pulse shape used in simulation.

## 5. Supplementary material

None supplied, none referred to, no ancillary files on arXiv.

## 6. Data and code availability

No statement in the paper.

## 7. Headline claims

1. A TCT device with a three-junction C-shunt coupler was realised (abstract; Sec. II). Tier 2.
2. The coupler provides a flux-tunable, positively anharmonic spectrum (abstract; Sec. II; Table I). Tier 2.
3. Ramsey and swap data identify an idle region with near-zero ZZ and suppressed exchange (abstract; Sec. III B; Conclusion). Tier 2.
4. ζ/2π tunes from about −5.2 to 10.5 MHz (Sec. III B; Conclusion). Tier 2.
5. Simultaneous X fidelities above 99.7%, consistent with individual (abstract; Sec. IV A). Tier 2.
6. 45 ns CZ with IRB fidelity estimate 99.23(15)% (abstract; Sec. IV B). Tier 2.
7. Coupler relaxation is an important CZ limitation; longer T1c would improve fidelity (abstract; Sec. IV C). Tier 2.
8. Positive anharmonicity moves the |020⟩–|101⟩ collision clear of the gate band (Sec. V; Conclusion). Tier 2.
9. Gate-induced ZZ changes decay quickly with distance in a six-qubit chain (Sec. V; Conclusion). Tier 1.
10. The results demonstrate feasibility of C-shunt couplers for low-interaction idling with fast entangling gates (abstract). Tier 2.

## 8. Open questions

- Q-1 (p. 3, Fig. 2f): where does the −5.2 MHz end of the ζ range appear? The plotted minimum is about −1 MHz.
- Q-2 (pp. 3, 6, Fig. 2i): is exchange suppressed at Φ ≃ 0.46? The panel puts the exchange zero near 0.43.
- Q-3 (p. 4): what are ζ and g_eff at the bias actually used for idling?
- Q-4 (Table I, Eq. C18, Fig. 2f): why is the plotted ζ^(2) about 13 MHz when Table I values give about 1 MHz?
- Q-5 (pp. 2–3, 7): what is the coupler anharmonicity at the idle, gate and collision frequencies, as opposed to at half flux?
- Q-6 (p. 9, Table II): is C1 = 8.3 fF compatible with α = −256 MHz?
- Q-7 (Fig. 2e): is the fringe-phase axis labelled correctly?
- Q-8 (p. 6): what leakage does the CZ gate have, and why do the two-qubit decays level off below 1/4?
- Q-9 (p. 6): what do the population-return and conditional-phase scans show?
- Q-10 (p. 6): how much of the 0.771% CZ error is due to coupler T1, and what are the T2 times?
- Q-11 (Fig. 1d,f): why do the design maps not include g12 = 7.5 MHz?
- Q-12 (p. 9, Fig. 5): the text says only low-frequency Z bias is delivered on the coupler line, but also that DC and pulsed waveforms are combined; which is meant?
