# Extraction

## 1. Bibliographic header

- Title: "Probing PbTe-Pb nanowire devices with radio-frequency reflectometry"
- Authors as printed: Xin-Yi Tang, Lin Li, Zezhou Xia, Jierong Huo, Wenyu Song, Lining Yang, Zonglin Li, Jiaye Xu, Peilin Li, Runan Shang, Qi-Kun Xue, Ke He, Hao Zhang
- Venue: arXiv preprint, cond-mat.mes-hall (also quant-ph)
- Identifier: arXiv:2606.04544, version v3 (16 Nov 2026); v1 3 Jun 2026, v2 16 Jun 2026
- Publicly available: yes
- Notices (https://arxiv.org/abs/2606.04544v3, read in this run): no withdrawal, erratum or retraction notice; no journal reference; no comments field; no ancillary files.

## 2. Abstract (verbatim from the PDF)

"We report the implementation of radio-frequency (rf) reflectometry on selective-area-grown PbTe-Pb nanowire devices on a CdTe substrate. These nanowires are predicted to host Majorana zero modes. We demonstrate the compatibility of the rf technique, including both resistive and capacitive sensing, with these nanowires. The effect of dielectric loss from the CdTe substrate is quantitatively characterized. Furthermore, the feasibility of rf reflectometry is verified under finite magnetic fields where zero-energy modes can emerge. Our results establish the fast control of PbTe quantum devices, paving the way for their applications in topological quantum computation."

The listing abstract was compared in paraphrase only (fetch tool limit); no difference was seen.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): fridge wiring (total ≈54 dB, coupler 15 dB, 145 MHz HPF, 2 GHz LPF, HEMT ≈30 dB), PCB circuit: C_interdigitated 2.8 pF in series; L_biasT 30 nH and R_onPCB 5 kΩ to dc-in; L_spiral 605 nH; C_fixed 0.2 pF and C_parasitic 0.75 pF and R_dissipation and R_device to ground; C_toGND 330 pF.
- Eq. 1 (p. 2): Γ = (Z_l − Z0)/(Z_l + Z0), Z0 = 50 Ω. Eq. 2 (p. 3): Z_l ≈ iωL + (iωC + 1/R)^-1, bias tee neglected; ω0 = 1/√(LC).
- Fig. 2 (p. 3), NS device, B = 0, V = −2 mV, V_TG = −5 V: (a) |S21| vs f and V_SG; (b) line cuts G = 0, 0.3, 0.5, 1.0 (2e²/h); G = 0 minimum −24.6 ± 0.1 dB at 241.7 ± 0.3 MHz; G = 1 minimum −22.8 dB at ≈246 MHz (read from Fig. 2b); (c) G and V_rf vs V_SG at 241.1 MHz; (d) V_rf (334–449 µV) vs G (0–2.55) with 6th-order polynomial.
- Fig. 3 (p. 4): (a) dc G(V, V_SG), 201 × 151 points, ≈400 min; (b) rf map, 39 min, 241.1 MHz, 8.872 kHz, 1000 averages; (c) line cuts at V_SG = −3.22 V, dc and rf-converted, peak heights ≈0.18 and ≈0.16 (2e²/h) near −0.9 mV; (d) rf-converted map.
- Fig. 4 (p. 4), out-of-plane B_y: (a) resonance at V_SG = −4 V: ≈241.7 (0 T), 241.0 (0.2 T), 240.5 (0.3 T), 239.9 (0.4 T), 238.4 (0.5 T), 236 MHz (0.6 T), ±0.3 MHz; suppressed at 0.7 T; (b) gate maps; (c) V_rf vs G with vertical offsets aligning curves at G = 2.5; at G = 0 the plotted values are ≈333 µV (0 T), ≈344 µV (0.3 T), ≈350 µV (0.4 T), ≈372 µV (0.5 T), ±2 µV.
- Fig. 5 (p. 5): resistive device (a–d): measured dip deepens from −16 dB (G = 0) to −24.4 dB (G = 3.14) near 167 MHz; (d) simulation, −6.4 to −10.9 dB. Capacitive device (e–h): resonance 364.8 MHz at V_G = 0, 363.6 MHz at 2 V; (h) conductance zero below V_G ≈ 0.65 V.
- Fig. 6 (p. 8): PCB and sapphire chip images. Fig. 7 (p. 8): simulated NS-circuit |S21|, single dip −7.4 dB (G = 0), −5.7 dB (2e²/h), FWHM ≈ 35 MHz. Fig. 8 (p. 9): in-plane B_z (to 1.8 T) and B_x (to 2.5 T), analogous to Fig. 4, curves in (c), (f) offset.
- Eq. A1 (p. 6–7): ln G = Σ a_n V_rf^n, n ≤ 6, coefficients given.

## 4. Methods

- Samples: "Three PbTe nanowire devices were studied, including one PbTe-Pb NS device and two PbTe field-effect devices." (p. 6). Abstract names "PbTe-Pb nanowire devices" only; Sec. V and conclusion name PbTe and PbTe-Pb. Data shown for all three (NS: Figs. 2–4, 8; resistive: Fig. 5a–d; capacitive: Fig. 5e–h).
- Layer stacks, Nb inductor fabrication and three e-beam steps as in Appendix A (p. 6).
- NS parameters: L = 605 nH (design 389 nH, difference attributed to bond wire), C_parasitic 0.75 pF ("independent characterization", not shown), R_diss 4 kΩ (chosen from ADS simulation). Resistive device: C_parasitic 4.3 pF, L 520 nH, R_diss 2.5 kΩ, Z = 27.9 − 2.7i Ω at G = 3 × 2e²/h, f = 167 MHz. NS: Z = 125.2 − 5.9i Ω pinched off.
- Unstated: rf power at the device; temperature and field-sweep protocol; how C_parasitic, L_spiral and the resistive-device values were obtained; L for the capacitive device and how 590 fF was estimated; what the dielectric constant and d = 50 nm in the parallel-plate estimate refer to; lock-in settings of the rf V_rf measurement outside Fig. 3; bias offset applied to Fig. 3; any noise or SNR figure; uncertainties on any quantity.

## 5. Supplementary material

No supplementary file; Appendices A–D are in the PDF. Nothing referred to is missing.

## 6. Data and code availability

"The data that support the findings of this article can be found at [34]." Zenodo 10.5281/zenodo.20592971 (CC-BY-4.0) was opened in this run: one zip with raw .dat files, processed .csv files and notebooks for Figs. 2–5, 7, 8. The review read these as data and ran none of the deposited code.

## 7. Headline claims

1. rf reflectometry implemented on SAG PbTe-Pb nanowire devices on CdTe (abstract). Tier 2.
2. Resistive sensing is compatible with these nanowires (abstract, Sec. III, V). Tier 2.
3. Capacitive sensing is compatible with these nanowires (abstract, Sec. V). Tier 2.
4. CdTe substrate dielectric loss is quantitatively characterized (abstract, conclusion). Tier 2.
5. rf reflectometry is feasible at fields where zero modes can emerge (abstract, Sec. IV). Tier 2.
6. rf shortens acquisition time by an order of magnitude (Sec. III, conclusion). Tier 1.
7. Results establish fast control of PbTe quantum devices (abstract). Tier 2.

## 8. Open questions

- Q-1 (p. 3): Does Eq. 2, with the series 2.8 pF neglected, give the observed 241 MHz?
- Q-2 (p. 3, 8): Does the simulated response (Fig. 7) reproduce the measured line width, not only the depth change?
- Q-3 (p. 3): Can a bond wire add 216 nH?
- Q-4 (p. 3): How was C_parasitic = 0.75 pF obtained?
- Q-5 (p. 5): Are the quoted simulated impedances obtained with the same circuit for both devices?
- Q-6 (p. 5, 6): In resistive sensing, does the resonance frequency stay fixed for the NS device?
- Q-7 (p. 6): Which dielectric constant gives C = 4.8 fF, and is it the gate dielectric's?
- Q-8 (p. 5, 6): Does the capacitive shift change at the nanowire's turn-on voltage?
- Q-9 (p. 4): Is the dc/rf time comparison made at equal noise?
- Q-10 (p. 4, 5): Without the added offsets, does the V_rf–G mapping stay unchanged up to 0.4 T?
- Q-11 (p. 7): In-plane, is the mapping unchanged up to 1 T?
- Q-12 (p. 6): Is a 0.3 eV PbTe/CdTe conduction-band offset what the literature reports?
- Q-13 (p. 1): Do refs. 19–21 show transport "superior" to InAs and InSb?
- Q-14 (p. 8): Ref. 18 has no volume or article number.
