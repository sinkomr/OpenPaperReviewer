# Extraction

## 1. Bibliographic header

- Title: Broadband Purcell Filter for Fast Superconducting Qubit Reset and Readout
- Authors as printed: Yu Zhao, Zhixu Chen, Hanxian Liu, Mingze Liu, Zixing Liu, Hao Pang, Meiyan Wan, Changkun Wu, Liuzhu Zhong, Sai Li, Yuefeng Yuan, Yuxuan Zhou, Ji Jiang, Ji Chu, Song Liu
- Server: arXiv:2609.14081v1 [quant-ph], submitted 12 Sep 2026; 10 pages, 10 figures. Publicly available.
- Notices: the arXiv abstract page (opened 2026-12-26) shows one version, no withdrawal note, no journal reference and no ancillary files. No correction or retraction found.

## 2. Abstract (verbatim)

"Rapid reset and readout of qubit states are essential for quantum error correction, yet accelerating these operations through stronger coupling to a dissipative environment inevitably increases qubit decay via the Purcell effect. Here we present a broadband Purcell filter that decouples the reset and readout paths, enabling both operations to be independently optimized without compromising qubit coherence. The filter employs two engineered notches—an intrinsic notch and a bandstop notch—to provide broadband Purcell protection, together with an additional reset stub that creates a reset mode below the protected band. To enable fast reset while suppressing filter-mediated interactions between qubits, we couple each qubit to a dedicated reset resonator. We experimentally demonstrate Purcell-limited relaxation times exceeding 1 ms across a 1.2 GHz bandwidth, simultaneously with 500 ns readout without a Josephson parametric amplifier and 100 ns reset with 99.6% efficiency. The reset resonator is designed with a deliberate κ–χ mismatch, which suppresses photon-shot-noise-induced dephasing by a factor of 70 compared to the readout resonator. Our work provides a scalable hardware solution that resolves the traditional trade-off between fast qubit operations and qubit protection, advancing the prospects for fault-tolerant quantum computing."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): chip image, circuit schematic, measured and simulated |S21|. Simulated notches ≈ 4.95 and 5.62 ± 0.03 GHz; deepest measured dips ≈ 4.94 and 5.59 GHz. Panel (a) shows five qubit sites.
- Fig. 2 (p. 3): simulated |S21| against reset-stub electrical length; design line θrs ≈ 49°.
- Fig. 3 (p. 3): measured T1 (≈4.14–5.66 GHz), extracted T1,P (≈4.25–5.63 ± 0.02 GHz), circuit simulation (3–8 GHz). Extracted T1,P crosses 1 ms at 4.71 ± 0.03 GHz and is ≈3 ms at its highest frequency; simulation crosses 1 ms at ≈5.85 ± 0.05 GHz. Simulation notches ≈4.95 and 5.44 GHz. Calibration point (star) 4.22 GHz.
- Fig. 4 (p. 4): (a) pulse sequence; (b) chevron; (c) line cuts at 4.08 and 3.98 GHz with a "κrst/2" theory curve; green minimum Pe ≈ 0.02 at ≈20 ns; (d) single-shot histograms, 500 ns readout, 100 ns reset: without reset g 98.60%, e 92.67%; with reset g 99.40%, e 0.37%; (e) echo dephasing rate against added photons, separate sample (κrst/2π ≈ 14.4 MHz, χrst/2π = 0.16 MHz): γro = 70.4, γrst = 1.02 µs⁻¹.
- Fig. 5 (p. 7): wiring; 5 GHz high-pass filters used for reset-efficiency data.
- Table I (p. 7), Q1: ωq,max/2π 5.664 GHz; α/2π −210 MHz; ωr/2π 7.28 GHz; κr/2π 7.58 MHz; ωrst/2π 4.08 GHz; κrst/2π 18.0 MHz; median T1 34.2 µs (4.4–5.6 GHz).
- Fig. 6 (p. 7): filter circuit model. Fig. 7 (p. 8): simulated S21 for reset-mode shifts −0.3 to +0.4 GHz, without and with compensation δθs (−18° to +7.5°).
- Fig. 8 (p. 9): T1 and Rabi frequency against qubit frequency, 4.6–5.6 GHz; Rabi maxima ≈4.655, 4.785, 4.905, 5.03, 5.155, 5.28, 5.41, 5.525 GHz.
- Fig. 9 (p. 9): SPICE model. Fig. 10 (p. 9): Pe against reset duration with and without high-pass filters.
- Eq. (1) reset-mode condition; Eq. (2), (D1) T1,P = C/Re Y; Eq. (3) Γp = Ω²ħωq/(4P); Eqs. (B1)–(B8) filter admittance and compensation.

Values read from the vector paths of Fig. 10 (orange, with filters; the peaks coincide with the red curve of Fig. 4c): maxima (t, Pe) = (14 ns, 0.70), (24, 0.58), (38, 0.38), (50, 0.24), (66, 0.12), (80, 0.064), (91, 0.031), (105, 0.017); value 0.004 at 86 ns, 0.031 at 91 ns, 0.005 at 100 ns.

## 4. Methods

- Samples: "Unless otherwise noted, all data presented in this paper refer to this example qubit, labeled Q1." (p. 3). "The data presented in Fig. 3 and Figs. 4(a)–(d) are obtained from Q1" (p. 7). Fig. 4(e): "These data were acquired on a separate sample" (p. 4). Appendix E: same qubit, different cool-downs.
- Flip-chip; sapphire; Al bottom chip, Ta top chip; flux-tunable transmons; 10 mK.
- T1,P: resonant drive through an added line into the readout chain; power calibrated at one point near the reset mode from Eq. (3); Rabi measured above it.
- Reset: flux pulse to resonance; single-shot readout, 500 ns, no JPA.
- Dephasing: white noise plus coherent tone injected into each resonator; spin echo at sweet spot.
- Not stated: number of shots; T1 of the dephasing sample; how T1 uncertainty was obtained; how n̄add was calibrated; readout κ, χ of the separate sample; frequency dependence of the drive line transmission; how band linewidths were extracted; χr, χrst, coupling of Q1 to its readout resonator; any two-qubit data.

## 5. Supplementary material

None supplied; none referred to beyond the appendices, which are in the PDF.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Two notches give broadband Purcell protection (abstract). Tier 1.
2. A reset stub creates a reset mode below the protected band (abstract). Tier 1.
3. The filter decouples reset and readout so both are independently optimized without compromising coherence (abstract). Tier 2.
4. Purcell-limited T1 > 1 ms over 1.2 GHz, experimentally (abstract, Sec. III, V). Tier 2.
5. 500 ns readout without a JPA (abstract, V). Tier 1.
6. 100 ns reset with 99.6% efficiency (abstract, IV, V). Tier 2.
7. Dedicated reset resonators suppress filter-mediated qubit interactions (abstract, V). Tier 2.
8. κ–χ mismatch suppresses photon-shot-noise dephasing 70-fold (abstract, IV, V). Tier 2.
9. A scalable solution resolving the trade-off between fast operations and protection (abstract, V). Tier 2.

## 8. Open questions

- Q-1: Does the measured T1,P cover 5.64–5.9 GHz, above the qubit's 5.664 GHz maximum? (p. 3, 5, 7)
- Q-2: Is the drive power at the chip the same at all frequencies? (p. 5)
- Q-3: Why is the upper notch 5.6 GHz in Sec. II but ≈5.46 GHz in Fig. 3? (p. 3)
- Q-4: Does the Fig. 10 period of oscillation support 110 MHz in Fig. 8? (p. 9)
- Q-5: Does the measured swap envelope decay with 17.6 ns? (p. 4, 9)
- Q-6: How sensitive is the 0.37% to the exact reset duration? (p. 4, 9)
- Q-7: Do the Fig. 4(e) slopes agree with the dispersive dephasing formula? (p. 4, 5)
- Q-8: Is any interaction between qubits measured? (p. 1, 5)
- Q-9: Is multiplexed readout demonstrated? (p. 1, 3)
- Q-10: Is "decay time constant ≈20 ns" consistent with "more than ten times the reset-resonator decay time" for 100 ns? (p. 1, 5)
- Q-11: Are refs [11] and [33] the same work? (p. 6)

No text addressed to a reviewer or AI system was found.
