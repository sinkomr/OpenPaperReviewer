# Phase 0: Extraction

## 1. Bibliographic header

- Title: A Superconducting Phase Transition Single-Electron Transistor
- Authors (as printed): Gorka Aizpurua-Iraola, Thomas H. Swift, Felix-Ekkehard von Horstig, Domenic Prete, James Kirkman, Grayson M. Noah, Fabio Olivieri, Alberto Gomez-Saiz, M. Fernando Gonzalez-Zalba
- Venue: arXiv preprint (quant-ph), arXiv:2608.27045v1, submitted 27 Aug 2026; publicly available.
- Landing page https://arxiv.org/abs/2608.27045v1 checked 2026-12-26: no correction, concern or withdrawal notice; 9 pages, 4 figures; no ancillary files listed.

## 2. Abstract (verbatim)

"Quantum computers require fast and accurate methods for qubit state detection. Phase-transition sensors exploit the abrupt change between two physical states of a material to achieve enhanced sensitivity and have enabled advanced detectors for quantum technologies, such as superconducting nanowire single-photon detectors. However, this sensing principle has not yet been applied to semiconductor spin qubits. Here, we demonstrate a superconducting phase-transition radio-frequency single-electron transistor (PTSET), a charge sensor for semiconductor spin qubits whose response is enhanced by a superconducting-to-normal phase transition. The transition is engineered by linking the sensor current to a low-critical-current, high-kinetic-inductance inductor integrated into the radio-frequency matching network. We demonstrate improvements in sensitivity of one and two orders of magnitude over conventional rfSETs in the large- and small-signal regimes, respectively. Our results establish phase-transition sensing as a route towards ultrasensitive, integrated charge sensors for semiconductor quantum computing and point to broader applications, including cryogenic photon detection for radio astronomy."

The listing abstract is the same.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): (a) matching circuit with the two film models; (b) SET cross-section; (c) simulated Coulomb peak against I_C; (d) calculated |Γ|(f).
- Eq. 1 (p. 2): ΔΓ → 2β/(1+β).
- Fig. 2 (p. 3): (a) V_DS(I_D) at 0.6 T, V_GS = 1 V, 312 kΩ slope removed, steps at |I_D| ≈ 33 nA; normal-branch slope about 80 kΩ (read ±5 kΩ). (b) I_D(V_GS, V_DS), no field; dashed line near V_DS = -11 mV (read ±0.5). (c) I_D(V_GS) peak ≈ 45 nA, I_C line 32 nA. (d) "|ΔΓ|² (dB)" vs f at 0.6 T; peaks ≈ 0.81 (40.8 nA), 0.17 (30 nA), 0.05 dB (8.6 nA) near 334 MHz.
- Eq. 2, 3 (pp. 3-4): t_min = t_int/SNR; SNR from IQ blob centres and widths.
- Fig. 3 (p. 4): (a) I_D(V_GS): peak 27 nA at V_DS = -4.5 mV, 38 nA at -7.5 mV; I_C = 32 nA. (b) reflected magnitude: -7.5 mV trace jumps from ≈5 to ≈33 mV at V_GS ≈ 0.3825 V and falls at ≈ 0.387 V (±0.0005). (c) large-signal t_min: -2.5 to -5.5 mV falls from ≈28 to ≈2.6 µs; -6 to -11 mV ≈ 0.2-0.6 µs. (d) small-signal t_min: ≈59-340 µs below transition; ≈0.43-0.8 µs above. All t_min readings ±15%. Insets: IQ blobs; off ("noise") blob at (I,Q) ≈ (2.34, 2.48) V for -4.5 mV and (3.35, 1.11) V for -7.5 mV (±0.01 V); the -4.5 mV I axis runs right to left.
- Fig. 4 (p. 5): (a) QUCS circuit; (b) Smith chart; (c) |ΔΓ| vs C_C for R_parasitic 10/20/40 kΩ; (d) SNR vs C_C for P_r/P_noise = 1, 5, 10.
- Eqs. 4-7 (pp. 5-6): SNR model; Eqs. 8, 9 (pp. 6-7): Bardeen and Kim critical-current forms.

## 4. Methods

- Device (one chip, one SET, one film): GlobalFoundries 22 nm FDSOI; TiN film in a polysilicon resistor, 360 nm × 50 µm, "estimated thickness of 3 nm [20]", T_c 1.1 K, L_K 122 nH at zero field; SET: FET 80 nm wide, 28 nm gate; C_C = 164 fF, C = 114 fF (p. 2).
- Measurement at dilution-refrigerator base temperature; 0.6 T out of plane for the PTSET data; I_C ≈ 33 nA, R_n = 75 kΩ (p. 2).
- Series resistance: 112 kΩ FET on-state plus 200 kΩ drain and source low-pass filters (Fig. 2 caption).
- SNR: IQ time traces, t_int = 637 µs; t_min = t_int/SNR; large signal = top vs bottom of peak; small signal = two points ΔV_GS = 467 µV apart (pp. 3-4).
- Simulation: QUCS; R_parasitic 20 kΩ fitted at zero field; R_SET 1 GΩ (superconducting) and 100 kΩ (normal); L_k = 122 nH (pp. 4-5).
- Sample list: abstract, methods, results and conclusion all refer to the one PTSET circuit; all figures with data show it.
- Unstated: rf drive power and frequency for Fig. 3; demodulation phase and gain settings; number of samples per IQ blob and number of repeats; how the small-signal gate points were chosen at each V_DS; gate-sweep direction; definition of V_DS (applied or across the device); zero-field resonance frequency and resonance data at 0.6 T; detection bandwidth and amplifier chain.

## 5. Supplementary material

None referred to; none supplied.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Demonstration of a PTSET charge sensor whose response is enhanced by the transition (abstract; tier 2).
2. Transition engineered by routing the sensor current through the inductor (abstract; tier 2).
3. One and two orders of magnitude sensitivity improvement over conventional rfSETs (abstract; tier 2).
4. Sharp jump in reflected voltage at I_D = I_C (Sec. IV; tier 2).
5. Large-signal: abrupt decrease of t_min, about an order of magnitude (Sec. IV; tier 2).
6. Small-signal: nearly two orders of magnitude (Sec. IV; tier 2).
7. Route towards ultrasensitive integrated charge sensors (abstract; tier 2).
8. Modelling and simulation establish performance limits and predict substantial SNR gains (Sec. V, VI; tier 2).

## 8. Open questions

- Q-1: Is the comparison trace (sub-threshold V_DS, 0.6 T) a representative conventional rfSET? (p. 4)
- Q-2: Why does the off-state IQ point differ between the -4.5 and -7.5 mV insets? (p. 4)
- Q-3: Were rf power and frequency the same at all V_DS, and what were they? (p. 4)
- Q-4: Can V_DS be the applied bias if 200 kΩ filters are in series? (pp. 3-4)
- Q-5: Why does Fig. 3(b) switch off near 32 nA when the retrapping current is 22 nA? (pp. 4, 7)
- Q-6: Is the SNR linear in t_int down to t_min? (p. 4)
- Q-7: Does L_K = 122 nH reproduce the 334 MHz resonance at 0.6 T? (pp. 3, 5)
- Q-8: Does the model respect the film's critical current under rf drive? (p. 5)
- Q-9: Is |ΔΓ|_rfSET = 0.167 right? (p. 6)
- Q-10: Does ref. [20] give the 3 nm thickness? (p. 2)
- Q-11: Is the PTSET absolute t_min competitive with other rfSETs? (abstract)
