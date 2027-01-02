# Extraction

## 1. Bibliographic header
- Title: Quantitative measurement of microwave power at millikelvin temperatures: Comparison between dispersively and directly coupled superconducting qubits
- Authors as printed: Asen L. Georgiev, Christoph Kissling, Fabian Kaap, Victor Gaydamachenko, Lukas Grünhaupt, Mark Bieler
- Server: arXiv:2611.21397v1 [quant-ph], submitted 16 Nov 2026. 33 pages: main text pp. 1-15, Supplementary Material (S1-S18) pp. 16-33.
- Public: yes. Landing page https://arxiv.org/abs/2611.21397v1 opened in this run: no withdrawal, correction or journal reference shown; comment line "15 pages, 5 figures".

## 2. Abstract (verbatim, p. 1)
"The Rabi frequency of a two-level system is directly proportional to the electric field amplitude being incident on this system. Taking advantage of this relationship, it is possible to use two-level systems as quantitative sensors of electric fields. Here, we apply this concept to superconducting qubits and use them for quantitative measurement of microwave power at millikelvin temperatures. Our superconducting circuit design includes three transmon qubits directly coupled to the central microwave feedline and three transmon qubits coupled dispersively via readout resonators to the feedline. We compare both coupling schemes to assess their reliability for microwave power sensing. Further, we describe the modeling behind each power-sensing method, including an uncertainty estimation based upon repeated measurements. By combining dispersively coupled and directly coupled qubits on the same device, we are able to explore different power ranges: from −155 dBm to −130 dBm for the directly coupled qubits and from −95 dBm to −55 dBm for the dispersively coupled qubits. When determining the microwave-line attenuation for a frequency of 6.0 GHz from room temperature to the millikelvin stage of the cryostat, we obtain best estimates and uncertainties for the directly coupled transmons of (74.7 ± 0.2) dB and for the dispersively coupled transmons of (75.4 ± 6.8) dB. The larger uncertainty of the dispersively coupled qubit measurements indicates that these qubits are less reliable for power sensing than the directly coupled qubits, most likely, due to the additional coupling resonator, whose transfer function is difficult to estimate accurately. Our results constitute the first step towards validation of qubit power sensing in dilution fridges, leading towards traceability for cryogenic microwave measurements. We believe such traceable measurement techniques will prove to be important for further developments in cryogenic quantum technologies."

The arXiv listing abstract was not compared word for word; the page's text matches in its closing sentences.

## 3. Figures, tables, equations
- Fig. 1 (p. 4): chip micrograph; input line. Caption: low-pass filter cut-off 8 GHz, Eccosorb 10 GHz.
- Eqs. 1-6 (pp. 3-5): wave-scattering model; Eq. 6 is t(δω, Ω). Text: Ω² = 2Γ1 P_feed/(ħω_q).
- Fig. 2 (p. 6): (a) |t|² map LP2 vs VNA power -84 to -51 dBm; (b) low-power frequency cut with fit; (c) power cut at resonance with fit; (d) A_L: LP1 74.8 ± 0.1, LP2 74.4 ± 0.2, LP3 74.8 ± 0.2 dB; (e) flux tuning.
  - Text p. 5: LP2 Γ1 = (2.08 ± 0.04) MHz, Γ2 = (1.36 ± 0.03) MHz, Γφ = (0.32 ± 0.03) MHz; extinction 93.38 %.
  - Vector coordinates, panel (c): 34 data points in 1.00 dB steps on the bottom (feedline) axis, -158.4 to -125.4 dBm. Bottom axis 4.16 pt/dB; top (instrument) axis 4.54 pt/dB.
  - Vector coordinates, panel (b): drawn fit curve FWHM 0.575 ± 0.02 MHz.
- Eqs. 7, 8 (pp. 7-8): driven transmon Hamiltonian; V_r = (1 + C/Cg) ħA_qp/Q_zpf.
- Fig. 3 (p. 8): circuit model and flow chart.
- Fig. 4 (p. 9): (a) HP1 two-tone map vs STS power, 6.0 GHz; (b) A_L: HP1 84.2 ± 1.4, HP2 73.3 ± 3.1, HP3 70.4 ± 2.0 dB. Top axis -110 to -80 dBm has a different dB spacing from the bottom instrument axis (about 10.1 vs 11.1 px per dB on a 1500 px crop).
- Table 1 (p. 10): 6.0 GHz: LP 74.8 ± 0.1, 74.4 ± 0.2, 74.8 ± 0.2; HP (fq 5.499, 5.650, 5.501 GHz) 84.2 ± 1.4, 73.3 ± 3.1, 70.4 ± 2.0 dB. Upper: LP (6.793, 6.816, 6.926 GHz) 75.4 ± 0.2, 75.9 ± 0.1, 75.9 ± 0.1; HP (fq 6.723, 7.088, 7.162; STS 8.0 GHz) 59.6 ± 1.5, 65.7 ± 2.1, 64.9 ± 2.2 dB.
- Fig. 5 (p. 11): Table 1 plotted with the set means.
- Text p. 11: means LP 74.7 ± 0.2 (6 GHz), 75.7 ± 0.2 dB; HP 75.4 ± 6.8 (6 GHz), 63.4 ± 2.4 dB.
- SM Fig. A1 (p. 17): wiring. SM Eqs. B1-B36 (pp. 18-22).
- SM Fig. B3 (p. 24): LP1, LP3 at 6.0 GHz; (c, d) drawn frequency-cut fit curves FWHM 0.59 MHz (both).
- SM Fig. B4 (p. 25): LP1-3 at sweet spots; (d-f) drawn fit curves of equal width on the page: 0.59, 0.49, 0.49 MHz on the printed axis labels (spans 6, 5, 5 MHz).
  - Text p. 23: LP1 6 GHz Γ1 1.63, Γ2 1.14, Γφ 0.32; LP3 6 GHz 1.99, 1.26, 0.26; sweet spot LP1 1.89, 1.18, 0.24; LP2 2.59, 1.48, 0.19; LP3 3.27, 1.83, 0.19 (all "MHz").
- SM Fig. C1 (p. 27): QuTiP population vs A_qp. Fig. C2 (p. 28): uSimmics circuit.
- SM Fig. C3 (p. 29): H_r = V_feed/V_r. Read from panel (b) at 6.0 GHz (±0.5 dB): uSimmics HP1 ≈ 0, HP2 ≈ 12.2, HP3 ≈ 18.6 dB; LTspice dots 2.2, 1.35, 10.9 dB. Panel (d) at 8.0 GHz (±0.1 dB): curves 29.35, 28.84, 28.4; dots 25.6, 23.2, 21.3 dB.
- SM Figs. C4, C5 (pp. 30-31): remaining HP two-tone maps. Fig. C6 (p. 32): HP3 T1 28 ± 2 µs, T2* 14 ± 1 µs, T2E 16 ± 2 µs.

## 4. Methods
- Sample: one chip, six transmons with asymmetric dc-SQUIDs: LP1-3 (direct, Cc 1.26, 1.42, 1.39 fF), HP1-3 (via λ/4 resonators, Cg 1.44, 1.56, 1.53 fF; Qc 12800, 11800, 13600). Al on C-plane sapphire. 20 mK stage.
- Sample lists: abstract "three ... directly coupled ... and three ... dispersively"; Table 1 and Figs. 2, 4, 5, B3, B4, C4, C5 show all six; coherence histograms for HP3 only.
- Instruments: VNA; separate RF generators for HP STS and drive; TWPA on for LP, off for HP; 40 dB extra attenuation after VNA for LP; common reference plane REF at room temperature ("thoroughly checked").
- Procedures: LP: fit Γ1, Γ2 to low-power frequency cut, then A_L as only parameter to power cut (Levenberg-Marquardt). HP: two-tone spectroscopy, QuTiP simulation fitted with A_L; V_r from Eq. 8; H_r from Sonnet + uSimmics.
- Uncertainties: LP from LM fit; HP from 2 % on Z0 and capacitances, repeated-measurement uncertainty of ω_t, H_r difference to LTspice; sets combined by five-step recipe (pp. 10-11).
- Statistics: three qubits per set.
- Unstated: number of repeated measurements and their spread; fit uncertainty for A_L in HP; weighting of the HP fit; how the H_r difference is turned into a standard uncertainty; calibration and uncertainty of the room-temperature power at REF; EJ, EC, g and anharmonicities (only HP1 α = -284.1 MHz); temperature of the qubit; VNA IF bandwidth; which normalisation trace; unit convention of Γ (angular or cyclic).

## 5. Supplementary material
Included in the arXiv PDF (S1-S18); all items the main text refers to are present. No ancillary files listed.

## 6. Data and code availability
"The data that support the findings of this study can be obtained from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims
1. (abstract, p. 1; p. 5) LP qubits sense -155 to -130 dBm. Tier 2.
2. (abstract; p. 9) HP qubits sense -95 to -55 dBm. Tier 2.
3. (abstract; p. 11) LP line attenuation at 6.0 GHz (74.7 ± 0.2) dB. Tier 2.
4. (abstract; p. 11) HP line attenuation at 6.0 GHz (75.4 ± 6.8) dB. Tier 2.
5. (abstract) uncertainty estimation based upon repeated measurements. Tier 1.
6. (abstract; p. 11) HP less reliable, most likely because of the resonator transfer function. Tier 2.
7. (p. 12) The two schemes agree within uncertainties at 6.0 GHz; step towards validation. Tier 2.
8. (p. 12) Quantitative dispersive formalism and the comparison not demonstrated before. Tier 2.

## 8. Open questions
- Q-1: Do the drawn frequency-cut fit curves and data widths agree with the quoted Γ1, Γ2 (pp. 5, 6, 23-25)?
- Q-2: Are the two power axes of Fig. 2c and Fig. 4a consistent with a single attenuation (pp. 6, 9)?
- Q-3: Is Γ1 = Γ1,radiative justified, and what does a non-radiative part do to A_L (pp. 5, 22)?
- Q-4: Is the HP set mean 75.4 dB what the stated recipe gives for 84.2, 73.3, 70.4 (pp. 10-11)?
- Q-5: Do the HP uncertainties follow from the H_r differences in Fig. C3 (pp. 9, 29-30)?
- Q-6: Where are the repeated measurements (pp. 1, 8)?
- Q-7: Is the 2 % capacitance uncertainty supported by one anharmonicity (p. 28)?
- Q-8: Is the attenuation at 8.0 GHz affected by the 8 GHz low-pass filter (pp. 4, 11)?
- Q-9: Did Refs. [19, 20] do only qualitative sensing (p. 2)?
- Q-10: Does Ref. [16] support the Y-factor statement (p. 2)?
- Q-11: Do Refs. [17, 18] give the -140 to -100 dBm limit (p. 2)?
- Q-12: Fig. 2b "MHz" rates: cyclic or angular (p. 5)?
