# 00 Extraction

## 1. Bibliographic header
- Title: Performance optimization of cascaded traveling wave Josephson parametric amplifiers
- Authors (as printed): I. Lilja, E. Mukhanova, S. Khaldeev, I. Golokolenov, V. Vesterinen, P. J. Hakonen
- Venue: arXiv preprint (quant-ph; cond-mat.supr-con), arXiv:2609.23126v1, submitted 19 Sep 2026; 16 pages, 3 figures. Publicly available.
- Landing page https://arxiv.org/abs/2609.23126v1 (opened this run): no correction, withdrawal or retraction notice; no ancillary files; no journal reference.
- Page numbers below are the printed ones, which match the PDF pages.

## 2. Abstract (verbatim; the listing's abstract agrees)
"Traveling-wave parametric amplifiers (TWPAs) based on Josephson metamaterials provide broadband gain with near-quantum-limited added noise. Whereas long nonlinear metamaterial devices can deliver high gain, short arrays suffer less from dissipation, pump depletion, and internal standing waves which can degrade noise performance. Here, we demonstrate a cascaded TWPA architecture that combines the advantages of both approaches by employing a short (736-element), low-dissipation Superconducting Nonlinear Asymmetric Inductive eLement (SNAIL)-based TWPA as the first amplification stage, followed by a conventional long (1632-element) TWPA that provides additional gain. The resulting amplifier cascade achieves nearly 30 dB of total gain over a tunable bandwidth of approximately 1 GHz while maintaining added noise close to the quantum limit. Our results establish a cascade of TWPAs as a practical approach for high-gain, broadband, quantum amplification with applications in quantum information processing, multi-mode entanglement, and quantum sensing applications at microwave frequencies."

## 3. Figures, tables, equations
Figs. 2 and 3 are vector graphics. Curve values marked "path" were taken from the vector paths (`pdftocairo -svg`), 81 points from 5.25 to 5.65 GHz in 5 MHz steps, with axes set from the tick labels; reading uncertainty about ±0.05 dB or ±0.005 K.

- **Fig. 1** (p. 5): (a) schematic; calibration load (50 Ω, "-20dB") joins the chain through a switch that selects between it and the S-TWPA output; then two 4–12 GHz circulators, 5–6 GHz filter, diplexer D2, circulator, L-TWPA, two circulators, 4–8 GHz filter, HEMT. (b) measured S21 (the caption does not say of which path): about 0 dB near 5.5 GHz, about −8 dB at 5.0 and 6.0 GHz, about −20 dB at 4.7 GHz (read by eye, ±2 dB). Pumps 11 GHz (S) and ≈9.4 GHz (L).
- **Fig. 2a** (p. 7, path): G^S 9.4–14.3 dB, mean 11.4; G^L 11.8–19.9 dB, mean 16.4; G^B 23.0–30.5 dB, mean 27.5; G^B ≥ 29.5 dB at 12 of 81 points; G^C − G^B mean 0.17 dB, maximum 0.41 dB.
- **Fig. 2b** (p. 7, path): ⟨G^S⟩ and ⟨Δ_G⟩ against S pump power. At −70/−66/−65 dBm: ⟨G^S⟩ = 10.8/15.8/9.8 dB, ⟨Δ_G⟩ = 0.15/1.0/5.3 dB. ⟨G^S⟩ peaks at 16.6 dB.
- **Fig. 2c** (p. 7, path): at 5.503 GHz, G^B 27.48 dB (low power), 27.78 dB (maximum, near −109 dBm), 1 dB down at −99.8 dBm (from low-power value) or −100.6 dBm (from maximum). ΔSNR^B 18.55 dB (low), 19.47 dB (max, −105 dBm), 18.48 dB at −100 dBm.
- **Fig. 2d** (p. 7, path): T^B_Sys 0.415 K at −130 dBm, 0.30 K minimum near −103.7 dBm, 0.33 K at −100 dBm, 0.50 K at −96 dBm. Dashed line "ħω + T_HEMT/G": 0.272 K (low power), 0.300 K (−96 dBm).
- **Eq. (1)** (p. 9): Friis formula. **Eq. (2)** (p. 9): T^S_Add = T^L_Sys (1/ΔSNR^S − 1/G^S) − T_Q (1 − 1/ΔSNR^S), T_Q = ½ħω.
- **Fig. 3a** (p. 10, path): output noise for load temperatures 0.3–0.9 K; fitted T^L_Sys 0.81–3.8 K, mean 1.49 K; dashed band half-width mean 0.11 K.
- **Fig. 3b** (p. 10, path): G^S 9.1–14.0 dB, mean 11.1; ΔSNR^S 3.2–7.9 dB, mean 5.25.
- **Fig. 3c** (p. 10, path): T^S_Add 0.166–0.251 K, mean 0.207 K (band half-width ≈0.024 K); T^B_Sys 0.353–0.600 K, mean 0.443 K. Reference lines ½ħω/k_B ≈ 0.125–0.135 K (top) and ħω/k_B ≈ 0.25–0.27 K (bottom).

## 4. Methods
- Devices: two VTT SNAIL TWPAs, "736 SNAIL units (S-TWPA)" and "1632 SNAILs (L-TWPA)" (p. 2); the abstract gives "short (736-element)" and "long (1632-element)"; the conclusion "one short and one long TWPA array of SNAILs". One device of each. All figures use this pair.
- Cryostat: Bluefors dilution refrigerator (p. 3). Instruments: Presto lock-in analyser, Agilent VNA, Anritsu signal analyser (p. 3); which made which measurement is mostly not said.
- Chain: diplexer per stage, 5–6 GHz interstage filter, circulators, 4–8 GHz filter, LNF HEMT (p. 4–6).
- Bias: L-TWPA set for flat gain (±2 dB) and T^L_Sys ≃ 1 K; S-TWPA then tuned (p. 6). Averaging window 5.25–5.65 GHz.
- Calibration: heated 50 Ω load, PID, switch, cable "identical to the cable connected to the S-TWPA output" (p. 6); Y-factor, 300–900 mK (p. 10), L-TWPA only pumped (p. 9).
- Noise: T^S_Add from Eq. (2) using G^S and ΔSNR^S (p. 9).
- Left unstated: flux bias points; pump powers at the devices for Figs. 2a, 2c, 2d, 3; fridge and load-attenuator temperatures; how input power at the device was calibrated; insertion loss of the unpumped S-TWPA; how G^S is referenced; analyser bandwidth, averaging and number of repeats; the meaning of the dashed uncertainty bands; the formula and data behind T^B_Sys and Fig. 2d; T_HEMT; whether the load noise used the Callen–Welton form.

## 5. Supplementary material
None supplied; the text refers to none. Nothing is missing by that route.

## 6. Data and code availability
No statement.

## 7. Headline claims
The registry marks as headline only claims that the abstract or conclusion states; items 5 and 6 below are stated in the Background summary and are judged as substantial, not headline.
1. Cascade architecture demonstrated that combines the advantages of short and long TWPAs (abstract; tier 2).
2. Nearly 30 dB total gain (abstract, p. 3; tier 2).
3. Over a tunable bandwidth of about 1 GHz (abstract; tier 2).
4. Added noise close to the quantum limit (abstract; tier 2).
5. Added noise temperature ∼½ħω at this gain (p. 3; tier 3).
6. 1 dB compression point −101 dBm (p. 3; tier 2).
7. Idler-side noise and mixing products of the first stage completely eliminated by the filter (conclusion p. 11; tier 2). Reclassified in Phase 7 as a setup statement, not a headline claim.
8. Gain of over 30 dB (conclusion p. 11; tier 2).
9. Practical approach / in line with the best TWPAs (abstract, p. 3; tier 2).

## 8. Open questions
- Q-1 (p. 3, 11): "over 30 dB", "nearly 30 dB": which is meant, and is it a peak or a band value?
- Q-2 (p. 3, 7): where are the data spanning ~1 GHz, or showing tuning, when Figs. 2a and 3 cover 0.4 GHz?
- Q-3 (p. 4, 11): with an 11 GHz pump, do the S-TWPA idlers (11 GHz − f_s) not fall inside the 5–6 GHz filter?
- Q-4 (p. 3 vs 10): how does "∼½ħω" added noise follow from Fig. 3c?
- Q-5 (p. 6, 10): does the calibration plane include the loss of the unpumped S-TWPA?
- Q-6 (p. 7): can Fig. 2d be obtained from Fig. 2c?
- Q-7 (p. 3, 8): how does a cascade input compression point of −101 dBm fit with the second stage compressing at 12 dB higher level?
- Q-8 (p. 6): does G^B agree with G^S + G^L to 0.1 dB?
- Q-9 (p. 9): what equation gives T^B_Sys?
- Q-10 (p. 3): does 10 pV/√Hz over 4 GHz give 1 µV and −107 dBm?
- Q-11 (refs 26, 28, 45): placeholders "TBD".
- No text addressed to a reviewer or AI system was found.
