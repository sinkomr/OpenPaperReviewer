# Phase 0: Extraction

## 1. Bibliographic header

- Title: An All-van-der-Waals Qubit
- Authors: Sein Park, Sameia Zaman, Junghyun Kim, Junyoung An, Daniel Rodan-Legrain, Hung-Yu Tsao, Chia-Chin Tsai, Aranya Goswami, Réouven Assouly, William P. Banner, Gabriel D. Cutter, Kenji Watanabe, Takashi Taniguchi, Terry P. Orlando, Gil-Ho Lee, Kyle Serniak, Max Hays, Jeffrey A. Grover, Philip Kim, Pablo Jarillo-Herrero, Joel Î-j. Wang, William D. Oliver
- Server: arXiv:2609.14230v2 [quant-ph], last revised 16 Sep 2026. Publicly available. Scope: experimental paper with new measurements (in scope).
- Notices: none on the arXiv abstract page (no withdrawal or correction notice). No published version is listed.

## 2. Abstract

Paper (verbatim): "Advances in solid-state physics, materials science, and device engineering have accelerated the development of superconducting qubits (1–8). Among emerging platforms, van der Waals (vdW) materials and their heterostructures are potentially attractive building blocks for quantum devices, yet their realization in qubit architectures remains underexplored (9–14). Here we report an all-vdW superconducting qubit based on a NbSe2–hBN–NbSe2 junction, in which a thin hBN layer simultaneously provides Josephson coupling and capacitive shunting between two NbSe2 leads, forming a “merged-element” transmon. Temporal characterization using circuit quantum electrodynamics (cQED) techniques yields an average energy-relaxation time T1,avg = 55 µs, Hahn-echo coherence time T2E,avg = 21 µs, and Ramsey coherence time T2R,avg = 1.9 µs. The relatively low Ramsey time is primarily attributable to an enhanced sensitivity to charge noise consistent with the realized device parameters and not a fundamental limitation. These results show that lumped-element superconducting qubits based on vdW heterostructures can achieve coherence times comparable to those of conventional Al–AlOx–Al qubits, while offering a reduced device footprint and suppressed stray capacitive coupling."

The arXiv listing differs in two places: "remains largely underexplored" and "between two NbSe2 islands".

## 3. Figures, tables, equations

- Fig. 1 (p. 4): circuit schematic; dry-transfer process (hBN pick-up at 160 K); optical image of the device with AFM inset (50 µm and 5 µm scale bars); chip with three vdW qubits and one Al transmon. The dark ground-plane opening around the qubit in Fig. 1C is about 115 × 160 µm (±10 µm, measured against the scale bar); in Fig. 1D it appears as a square about 0.2 mm on a side, and the cross-shaped Al transmon spans about 0.42 mm. Printed labels on the chip read 6.268 GHz above the Al transmon's resonator and 4.4580 GHz above the resonator of the highlighted vdW qubit.
- Table 1 (p. 7): fres 6.27 GHz; f01 2.00 GHz; EJ/h 4.29 GHz; EC/h 0.13 GHz; δf01 160 kHz; κ/2π 454 kHz; χ0/2π 155 kHz; χ01/2π 34 kHz. No uncertainties.
- Eq. (1) (p. 7): Cooper-pair-box Hamiltonian with parity P = ±1.
- Fig. 2 (p. 6): A two-tone spectroscopy (f01 2.00, f02/2 1.92, f12 1.84 GHz); B Rabi chevron at Arabi = 0.3 V, 0–1 µs: maxima spaced about 0.11 µs at resonance (read from the panel rendered at 600 dpi); C Rabi amplitude vs duration.
- Text p. 8: at resonance "minimum Rabi frequency Ωrabi/2π = 1.46 MHz".
- Fig. 3 (p. 9): A T1 = 78 ± 3 µs; B T2R,max = 3.9 ± 0.2 µs; C T2E,max = 28 ± 1 µs; D T1 histogram, 55 ± 16 µs, bar heights 6,4,18,12,9,2,1,1 (sum 53); E T2R histogram, 1.9 ± 0.7 µs, heights 1,8,16,8,6,6,2,2,1 (sum 50); F T2E histogram, 21 ± 3 µs, heights 2,6,7,12,10,4,3 (sum 44); G times per cooldown, read with about ±5 % uncertainty on the log axis:

| Cooldown | T1 (µs) | T2R (µs) | T2E (µs) |
|---|---|---|---|
| 1 | 52 ± 19 | 1.0 | 35 |
| 2 | 37 | 0.17 | 1.2 |
| 3 | 10 | 1.2 | 2.5 |
| 4 | 31 ± 6 | 1.7 ± 0.6 | 13 ± 2 |
| 5 | 52 ± 12 | 1.9 ± 0.7 | 21 ± 4 |

- Fig. 4 (p. 11): A calculated f03(ng), 5.515 GHz maximum, crossing near 5.492 GHz; B repeated f03 spectroscopy over 4 h; C interleaved T2R (about 1–7 µs) and T2E (about 9–21 µs). Fourth cooldown.
- Text p. 10, 12–13: EJ/EC ≈ 33; δf03 = 44 MHz; T2R ≈ 6 µs near ng ≈ 0.25, 1–2 µs near 0 or 0.5; photon shot noise would need about 636 mK.
- Text p. 8: TφR,avg = 1.9 µs, TφE,avg = 26 µs, standard deviations 0.7 and 5 µs; 2T1 ≈ 100 µs.

## 4. Methods

- Samples: NbSe2–hBN–NbSe2 stacks assembled by dry transfer in argon and released onto Al-based cQED chips. hBN is called "A 2–3-layer hBN barrier" (p. 3), "A three-layer hBN flake" (p. 5) and "a thin 2–3-layer hBN barrier" (p. 13).
- Sample lists: abstract: "an all-vdW superconducting qubit"; p. 5: "Among the fabricated devices, we focus on the vdW qubit shown in Fig. 1C ... All measurements reported in the main text were performed on this device. We also fabricated a frequency-tunable device using a SQUID configuration"; Fig. 1D: three vdW qubits and one Al transmon on the chip; conclusion: one "all-vdW merged-element transmon qubit". Figures 2–4 show one device.
- Measurements: two-tone spectroscopy, Rabi, inversion recovery, Ramsey, Hahn echo; 50 repetitions over 10 h; five cooldowns.
- Left unstated: junction overlap area; how hBN thickness was determined; capacitance budget (junction vs stray); how NbSe2 connects to the Al circuit; readout and filtering chain (said to be in Supplementary Fig. S1); number of averages per trace; fit functions; rule for excluding fits; which cooldown Fig. 3D–F come from; base temperature; number of devices fabricated and yield.

## 5. Supplementary material

Not supplied. The arXiv v2 PDF (19 pages) has none; no ancillary files are listed on the abstract page; the v1 PDF (18 pages, downloaded to check) has none either. Referred to and missing: Figs. S1–S8, Table S2, Sec. 6.

## 6. Data and code availability

Data "available from the corresponding authors upon reasonable request and with the cognizance of our US government sponsors"; no code statement.

## 7. Headline claims

1. An all-vdW qubit (NbSe2–hBN–NbSe2 junction, merged-element transmon) is realized. Abstract, conclusion. Tier 2.
2. The thin hBN layer provides both Josephson coupling and capacitive shunting. Abstract, conclusion. Tier 2.
3. T1,avg = 55 µs, T2E,avg = 21 µs, T2R,avg = 1.9 µs. Abstract, conclusion. Tier 2.
4. The low Ramsey time is primarily due to charge-noise sensitivity set by device parameters. Abstract, conclusion. Tier 2.
5. It is not a fundamental limitation. Abstract, conclusion. Tier 1.
6. Such qubits can reach coherence comparable to Al–AlOx–Al qubits. Abstract. Tier 2.
7. They offer a reduced device footprint. Abstract, conclusion. Tier 2.

## 8. Open questions

- Q-1 (p. 8, Fig. 2B): Does the quoted 1.46 MHz Rabi frequency agree with the fringe spacing in Fig. 2B?
- Q-2 (p. 9, Fig. 3D–F): Why do the histograms hold 53, 50 and 44 entries when 50 repetitions are stated?
- Q-3 (p. 9, Fig. 3G): Which cooldown do the headline averages come from, and why do other cooldowns give values up to 18 times lower?
- Q-4 (p. 9, Fig. 3G): Is the fifth cooldown's T1 longer than the first's?
- Q-5 (p. 7, Table 1): Do EJ = 4.29 and EC = 0.13 GHz reproduce f01, f02/2, f12 and f03?
- Q-6 (p. 3, 5, 13): Is the barrier two or three layers?
- Q-7 (abstract): What measurement supports "suppressed stray capacitive coupling"?
- Q-8 (abstract, p. 3): What is the device footprint?
- Q-9 (p. 12): What formula gives 636 mK?
- Q-10 (p. 3): Do refs. 10 and 11 both show tan δ < 10⁻⁵, and do the hBN capacitors reach participation above 90 %?
- Q-11 (p. 4, 7): The chip label above the highlighted vdW qubit's resonator reads 4.4580 GHz; Table 1 gives fres = 6.27 GHz. Which resonator and device were measured?
