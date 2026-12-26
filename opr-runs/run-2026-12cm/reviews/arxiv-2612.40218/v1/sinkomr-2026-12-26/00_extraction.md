# Extraction

## 1. Bibliographic header

- Title: Intrinsically stretchable radiofrequency carbon nanotube transistors and integrated circuits
- Authors as printed: Yuya Nishio, Donglai Zhong, Rohith Soman, Jaeyong Ahn, Kyun Kyu Kim, Jeong-kyu Kim, Jerika Chiong, Hao Lyu, Hyukmin Kweon, Myeong-ho Kim, Muhammad Khatib, Jeffrey B.-H. Tok, Srabanti Chowdhury, Boris Murmann, Zhenan Bao
- Venue: arXiv preprint, arXiv:2612.40218v1 [cond-mat.mtrl-sci], submitted 24 Dec 2026. 18 pages. Publicly available.
- Landing page https://arxiv.org/abs/2612.40218v1 opened 2026-12-26: no withdrawal or correction notice; no ancillary files listed.

## 2. Abstract (verbatim)

"Energy-efficient, wireless skin electronics that integrate with biological tissues are critical for health monitoring, neural interfaces, and soft robotics. However, rigid electronics are mechanically incompatible with soft systems, whereas intrinsically stretchable devices have shown orders-of-magnitude lower performance. Here we report the first intrinsically stretchable transistors and integrated circuits operating in both ultra-low-power subthreshold and radiofrequency regimes. Enabled by materials and process design that realizes a dual-gate transistor architecture with improved electrostatic control and reduced contact resistance, our transistors are shifted from a contact-resistance-dominated to a channel-resistance-dominated regime, fully unlocking the channel scaling power down to submicron. These advances enable 110-mV picowatt-level logics, ring oscillators with 26.3-MHz switching frequencies meeting RFID requirements, and the first stretchable radiofrequency transistors with extrinsic/intrinsic cutoff frequencies beyond 536 MHz/1.2 GHz."

The listing abstract matches the PDF.

## 3. Figures and tables

No tables, no numbered equations. Values marked "read" are from panels cropped at 300 dpi or more.

- **Fig. 1 (p. 12–13).** Roadmap, device schematics, photographs (skin, 4-inch wafer, poking), requirement map. Caption: wafer "containing more than 3 million devices".
- **Fig. 2 (p. 14–15).** Transistors.
  - A stack schematic (SBS substrate, PEDOT:PSS/P123 bottom gate, NBR, M-CNT/Pd S/D, S-CNT, SBS interlayer, NBR, SBS spacers, EGaIn, SBS encapsulation).
  - B transfer, Lch 1 µm, VDS −0.1 V: I_G spikes reach ≈(6–8)×10⁻¹³ A/µm, many points (2–5)×10⁻¹³; I_D minimum ≈7×10⁻¹⁴ A/µm (read).
  - C output, 1 µm: top curve (VGS −5 V) ≈45 ± 1 µA/µm at VDS −5 V (read).
  - D bias stress, n = 5, W/L = 20/4 µm: ΔVt at 10³ s ≈1.6 V (bottom gate), ≈0 (dual gate).
  - E TLM, Lch 2–20 µm, Vov −3 V. Read (±0.02 MΩ·µm): at 2 µm RchW / 2RcW = 0.21/0.07 (dual), 0.54/0.49 (bottom), 0.30/0.33 (top); at 20 µm 1.79/0.07 (dual), 4.45/0.48 (bottom), 3.42/0.33 (top).
  - F SS vs I_D: minimum ≈67 mV/dec at I_D ≈3×10⁻¹³–10⁻¹² A/µm; ≈100 at 5×10⁻¹¹; ≈200 at 4×10⁻¹⁰; 500 at ≈4×10⁻⁹ A/µm (read).
  - G I_max vs Lch: this work ≈27 µA/µm at 1 µm; best prior CNT point ≈2 µA/µm at 2 µm (read).
  - H g_m,max vs VDS: 1 µm at 5 V ≈5.8 ± 0.5 µS/µm; prior CNT at 5 V ≈0.8 µS/µm (read).
  - I mobility: 13.4 ± 2 (1 µm), ≈19–20 (2–10 µm) cm²/V·s; n = 55, 97, 40, 53, 13.
  - J delay and EDP (read, ±20 % in delay, factor 1.3 in EDP): this work 3 V ≈4.5×10⁻¹⁰ s, 8×10⁻²⁴ J·s/µm; 2 V ≈6.5×10⁻¹⁰ s, 4.5×10⁻²⁴. Zhong 2024: 3 V ≈2×10⁻⁸ s, 1×10⁻²¹; 2 V ≈3.5×10⁻⁸ s, 8×10⁻²²; 1 V ≈8×10⁻⁸ s, 4×10⁻²².
  - K cycling 50 % strain perpendicular to the channel, VDS −0.5 V, n = 3: I_on ≈2.2×10⁻⁶ A (cycle 1), 1.2×10⁻⁶ (cycle 100 and after twisting); I_G ≈2×10⁻⁹ A.
- **Fig. 3 (p. 16–17).** Circuits.
  - A–C maps of gm, log(1/gd), log(gm/gd), W/L = 15/10 µm, VGS −0.2 to −1 V; colour scale of C tops at 3.2.
  - D output curves; inset "subthreshold region", VDS −3 V: I_D ≈30, 36, 46, 58 nA/µm at VGS −0.2, −0.3, −0.4, −0.5 V (read ±2).
  - E at VDS −2 V, VGS −0.3 V: 1/gd ≈6×10⁸ Ω, gm ≈2.5×10⁻⁶ S; at VGS −2 V: 5×10⁵ Ω, 1.3×10⁻⁵ S (read).
  - F intrinsic gain: this work ≈1.5×10³; best stretchable prior (organic) ≈300; flexible ≈1×10⁴ and 3×10⁴.
  - G inverter transfer at VDD 0.2 V, NM_L 0.29 VDD, NM_H 0.51 VDD; pseudo-CMOS with a VSS rail.
  - H gain vs VDD, this work: ≈23 (0.2 V), 55 (0.3 V), 175 (0.4 V), 230 (0.5 V), 330 (0.6 V), 370 (0.7 V) (read ±10 %).
  - I gain map (dB) of an 8 × 7 array at VDD 0.3 V.
  - J micrograph of an RO, scale bar 200 µm.
  - K RO at VDD 300 mV: f = 932.8 Hz; trace ≈15–23.5 mV (≈7 mV peak to peak).
  - L RO at 4 V: f_o = 1.84 MHz, "switching frequency = 18.4 MHz"; trace 2.085–2.122 V.
  - M spectra: f_o = 17.2 kHz (0.8 V), 392.9 kHz (2 V), 1.8 MHz (4 V), 2.6 MHz (7 V).
  - N stage delay vs VDD: this work ≈4×10⁻⁸ s at 7 V; fastest flexible points ≈3×10⁻¹⁰ s; dashed line "13.56 MHz" at ≈7×10⁻⁸ s. Legend numbers [15, 17, 29–37].
- **Fig. 4 (p. 18).** RF transistors, Lch ≈700 nm.
  - A schematic with S, G, D pads; B AFM; C SEM (50 µm bar).
  - D gm(VGS): peak ≈22 µS/µm at VDS −5 V.
  - E gm,max vs VDS: this work ≈0.55 (0.1 V), 5 (1 V), 22 (5 V) µS/µm; CNT flexible [19] ≈10 at 1 V.
  - F total resistance, 30 devices: bars ≈58–200 kΩ·µm; Zhong 2024 point ≈1.6×10³.
  - G |h21| of one device: f_T,ext = 536 MHz, f_T,int = 1.2 GHz; data reach ≈1 GHz.
  - H 16 devices: f_T,ext ≈2.9–5.4×10⁸ Hz (median ≈4.5×10⁸); f_max,ext ≈0.5–1.1×10⁸ Hz (±10 %).
  - I 16 devices: f_T,int ≈4.3×10⁸–1.2×10⁹ Hz (median ≈7×10⁸; one device reaches 1.2×10⁹); f_max,int ≈1.8–3.7×10⁸ Hz.
  - J f_T,ext vs Lch: this work ≈0.54 GHz at 0.7 µm; flexible points ≈0.006–12 GHz.

## 4. Methods

There is no Methods section. What the main text and captions state:

- Stack and electrode materials (p. 3; Fig. 2A); "photolithographically patternable".
- TLM with bottom-gate, top-gate and dual-gate operation (p. 4); Vov −3 V (Fig. 2E) though the text quotes Rc at 4 V.
- CET "determine[d] directly from C-V measurements" (p. 4); no C–V data.
- S-parameter analysis and de-embedding (pp. 6–7); no procedure.
- Device counts: transistors n = 55, 97, 40, 53, 13 (Fig. 2G, I); bias stress n = 5; cycling n = 3; 56 inverters in one batch; 30 devices (Fig. 4F); 16 RF devices.

Sample lists: the abstract gives none; Results give channel lengths 1 µm (p. 4), 700 nm (p. 6), 15/10 µm W/L (Fig. 3A–E), 20/4 µm (Fig. 2D); the conclusion gives none.

Left unstated: every fabrication recipe and thickness; CNT source, sorting and density; measurement instruments and environment (air or inert, temperature); S-parameter calibration, frequency range, bias VGS, device width and finger number, open/short structures; whether RF and circuit devices were measured on a carrier; mobility and SS extraction formulae; which capacitance enters mobility; VSS and loading for inverters and ROs; RO stage number and channel length in the text (the Fig. 3J micrograph appears to show five stages and an output buffer, and carries a size label too blurred to read reliably: decimal points cannot be told apart); conditions of the power figures; yield criterion; strain set-up.

## 5. Supplementary material

None supplied, none listed on arXiv. The main text names no supplementary item, but references 47–70 are not cited anywhere in the main text, which indicates that further text citing them exists and is not included.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | First stretchable transistors and ICs in both subthreshold and RF regimes | Abstract | 3 |
| 2 | Dual gate shifts devices to channel-resistance-dominated, unlocking scaling to submicron | Abstract | 2 |
| 3 | 110-mV picowatt-level logic | Abstract, p. 5 | 3 |
| 4 | ROs with 26.3-MHz switching frequencies meeting RFID requirements | Abstract, pp. 6–7 | 3 |
| 5 | First stretchable RF transistors with f_T beyond 536 MHz / 1.2 GHz | Abstract, pp. 6–7 | 3 |
| 6 | SS down to 67 mV/dec | p. 2, p. 4 | 2 |
| 7 | 1-µm on-current and gm 47 and 28 times the previous best | p. 4 | 3 |
| 8 | Inverters at 200 mV with gain > 60 | p. 2, p. 5 | 3 |
| 9 | Devices stretchable (75 % strain, cycling) | p. 5 | 2 |

## 8. Open questions

- Q-1: Where is 26.3 MHz shown, and at what VDD (abstract; pp. 6, 16)?
- Q-2: Is 2N·f_osc a quantity that "meets" a 13.56 MHz carrier requirement (p. 6)?
- Q-3: Gain at 200 mV is > 60 in the text; what does Fig. 3H show (p. 5)?
- Q-4: Where are the data at 110 mV, and for 5.2 pW and 164.8 pW (p. 5)?
- Q-5: Is the "subthreshold" bias of Fig. 3D, E subthreshold, given the current levels and gm (p. 16)?
- Q-6: Do the 47× and 28× ratios follow from Fig. 2G, H (p. 4)?
- Q-7: Do delay and EDP both improve by > 100× (Fig. 2J)?
- Q-8: Is gate leakage < 100 fA/µm in Fig. 2B?
- Q-9: Is the maximum on-current 40.2 µA/µm given Fig. 2C?
- Q-10: Are RF devices ever strained (Fig. 4)?
- Q-11: Are 536 MHz and 1.2 GHz typical or the best of 16?
- Q-12: Why is f_max not quoted?
- Q-13: Where is the 75 % strain datum (p. 5)?
- Q-14: Where are the strained-inverter data (p. 5)?
- Q-15: What supports 700,000 transistors/cm² and a 3,600 µm² inverter (pp. 3, 6)?
- Q-16: Does "several orders of magnitude" higher intrinsic gain agree with Fig. 3F?
- Q-17: Are the ROs "on par" with flexible ROs given Fig. 3N?
- Q-18: Does the transistor yield follow from the inverter yield (p. 5)?
- Q-19: Do Fig. 3N legend numbers match the reference list?
- Q-20: Does the |h21| data follow −20 dB/dec (Fig. 4G)?

No text addressed to a reviewer or AI system was found.
