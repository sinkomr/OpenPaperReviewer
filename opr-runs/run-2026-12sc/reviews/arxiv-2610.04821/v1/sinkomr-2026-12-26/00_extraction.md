# Phase 0: Extraction

## 1. Bibliographic header
- Title: Epitaxial NbN-junction-based self-shunted superconducting flux qubit with high anharmonicity
- Authors as printed: Tokunoshin Uchida, Shingo Nozaki, Daiki Kurihara, Hiroki Kutsuma, Shotaro Shirai, Atsushi Noguchi, Hirotaka Terai, Taro Yamashita
- Server: arXiv:2610.04821v1 (submitted 4 Oct 2026), 14 pages, 6 figures; publicly available. Landing page https://arxiv.org/abs/2610.04821v1 : no withdrawal, correction or retraction notice seen; no ancillary files.

## 2. Abstract (verbatim)
"We report a demonstration of a self-shunted superconducting flux qubit (SSFQ) as an ultracompact, strongly anharmonic, and long-lifetime qubit by using the full epitaxially grown NbN/AlN/NbN Josephson junctions. The NbN-junction-based SSFQ achieved a high anharmonicity of 797 MHz as well as drastically reduced footprint of the qubit compared to capacitively shunted (C-shunt) flux qubits with a large shunt capacitor. The lifetime of the SSFQ reached 13 – 25 μs, which is comparable to or relatively higher than that of NbN-based C-shunt flux qubits and Al-based flux qubits with more than 10 times smaller junctions. This indicates that the large epitaxial NbN-based junction can be adopted for SSFQ as well as merged-element transmon with the relatively large junctions. The results presented in this work will offer a new choice of the scalable qubits as well as the material platform toward the realization of large-scale superconducting quantum computers."
The listing abstract is the same.

## 3. Figures, tables, equations
- Fig. 1 (p.3): circuit; chip micrograph; (c) SSFQ with coupling capacitor, 20 µm bar; (d) loop with three junctions and a via, 3 µm bar. Loop structure about 6 µm across (read, ±1 µm).
- Fig. 2 (p.4): reflection phase vs probe frequency and flux; fit overlaid in (c). Resonator 8.074 GHz at Φ=0, 8.077 GHz at Φ/Φ0=0.5 (±0.001); narrow anticrossings near ±0.48, ±0.52.
- Fig. 3 (p.6): two-tone spectroscopy 3–11 GHz; (b) fitted f01, f02 and resonator. Caption labels the second panel "(c)". In (a) faint lines near 3.2 GHz and 7.25 GHz at Φ/Φ0 = −0.5 (±0.1 GHz).
- Table 1 (p.7): designed/fitted EJ/h 49.8/47.7 GHz, EC/h 0.480/0.359 GHz, α 0.429/0.465, Cc 4.40/3.09 fF, Er/h 8.3000/8.0957 GHz.
- Table 2 (p.7): designed/"measured" fr 8.2742/8.0772 GHz, f01 4.4040/3.2255 GHz, g/2π 83.17/42.54 MHz, 2χ/2π 1.49/0.307 MHz, A 760/797 MHz. Text (p.7): g and 2χ "estimated by the fitting results".
- Fig. 4 (p.7): (a) one decay trace, single-exponential fit, T1 = 24.7 µs, delays 0–80 µs; (b) histogram of 188 T1 values, log-normal fit, center 15.5 µs, σ = 0.15 ± 0.01. Histogram spans about 13.1 to 24.7 µs.
- Fig. 5 (p.8): Ramsey T2* = 0.52 µs; Hahn echo T2E = 3.4 µs.
- Eqs. A.1–A.4 (p.10): Hamiltonian of qubit, resonator and coupling.
- Fig. A.1 (p.12): measurement wiring.
- In text: Jc = 12–14 A/cm² on a test chip, design 10 (p.5); QL, Qi, Qe = 4.319e3, 1.735e4, 5.735e3, tanδ = 5.764e-5 (p.5); footprint 1/3100 and 1/200 (p.5); temperature below 13 mK (p.5); 188 repeats over 25 h (p.8); pure Hahn dephasing about 3.8 µs (p.8).

## 4. Methods
- Samples: one device (one SSFQ on one chip, 2.5 × 5 mm²) carries all qubit data. Jc from "a test chip fabricated on the same substrate". Abstract, methods, results and conclusion all speak of "the SSFQ" (one).
- Fabrication (pp.5, 11): TiN(100 nm)/NbN(150)/AlN(~2)/NbN(50) on high-resistivity Si(100); e-beam lithography; lifted-off MgO/NbN mask; CF4 RIE; SiO2 interlayer by RF sputtering (p.6); CMP; 300 nm NbTiN wiring; SiO2 removed by BHF.
- Junction size: "diameter of around 1 μm" (p.3), larger junctions "approximately 1 μm2" (p.3).
- Measurement (p.5, App. C): dilution refrigerator, magnetic shields, VNA, signal generator, Keysight QCS.
- Analysis: fit of spectra to Eqs. A.1–A.4; exponential fit of T1; log-normal fit of the T1 histogram.
- Left unstated: resonator photon number / power for Qi; flux bias procedure and stability during time-domain runs; readout and pulse parameters; number of averages; which spectroscopic data entered the fit and its free parameters and uncertainties; the Cr used; any selection of T1 traces; uncertainties on T1, T2*, T2E single values; structural data on the epitaxial films.

## 5. Supplementary material
None referred to; appendices are in the paper.

## 6. Data and code availability
No statement found.

## 7. Headline claims
1. Fully epitaxial NbN/AlN/NbN junctions used (Abstract 1) — tier 1
2. Anharmonicity 797 MHz (Abstract 2; Table 2) — tier 2
3. Drastically reduced footprint vs C-shunt flux qubits (Abstract 2) — tier 1
4. T1 13–25 µs (Abstract 3; Fig. 4) — tier 2
5. T1 of 24.7 µs (p.7, p.3 "25 µs") — tier 2 (Phase 7: not marked headline in the registry; the abstract and conclusion state the range of claim 4)
6. Lifetime comparable to or higher than NbN C-shunt flux qubits (Abstract 3) — tier 2
7. Comparable to or higher than Al flux qubits with >10× smaller junctions (Abstract 3) — tier 2
8. Large epitaxial NbN junctions can be adopted for SSFQ and MET (Abstract 4) — tier 2
9. "ultracompact, strongly anharmonic, long-lifetime" demonstration (Abstract 1; Conclusion) — tier 2

## 8. Open questions
- Q-1: Is the decay in Fig. 4a single-exponential at short delays? (p.7)
- Q-2: Why does the histogram in Fig. 4b have no values below about 13 µs although the fitted curve does? (p.7)
- Q-3: Which quantities in the "Measured" row of Table 2 are model outputs? (p.7)
- Q-4: Do Tables 1 and 2 follow from the Hamiltonian of Appendix A? (pp.7, 10)
- Q-5: Do refs [10], [11], [12] support the lifetime comparisons? (p.8)
- Q-6: Does ref [22] support that NbTiN has a smaller gap than NbN? (p.5)
- Q-7: Do 1/3100 and 1/200 follow from the images? (p.5)
- Q-8: At what power was Qi measured, and is 1/Qi a loss tangent of the substrate? (p.5)
- Q-9: What limits T2E = 3.4 µs? (p.8)
- Q-10: No uncertainties on Table 1/2 values or single-trace times. (pp.7–8)
- Q-11: No Rabi oscillation or π-pulse calibration shown. (p.7)
- Q-12: Fig. 3 caption names panel (c); the figure has (a), (b). (p.6)
- No text addressed to a reviewer or AI system was found.
