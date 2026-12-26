# Phase 0: Extraction

## 1. Bibliographic header

- Title: A Memory-Configurable Readout Architecture for High-Count-Rate Superconducting Nanowire Single-Photon Detectors
- Authors: Dianpeng Wang, Jiamin Xiong, Jia Huang, Hao Liu, Haoji Wang, Hongxin Xu, Huiqin Yu, Lixing You, Hao Li
- Server: arXiv:2612.01104v1, submitted 1 Dec 2026; 16 pages, 6 figures. Public: yes.
- Notices: none found on https://arxiv.org/abs/2612.01104v1 (no withdrawal or comment beyond page count; no ancillary files).

## 2. Abstract (verbatim; the listing matches the PDF)

> High-throughput quantum-optical applications, such as quantum key distribution and deep-space laser communication, require superconducting nanowire single-photon detectors (SNSPDs) with high counting rates and low timing jitter. However, conventional AC-coupled readout introduces an additional electrical memory timescale, which can substantially exceed the intrinsic recovery time of the SNSPD. The resulting mismatch between the detector and readout dynamics leads to residual pulse responses and charge accumulation under successive detection events, potentially causing baseline fluctuations, operating-point instability, and degradation of timing performance. Here, we introduce a memory-configurable readout (MCR) architecture that treats the electrical memory time of the AC-coupled readout circuit as an independently configurable design parameter. By configuring the readout memory time to be comparable to the electrical recovery time of the nanowire, the MCR architecture reshapes the conventional quasi-unipolar readout pulse into a bipolar response with a pronounced negative-area component, suppressing charge accumulation and the associated baseline and bias-point drift at high count rates. Experimentally, the MCR architecture reduces the timing jitter from approximately 45 ps to 29 ps at 10 Mcps while maintaining nearly unchanged timing performance at low count rates. For a single SNSPD with a kinetic inductance of approximately 200 nH, the MCR readout enables a maximum measured count rate of 254 Mcps, at which the readout circuit is no longer the dominant limiting factor of the detector's count-rate capability. These results establish readout memory time as an independent design degree of freedom for high-count-rate SNSPDs and provide a circuit-design strategy for tailoring the temporal characteristics of the readout to the intrinsic recovery dynamics of the detector.

## 3. Figures, tables and equations

- Fig. 1 (p. 4): schematic. Conventional: SNSPD, R_bias, voltage source, C_tot, 50 ohm LNA (tau_mem >> tau_e). MCR: same node plus series R_RL + L_RL to ground (tau_mem ~ tau_e). (b) concept of three regimes.
- Eq. (1) (p. 6): zeta = (R_L/2) sqrt(C_tot/L_k). Text: critical C_tot about 0.8 nF.
- Fig. 2 (p. 6): LTspice. (a,b) pulse and bias current for C = 100, 10, 1, 0.1 nF without RL; (c,d) 0.1 nF with and without RL against 100 nF. Time axis 0-220 ns, step at 20 ns. In (c) the RL case crosses zero and undershoots by 0.125 +/- 0.01 of its peak, minimum about 14 ns after the step (read from the embedded image).
- Eq. (2),(3) (p. 7): R_RL = R_L, L_RL = C_tot R_L^2; I(t) = I_bias(1 - exp(-t R_L/L_k)). Simulated values C_tot = 100 pF, L_k = 500 nH, R_RL = 50 ohm, L_RL = 250 nH.
- Fig. 3 (p. 8): 12 um diameter device, 0.85 K. (a) Peaks about 90 mV (conv.) and 73 mV (MCR), stated ratio 81%; MCR minimum -16 +/- 1 mV about 8 ns after its peak, back to zero by about 25 ns; conv. tail falls with a time constant of about 10 ns and shows no visible undershoot to 80 ns. (b) normalized SDE and DCR, 10-27 uA; DCR with MCR is above conv. at most currents. (c) jitter 19.5 ps at 25 uA, both. (d) g2 on a log axis, onset about 8.5 ns for both. Read times after the event: g2 = 0.5 at 11.9 ns (MCR), 14.3 ns (conv.); 0.9 at 16.5 and 25.7 ns; 0.95 at 18.7 and 31 ns (each +/- 0.5 ns).
- Fig. 4 (p. 9): SDE vs bias at six count rates (axis 0-12 Mcps, rates of the curves not printed), 3D projection. Upper current limit, read from the last high point of each curve after undoing the perspective (+/- 0.3 uA): MCR 27.0 uA at every rate; conv. 27.0, 26.6, 25.0, 24.2, 22.6, 22.2 uA from lowest to highest rate (rates about 0.1, 0.5, 2, 4, 9, 12 Mcps, read from the slice baselines, +/- 1 Mcps; corrected in Phase 7).
- Fig. 5 (p. 10): jitter vs count rate, bias 0.92 x maximum at each rate. Points (Mcps, ps): MCR (0.028,19.2) (0.11,19.6) (0.22,19.7) (0.43,19.8) (0.85,20.2) (1.7,20.9) (2.6,21.8) (3.8,23.1) (5.9,25.2) (8.5,27.7) (11.7,29.4); conv. (0.031,19.7) (0.12,19.9) (0.24,19.9) (0.47,21.0) (0.92,21.6) (1.8,22.7) (2.8,25.3) (4.2,28.5) (6.3,31.5) (8.9,41.6) (10.4,46.8). Reading uncertainty about 0.3 ps. No error bars.
- Fig. 6 (p. 11): L_k about 200 nH device, MCR only. Normalized SDE and count rate vs "photon flux" 5e5 to 2e9 cps. SDE 0.56 at 2.0e8, 0.45 at 3.3e8, 0.12 at 2.0e9. Last count-rate points about 205, 230, 254 Mcps (still rising).

## 4. Methods

Stated: two detectors (12 um diameter, L_k not given; a "high-speed" one, L_k about 200 nH); 0.85 K (first device); C_tot = 33 pF, R_RL = 51 ohm, L_RL = 86 nH (second device); amplifier input impedance about 47 ohm and R_RL about 51 ohm (p. 9); 20 MHz femtosecond laser for jitter vs rate, single-photon peak fitted only; count rate in Fig. 6 by oscilloscope threshold discrimination; LTspice simulations.

Samples: the abstract names one device (L_k about 200 nH); Section 3.1 a 12 um device; Section 3.3 the 200 nH device; the conclusion names the 200 nH device. Figs. 3-5 show the 12 um device (stated for Fig. 3, not restated for Figs. 4-5); Fig. 6 the 200 nH device.

Not stated: C_tot, R_RL, L_RL used for Figs. 3-5; C_tot of the experimental conventional readout; bias resistor value; amplifier model, temperature and bandwidth; position (temperature) of C and RL; L_k of the 12 um device; bias current for Figs. 3a, 3d and 6; light source for Figs. 3d, 4 and 6; absolute SDE; threshold levels; number of repeats; uncertainties; material and film of the nanowires.

## 5. Supplementary material

Referred to for the circuit model and derivation of Eqs. (1)-(3), the experimental setup, the jitter fitting procedure and raw waveforms vs count rate. None supplied; no ancillary files on arXiv; no published version found.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | New MCR architecture; memory time as independent design degree of freedom | abstract, conclusion | 2 |
| H2 | Small C gives a bipolar pulse | abstract, Figs. 2-3 | 1 |
| H3 | RL rule gives monotonic recovery with unchanged tau_e | conclusion, Eqs. (2)-(3) | 1 |
| H4 | Matching memory time suppresses baseline and bias-point drift | abstract | 2 |
| H5 | Stable maximum bias current with MCR | conclusion, Fig. 4 | 2 |
| H6 | Jitter 45 to 29 ps at 10 Mcps | abstract, Fig. 5 | 2 |
| H7 | Low-rate performance preserved | abstract, Fig. 3 | 1 |
| H8 | 254 Mcps maximum measured count rate | abstract, Fig. 6 | 2 |
| H9 | Readout no longer the dominant count-rate limit | abstract, conclusion | 2 |

## 8. Open questions

- Q-1: What circuit values were used for Figs. 3-5, and what coupling capacitor did the conventional readout have? (p. 8-10)
- Q-2: Can a 51 vs 47 ohm load produce the difference between the two g2 curves? (p. 9)
- Q-3: Does the measured MCR undershoot (depth, timing) match the designed circuit? (Fig. 3a)
- Q-4: Is the bias-current stability due to short memory or to the DC path through the RL branch? (Sec. 2)
- Q-5: Does ref. [18] support that a shorter memory reduces baseline fluctuation? (p. 11)
- Q-6: Is the RL-to-ground topology already published? (p. 2)
- Q-7: With no conventional-readout data on the 200 nH device, what shows the readout limit was removed? (Sec. 3.3)
- Q-8: Is the "photon flux" axis of Fig. 6 an incident flux? (p. 11)
- Q-9: Fig. 6 labels 254 Mcps as approximately L_k/R_L, which has units of time. (p. 11)
- Q-10: Ref. [17] is dated 2005 (published 2006); ref. [5] repeats the doi.org prefix; ref. [15] has a garbled page range. (p. 13-14)
