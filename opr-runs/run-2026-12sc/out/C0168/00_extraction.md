# Extraction

## 1. Bibliographic header

- Title: Multimode Parametric Amplifier for K-Band Quantum Measurements
- Authors as printed: Chulwoo Ahn and Vladimir Manucharyan (EPFL)
- Venue: arXiv preprint, quant-ph
- Identifier: arXiv:2610.27743v1, submitted 20 October 2026; dated 19 October 2026 in the text
- Publicly available: yes
- Notices: none on the arXiv abstract page (https://arxiv.org/abs/2610.27743v1), checked 2026-12-26; only v1 listed.

## 2. Abstract (verbatim)

"We demonstrate K-band nondegenerate three-wave-mixing amplification in a multimode resonator comprising an array of 500 SNAILs. Pairing K-band signal modes with lower-frequency internal idler modes enables 20 dB of gain continuously from 19.6 to 25.6 GHz with pump frequencies below 32.2 GHz. At 20 dB gain, the 3-dB bandwidth ranges from 2.6 to 11.7 MHz, and the input-referred 1-dB compression power reaches −100.9 dBm. In the 20–22 GHz band, the average added noise is 0.73 quanta. A two-mode nondegenerate parametric amplification model describes the measured gain response and gain–bandwidth behavior, while a multimode Kerr model captures the overall compression scale. Our amplifier provides a practical solution for implementing a state-of-the-art readout of superconducting qubits in the K-band."

The listing abstract is the same.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): (a) pump-frequency schematic; (b) circuit, 500 SNAIL cells, pad and pump capacitors; (c) flux spectroscopy of modes 6–8 with model curves, flux 0.04–0.46 Φ0; (d) calculated zero-flux modes 1–10 (mode 2 ≈ 6.3, mode 3 ≈ 9.8, mode 7 ≈ 23.1, mode 8 ≈ 26.0 GHz, read ±0.2) and measured "flux-quantum points" at modes 5–8 only.
- Fig. 2 (p. 3): (a) 12 gain traces of the 7–3 branch, inset fit at 21.494 GHz, BW20 = 6.97 MHz; (b) 12 traces of 8–2, inset at 22.057 GHz, 3.11 MHz; (c) BW20 and "harmonic-mean prediction" vs frequency, about 50 points (7–3, 19.6–22.8 GHz) and 24 (8–2, 21.8–25.6 GHz). Widest 8–2 gap between points about 0.34 GHz (23.96 to 24.30 GHz).
- Fig. 3 (p. 4): P1dB markers and Kerr-limited curves. 7–3 data −111.8 to −102.2 dBm; 8–2 −109.9 to −100.9 dBm. Theory reaches about −97 (7–3, 20.1 GHz) and −94 (8–2, 22.2 GHz).
- Fig. 4 (p. 4): (a) 1/R_SNR vs 1/G_rel, 14 points from 1/G = 0.007 to 0.050, line with intercept 0.0288 and slope 0.985 (read by this review from a 600 dpi render); (b) spectra: floor −116.6 (off), −114.5 (13 dB), −110.4 (20 dB) dBm, ±0.5; (c) N_add vs frequency, 20.05–22.8 GHz (7–3) and 21.8–24.96 GHz (8–2), from about 0.4 to 4.2 quanta.
- Eq. (1) multimode Hamiltonian (p. 2); Eq. (2) corrected gain–bandwidth scale (p. 3); Eq. (3) SNR improvement R (p. 4).
- Supplement (pp. 7–9): S1–S10 gain model and bandwidth factor; S11–S19 Kerr model and input-power calibration; S20–S22 noise calibration.

## 4. Methods (as stated)

- Device: distributed "short–open" resonator, 500 SNAIL cells; HFSS capacitance matrix; junction capacitance 45 fF/µm²; fit L_geo = 28.9 pH, L_J0 = 23.5 pH, α = 0.091 (p. 2).
- Samples: one device; no other sample is mentioned in the abstract, results or conclusion.
- Gain: pump-on over pump-off reflected power at the same frequency (p. 2).
- κ_s from one-tone resonator fits; κ_i, |λ|, δ from NDPA fit of each trace (pp. 2, 8).
- P1dB: P_SPA,in = P_VNA + S11,bg − G_rest, assuming |Γ_bg|² = 1; midpoint of the power step; σ from S11,bg, G_rest, step (p. 8).
- Noise: SNR improvement vs pump power, fit 1/R = a/G + b, N_add = b N_off/H_off − N_sig (p. 4). N_rest from a Y-factor measurement with a variable-temperature 50 Ω source, line-loss correction S21 (p. 9). H_off from pump-off S11 (p. 9).

Left unstated: fabrication, materials, junction areas and critical currents, chip and package, wiring diagram, circulator and HEMT, fridge temperature, T_input, T_MXC, values of N_rest and its uncertainty, G_rest, H_off, κ_s, κ_i, α_s, pump frequencies and powers, idler frequencies, gain at which P1dB was measured, the frequency of the Fig. 4(a,b) operating point.

## 5. Supplementary material

Supplied: Supplementary Material Secs. I–III (pp. 7–9 of the PDF). The main text refers to Secs. I and II; nothing referred to is missing. No ancillary files.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

1. 20 dB gain continuously from 19.6 to 25.6 GHz (abstract, p. 2). Tier 2.
2. Pump frequencies below 32.2 GHz (abstract, p. 1). Tier 1.
3. BW 2.6–11.7 MHz at 20 dB (abstract, Fig. 2c). Tier 1.
4. P1dB reaches −100.9 dBm (abstract, p. 3). Tier 2.
5. Average added noise 0.73 quanta, 20–22 GHz (abstract, Fig. 4c). Tier 2.
6. Two-mode NDPA model describes gain–bandwidth behavior (abstract, Fig. 2c). Tier 2.
7. Gain response described by the model (abstract). Tier 1.
8. Kerr model captures the compression scale (abstract, Fig. 3). Tier 1.
9. Practical solution for state-of-the-art K-band qubit readout (abstract). Tier 2.
10. Broadest continuous range among recent resonator-based K-band paramps (conclusion). Tier 2.
11. Nondegenerate mixing is an effective strategy (conclusion). Tier 1.

## 8. Open questions

- Q-1: Is the absolute uncertainty of N_rest given anywhere (pp. 4, 9)?
- Q-2: Were line losses measured (p. 9, first paragraph of III.A) or estimated from manufacturer data (second)?
- Q-3: To which plane is N_rest referred: S21 says the 50 Ω source plane, the main text the SPA input plane (pp. 4, 9)?
- Q-4: Where are the pump frequencies behind "below 32.2 GHz" (p. 1)?
- Q-5: Is the Fig. 2(c) "prediction" independent of the traces it is compared with, given κ_i comes from fitting them (p. 2)?
- Q-6: What are α_s, κ and H_off, and what is the net (not on/off) gain (p. 2)?
- Q-7: Does the Fig. 4(a) slope agree with the stated noise model (p. 4)?
- Q-8: How far do the Kerr curves depart from the data (Fig. 3)?
- Q-9: Fig. 1(d) legend and caption: were mode-5 anchors used in the fit, which the text says used modes 6–8 (p. 2)?
- Q-10: Are idler modes 2 and 3 measured at all (Fig. 1d)?

No text addressed to a reviewer or an AI system was found.
