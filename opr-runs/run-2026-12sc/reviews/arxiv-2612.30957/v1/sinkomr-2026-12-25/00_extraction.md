# Phase 0: Extraction

## 1. Bibliographic header

- Title: Manhattan-Style Josephson Junction Arrays for Compact Low-Loss Quantum Circuits
- Authors as printed: Leo Tuuliainen, Jukka-Pekka Kaikkonen, Richa Mitra, Elsa T. Mannila, Jorden Senior, Mikael Kervinen
- Venue: arXiv preprint (quant-ph, cond-mat.mes-hall), arXiv:2612.30957v1, submitted 18 December 2026 (PDF dated December 21, 2026); publicly available, 10 pages
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2612.30957v1, opened in this run). No journal reference listed.

## 2. Abstract (verbatim)

"Compact, low-loss inductors are essential components of superconducting quantum circuits, with applications in resonators, amplifiers, filters, qubits, and coupling elements. However, simultaneously achieving a small device footprint, low microwave loss, and fabrication robustness remains challenging with conventional inductor implementations. Josephson junction arrays (JJAs) fabricated using the Manhattan technique offer an approach that combines relatively compact dimensions with a robust fabrication process. Here, we investigate the microwave performance of Manhattan-style JJAs incorporated into lumped-element resonators. Using microwave scattering measurements, we measure internal quality factors exceeding Qi = 10^6 at the single-photon level. Furthermore, when operated as bosonic qubits coupled to ancillary transmons, the JJA resonators exhibit quality factors exceeding Q = 3.5 × 10^6. These results establish Manhattan-style JJAs as promising compact, low-loss inductive elements for high-coherence superconducting quantum circuits."

The arXiv listing abstract is the same.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): circuit, micrographs, SEM of the array.
- Eq. (1) (p. 2): K_J/2π ≈ -(e²/2hC)/N² ≈ -90 kHz, with N = 50, C ≈ 90 fF, L ≈ 15 nH.
- Fig. 2 (p. 2): (a) |S21| vs power, 3 dB steps, f0 = 4.32 GHz; single-photon power -153 dBm; (b) f - f0 vs <n>, slope -18 ± 1 kHz per photon (read from panel: -18.5 ± 0.5 kHz at <n> = 1); (c) circle fit at <n> ≈ 0.01: Qi = (1.65 ± 0.32)e6, Qc = (87 ± 1)e3.
- Eq. (2) (p. 3): Duffing Hamiltonian.
- Fig. 3 (p. 3): (a) number splitting, χ/2π = 1.2 MHz; (b) P0(t), |α0| ≈ 3, quasiparticle fit T̃qp = 167 ± 4 µs, TR = 403 ± 5 µs; data and solid curve level off at P0 ≈ 0.91 ± 0.01 at 3.5 ms, dashed single-rate curve reaches 1.0; (c) P1(t): T̃qp = 141 ± 17 µs, TR = 538 ± 31 µs; (d) Ramsey, |α| = 0.83, T2 = 97 ± 6 µs.
- Eqs. (3)-(5) (p. 4): coherent-state decay, quasiparticle-number rate, Poisson-averaged P1.
- Table I (p. 5): devices A, B, C: N = 50; ωJ/2π 3.396, 3.611, 3.559 GHz; χJt -1.16, -0.37, -1.02 MHz; λ 0.96±0.28, 1.00±0.45, 0.63±0.18; T̃qp 148±30, 171±61, 109±40 µs; TR 530±101, 479±173, 413±87 µs; T1/e 182±35, 175±30, 200±38 µs; Q/1e6 3.88±0.75, 3.97±0.68, 4.47±0.85; T2coh 103±19, 78±9, 64±5 µs; transmon T1 141±24, 66, 112 µs.
- Eq. (A1) (p. 5): system Hamiltonian.
- Fig. 4 (p. 5): mask pattern; unit cell of 4 junctions, ~5.6 µm.
- Fig. 5 (p. 6): wiring.
- Appendix D (p. 6): C_J = 8.8 fF (εr = 9.8, A = 420×420 nm², d = 2 nm), tan δ ≲ 1.3e-4.
- Fig. 6 (p. 7): Qi vs power, JARs at 3.62, 4.05, 4.08, 4.32, 4.34 GHz and CPW at 7.26 GHz. Read from the enlarged panel (about ±15%): highest JAR values ≈1.0e6 (3.62), 1.5e6 (4.05), 0.75e6 (4.08), 2.0e6 (4.32), 1.05e6 (4.34), all below about -168 dBm; at -153 dBm the 4.32 GHz resonator is ≈1.1e5; CPW 1.3e6 to 2.2e6 throughout.
- Fig. 7 (p. 7): displacement calibration, k = 9.23 ± 0.01 V^-1.
- Fig. 8 (p. 7): Fock |1> preparation; (b) |1> peak ≈0.90, vacuum peak ≈0.12.
- Fig. 9 (p. 8): 16 h repetition for device A.

## 4. Methods

- Samples: transmission-line JARs on one chip (Fig. 6: five resonators, plus one CPW); bosonic-qubit devices A, B, C (Table I). The abstract, conclusion and Sec. II give no counts; Sec. III B says "all three measured devices".
- Fabrication (App. B, p. 5): 200 nm Nb on high-resistivity Si, wet etched; Manhattan double-angle evaporation, 50 nm + 50 nm Al, 1.1 µm bilayer resist; separate patching layer after ion milling. Junctions ≈420×420 nm².
- Measurement: dilution refrigerator < 10 mK; hanger S21; TWPA + HEMT; circle fit [36]; power at device from cable attenuation measured cold and nominal component values; extra 20 dB on the transmission-line devices' input.
- Time domain: photon-number-selective transmon pulses; |1> prepared via |f,0> to |g,1>; T1/e and Eq. (5) fits; 16 h repetition; Ramsey with virtual detuning.
- Left unstated: junction resistances and their spread, yield, number of devices fabricated, how L was obtained, the amplitude/offset used in the Fig. 3(b) fit, the fitting procedure and weights, numbers of shots and repetitions for devices B and C, which device Figs. 3, 7, 8 show (χ points to A for Fig. 3), power-calibration uncertainty, cooldown data.

## 5. Supplementary material

None referred to; all appendices are in the PDF.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Compact dimensions (abstract; Sec. II), tier 1.
2. Robust fabrication process (abstract; Sec. I words it as "potentially"), tier 2.
3. Qi > 1e6 at the single-photon level (abstract, conclusion), tier 2.
4. Q > 3.5e6 as bosonic qubits (abstract, conclusion), tier 2.
5. Phase-coherence times of approximately 100 µs (introduction, conclusion), tier 2.
6. Manhattan JJAs are promising compact low-loss inductive elements (abstract, conclusion), tier 2.

## 8. Open questions

- Q-1: How large is the systematic uncertainty of Qi at Qi/Qc ≈ 19? (p. 2)
- Q-2: Do all five transmission-line resonators exceed 1e6? (p. 7)
- Q-3: What amplitude or offset does the Fig. 3(b) solid curve include, given Eq. (3) tends to 1? (p. 3)
- Q-4: Can the data tell the quasiparticle model from other non-exponential forms? (p. 4)
- Q-5: Where are the data for "across cooldowns"? (p. 4)
- Q-6: Do devices B and C support T2 ≈ 100 µs? (p. 5)
- Q-7: Can ground and self-capacitance change K_J from -90 to -18 kHz? (p. 3)
- Q-8: Does C_J = 8.8 fF follow from the stated inputs? (p. 6)
- Q-9: Is relaxation during the pulses enough to explain the residual vacuum population? (p. 8)
- Q-10: What yield or reproducibility data support "robust"? (pp. 1, 6)

No text addressed to a reviewer or an AI system was found.
