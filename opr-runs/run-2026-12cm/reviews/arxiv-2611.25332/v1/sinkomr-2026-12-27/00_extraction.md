# Phase 0: Extraction

## 1. Bibliographic header

- Title: Circuit model for gate-induced excitation of quantum Hall edges tuned by DC gate bias
- Authors as printed: Kodai Sugizaki, Takaaki Mano, Go Yusa
- Venue: arXiv preprint (cond-mat.mes-hall), arXiv:2611.25332v1, submitted 19 Nov 2026 (manuscript dated 20 November 2026). Publicly available.
- Notices: the arXiv abstract page, opened in this run, shows one version (v1) and no withdrawal, correction or ancillary files.

## 2. Abstract (verbatim)

"Edge excitations, which propagate along the edge of a quantum Hall system, are of great interest in the study of low-dimensional electron systems and mesoscopic transport phenomena. In this study, we investigate the relationship between the input voltage and the excitation waveform for gate-induced excitations. By varying the offset voltage applied to the gate, we observe that the excitation waveform changes from a first-derivative-like response to a response proportional to the input waveform in the time domain. In the frequency domain, we observe that the frequency dependence of the gate excitation changes significantly as the offset voltage crosses the pinch-off voltage. We show that these changes can be described by a single equivalent circuit model with different effective gate-2DEG capacitances on either side of the pinch-off voltage. In addition, we confirm that the effective capacitance obtained from the fitting of the model with the experimental data is consistent with the capacitance calculated from the device structure."

The arXiv listing shows the same abstract.

## 3. Figures, tables, equations

- Fig. 1 (p. 1): device schematic. Excitation gate 20 µm along the edge, 50 µm toward the bulk; ohmic-to-gate 70 µm; gate-to-detector 750 µm; bias tee on the gate; center gate to block the edge.
- Fig. 2(a) (p. 2): ohmic-excitation transmission vs f, 0–50 MHz, V_off = 0.4, 0.2, 0.0, −0.1, −0.2, −0.4 V, B = 2 T. At 20 MHz: about 0.27 % (0.4 V), 0.39 % (−0.4 V); at 47 MHz: 0.14 %, 0.24 % (±0.005 %).
- Fig. 2(b) (p. 2): gate-excitation transmission, same settings. 0.4 V: maximum about 0.22 % near 15–20 MHz; −0.1 V: 0.29 % near 22 MHz; −0.4 V rises to 0.06 % at 50 MHz.
- Fig. 2(c) (p. 2): colour map, 11 offset values from −0.5 to 0.5 V in 0.1 V rows (Fig. 2(b) shows 6).
- Fig. 2(d) (p. 2): time traces. V_off = −0.4 V: negative lobe about −0.13 mV at 16–20 ns, positive peak +0.27 mV at 21.7 ns. V_off = +0.4 V: single negative pulse about −0.25 mV, 16–23 ns, then a weak positive baseline, about +0.05 ± 0.03 mV, at 28–45 ns. No input waveform is drawn.
- Eq. (1) (p. 3): T_gate,prop/T_ohmic,prop = [T_ohmic,prop(f0)/T_ohmic,prop(0)]^((x_gate − x_ohmic)/x_ohmic); x_gate = 750 µm, x_ohmic = 840 µm. Stated maximum deviation from unity about 31.2 % at 50 MHz, V_off = −0.1 V, B = 5 T.
- Eq. (2) (p. 3): T_r = T_gate/T_ohmic ≈ T_ex,gate/T_ex,ohmic.
- Eq. (3) (p. 3): T_ex,gate = iωC_gZ0/(1 + iωC_gZ0).
- Eq. (4) (p. 3): T_r = A |iωC_gZ0/(1 + iωC_gZ0)|.
- Fig. 3(a) (p. 4): T_r vs f at B = 2 T. At 50 MHz: about 105 % (0.4 and 0.0 V), 82 % (0.2 V), 42 % (−0.2 V), 28 % (−0.4 V); −0.1 V passes 160 % near 40 MHz.
- Fig. 3(b) (p. 4): T_r and fits at V_off = +0.4 V, B = 1–5 T; data to 47.5 MHz. The 5 T fit departs from the data (data about 10 points below the curve near 20–25 MHz and above it near 45 MHz).
- Fig. 3(c) (p. 4): C_g and A at +0.4 V, B = 0.5–5 T. C_g read as 652, 714, 630, 672, 870, 575, 686, 705, 667, 418 fF; A as 1.13, 1.02, 1.00, 1.13, 0.82, 1.16, 0.97, 0.94, 0.68, 0.79 (±5 fF, ±0.01).
- Fig. 3(d) (p. 4): T_r and linear fits at −0.4 V, B = 1–5 T.
- Fig. 3(e) (p. 4): AC_g (45–65 fF), AC_gR_xy (to 1.56 ns) and R_xy (to 25.8 kΩ) vs B.
- Values in the text (pp. 3–4): A = 0.96 ± 0.15, C_g = 658 ± 108 fF at +0.4 V ("standard deviations"); parallel plate ε_r ε0 S/d ≈ 732 fF with ε_r = 12.4, S = 20 × 50 µm², d = 150 nm; AC_g = 55.8 ± 5.9 fF at −0.4 V; C_g ≈ 58.1 fF "assuming that A is the same".

The PDF figures are vector graphics. The reviewer extracted curve and marker coordinates from them; the extraction reproduces the Fig. 3(c) parameters on refitting. Several curves in the file continue beyond the plotted 50 MHz (clipped from view); no verdict rests on those hidden points.

## 4. Methods

Samples: "GaAs/AlGaAs single heterostructures" (p. 1); "electron density n was 1.057 × 10^11 cm^-2"; Ni/AuGe/Ni ohmic contacts, Al gates (p. 1). One device is shown; the number of devices and cooldowns is not given. Abstract and conclusions name no sample. All figures appear to come from the one device of Fig. 1.

Settings (p. 2): VNA power −24 dBm (20 mV amplitude into 50 Ω, 40 mV open circuit); frequency domain at 20–40 mK; time domain with 90 ps rise, 100 mV, 50 ns period, 5 ns pulse, room-temperature amplifier 18.8 dB, 20 MHz–3 GHz, at 1.5 K. Figs. 2 and 3(a) at B = 2 T. Pinch-off about −0.15 V.

Processing: crosstalk subtracted using negative-B data (frequency domain) or the center gate closed (time domain); T_r as the ratio of gate and ohmic transmissions at the same V_off; fits of Eq. (4) with Z0 = measured R_xy.

Not stated: heterostructure layer structure and mobility; how d = 150 nm is known; the frequency range used in the fits; number of averages; fit weighting; the reference impedances and calibration plane of the VNA; pulse polarity; how the time-domain input waveform looks at the detector.

## 5. Supplementary material

None supplied; none referred to.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code mentioned.

## 7. Headline claims

| Claim (location) | Tier |
|---|---|
| Frequency dependence of gate excitation changes as V_off crosses pinch-off (abstract; Fig. 2(b)) | 2 |
| Waveform is derivative-like at −0.4 V (abstract; Fig. 2(d)) | 1 |
| Waveform is proportional to the input at +0.4 V (abstract; Fig. 2(d)) | 2 |
| One equivalent circuit with different capacitances describes both regimes (abstract; p. 5 conclusion) | 2 |
| Fitted capacitance agrees with the device-structure value (abstract; p. 4) | 2 |

## 8. Open questions

- Q-1 (p. 3): If the gate capacitance loads the edge in the lumped model, what does it do to the ohmic signal passing under the gate, and does it cancel in T_r?
- Q-2 (p. 3): Is a lumped capacitor valid for a 20 µm gate when ωC_gZ0 exceeds 1?
- Q-3 (p. 4): Why should the capacitance to the edge include the whole 20 × 50 µm² area in a quantum Hall state?
- Q-4 (p. 4): Why is C_g independent of B across plateaus and transitions?
- Q-5 (p. 4): T_r exceeds 100 % and at −0.1 V exceeds 160 %; what does A then mean?
- Q-6 (p. 4): What fit range was used, and how sensitive are A and C_g to it, especially at 5 T?
- Q-7 (p. 4): Does a 20–40 mV drive reach pinch-off from −0.1 V?
- Q-8 (p. 2): Is the +0.4 V time trace proportional to the input, given the positive baseline afterwards and no input trace?
- Q-9 (p. 2, p. 4): Frequency data are at 20–40 mK and time data at 1.5 K with 100 mV drive; do the circuit parameters carry over?
- Q-10 (p. 2): Fig. 2(c) has 11 offsets, Fig. 2(b) 6, though the caption calls (c) the data in (b).
- No text addressed to a reviewer or an AI system was found.
