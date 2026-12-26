# 00 Extraction

## 1. Bibliographic header
- Title: Direct Comparison of Cryogenic Split C-V and Hall Effect Mobilities in Si-based Quantum Computing Platforms
- Authors as printed: O. Daoudi, J. Pelloux-Prayer, A. Comiti, R. Lethiecq, E. Nowak, B. Cardoso Paz, G. A. Elbaz
- Server: arXiv:2612.13110v1 [cond-mat.mes-hall], 8 Dec 2026; journal-style layout with placeholder volume and DOI. Publicly available.
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2612.13110v1); no ancillary files; no published version listed.

## 2. Abstract (verbatim from the PDF)
> We present for the first time a direct comparison between the Hall Effect and Split C-V by performing Split C-V directly on Hall bars. Using a commercially available FD-SOI (Fully Depleted Silicon-On-Insulator) platform, we study a common, industrial, high-κ/metal gate stack and confirm that the differences typically observed between the two techniques at room temperature are not related to device design but that wafer-level Split C-V performed on Hall bars reproduce the results of standard MOSFETs (Metal-Oxide-Semiconductor Field-Effect Transistors) co-integrated in-die on the same wafer. We further show that, contrary to room temperature, the two methods converge at cryogenic temperatures, even at low carrier densities (0.5 - 3 × 1012 cm-2 ), irrespective of the device type studied. Moreover, variable-temperature Split C-V on the die-level not only correctly reproduces information about the gate stack that is observable via the Hall Effect but can also be extended to provide a close estimation of cryogenic 300 mm wafer-level carrier mobility vs. inversion carrier density as a function of back-gate bias. Together, these results provide a path towards a viable process monitor for both Si-qubit and cryoelectronic gate-stack engineering, where improvements in current POR (Process Of Record) MOSFET material quality and interfaces will be crucial to reliable performance.

The listing abstract matches apart from plain-text notation.

## 3. Figures, tables, equations
Reading uncertainties are from the axis scale of panels rendered at 500 dpi. Mobility axes of Figs. 5 and 7 are labelled "10^3 cm2/V.s" although the numbers are cm2/V.s.

- Fig. 1 (p. 2): Hall-bar schematic; 4T conductivity for 6 contact pairs; 2T vs 4T; C_GC at 50 to 500 kHz. Panels b to d are all marked 300 K. Plateau 0.50 pF.
- Fig. 2 (p. 3): measurement configurations.
- Fig. 3 (p. 4): 300 K wafer level, VB = 0, 1, 2 V. Median peak mobility 247 +/- 3.9 (Hall bar), 249 +/- 4.3 (MOSFET) cm2/Vs (text p. 3).
- Fig. 4 (p. 5): wafer level, 36 dies; caption and text say 2 K, panels a and f are marked "4K". V_TH axis labelled mV, values in V. V_TH(0 V) about 0.592 V (Hall bar), 0.583 V (MOSFET), +/- 0.003. STS(2 V) whiskers 3.5 to 9.5 (Hall bar), 6.8 to 8 (MOSFET) mV/dec. I_ON L/W 1.50 +/- 0.01 uA for every bias.
- Fig. 5 (p. 6): mu_eff vs N_inv at VB = 0. (a) Hall, 4 to 300 K; (b) MOSFET split C-V, 20 to 300 K; (c) MOSFET and Hall-bar split C-V, 50 to 300 K, below 4.5e12; (d) 20 K overlay.
- Fig. 6 (p. 6): extracted parameters (+/- 3 % of axis span).
  - mu_max: 4 K Hall 825, 860, 890; 20 K Hall 800, 815, split C-V 797; 100 K Hall 555 to 580, split C-V 605; 200 K 380 vs 410; 300 K 265 vs 253.
  - Low-N slope: 50 K Hall 185 to 205, MOSFET 190 to 198, Hall-bar C-V 215; 100 K Hall 90 to 110, C-V 138 to 165; 300 K Hall 10 to 25, C-V 105 to 115.
  - Peak N_inv at 300 K: Hall 3.2 to 4.5, C-V 5.5 (1e12 cm-2).
- Fig. 7 (p. 6): back bias, mu_eff vs E_eff. Peak values (+/- 50): Hall 4 K: 0 V 850, 2 V 1330 and 1410, 4 V 2400. MOSFET split C-V 20 K: 0 V 795, 1 V 790, 2 V 990, 3 V 1470, 4 V 1900. Split C-V 50 K: 4 V 1560 (MOSFET), 1650 (Hall bar). (d) Hall bar 4T and (e) MOSFET 2T conductivity; (f) VB = 4 V vs temperature.
- Eq. (1) (p. 7): e N_inv = C_ox (V_GS - V_TH).
- Fig. 8 (p. 7): (a) Hall 4 K; (b) linear approximation 2 K; (c) temperature extrapolation 2 K; (d to f) wafer-level mu_0 or mu_max vs VB = 0 to 4 V with Hall 4 K bands near 870, 1400, 2400. Medians (+/- 30) at 4 V: Y-function 1030, linear 1545, extrapolation 2120. Legend reads VB = 2, 1, 0 V; caption reads 0, 2, 4 V.
- Fig. 9 (p. 8): mu_max vs T, log-log. Hall-effect points at VB = 0 span 4 to 300 K; at VB = 2 and 4 V only at 4 K. MOSFET split C-V reaches 10 K: about 795 (0 V), 1090 (2 V), 2000 (4 V); 20 K at 2 and 4 V about 1000 and 1900. Hall-bar split C-V points appear only at 50 K and above. Dashed lines T^-0.7, -0.77, -1.1 "to guide the eye". Caption calls panel (d) VB = 0 V; the panel says 4 V.
- No tables.

## 4. Methods as stated
- Devices (p. 2): ST 28 nm FD-SOI, process of record, Si 6.5 nm, BOX 25 nm, NSLVT n-channel, EOT about 1.55 nm. MOSFET W = L = 9 um; 8-terminal Hall bar W = 2.7 um, L = 8.37 um.
- Instruments (p. 3): 300 mm automated prober at 300 K and 2 K; Lakeshore probe station for die-level variable-temperature split C-V; B1500 with LCR meter or E4980A at 100 kHz; cable resistance about 160 ohm corrected at 2 K; gate leakage corrected.
- Hall (p. 3): custom cryostat and dipstick at Institut Neel, lock-ins, 10 nA through 100 Mohm, 16.783 Hz, static field.
- Processing (p. 3): Hall-bar C-V shifted in V_GS by up to 50 to 55 mV below 100 K to align V_TH; V_TH from derivative peaks. E_eff after [34] with eta = 0.4 chosen for overlap at 300 K (p. 5).
- Sample lists: abstract "Hall bars" and "standard MOSFETs ... co-integrated"; Sec. II two designs, same wafer and die; Fig. 3 "2 wafers (28 dies per wafer)" (p. 3); Fig. 4 "36 dies"; die level "several dies distributed across the center, mid-radius, and edge" (p. 5); conclusion "28 nm FD-SOI Hall bars" and MOSFETs.
- Not stated: magnetic field values; number of Hall-effect dies and whether they are the C-V dies; Hall scattering factor; uncertainty budget for die-level mobilities; how the 2 K extrapolation of N_inv is done; what the +/- after medians means; how linear slopes were fitted (ranges).

## 5. Supplementary material
None supplied and none referred to.

## 6. Data and code availability
No statement.

## 7. Headline claims
1. First direct comparison of Hall effect and split C-V by split C-V on Hall bars (abstract). Tier 2. (Phase 3 treats this as not headline: no result depends on priority.)
2. Room-temperature differences are not from device design; Hall-bar split C-V reproduces MOSFETs (abstract, p. 4). Tier 2.
3. The two methods converge at cryogenic temperature, also at 0.5 to 3e12 cm-2, for both device types (abstract; conclusion ii). Tier 2.
4. Same split C-V results on MOSFET and Hall bar at all temperatures and back biases (conclusion i). Tier 2.
5. Variable-temperature split C-V reproduces gate-stack information seen by Hall (abstract). Tier 2.
6. It can be extended to a close wafer-level estimate at 2 K vs back bias (abstract, p. 7, conclusion). Tier 2.
7. Path to a process monitor (abstract, p. 8, conclusion). Tier 2.

## 8. Open questions
- Q-1: Does the 1.2x mobility ratio between 20 K and 4 K (p. 5) agree with Fig. 6b?
- Q-2: Do the back-bias gains of Hall (4 K) and split C-V (20 K) agree (p. 5, Fig. 7)?
- Q-3: How large is the carrier-density effect of the 50 to 55 mV shift relative to the 0.5 to 3e12 range (p. 3)?
- Q-4: Is there Hall-bar split C-V below 50 K (Figs. 5c, 9)?
- Q-5: Is there Hall data away from 4 K at VB = 2 and 4 V (Fig. 9c, d)?
- Q-6: Was frequency independence or contact resistance checked below 300 K (Fig. 1)?
- Q-7: How is N_inv extrapolated to 2 K (p. 7)?
- Q-8: Is Fig. 4 at 2 K or 4 K?
- Q-9: Why is I_ON at V_TH the same to under 1 % for all devices and biases if V_TH is a derivative peak (Fig. 4e, j; p. 3)?
- Q-10: Do references [38] and [39] duplicate each other (p. 9 and 10)?
- Q-11: Has split C-V been compared with Hall on Hall-bar MOSFETs before?
