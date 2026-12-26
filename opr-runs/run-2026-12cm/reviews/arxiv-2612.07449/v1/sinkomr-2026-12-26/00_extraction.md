# Extraction

## 1. Bibliographic header

- **Title:** All-electrical quantum control of a silicon MOS qubit array via intrinsic spin–orbit coupling
- **Authors (as printed):** Noah D. Johnson, Vatsal K. Bandaru, Seong Woo Oh, Shize Che, Mridul Pushp, Jonathan M. Hess, Giovanni A. Oakes, David J. Ibberson, Keith Muir, April Carniol, Sofie Beyne, Yosuke Shimura, Danny Wan, Julien Jussot, Stefan Kubicek, Kristiaan De Greve, M. Fernando Gonzalez-Zalba, Ross C. C. Leon, John J. L. Morton, Anthony J. Sigillito
- **Server / identifier:** arXiv:2612.07449v1 [cond-mat.mes-hall], 4 Dec 2026. Public.
- **Notices:** none found on https://arxiv.org/abs/2612.07449v1 (only v1; no withdrawal, no journal reference).
- **Ancillary files:** none listed on the abstract page.

## 2. Abstract (verbatim; the listing's abstract is the same apart from typography)

"Silicon spin qubits based on industrial metal–oxide–semiconductor (MOS) processes are promising for scalable quantum computing, but controlling their spins usually requires extra structures, such as microwave antennas or micromagnets, which complicate scaling. Here we show that the gates that already define the quantum dots can control the spins on their own, using only the weak intrinsic spin-orbit coupling at the silicon-oxide interface. We electrically drive all four qubits in an array fabricated on a 300-mm wafer line, reaching single-qubit gate fidelities of up to 99.53%, comparable to antenna-driven gates on the same device. The number of electrons in each dot provides a postfabrication tuning knob: at one site, filling the dot from one to five electrons increases the electrically driven Rabi frequency from 0.14 to 1.03 MHz and the gate fidelity from 96.09% to 99.50%. Because no additional structures or control lines are required, the approach extends directly to the dense, multiqubit devices already being fabricated in foundries."

## 3. Figures and tables

- **Fig. 1 (p. 2).** a: gate layout of the 2×4 array. b: charge stability diagrams of P1–P4.
- **Fig. 2 (p. 3).** Site P1 Rabi chevrons, antenna (c–e, power P0) and gate B2 (f–h, P0 − 10 dB), 1/3/5 electrons. Text (p. 4): antenna Tπ/2 = 462.9, 431.0, 118.5 ns (0.54, 0.58, 2.11 MHz); gate Tπ/2 = 1.77 µs, 945.2 ns, 242.3 ns (0.14, 0.26, 1.03 MHz).
- **Fig. 3 (p. 5).** a–c: P1 T1, Hahn echo, Ramsey. e–h: T1, T2Hahn, T2*, T2*/Tπ/2 at all sites. Read from e–h (≈ ±0.1 µs for T2*, ±0.5 for quality factor): T2* (µs) P2 1e/3e/5e 5.2/6.0/6.0; P3 3.6/6.3/6.0; P4 4.7/5.5/5.3. Quality factor P2 9.0/9.2/10.1; P3 3.5/8.3/3.8; P4 6.6/5.3/4.0.
- **Table I (p. 5).** P1: Tπ/2 1770.8/945.2/242.3 ns; T1 152±14, 113±5, 11.6±0.8 ms; T2* 3.4±0.7, 5.5±0.7, 5.0±0.5 µs; T2Hahn 323±18, 299±30, 104±10 µs; T2*/Tπ/2 1.9±0.4, 5.8±0.7, 21±2; T2Hahn/Tπ/2 182±10, 316±32, 429±41.
- **Fig. 4a (p. 6).** Electrically driven RB at P1, rescaled by (s, c). Text: Clifford fidelity 95.80, 98.51, 98.50 % (1/3/5 e); primitive 97.76, 99.21, 99.20 %. From the vector data of the panel (22 lengths, m = 1 to 1200), the drawn fit curves have p ≈ 0.961, 0.972, 0.969.
- **Fig. 4b (p. 6).** GST average fidelities, antenna and gate, best occupancy (P1 5e, P2 1e, P3 3e, P4 1e). From the vector data (%, ±95 % half-width): P1 ESR X 99.74±0.21, Y 99.72±0.22, EDSR X 99.50±0.18, Y 99.22±0.22. P2 99.44±0.14, 99.56±0.13, 99.42±0.16, 99.53±0.14. P3 99.78±0.12, 99.59±0.14, 99.11±0.50, 98.59±0.62. P4 98.50±0.35, 98.68±0.34, 98.87±0.57, 99.25±0.49.
- **Fig. 4c,d (p. 6).** Process matrices of Xπ/2 and Yπ/2 (P1, 5e); FX = 99.50 %, FY = 99.22 %. Square side from vector data, area ∝ magnitude, full square = 1. X gate, identity column: I 1, X −0.001, Y +0.10, Z +0.13. Y gate, identity column: I 1, X −0.11, Y −0.002, Z +0.12. Ideal-position elements: X gate XX 0.99, YZ −0.98, ZY 0.98; Y gate YY 0.99, XZ 0.98, ZX −0.99.

No numbered equations.

## 4. Methods (pp. 7–8)

- **Samples:** one device, a 2×4 array (2 rows; upper row qubits P1–P4, lower row SET sensors); 28Si with 800 ppm 29Si; imec 300-mm, overlapping poly-Si gates; on-chip antenna above the array. Abstract: "all four qubits"; results and conclusion: the same four sites. Figs 2, 3a–c, 4a, 4c–d show P1; Figs 3e–h, 4b show P1–P4.
- **Setup:** Bluefors LD250, ~9 mK; Te ≈ 130 mK; B0 = 620 mT along [110]; f0 ≈ 17.36–17.38 GHz; SGS100A/SGU100A, I/Q from HDAWG, amplifier, PIN switch, cavity filter; antenna line has 10 dB less cryogenic attenuation than gate lines; gate lines use on-PCB bias tees.
- **Readout:** Elzerman, 15 ms integration, 10 kHz bandwidth, threshold.
- **Coherence:** T1 500 shots per point; Hahn 50 shots (10×5), stretched exponential; Ramsey 80 shots (40×2), detuned 0.25–1 MHz, exponential envelope; errors 1σ from fit covariance.
- **RB:** 24 Cliffords from {I, X/2, Y/2, X, Y}, 1.875 primitives per Clifford, 100 shots per sequence, fit Ap^m + c.
- **GST:** {I, Xπ/2, Yπ/2}, pyGSTi 0.9.14.3, Lmax = 64, 100 shots per circuit, "full trace-preserving model", "gauge-invariant error metrics".
- **Left unstated:** number of random RB sequences per length; uncertainties on RB fidelities; GST goodness of fit, gauge-optimization settings, the definition of the quoted fidelity and whether complete positivity was imposed; drive power P0 at the source or device; which gate drives P2–P4 (deferred to SI); number of cooldowns and dates; SPAM/readout visibilities.

## 5. Supplementary material

None supplied; the PDF (11 pages) holds no supplement and arXiv lists no ancillary files. Referred to and missing: Figs. S1, S3, S4; Tables S2, S3; Sections S2, S4, S6, S7, S8, S9, S10.

## 6. Data and code availability

Both "available from the corresponding author upon reasonable request"; data not publicly deposited, with a stated reason.

## 7. Headline claims

1. Gates that define the dots control the spins using only intrinsic interface SOC (title, abstract). Tier 2.
2. All four qubits of the array are electrically driven (abstract). Tier 2.
3. Fidelities up to 99.53 % (abstract, p. 7). Tier 2.
4. Electrical gates comparable to antenna-driven gates (abstract, pp. 6–7). Tier 2.
5. At P1, 1→5 electrons raises Rabi frequency 0.14→1.03 MHz (abstract). Tier 2.
6. … and gate fidelity 96.09→99.50 % (abstract). Tier 2.
7. Faster control at higher occupancy with more gates per coherence time and suppressed quasistatic dephasing (conclusions). Tier 2.
8. At other sites the single-electron configuration remains optimal (pp. 2, 7). Tier 2.
9. No evidence of parasitic leakage; site selectivity (conclusions). Tier 2.
10. The approach extends directly to dense multiqubit foundry devices (abstract, conclusions). Tier 2.

## 8. Open questions

- Q-1: Does the 1-electron RB fidelity of 95.80 % match the decay drawn in Fig. 4a? (p. 6)
- Q-2: Do Fig. 4b's values satisfy "within ∼0.5%" at every site? (p. 6)
- Q-3: P3's best occupancy is 3 electrons; how does that fit "At other sites, the single-electron configuration remains optimal"? (pp. 2, 6, 7)
- Q-4: Are the identity-column elements of Fig. 4c,d (~0.1) compatible with fidelities above 99 %? (p. 6)
- Q-5: Which GST fidelity is "gauge-invariant", and what is the model violation? (pp. 6, 8)
- Q-6: Is coherent error really below 0.0049 % of the total infidelity? (p. 6)
- Q-7: "more than doubles" refers to which quality factor? (p. 4)
- Q-8: Are the Rabi frequencies employed 0.5–2 MHz? (p. 7)
- Q-9: Is the P1 rise in T2* significant? (pp. 4–5)
- Q-10: Do the cited micromagnet and degeneracy-point works have Rabi frequencies near 1 MHz? (p. 4)
- Q-11: Are panel letters "Fig. 3d–f" and "Fig. 3d" right? (pp. 4–6)
- Q-12: Does Fig. 1b show the empty-dot regime at every site? (p. 2)
