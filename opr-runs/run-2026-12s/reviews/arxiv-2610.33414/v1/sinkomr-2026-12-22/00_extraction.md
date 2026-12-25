# Extraction

## 1. Bibliographic header

- Title: Zeptojoule Microwave Calorimetry with Nanosecond Recovery in Graphene
- Authors as printed: Seunghan Lee, Woochan Jung, Jayeon Kim, Dongsung T. Park, Seong Jang, Seongeun Jeon, Kenji Watanabe, Takashi Taniguchi, Jong-Chul Park, Philip Kim, Kin Chung Fong, Gil-Ho Lee
- Venue: arXiv preprint, arXiv:2610.33414v1 (submitted 24 Oct 2026). Publicly available. PDF of 21 pages.
- Notices: none on the arXiv listing (https://arxiv.org/abs/2610.33414v1); no v2; no ancillary files.

## 2. Abstract (verbatim, from the PDF; the listing's text is the same)

"Graphene calorimeters are predicted to combine extreme energy sensitivity with rapid thermal recovery, yet experiments remain far from ideal estimates. Here, we directly calibrate a graphene Josephson-junction microwave calorimeter using nanosecond pulses and independently determine the thermal parameters of the same operating device. At 110 mK, calibrated pulse measurements yield a characteristic switching-energy scale of 18.1 meV (2.90 zJ), while time-resolved two-pulse thermometry gives an intrinsic relaxation time of 19.5 ns. Pulse-width-dependent calorimetry and bolometric thermometry show that the electronic heat capacity is 12.4 times and the electron–phonon coupling is approximately 50 times larger than ideal estimates. A thermal model using these measured parameters predicts 21.2 meV, quantitatively reproducing the observed switching response. These results identify the microscopic origin of the sensitivity gap in graphene calorimeters and establish a self-consistent calibration framework for ultrafast nanoscale thermal detectors."

## 3. Figures, tables, equations

- Fig. 1 (p. 4): (a) SEM, 3 µm bar; (b) circuit; (c) I–V at 0.01–0.82 K, inset Is(T) about 2.7 µA at low T falling to about 2.1 µA at 0.8 K (±0.05); (d) detection schematic; (e) example traces on a millisecond axis, bias windows of about 10 ms every 20 ms, Ib about 1.6 µA.
- Fig. 2 (p. 6): (a) 2 ns pulse; (b) S11 (dip about −23 dB near 7.64 GHz; off-resonance ripple between about 0 and −5 dB) and pulse spectrum; (c) efficiency η(Ep) at Ib = 2.55–2.73 µA, 10,000 trials per point; (d) Emid(Ib) measured (±0.1 meV reading) and simulated, and Pdark(Ib). Read from the 350 dpi panel: measured Emid = 26.8 (2.55), 22.8 (2.60), 18.9 (2.65), 18.14 (2.66), 17.38 (2.67) meV; simulated ≈ 35.5 (2.55), 29.8 (2.60), 22.5 (2.66), 21.3 (2.67) meV (±0.3); Pdark ≈ 0.04 (2.67), 0.07 (2.68).
- Fig. 3 (p. 9): (a) η(Ib) at tp = 1 ns, Ep 0–40 meV; (b) Ib50 vs Ep, tp = 1–10 ns; (c) Ep for Ib50 = 2.60 µA vs tp: about 22.3 (1 ns), 22.6 (2 ns), 39 meV (10 ns), extrapolation about 19 meV at tp = 0 (±0.5).
- Fig. 4 (p. 11): (a) schematic; (b) Ib50(Δt) at tp = 1.4 ns, Ep = 26.8 meV: 110 mK rises 2.465→2.490 µA between 12 and 100 ns; (c) τth = 19.5 ± 5.9 ns at 110 mK, about 14.2, 13.8, 12, 9.4 ns at 190, 280, 370, 460 mK; Gth points and 3ΣATe² curve (at 440 mK points about 1550 fW/K, curve about 1270); (d) Ce about 112, 243, 513, 779, 944 kB (error about ±33, ±55, ±140, ±185, ±220), α = 12.4 ± 1.8; (e) simulated Ethres(α, Σ), tmeas = 130 µs.
- Eq. (1) (p. 7): Ce dTe/dt = −ΣA(Te³ − T0³) + Ppulse(t), Ce = αAγTe, γ = 4π^(5/2) kB² n^(1/2)/(3 h vF).

## 4. Methods

Samples: one device (monolayer graphene on hBN with a graphite bottom gate, MoRe contacts and resonators). Abstract: "the same operating device"; introduction: "a single device"; results: "a GJJ"; conclusion: "a single device". All figures show that device.

Instruments (pp. 15–17): VNA (E5063A), gate source (Yokogawa 7651), AWG bias and trigger (33512B), AWG7102 pulses, IQ mixer, 8.64 GHz local oscillator, voltage amplifier (SP1004), DMM (Keithley 2000). Processing: S11 = S12 − S13 reference subtraction (SI), absorption weighted over the pulse spectrum; CDF fits to η; inverse-exponential fit of Ib50(Δt) for Δt ≥ 12 ns; Gth by differentiating input power.

Not stated in the main text: graphene area or dimensions, carrier density or gate voltage, value of vF, normal resistance, hBN thickness, functional form of the fitted CDF, input-line attenuation and its uncertainty, the dark-count window (beyond tmeas in Fig. 4e), repetition period during pulse measurements, how Ic(T) enters the simulation.

## 5. Supplementary material

Supplied: none. Referred to: SI Fig. S1 (reflectometry), S2 (base temperature), S3 (bolometry, Σ, cubic vs quartic), S4 (simulation), S5 (other bias values). None is in the PDF, the listing has no ancillary files, and no published version was found on the listing.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Direct pulse calibration and self-consistent framework (abstract, conclusion): tier 2.
2. Switching-energy scale 18.1 meV at 110 mK: tier 2.
3. Intrinsic relaxation time 19.5 ns: tier 2.
4. Ce 12.4 times the ideal estimate: tier 3.
5. Electron–phonon coupling about 50 times the ideal estimate: tier 3.
6. Model predicts 21.2 meV, reproducing the response: tier 2.
7. Microscopic origin of the sensitivity gap identified: tier 3.
8. meV sensitivity with nanosecond recovery, at the forefront: tier 3.

## 8. Open questions

- Q-1: Does Fig. 2d give 18.1 meV at Ib = 2.67 µA, the value the text states? (p. 7)
- Q-2: Does the Fig. 2d simulated line reproduce the measured Emid? (pp. 6, 8)
- Q-3: Is the 0.021 W m⁻² K⁻³ theory value a coefficient of a cubic law? (p. 13)
- Q-4: Is the temperature rise at Δt = 12 ns small enough to linearise? (p. 12)
- Q-5: Why does Ib50 at large Δt in Fig. 4b (2.49 µA) lie below what Figs. 2–3 give for one 26.8 meV pulse (about 2.55 µA)? (p. 11)
- Q-6: Which of α = 12.4 and α = 8.9 does each simulation use? (pp. 10–13)
- Q-7: What are A, n and vF? (pp. 7, 15)
- Q-8: What is the reset time after a switching event? (pp. 5, 14)
- Q-9: What is the uncertainty on Ep? (p. 7)
- Q-10: Where does Ic0 ≈ 3.10 µA come from? (p. 7)
No text addressed to a reviewer or an AI system was found.
