# Phase 0: Extraction map

## 1. Header
Quantitative characterization of superconducting qubits as particle detectors. F. De Dominicis, R. Y. M. Khan, D. L. Helis, A. Mariani, L. Tirabasso, A. Ressa, M. Bal, F. Bellini, C. Bonomo, N. Casali, G. Catelani, I. Colantoni, F. Crisa, A. Cruciani, S. Garattoni, L. Gironi, A. Melchiorre, L. Pagnanini, V. Pettinacci, S. Pirro, A. Puiu, T. Roy, S. Zhu, A. Grassellino, L. Cardani. arXiv:2609.35850v1 [physics.ins-det], submitted 25 Sep 2026 (PDF dated 30 Sep 2026). Public. 14 pages including supplement. Landing page (https://arxiv.org/abs/2609.35850v1): no correction or withdrawal notice; no journal reference; no ancillary files.

## 2. Abstract (verbatim)
"Ionizing radiation is a major source of correlated errors in superconducting quantum processors, yet the mechanisms responsible for the qubit response to particle interactions remain only partially understood. In this work, we operate superconducting qubits as particle detectors while simultaneously monitoring the deposited energy with an independent semiconductor cryogenic sensor. This complementary measurement provides an absolute determination of the particle interaction rate in the chip, enabling the first direct measurement of the detection efficiency of superconducting qubits exposed to environmental radiation. We measure individual qubit detection efficiencies of about 30-40%, increasing to approximately 50% when combining the response of two qubits. Under the conservative assumption that the efficiency loss is entirely determined by a finite detection threshold, we derive an upper limit on the effective energy threshold of the detector of 70±20 (stat)±30 (syst) keV. Measurements with radioactive sources producing different deposited-energy spectra further show that the detection efficiency decreases for lower-energy interactions. We further investigate the origin of the qubit response by injecting controlled thermal pulses with a resistive heater. Although these pulses deposit energies comparable to those released by particle interactions, they do not reproduce the radiation-induced signatures, demonstrating that the qubit response to radiation cannot be explained by a transient increase in substrate temperature alone. Our results establish an experimental framework for quantitatively connecting particle energy deposition to radiation-induced responses in superconducting quantum circuits."

## 3. Figures
- Fig. 1 (p.3): photo of chip with NTD and heater.
- Fig. 2 (p.4): one two-qubit event.
- Fig. 3 (p.4): selected-event rate vs day, Q1, Q2, combined, with fits A0·ε·exp(−t/τ)+C. Legend: ε1=0.33±0.03, C1=0.033±0.007, χ²/ndf=3.13; ε2=0.34±0.05, C2=0.077±0.008, χ²/ndf=2.58; ε=0.51±0.06, C=0.065±0.011, χ²/ndf=1.02. Read values (±0.005 s⁻¹): day 0.3 Q2 0.176, combined 0.258; day 0.8 Q2 0.210, combined 0.175; day 2.4 Q2 0.170, combined 0.207; day 2.8 Q2 0.178, combined 0.170; day 6.8 Q2 0.122, combined 0.086.
- Fig. 4 (p.5): top, Geant4 224Ra spectrum in chip with thresholds (Q2 320 keV, combined 70 keV); bottom, 232Th spectrum with Q2 threshold 400 keV. Vector graphics: integrating the plotted histogram gives 0.230 s⁻¹ total (top), of which 91% lies above 70 keV, 73% above 320 keV, 62% above 3 MeV.
- Fig. 5 (p.6): measured vs predicted-heater-only rates, days 5.75–6.75. Predicted: about 3–4 s⁻¹ (days 5.9, 6.75) and 0.06–0.08 s⁻¹ (day 5.75).
- Fig. S1 (p.10): NTD rate decay. Fig. S2 (p.11): Geant4 spectra; the 224Ra histogram integrates to 0.39 s⁻¹ (vector data), 62% above 3 MeV.
- Fig. S3 (p.12): RF chain. Fig. S4 (p.12): I/Q blobs and trace selection for Q1.
- Fig. S5 (p.13): selection efficiency and background acceptance vs P_S (chosen point: about 0.96, about 1e-5).
- Fig. S6 (p.13): re-analysed FNAL data; present/previous rate ratio about 1.41, 1.48, 1.61, 1.61, 1.61, 1.88 for 40–74 µs.
- Fig. S7, S8 (p.14): zero-count histograms. S8: 13059 Q2 triggers, 1615 coincident, 1373 coincident after P_S.
- No numbered tables. One numbered model: A0 εi e^(−t/τ) + Ci.

## 4. Methods
- Chip: 432 µm sapphire, 7.5×7.5 mm², Nb film, eight transmons, Ta cap; four read out, Q1 and Q2 analysed (p.2, p.3, p.12).
- NTD 3×0.6×0.4 mm³ glued on substrate; Si heater (p.2). NTD threshold (50% efficiency) 96 keV; calibration on the α peak (p.10).
- Source: 224Ra implanted on tape, τ = 5.24 days; external 232Th (p.2, p.6, p.10–11).
- Protocol: prepare |e>, read after a few µs, 60.7 µs sampling; trigger on 4 consecutive zeros; 40-point signal, 100-point control; P_S cut; traces with P(g)<0.11 and P(e)>0.7 (p.3–4, p.11–13).
- A0 = 0.40±0.01 s⁻¹ from NTD rate above 3 MeV extrapolated with Geant4 (p.11).
- Threshold: integrate MC spectrum from high energy until cumulative rate equals the qubit rate (p.5).
- Heater: 15 ms pulses at 10 Hz, 1–11 MeV (p.6).
- Sample list: abstract "superconducting qubits"; Sec. III "restricted to four qubits"; results Q1, Q2; Th analysis Q2 only.
- Unstated: live time per point; number of events per run; which run(s) and which rate were used for the thresholds; how the combined systematic was obtained; Th measurement date, duration, rate and uncertainty on the 23%; NTD spectrum; NTD–qubit timing; heater data sizes and population values; how the residual rate 5.3e-3 s⁻¹ was obtained.

## 5. Supplementary material
Supplement A–G is in the PDF. Ref. [59] (active reset) is "in preparation" and unavailable.

## 6. Data and code availability
Not stated.

## 7. Headline claims
A-02 absolute interaction rate (abstract; tier 2); C-01 efficiencies 30–40% (tier 2); C-03 ~50% combined (tier 2); C-04 first direct efficiency measurement (tier 2); D-01 threshold ≤70 keV (tier 2); D-03 lower efficiency for softer spectrum (tier 2); E-03 heater excludes temperature-only origin (tier 2); F-01 framework connecting deposition and response (tier 2).

## 8. Open questions
- Q-1: Does integrating the plotted spectrum down to 70 keV give the measured efficiency? (p.5)
- Q-2: How can the efficiency be below the fraction of MeV α hits? (p.5–6)
- Q-3: How can a coincidence-required selection exceed the Q2 trigger efficiency? (p.5, p.14)
- Q-4: What is the constant term C, which is far above the 5.3e-3 s⁻¹ lab rate? (p.4)
- Q-5: Are fits with χ²/ndf 3.1 and 2.6 good? (p.4)
- Q-6: What uncertainty has the 23% Th efficiency? (p.6)
- Q-7: Are the heater pulses comparable in time structure and peak temperature? (p.6)
- Q-8: Why is the Fig. 5 day-5.75 heater prediction about 40 times lower than the others? (p.6)
- Q-9: Were NTD and qubit events ever matched in time? (p.4)
