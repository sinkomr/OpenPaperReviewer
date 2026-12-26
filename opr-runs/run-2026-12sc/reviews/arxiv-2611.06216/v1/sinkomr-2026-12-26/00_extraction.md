# Phase 0: Extraction

## Bibliographic header
- Title: Resetting a Superconducting Qubit with a Compact Colder Resistive Dissipator below the Qubit Frequency
- Authors as printed: Jiajia Tian, Meiling Li, Weijie Sun, Yanjun Ma, Zhenyu Mi, Fei Yan, Huikai Xu, Pei Liu, Guangming Xue, Haifeng Yu
- Venue: arXiv preprint (quant-ph), arXiv:2611.06216v1, submitted 4 Nov 2026. Publicly available.
- Landing page https://arxiv.org/abs/2611.06216v1: no correction, withdrawal or retraction notice seen; no ancillary files.
- Scope check: the paper reports its own measurements (experimental). Review proceeds.

## Abstract (verbatim)
"Efficient qubit reset has become a key requirement for large-scale superconducting quantum processors, as initialization fidelity increasingly lags behind gate performance and quantum error correction demands rapid, high-fidelity state re-initialization. This work proposes a compact on-chip dissipator consisting of two transmon dissipation modes and a thin-film resistor, and experimentally demonstrates an unconditional reset protocol. With no additional control lines and negligible impact on the qubit T1, the effective temperature of the transmon qubit is reduced from 49 mK to 35 mK. Quantum process tomography is employed to benchmark the reset process, achieving a process error of 0.0028. This reset protocol is robust to pulse parameter deviations, thereby relaxing calibration requirements. The dissipator architecture provides a practical, calibration-friendly reset solution for large-scale superconducting quantum processors."
The arXiv listing abstract matches.

## Figures, tables, equations
- Fig. 1 (p.2): device micrograph, circuit, level diagram.
- Eq. (1) (p.2): mode decay rate from resistor. Eq. (2) (p.2): coupled Hamiltonian.
- Fig. 2 (p.3): (a) spectrum; insets: avoided crossings at ω2 (about 16 ± 2 MHz splitting) and ω1. (b,d) swap chevrons. (c,e) damped swaps, Γ2/2π = 0.64 MHz; oscillation period about 54 ns (c) and 41 ns (e), ± 3 ns read from peaks; in (c) no minimum before t ≈ 55 ns. (f) g2q/2π ≈ 8.46 MHz. (g) static decay Γ2/2π = 0.92 MHz.
- Fig. 3 (p.4): (a) protocol; (b) P1 vs exchange time: 1g↔0e flat near 0.85 to about 30 ns, minimum about 0.012 at 57 ns; 2g↔1e minima about 52 and 94 ns. (c) histograms; P(1|0) 1.60% → 0.66% (text). (d) nine repeats in 26 h; blue points about 21, 25, 29, 31, 35, 38, 39, 40, 40 mK (± 1 mK reading); median line about 35 mK; dotted line (no reset) about 50 mK.
- Eq. (3) (p.4): effective temperature from P(1|0).
- Eq. (4) (p.4): generalised process fidelity.
- Fig. 4 (p.5): (a) χ for A = −0.227, t = 57 ns, T = 250 ns, n = 10; F = 0.9972. (b) ε vs n for T = 100, 200, 1000 ns; values at large n between about 0.003 and 0.005; ε(n=2, T=100 ns) ≈ 0.16; inset ε vs T at n = 10. (c) ε vs n for ΔA = 0.001 and Δt = −2 ns at T = 100 ns; Δt = −2 ns curve has two points at n = 6 (≈ 0.019 and ≈ 0.19).
- Table S1 (p.10): design capacitances, EJ, R = 30 Ω. No value for Cr, which appears in Eq. (S3).
- Table S2 (p.10): simulated/measured ωq 4.250/4.309 GHz, ω1 3.125/3.029, g1q 17.76/16.60 MHz, Γ1 1.71/-, ω2 3.676/3.687, g2q 9.44/8.46, Γ2 0.91/0.92 MHz.
- Table S3 (p.11): T1 (µs) Q0101 32±1, Q0102 73±5, Q0103 68±2, Q0104 35±2, Q0105 45±1, Q0106 18±3 (with dissipator); Q0203 48±2, Q0205 48±2 (without).
- Fig. S1 (p.11): simulated Purcell limit, >300 µs at 4.25 GHz. Fig. S2 (p.11): T1 decays; Q0105 labelled 44±1 µs. Fig. S3 (p.12): T1 68±2 and 49±3 µs; T2R 26±1, T2E 29±1 µs; EPC 0.060±0.001%.
- Eqs. S18–S34 (pp.12–13): derivation that F ∈ [0,1].

## Methods
- Sample: a 6 × 12 transmon array; six qubits with individual dissipators; two reference qubits without; reset experiments on one qubit, Q0103 (p.11).
- Flux pulse of amplitude A, duration t, then wait T; repeated n times (p.3).
- Readout: single-shot; 1024 shots per point stated for Fig. 3(d) (p.4). Readout correction applied in QPT; same reset applied before correction calibration and QPT (p.13).
- Left unstated: shot numbers for Figs. 2, 3(c), 4; how P(1|0) is obtained (threshold counting or fit); readout assignment matrix; QPT reconstruction method and constraints; uncertainty of ε and Tq (beyond bootstrap bars); n, T used for each Fig. 3(d) repeat; how the sweet-point idle frequency relates to A; fridge and line wiring; resistor material and fabrication; Cr.
- Sample lists: abstract: one transmon qubit; methods/SM: Q0103 for reset, six plus two for T1; conclusions: "the transmon qubit". Reset data are from one qubit.

## Supplementary material
Appended to the PDF (pp.9–13): circuit quantization, qubit decoherence, QPT derivation. Nothing referred to is missing.

## Data and code availability
No statement.

## Headline claims
1. Compact dissipator of two transmon modes and a thin-film resistor enables unconditional reset (abstract; tier 2).
2. No additional control lines (abstract; tier 1).
3. Negligible impact on qubit T1 (abstract, p.3; tier 2).
4. Effective temperature reduced from 49 mK to 35 mK (abstract, p.4, p.5; tier 2).
5. The dissipator is colder than the qubit although its frequency is lower (title, p.4; tier 2).
6. Process error 0.0028 (abstract, p.4; tier 2).
7. Robust to pulse-parameter deviations (abstract, p.5; tier 2).
8. Practical, calibration-friendly solution for large-scale processors (abstract; tier 2).

## Open questions
- Q-1: Does readout correction calibrated after the same reset remove the reset's own residual population from ε? (p.13)
- Q-2: Can Tq values near 21 and 25 mK come from 1024 counted shots? (p.4)
- Q-3: Fig. 3(c) gives 1.60% → 0.66%, which is 50 → 41 mK by Eq. (3); where does 35 mK come from? (p.4)
- Q-4: Is Tq with measurement error "included" (text) or "neglected" (caption)? (p.4)
- Q-5: Why is the selected t = 57 ns about twice the resonant swap time implied by g = 8.46 MHz? (pp.3–4)
- Q-6: Two points at n = 6 in Fig. 4(c)? (p.5)
- Q-7: Does the T1 comparison (6 vs 2 qubits, 18–73 µs) have the power to show "no degradation"? (pp.3, 10–11)
- Q-8: Is F ∈ [0,1] true for any target with a zero eigenvalue? (pp.12–13)
- Q-9: Can Table S2's simulated Γ1, Γ2 be reproduced without Cr? (p.10)
- Q-10: What uncertainty does ε = 0.0028 carry, and was its operating point chosen from the scan? (p.4)
- Q-11: Does a reset of about 3 µs (n = 10, T = 250 ns) match "no more than 2 µs"? (p.5)
- Q-12: T1 of Q0105 is 45 µs in Table S3 and 44 µs in Fig. S2? (p.11)

No text addressed to a reviewer or an AI system was found.
