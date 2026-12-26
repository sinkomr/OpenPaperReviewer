# Phase 0: Extraction

## 1. Header
- Title: Back-End-Of-Line Integration of 2-Terminal Ferroelectric Hafnia Synaptic Weights on Commercial CMOS Process
- Authors as printed: Alexander Flasby, Anwesha Panda, Nathan Savoia, Laura Bégon-Lours
- arXiv:2610.37530v1 [cond-mat.mtrl-sci], 27 Oct 2026; 5 pages; public. Listing comment: "5 pages, 6 figures, submitted to ISCAS 2027 ..."
- Notices: none on https://arxiv.org/abs/2610.37530v1 (only v1 listed). Ancillary files: none seen.

## 2. Abstract (verbatim, from the PDF)
"Functionalising the back-end-of-line (BEOL) of CMOS with emerging materials is a key route to neural network accelerators and neuromorphic systems. In this work, we demonstrate for the first time the integration of 2-terminal ferroelectric synaptic weights in the BEOL of as-delivered commercial 180 nm CMOS dies. A novel material stack is proposed, in which a WOx/[HfO2-ZrO2] bilayer is sandwiched between TiN and Mo electrodes. For devices annealed at 450 °C, programming below 1.8 V is achieved with a cycle-to-cycle variation below 3 %. Synaptic weights annealed at 500 °C exhibit more gradual weight updates, while the tested underlying NMOS transistors remain functional after the complete integration process. The trade-off between thermal budget and on-device training performance is illustrated using hardware-aware neural network simulations."

## 3. Figures and tables
- Fig. 1 (p.1): process flow and cross-section (SiO2 / Mo / HZO-ML / WOx / TiN / W on XP018).
- Fig. 2 (p.2): Id-Vg at Vd = 1.8 V, 3 NMOS sizes; reference, processed 1, processed 2 (500 °C). At Vg = 0, read ±30 %: reference ≈ 0.9-1.1e-10 A; processed 1 ≈ 3e-11 to 4e-11 A; processed 2 ≈ 2e-11 A. Steps in the processed 0.22/0.18 traces below about 1e-6 A.
- Table I (p.2): Vth, SS, Ron, Id,sat. SS (mV/dec), Ref./P1/P2: 0.22: 83/89/86; 0.5: 89/86/92; 2/2: 97/84/83. Id,sat (µA): 115.2/107.9/112.5; 198.0/187.9/188.6; 98.4/99.0/100.3.
- Fig. 3 (p.2): (a) w vs Vwrite before (black) and after (red) 1000 cycles, 4 cycles each, one device; W-electrode device (blue) flat at w ≈ 0. Before wake-up range ≈ 0.3-0.4 of post-wake-up range. (b) retention of LRS/HRS to ≈ 7e3 s, 3 devices; final means ≈ 0.925 and 0.096; shaded bands ≈ ±0.045 and ±0.06 at the last point.
- Fig. 4 (p.3): (a) |J| vs area (2000, 4000, 5000 µm²), at ±1 V and LRS/HRS at −0.5 V. At 5000 µm² (read ±2 %): HRS 0.0104, 0.0095, 0.0094, 0.0092; LRS 0.029, 0.0285, 0.028, 0.028 A/cm². At 2000 µm²: LRS 0.034, 0.036, 0.021. (b) PUND at 100 kHz, 8-cycle average, one device; sweep ±3 V; switching peaks near +1.4 V and −2.2 V; 2Pr = 22.1 µC/cm².
- Fig. 5 (p.3): (a) |dG/dV| vs Vwrite for 500 µs, 50 µs, 5 µs, 500 ns. Peak positions read ±0.03 V: positive 0.52, 0.62, 0.79, 0.97 V; negative −1.32, −1.43, −1.58, −1.95 V. Sweeps reach about −2.95 and +2.45 V at 500 ns. (b) left axis labelled −1/Vc− ("potentiation", black), 1.04-1.93 1/V; right axis 1/Vc+ ("depression", red), 0.545-0.75 1/V.
- Fig. 6 (p.4): weight update at 450 °C, 500 °C and ref. [9]; 5 cycles per device. (a) w = 0.5 at −1.25 / +0.33 V (450 °C) and −0.90 / +0.48 V (500 °C), read ±0.02 V. (b) w vs n/N. (c) peak |dw/d(n/N)| 4.5-4.7 (450), 2.6-2.85 (500), 5.0-5.4 ([9]).
- Table II (p.4): sim parameters "real": dw_min_std 0.041, dw_min_dtod 0.494, w_min_dtod 0.113, w_max_dtod 0.115, up_down_dtod 0.075, 3 seeds. Accuracy 450/500 °C: MP-SGD real 97.0±0.1 / 97.0±0.1; SGD ideal 80.0±1.7 / 87.0±0.2; SGD real 69.0±1.7 / 82.0±2.9 %.
- No numbered equations; w = (G − GHRS)/(GLRS − GHRS) is inline (p.3).

## 4. Methods
- Substrate: as-delivered XFAB XP018 dies; 200 nm RF SiO2; 20 nm DC Mo; PEALD 5×(5 HfO2 + 10 ZrO2 cycles) at 300 °C (5 nm); 45 cycles WOx at 360 °C (2 nm); 3 nm TiN (ALD); 20 nm W; RTA 450 or 500 °C, 60 s, 30 °C/s, Ar; RIE (SF6); vias by RIE/IBE; 100 nm SiO2, 150 nm W.
- Devices 2000-5000 µm²; NMOS W/L 0.22/0.18, 0.5/0.18, 2/2 µm.
- Instruments: Keysight B2912B, aiXACCT TF3000, Keysight B1500A; bias on top electrode.
- Electrical: read at −0.5 V; wake-up 1000 cycles; amplitude ramp −1.6 to 1.2 V, 25 mV steps, 500 µs.
- Simulation: aihwkit PiecewiseStepDevice; MLP 784-256-128-10; batch 64; learning rate 0.5; 50 epochs.
- Samples by place. Abstract: 450 °C and 500 °C. Methods: 450 or 500 °C. Results: one reference die, two processed dies (500 °C); 450 °C devices; "a second chip" at 500 °C; one W/TiN device (450 °C); ref. [9] data. Summary: same.
- Not stated: number of synaptic devices at each temperature; wake-up waveform; PUND waveform (shape, delays) and device state; definition of cycle-to-cycle and device-to-device variability; which data fixed the "real" simulation parameters; meaning of the ± values; anneal temperature of the Fig. 5 devices (context implies 450 °C).

## 5. Supplementary material
None supplied; none referred to.

## 6. Data and code availability
No statement.

## 7. Headline claims
1. Integration of the weights on as-delivered XP018 dies (Sec. IV; tier 2).
2. First such integration (Abstract; tier 2).
3. NMOS remain functional (Abstract; tier 1).
4. Programming below 1.8 V at 450 °C (Abstract; tier 2).
5. Cycle-to-cycle variation below 3 % at 450 °C (Abstract; tier 1).
6. 500 °C gives more gradual updates (Abstract; tier 1).
7. 500 °C improves LTP/LTD linearity (Sec. IV; tier 2).
8. Ferroelectric switching established by three observations (Sec. IV; tier 2).
9. Weight update originates from domain reversal (Sec. III-C; tier 2).
10. 13-point simulated accuracy gain (Sec. IV; tier 2).

## 8. Open questions
- Q-1 (p.2): Do Table I values support "stable SS, varying by at most 6 %"?
- Q-2 (p.2): Does Fig. 2 show processed Id(Vg=0) at or below 20 pA?
- Q-3 (p.3): Do the axis labels of Fig. 5(b) match the peak positions of Fig. 5(a)?
- Q-4 (p.3-4): Which cycle-to-cycle value holds (5→1.5 %, <1 %, 2.3 %, <3 %, <1.5 %)?
- Q-5 (p.2): How do ±0.4 and ±0.6 % follow from the bands of Fig. 3(b)?
- Q-6 (p.4): Is the linearity gain independent of the chosen voltage window?
- Q-7 (p.4): Where do the "real" simulation parameters come from?
- Q-8 (p.3): Can 2Pr be reproduced from Fig. 4(b)?
- Q-9 (p.4): "Four cycles" (text) against "five cycles per device" (Fig. 6 caption)?
- Q-10 (p.4): Is "offset −0.1 V" at 500 °C what Fig. 6(a) shows?
No text addressed to a reviewer or an AI system was found.
