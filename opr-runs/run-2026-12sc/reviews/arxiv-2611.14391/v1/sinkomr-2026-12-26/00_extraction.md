# Phase 0: Extraction

## 1. Bibliographic header
- Title: Implementing rapid reset of superconducting qubits with on-chip dissipation
- Authors: Feiyu Li, Yang Liu, Zhen Yang, Zhenxing Liu, Jiayu Ding, Yang Gao, Xuehui Liang, Weijie Sun, Yanjun Ma, Chuhong Yang, Guangming Xue, He Wang, Fei Yan
- arXiv:2611.14391v1 (quant-ph), submitted 10 Nov 2026; PDF dated November 11, 2026; public. Main text pp. 1-8, Supplemental Material pp. 8-14.
- Landing page (https://arxiv.org/abs/2611.14391v1): no comments, journal reference, withdrawal or other notice; no ancillary files.

## 2. Abstract (verbatim)
"Rapid and high-fidelity qubit reset is essential for quantum state initialization and quantum error correction. Conventional reset protocols for superconducting qubits often rely on dissipative elements connected to external circuitry, exposing qubits to thermal noise from higher-temperature environments. Here, we experimentally demonstrate a scalable approach to qubit reset and leakage removal over multiple transmon qubits using dedicated dissipation units comprising resonators coupled to on-chip resistive loads. This architecture provides Purcell protection while isolating the qubits from warmer external circuitry. We achieve a median reset time constant of approximately 48 ns for the |g⟩ − |e⟩ transition, with an effective bath temperature of 30 mK. A 400-ns reset pulse yields residual excited-state populations of 0.29% and 0.67% for qubits initialized in |g⟩ and |e⟩, respectively. We further demonstrate efficient leakage removal from the |f⟩ state, reducing its residual population to 0.51%. These results establish a simple, reproducible, and easy-to-integrate approach to dissipation engineering in superconducting quantum processors."

The listing abstract matches.

## 3. Figures, tables, equations
- Fig. 1 (p. 2): architecture; six dissipators per reset line; 60 x 5 um PdAu termination; (f) kappa_r/2pi vs R0, design 10.0 MHz (analytic), 9.7 MHz (simulation), wr/2pi = 3.7 GHz, M = 140 pH.
- Eq. (1) (p. 2): kappa_r = 2 wr^3 M^2/(pi Zr R0).
- Fig. 2 (p. 3): (a) Pe(wq,t) for "Q0", fit g/2pi = 5.9, kappa_r/2pi = 8.6 MHz; feature near 4.0 GHz. (b) median wr/2pi 3.724, idle 4.768, max 4.799 GHz. (c) median T1reset 48.1 ns, T1off 24.6 us. (d) median g/2pi 5.5, kappa_r/2pi 11.0 MHz.
- Eq. (2) (p. 3): kappa_q = (1/2)[kappa_r - Re sqrt((kappa_r+2i D)^2 - 16 g^2)].
- Fig. 3 (p. 3): single shot. Q0: P(e|g) 1.39 -> 0.18%, P(e|e) 95.78 -> 0.37%. Medians: P(e|g) 0.70 (0.52-0.89) -> 0.29 (0.17-0.46)%; P(e|e) 94.74 (92.88-95.57) -> 0.67 (0.47-1.75)%; 8192 shots.
- Fig. 4 (p. 4): Q0, |f> prepared. Without LR: f 77.54, e 18.95, g 3.52%; with 400 ns LR: f 0.51, e 81.13, g 18.36%; 2048 / 4096 shots.
- Temperatures (p. 4): 46.2 mK from P(e|g) 0.70% at 4.768 GHz; 30.6 mK from 0.29% at 3.724 GHz.
- Figs. S1-S3 (pp. 9-10): kappa_r vs position and R0 on a 19 mm line; frequency dependence (fit M = 132 pH, Cc = 52.8 fF); resistance dependence.
- Fig. S4 (p. 10): master-equation Pe(t), g/2pi 8.5, kappa_r/2pi 10 MHz, dephasing 0, 10, 100 (in 10^6 s^-1).
- Figs. S5-S6 (p. 11): 72-qubit layout, four groups; 1 ns cosine edges.
- Fig. S7 (p. 12): exponential fits for 20 qubits at nine detunings. "+0 MHz" lifetimes (ns): 64, 57.3, 65.6, 44.5, 56.1, 64, 15.8, 62.7, 67.5, 50.7, 48.9, 47.4, 7.47, 30, 52.3, 46.1, 31.2, 38.8, 45.5, 34.7 (median 48.15). On resonance the points stay near their initial value, drop steeply, then show a secondary bump.
- Fig. S8 (p. 13): reset maps with fitted g (4.5-9.5 MHz) and kappa_r (6.5-13.6 MHz) per qubit.
- Fig. S9 (p. 14): CDFs of measured (median 48.1 ns, smallest about 7.5 ns) and model (median 28.9 ns) lifetimes.

## 4. Methods
- Samples: abstract "multiple transmon qubits"; main text p. 2 "20 operational qubits on a 72-qubit test processor" of design similar to Ref. [28]; SM p. 11: 20 qubits from seven lines; conclusion: medians over qubits, leakage removal "on Q0". Figures show data for 20 qubits (L5Q2 ... L11Q2), and "Q0" (Figs. 2a, 3a, 4).
- Tantalum qubits and resonators; PdAu 45 nm, 1:1 mass ratio, thermally evaporated after ion milling.
- Reset: flux pulse with 1 ns cosine edges; 400 ns hold for single shot; IIR flux correction.
- Lifetimes: fit c + A exp(-t/T1) with c fixed (value not stated); T1reset = minimum fitted T1 over hold frequency; then fit of g, kappa_r to log T1 with wr and Gamma_bg = 1/T1off fixed.
- Readout: threshold from no-reset data; three-state spherical GMM for leakage; simultaneous in four groups.
- Not stated: how the 20 qubits were chosen; which qubit is Q0; anharmonicity; definition of T1off (how extracted); fit offset c; time sampling; readout duration and error; any measurement of R0 at low temperature; uncertainties on fitted values; number of cooldowns.

## 5. Supplementary material
Included in the PDF (Secs. I-VI, Figs. S1-S9). Nothing referenced is missing.

## 6. Data and code availability
No statement.

## 7. Headline claims
1. Scalable approach to reset and leakage removal over multiple qubits (abstract; tier 2).
2. Purcell protection and isolation from warmer circuitry (abstract; tier 2).
3. Median reset time constant about 48 ns (abstract, conclusion; tier 2).
4. Effective bath temperature 30 mK (abstract; tier 2).
5. Residuals 0.29% and 0.67% after 400 ns (abstract, conclusion; tier 2).
6. Leakage removal to 0.51% (abstract, conclusion; tier 2).
7. Simple, reproducible, easy-to-integrate (abstract; tier 2).

## 8. Open questions
- Q-1 (p. 12): Are the resonant Pe(t) traces exponential, and what does a single time constant mean for them?
- Q-2 (p. 14): What would an exponential fit to the model trace give, compared with 28.9 ns?
- Q-3 (p. 14): How can two qubits have lifetimes (7.5, 15.8 ns) below the model floor 2/kappa_r?
- Q-4 (p. 2, 11): How were the 20 of 72 qubits chosen?
- Q-5 (p. 4): Which qubit is Q0?
- Q-6 (abstract): On how many qubits was leakage removal shown?
- Q-7 (p. 3): What is T1 without dissipators on the same design?
- Q-8 (p. 4): Why does P(e|e) after reset (0.67%) differ from P(e|g) (0.29%) if the qubit has equilibrated?
- Q-9 (p. 4): Can residual Purcell decay account for the rise of P(g|f) to 18.36%?
- Q-10 (p. 12): Why do some traces (e.g. L5Q2) have Pe well above 1?
