# Phase 0: Extraction

## 1. Bibliographic header

- Title: All-in-one Spintronic Sensory Neurons for Magnetic Edge Intelligence
- Authors as printed: Jiajia Jian, Bin Rong, Jiaxin Liu, Fangyi Zhao, Kai Li, Tao Huang, Xue Zhou, Xin Yue, Zeyu Ma, Xuefeng Zheng, Weidong Zhang, Jian Fu Zhang, Yumeng Yang, Zheng Chai
- Server: arXiv (cond-mat.mes-hall), arXiv:2611.30740v1, submitted 23 November 2026. Publicly available. 20 pages.
- Notices: none found on https://arxiv.org/abs/2611.30740v1 (no withdrawal or comment field seen).
- Ancillary files: none listed.

## 2. Abstract

Abstract in the PDF (p. 2), verbatim:

"Magnetic fields enable non-contact sensing through nonmagnetic materials, supporting magnetic edge intelligence in autonomous recognition, navigation, and control. Magnetic edge intelligence requires efficient local sensing and processing, yet directly converting magnetic stimuli into neural spikes for neuromorphic computing remains challenging. Here, we demonstrate an all-in-one spintronic sensory neuron (SSN) based on spin-transfer torque magnetic tunnel junctions (STT-MTJs) fabricated in a 40-nm Magnetoresistive Random-Access Memory (MRAM) process. With magnetic-field-modulated stochastic switching, the SSN enables probabilistic sensing with a sensitive field window electrically shifted by write voltage, allowing adaptive operation across magnetic-field ranges without structural modification. This tunability alleviates the fixed sensitivity–range constraint of conventional tunneling magnetoresistance sensing, enabling a ±40 mT sensing range with an average sensitivity of 2.91%/mT. More importantly, such stochastic switching also directly transduces analog magnetic stimuli into neural spikes, integrating magnetic sensing, nonlinear rate encoding, and spike generation within the same device. The sigmoidal spike-rate response provides efficient magnetic-field encoding, verified by the neural engineering framework. With optimized encoding, a 10×10 SSN array achieves 90.7% accuracy for contactless magnetic trajectory recognition, approaching the software baseline. These results establish a scalable, MRAM-compatible route towards integrated sensing and neural processing for magnetic edge intelligence."

The arXiv listing abstract differs in wording. Differences that matter: it says "an accessible sensing range of +/-40 mT with an average probability sensitivity of 2.91%/mT", "magnetic-field encoding, experimentally validated using the Neural Engineering Framework", and "a simulated 10 x 10 SSN array ... Using experimentally characterized device responses". The PDF abstract does not contain "simulated" or "probability sensitivity".

## 3. Figures, tables, equations

- Fig. 1 (p. 4): schematic of a conventional sensor-ADC-processor chain and of the SSN.
- Fig. 2 (p. 6): (a) TEM, 100 nm bar, 78 nm pillar; (b) stack; (c) R-V loop: P ≈ 4 kΩ, AP ≈ 10-11 kΩ near 0 V, switching near +0.33 V and -0.37 V (±0.01 V, read off); (d) barrier schematic; (e) pulse sequence; (f) 250-cycle records at 260 mV: Psw = 0.25, 0.52, 0.76 at -10, 0, +10 mT; (g) Psw(B, Vwrite) map, B from -40 to 40 mT. Contours, read ±3 mV: Psw = 0.2 runs from (-40 mT, 286 mV) to (40 mT, 220 mV); Psw = 0.8 from (-40, 303) to (40, 238). Annotated "Range: ±40 mT, Sensitivity 2.91 %/mT (Psw = 0.2-0.8)".
- Fig. 3 (p. 8): (a) PCSA readout schematic; (b) 100-cycle sequence; (c) Psw (≈0.76) and extracted B (≈9.7 mT) against N up to 2000; (d) extracted B at 10 mT for N = 1e3, 1e4, 1e5; (e) Bmin against N, points "Exp.": 1.105 (N = 200), 0.78 (400), 0.64 (600), 0.55 (800), 0.49 (1000), 0.35 mT (2000), ±0.01 mT, with an N^-1/2 curve through them.
- Fig. 4 (p. 10): (a) spike rate against B at 260 mV, sigmoid fit, R^2 = 0.99; points read ±0.01: 0.065 (-20 mT), 0.25, 0.525, 0.765, 0.94 (+20 mT); (b) decoded against applied constant field at -20, -10, 0, 10, 20 mT, decoded ≈ -19.7, -10.2, 0.2, 9.5, 21.4 (±0.3 mT), annotated "RMSE=0.5 mT"; (c) schematic; (d) decoded sinusoids for encoding ratio 5, 10, 25, 50; (e) normalized error, mean ≈ 0.081, 0.065, 0.051, 0.047 (±0.002); (f) sinusoids for 1, 5, 10, 50 MTJs; (g) mean ≈ 0.084, 0.0495, 0.0475, 0.044.
- Fig. 5 (p. 12): (a) array with "spherical magnet"; (b) trajectory snapshots and field maps, 0-20 mT; (c) SNN, 100 inputs, 128x2, 10 outputs; (d) spike rasters for 10 SSNs, captioned Vwrite = 250 mV; (e, f) confusion matrices at 5 and 30 epochs; (g) test accuracy against epoch: 90.7% (optimized), 87.2% (original), software SNN dashed ≈ 92%.
- Eq. 1 (p. 5): Psw = 1 - exp[-(t/tau0) exp(-E(B,V)/kBT)]. Eq. 2: E = E0 (1 - B/BK)^2 (1 - V/VC). Eq. 3 (p. 7): Bmin = sqrt(SP(f)) / |dPsw/dB| × sqrt(fcycle/2N). Eqs. 4, 5 (p. 14): Bz = Bmax h^3 / (d^2 + h^2)^{3/2}.
- No tables in the PDF. Table S1 is cited and not supplied.

## 4. Methods

Stated (pp. 5, 13-14):
- Stack: Co/Pt SAF, CoFeB reference, MgO, CoFeB free layer, NiCr seed, vacuum anneal; circular pillars by lithography and etch. Foundry 40 nm MRAM process on 12-inch wafers.
- Instruments: Keithley 4200-SCS with PMUs; CPX-VF superconducting-magnet probe station; LabVIEW; room temperature; field perpendicular to the plane.
- Cycle: reset to P, sub-threshold write (500 ns), read; 1.5 µs per cycle (fcycle ≈ 0.667 MHz).
- NEF decoding in MATLAB, exponential synaptic kernel; details in SI Section 5.
- Dataset: UNIPEN isolated digits, 7,274 trajectories, random split 5,819 / 1,455; 10×10 array, 1 mm pitch, Bmax = 20 mT.
- SNN: PyTorch and SpikingJelly, two hidden layers of 128.

Samples: the abstract says "STT-MTJs"; Sec. 2.1 says "STT-MTJs fabricated on 12-inch wafers" and shows "a 78-nm-diameter MTJ"; results say "our device". The number of junctions measured is not stated anywhere, and no identifier links the data of Figs. 2-4 to a junction.

Left unstated: number of devices and of repeated runs; reset and read amplitudes and widths; temperature stability; field calibration and remanence; which voltages and how many cycles per point make Fig. 2g; whether the LUT data and the test data of Figs. 3 and 4 are separate runs; decoder weights, kernel time constant and fitting data; definition of "normalized error", of "encoding ratio" per time step and of the average in "average sensitivity"; amplitude of the sinusoid and whether it was applied in the magnet or synthesized from static statistics; source height h; SNN loss, optimizer, seeds, validation set.

## 5. Supplementary material

Not supplied, and none in arXiv ancillary files. Referred to: Supplementary Figures 1 (EDX, 5 ns pulses), 2 (read currents), 3 (sequences), 4 (noise spectrum), 5 (transistor count), Table S1 (sensor comparison), Supporting Information Section 5 (NEF). No published journal version is indicated (the PDF has placeholder received/revised dates).

## 6. Data and code availability

"available from the corresponding author upon reasonable request"; no code statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | All-in-one SSN integrating sensing, encoding and spike generation in one STT-MTJ | Abstract; Sec. 2.5 | 2 |
| H2 | Sensing range ±40 mT | Abstract; Sec. 2.1; Fig. 2g | 2 |
| H3 | Average sensitivity 2.91%/mT | Abstract; Fig. 2g | 1 |
| H4 | Sensitive window shifted by write voltage | Abstract; Sec. 2.1 | 1 |
| H5 | Alleviates the fixed sensitivity-range constraint of TMR sensing | Abstract | 2 |
| H6 | Sigmoidal spike-rate response | Abstract; Fig. 4a | 1 |
| H7 | Field encoding verified by NEF on measured spike trains | Abstract; Sec. 1; Fig. 4b | 2 |
| H8 | 90.7% trajectory-recognition accuracy | Abstract; Sec. 2.4; Fig. 5g | 2 |
| H9 | Scalable, MRAM-compatible route to magnetic edge intelligence | Abstract; Sec. 2.5 | 2 |

## 8. Open questions

- Q-1 (p. 13): How many junctions were measured, and do they agree?
- Q-2 (p. 6): Is ±40 mT available at any single write voltage, and how is the voltage chosen for an unknown field?
- Q-3 (p. 9-10): The text gives a mean absolute error of 0.544 mT and Fig. 4b gives RMSE = 0.5 mT; which is right?
- Q-4 (p. 9): Are the sinusoidal-field results measured or synthesized?
- Q-5 (p. 7-8): Are the Fig. 3e "Exp." points measured spreads or Eq. 3 evaluated at each N?
- Q-6 (p. 7 vs p. 13): Was a pre-charge sense amplifier used, or only the parameter analyzer?
- Q-7 (p. 12, 14): Fig. 5a shows a spherical magnet; why is the field profile of monopole form, and what is h?
- Q-8 (p. 12): Where is the device-variation analysis the conclusion refers to?
- Q-9 (p. 3-4): Do refs. 6 and 7 support the sentence on artificial sensory neurons?
- Q-10 (p. 13): Was temperature controlled, given the exponential dependence of switching on it?
- Q-11 (p. 12): Fig. 5d uses 250 mV and Fig. 4 uses 260 mV; which response curve drives the SNN?

No text addressed to a reviewer or an AI system was found.
