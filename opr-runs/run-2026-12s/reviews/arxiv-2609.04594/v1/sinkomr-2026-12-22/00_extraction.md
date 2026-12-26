# Phase 0: Extraction

## 1. Bibliographic header

- Title: Initialization-free ultralow-power programmable spin-orbit torque logic devices enabled by chirally asymmetric switching
- Authors as printed: Qianbiao Liu, Lijun Zhu
- Server: arXiv (cond-mat.mtrl-sci); arXiv:2609.04594v1, submitted 4 September 2026; publicly available
- Notices on the arXiv landing page (https://arxiv.org/abs/2609.04594): none found. No ancillary files.
- 8 pages, 5 figures, no tables apart from those inside Figs. 2-5, no numbered equations, 36 references.

## 2. Abstract (verbatim; the listing's abstract is the same)

"Spin logic is of great interest for the development of high-performance, non-Von Neumann artificial intelligence chips. Of particular advantage is the programmable spin-orbit torque logic that can achieve the complete set of the 16 Boolean logic operations within a single device in an initialization-free, low-power, and scalable manner, which is, however, a challenge despite remarkable efforts over more than two decades. Here, utilizing chirally asymmetric switching, we demonstrate an initialization-free, low-power, programmable spin-orbit torque logic device that is capable of the complete set of 16 Boolean logic operations within a single device with only three inputs and ultralow power of < 1 fJ/bit. We also propose the first initialization-free, all-electrical spin-based cascading computing devices, including a half adder, a three-level full adder, a two-level full adder, and a Transfer/NOT selector. These compact and scalable computing devices are enabled by the chirally asymmetric spin-orbit torque switching of a Ta/FeCoB bilayer with a significant perpendicular Dzyaloshinskii-Moriya interaction field. These results pave an intriguing way for the development of next-generation high-performance large-scale in-memory computing chips based on chirally asymmetric spin-orbit torque switching."

## 3. Figures

- Fig. 1 (p. 2). (a) schematic of von Neumann architecture and the two-input device; (b) mechanism cartoon; (c) R_H vs current at H_x = +600 and -600 Oe; (d) I_c vs pulse width with log fits; (e) R_H vs H_z at ±600 Oe; (f) H_c and H_DMI^z vs H_x. The caption's letters are offset from the panel letters.
  - (c): +600 Oe switches up near +3.1 mA and down near -1.2 mA; -600 Oe switches down near +3.1 mA and up near -1.2 mA. At -600 Oe the up transition has partial states from about -1.25 to -1.75 mA and is complete near -2.0 mA (±0.1).
  - (d), read from a 600 dpi crop: upward fit line about 3.27 mA at 1e-5 s and 2.98 mA near 2e-2 s; downward about -1.87 and -1.18 mA (±0.05 mA). Labels I_c0 = 3.7 and -2.4 mA. Text: Δ = 20 (13).
  - (e): +600 Oe switching fields about +180 and -172 Oe (±3); -600 Oe about +168 and -185 Oe. Purple line at the loop centre is labelled -H_DMI^z.
  - (f): H_c about 180 Oe at H_x = 0 and ±600 Oe, maximum about 240 Oe at ±300 Oe. H_DMI^z about -5 Oe at +300 and +600 Oe, -11 at +900, -20 at +1200; about +9 to +12 at -300 to -900 Oe; error bars about ±3 Oe.
- Fig. 2 (p. 3). Encoding A, B: -4 mA "0", 2 mA "1"; H_x 600 Oe "0", -600 Oe "1". Panels: XOR (of A and H_x, B = 1), AND, NAND, Transfer A/B, NOT A/B, Null, Identity. Current traces take only +4, -2, -8 mA.
- Fig. 3 (p. 3). A, B: 2 mA "0", -4 mA "1". XNOR (of A and H_x, B = 0), OR, NOR.
- Fig. 4 (p. 4). (a) A: -4/2 mA, B: 2/-4 mA: NIMP, IMP. (b) A: 2/-4, B: -4/2: RNIMP, RIMP. The IMP trace is 0 only in the column labelled A=0, B=1, while its current there is -8 mA at H_x = -600 Oe (see Q-4).
- Fig. 5 (p. 5). (a) half adder; (b) three-level full adder (gate schematic); (c) two-level full adder; (d) Transfer/NOT selector; (e) comparison table of nine devices. (c) input table: A, B: I0 "1", -(1+η)I0 "0"; C: (1+η)I0 "1", -I0 "0". (d) input table: A, B, C: (1+η)I0 "1", -I0 "0".

## 4. Methods

- Ta(5 nm)/Fe60Co20B20(1.3 nm)/MgO(1.6 nm)/TaOx(3 nm), sputtered on oxidized Si; 5 µm Hall crosses; "two current inputs (A and B)" (pp. 1-2).
- Sample list: one stack; "device" singular in abstract, results and conclusion. Figures show data for one Ta/FeCoB device.
- Readout: anomalous Hall resistance; 0.1 mA for field loops (p. 2).
- Pulse-width fit: I_c = I_c0[1 - Δ^-1 ln(τ/τ0)], τ0 ≈ 1 ns [32] (p. 2).
- Unstated: pulse width of Fig. 1c and of the logic operations; sense current after write pulses; whether one or two current sources; number of devices; cycle and error statistics; device and channel resistance or resistivity; magnetometry; field alignment; fit uncertainties.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

"All data are present in the paper." No code statement.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Chirally asymmetric switching from a significant perpendicular DMI field | abstract, p. 1, conclusion | 2 |
| All 16 Boolean operations in one device | p. 2-4 | 2 |
| Only three inputs | abstract, p. 4 | 2 |
| Initialization-free | abstract, p. 4 | 2 |
| Ultralow power < 1 fJ/bit | abstract, conclusion | 3 |
| Computing devices enabled by the asymmetric switching | abstract | 2 |
| Compact, scalable cascading devices proposed | abstract, p. 4, conclusion | 2 |
| First initialization-free all-electrical spin-based cascading devices | abstract, p. 5 | 3 |
| First initialization-free programmable SOT logic device with 16 operations | p. 1, conclusion | 3 |

## 8. Open questions

- Q-1 (p. 2): Do Δ = 20 (13) and I_c0 = 3.7 (-2.4) mA follow from the data of Fig. 1d?
- Q-2 (p. 2): On what resistance and scaling is 0.85 (0.36) fJ/bit computed?
- Q-3 (pp. 3-4): Were A and B applied from two sources, or was their sum applied from one?
- Q-4 (p. 4): Do the IMP and RIMP traces of Fig. 4 and the text definitions agree with the switching polarity of Fig. 1c and of the other -600 Oe panels?
- Q-5 (pp. 2-4): What pulse width was used for the logic operations?
- Q-6 (p. 5): Can the same A and B lines carry the two encodings of Figs. 5c and 5d?
- Q-7 (p. 5): How does the output of one device become the input current of the next?
- Q-8 (p. 2): Is the sign of H_DMI^z = (H↑+H↓)/2 consistent with Fig. 1e and 1f?
- Q-9 (p. 4): Is "Sum and Carry" assigned to the correct gates in the half adder?
- Q-10: No text addressed to a reviewer or an AI system was found.
