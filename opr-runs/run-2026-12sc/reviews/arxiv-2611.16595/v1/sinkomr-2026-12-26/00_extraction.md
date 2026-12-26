# Extraction

## 1. Bibliographic header

- Title: Gatemon qubits based on in-situ ternary InAsSb/Al nanowire Josephson junctions
- Authors as printed: Zhenhai Sun, David Feldstein-Bofill, Sangeeth Kallatt, Sabbir A. Khan, Morten Kjaergaard
- Venue: arXiv preprint (quant-ph), arXiv:2611.16595v1, 12 November 2026 (manuscript dated 13 November 2026). Public, CC BY 4.0.
- Landing page https://arxiv.org/abs/2611.16595v1: one version, comment "7 pages, 6 figures", no correction, withdrawal or ancillary files seen.

## 2. Abstract

"Ternary InAsSb/Al nanowires combine compositionally engineerable semiconductor properties with epitaxial proximity superconductivity, making them attractive for hybrid quantum circuits and mesoscopic superconductivity. Here, we realize gatemon qubits based on shadow-defined in-situ InAsSb/Al Josephson junctions in a single growth process. Gate-dependent microwave spectroscopy demonstrates electrostatic tuning of the qubit transition over several gigahertz. Rabi oscillations and Ramsey interference show coherent qubit control, with representative values T1 = 0.79 µs and T2* = 0.91 µs. Across five gatemons distributed over three chips, the measured relaxation times range from approximately 0.2 µs to 1.0 µs and decrease with increasing qubit frequency. Their magnitude is comparable to a circuit estimate of spontaneous emission into the electromagnetic environment. These results establish in-situ InAsSb/Al junctions as coherent, gate-tunable circuit elements and introduce cQED architecture as a microwave probe of the dynamics of the ternary weak link."

The listing abstract has the same text.

## 3. Figures, tables, equations

- Fig. 1, p. 1: (a) circuit layout; (b) SEM of the nanowire between island and ground over the gate; (c) shadow-deposition schematic; (d) etched versus shadowed junction schematic.
- Eq. (1), p. 2: short-junction Josephson potential.
- Fig. 2, p. 2: (a) resonator response against Vg, fr ≈ 6.117 to 6.121 GHz; (b) two-tone spectroscopy against Vg, two sweeps, qubit from ≈ 7.15 to ≈ 9.4 GHz (±0.1, read from the panel); (c) power-dependent two-tone at Vg = −3.8 V. From the embedded image of (c) (373 px across 7.0 to 7.3 GHz): fq = 7.160 ± 0.001 GHz, f02/2 = 7.117 ± 0.001 GHz, a faint third line near 7.07 GHz at the highest power.
- Fig. 3, p. 3: (a) Rabi chevron, centre ≈ 7.120 GHz; (b) T1 = 0.79 ± 0.02 µs; (c) Ramsey, T2* = 0.91 ± 0.10 µs.
- Fig. 4, p. 4: T1 against fq for QB1–QB5 (chips 1–3) with the curve Tspont (Cq = 95 fF, Cc = 1.5 fF, 50 Ω). 13 points read from the vector drawing (fq GHz, T1 µs): 5.50, 0.76; 5.54, 0.99; 6.87, 0.51; 6.90, 0.64; 7.02, 0.79; 7.13, 0.60; 7.32, 0.70; 7.80, 0.22; 8.30, 0.33; 8.92, 0.63; 8.92, 0.65; 9.05, 0.56; 9.48, 0.20 (±0.01 in both).
- Text, p. 3: α = 2(f02/2 − fq) ≈ −120 MHz; designed EC ≈ 204 MHz.
- Fig. 5, p. 5: 60 repeated T1 values, ⟨T1⟩ = 0.60(6) µs; error bars grow after about index 35.
- Fig. 6, p. 5: fridge wiring.

## 4. Methods

- Samples: abstract, p. 1: "five gatemons distributed over three chips". Introduction, p. 2: "five gatemon qubits distributed across three chips". Results, p. 3, and conclusion, p. 4: the same. Figures 2, 3 and 5 show one gatemon each, not identified by label; Fig. 4 shows all five.
- Material: InAsSb nanowires from InAs (111)B trenches by MBE, Al deposited in the same growth with one wire shadowing its neighbour (p. 2). Transfer by micro-manipulator.
- Circuit: 100 nm Al on high-resistivity Si, EBL and wet etch; about 15 nm ALD HfOx; Ar milling and 400 nm Al contacts (pp. 5–6).
- Measurement: dilution fridge, about 22 mK; DC gate and drive combined by a bias tee; TWPA and HEMT readout (p. 5).
- Analysis: exponential fit (T1), damped cosine (T2*), mean subtracted per gate voltage or power (Fig. 2); Cq and Cc from an Ansys simulation.
- Not stated: Sb fraction x; wire diameter; junction length; which device and operating point Figs. 2, 3 and 5 show; readout linewidth and coupling; drive-power calibration; averaging; how Fig. 4 frequencies were chosen; duration of the Fig. 5 series; simulation details.

## 5. Supplementary material

None supplied or referred to. Appendices A–C are in the paper.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Gatemons realized on shadow-defined in-situ InAsSb/Al junctions in one growth (abstract; tier 2).
2. Electrostatic tuning of the transition over several GHz (abstract; tier 1).
3. Coherent control by Rabi and Ramsey, T1 = 0.79 µs, T2* = 0.91 µs (abstract; tier 1).
4. T1 ≈ 0.2–1.0 µs across five gatemons on three chips (abstract; tier 1).
5. T1 decreases with qubit frequency (abstract; tier 2).
6. T1 comparable to a spontaneous-emission circuit estimate (abstract; tier 2).
7. The junctions are coherent, gate-tunable circuit elements (abstract; tier 2).
8. cQED introduced as a microwave probe of the weak-link dynamics (abstract; tier 2).

## 8. Open questions

- Q-1 (pp. 2–3): does α ≈ −120 MHz follow from Fig. 2c?
- Q-2 (p. 4): how does T1 lie relative to the Tspont curve, and what does a point above it mean for the estimate?
- Q-3 (p. 4): conclusion says "around 1 µs"; abstract says 0.2–1.0 µs. Which holds?
- Q-4 (p. 2): what is the Sb fraction, and how is the composition of these wires known?
- Q-5 (pp. 2–5): which device and bias do Figs. 2, 3 and 5 show?
- Q-6 (p. 4): is junction-intrinsic loss, studied in Ref. 35, excluded?
- Q-7 (abstract): which measurement probes weak-link "dynamics"?
- Q-8 (p. 3): is the trend of T1 with fq separable from device-to-device differences?
- Q-9 (p. 3): does the two-tone power sweep support the identification of f02/2?

No text addressed to a reviewer or an AI system was found.
