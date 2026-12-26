# Extraction

## 1. Bibliographic header

- Title: Phase-sensitive cascade quantum amplifier with nearly noiseless operation
- Authors as printed: Ilari Lilja, Ekaterina Mukhanova, Michael Perelshtein, Kirill Petrovnin, Stanislav Khaldeev, Visa Vesterinen, Gheorghe-Sorin Paraoanu, Pertti Hakonen
- Server: arXiv:2608.25645v1 [quant-ph; cond-mat.supr-con], 26 Aug 2026, 13 pages, 3 figures. Publicly available.
- Notices: the abstract page (https://arxiv.org/abs/2608.25645v1), fetched in this run, shows no withdrawal, correction or ancillary files.

## 2. Abstract (verbatim)

"Phase-sensitive parametric devices enable quadrature-selective amplification with the potential for sub-quantum-limited noise performance. In this work, we investigate the operation of a SQUID-based Josephson Parametric Amplifier (JPA), comparing its performance in the phase-preserving and phase-sensitive regimes. The device, fabricated using VTT SWAPS technology, is driven in a three-wave mixing configuration and characterized in a reflection-based measurement setup at millikelvin temperatures. To directly probe the noise performance at low JPA gains, we employ a cascaded amplification scheme in which a Traveling-Wave Parametric Amplifier (TWPA) provides low-noise pre-amplification of the JPA output. In a phase-preserving operation, the JPA exhibits near-quantum-limited performance with a system noise temperature of 351 ± 53 mK at 6 GHz. In contrast, phase-sensitive operation yields a minimum system noise temperature of 94 ± 12 mK, well below the standard quantum limit of 288 mK. Our results demonstrate that a JPA–TWPA amplifier cascade opens the door to direct, high-fidelity probing of quantum devices without the need for background noise subtraction."

The arXiv listing abstract is the same text.

## 3. Figures, tables, equations

- Eqs. 1–3 (p. 2): commutator argument for added noise. Eq. 4 (p. 2): output field with cavity loss. Eqs. 5–6 (p. 3): phase-preserving (PP) quadrature variance and added noise. Eqs. 7–10 (p. 4): phase-sensitive (PS) versions; G_PS = 4 G_s.
- Eq. 11 (p. 5): Friis, T_S = T_Q + T_N1 + T_N2/G1 + …; T_Q = ħω/2 = 144 mK (stated as ħω_s/2, units with k_B omitted).
- Eq. 12 (p. 6): T_N = T_S(1/ΔSNR − 1/G) − T_Q(1 − 1/ΔSNR), attributed to Ref. 7.
- Fig. 1 (p. 6): wiring and chip.
- Table 1 (p. 7): JPA ω_p/2π "6.045 GHz" (half-pump), GBW 400 MHz, P_sat −120 dBm, pump −90 dBm; TWPA 5.5 GHz, 400 GHz, −101 dBm, −66 dBm; T0 15 mK.
- Fig. 2a (p. 8): PP gain and ΔSNR vs frequency. At 6.045 GHz: total gain 35.7 ± 0.3 dB, TWPA gain 20.6 ± 0.3 dB; total ΔSNR 15.4 ± 0.3 dB, TWPA ΔSNR 11.5 ± 0.3 dB. 3 dB full width of the JPA peak 1.0 ± 0.3 MHz (read from 400 dpi crop).
- Fig. 2b: T_S,JPA vs frequency; minimum 0.35 ± 0.01 K at resonance; 0.8–1.0 K at the edges. Caption gives T_S,TWPA ≃ 0.75 K.
- Fig. 2c: PS gain and ΔSNR vs phase θ; total gain 42 ± 1 dB, total SNR 21.5 ± 0.5 dB at the maximum; minima near 88° and 266°.
- Fig. 2d: T_N,JPA vs θ; minimum ≈ 0.02 K; dashed line "1/2 ħω_s".
- Fig. 3a (p. 9): ΔSNR vs G_JPA. PP saturates at 4.8 ± 0.1 dB (16–24 dB); PS maximum 10.5 ± 0.1 dB at 22 dB, 10.1 ± 0.1 dB at 29 dB.
- Fig. 3b: T_N,JPA vs gain; PP ≈ 0.20 K; PS 0.01–0.04 K.
- Fig. 3c: T_S,JPA vs gain; at 0 dB ≈ 0.88 K (PP), 0.92 K (PS) ± 0.02 K; PP 0.35 K at ≥16 dB; PS 0.094 K at 22 dB, 0.105 K at 29 dB. Lines at ħω_s and ħω_s/4.
- Text values (pp. 7–8): T_N,TWPA ≈ 700 mK, gain ∼20 dB, T_S,TWPA ≈ 900 mK; γ = 0.22κ; PP T_N 200 ± 54 mK (0.71 photons); PS T_N 17 ± 12 mK (0.06 photons); PS T_S 94 ± 12 mK, of which ≈89 mK quantum plus JPA and ∼5 mK later chain.

## 4. Methods

- Sample: one SQUID-terminated quarter-wave JPA (VTT SWAPS), flux pumped, 3WM, reflection with circulator; one VTT TWPA after it. Abstract, methods, results and conclusion all refer to this one JPA–TWPA pair; all figures show data for it.
- Signal and pumps from one Anapico APMS12G-4; stated relative phase stability 3 mrad over 5 h.
- Calibration (p. 5 and footnote): mixing-chamber heating, Y-factor, 500 mK cold and 1 K hot load, 1 MHz bandwidth, 100 averages; ∼10 K "referred to the JPA input"; estimated uncertainty ±1 dB.
- ΔSNR and gain measured with a spectrum analyzer; T_N from Eq. 12; T_S from Eq. 11.
- γ from a complex circle fit.
- Unstated: how ΔSNR is defined and measured in PS mode (bandwidth, tone frequency, detector); how the ±53, ±54, ±12 mK uncertainties were obtained; which T_Q and T_S enter Eq. 12 for PS; Y-factor raw data; number of repetitions; γ fit data; flux-tuning data.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. PP: near-quantum-limited, T_S = 351 ± 53 mK (abstract). Tier 2.
2. PS: minimum T_S = 94 ± 12 mK (abstract, conclusion). Tier 2 (set in Phase 7): below the 144 mK of Eq. 11, but above the 72 mK single-quadrature vacuum of p. 4.
3. PS T_S well below the 288 mK SQL (abstract). Tier 2.
4. PS T_N = 17 ± 12 mK (conclusion). Tier 2.
5. "Nearly noiseless operation" (title). Tier 2.
6. Cascade allows direct probing of quantum devices without noise subtraction (abstract, conclusion). Tier 2.

## 8. Open questions

- Q-1: How can a system noise of 94 mK sit below T_Q = 144 mK in Eq. 11? (pp. 5, 8)
- Q-2: Which quantum term was used in Eq. 12 for PS? With 144 mK, do the quoted values follow? (p. 6)
- Q-3: Do the quoted uncertainties include the ±1 dB calibration uncertainty? (pp. 5, 7–9)
- Q-4: T_S,TWPA is 0.75 K (Fig. 2 caption) and 900 mK (text); which was used? (pp. 7–8)
- Q-5: Is 700 mK added noise "near-quantum-limited"? (pp. 7, 9)
- Q-6: Is a JPA gain–bandwidth product of 400 MHz compatible with Fig. 2a? (p. 7)
- Q-7: Does Eq. 6 use G_i = G_s as stated? (p. 3)
- Q-8: Do the cited earlier values (0.31, 0.12, 0.1 photons) match their sources? (p. 9)
- Q-9: Does Ref. 7 contain Eq. 12? (p. 6)
- Q-10: Where are data for 5.4–6.1 GHz tunability? (p. 9)
