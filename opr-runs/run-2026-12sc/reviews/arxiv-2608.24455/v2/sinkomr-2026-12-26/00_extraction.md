# Phase 0: Extraction

## 1. Bibliographic header

- Title: Electronic cooling of a TiW alloy normal-metal island using Nb-based superconducting tunnel junctions
- Authors: Joel Hätinen, Renan Pires Loreto, Arvind Kumar, Jani M. Taskinen, Mika Prunnila
- Preprint: arXiv:2608.24455v2 [cond-mat.mes-hall] (v1 25 Aug 2026, v2 14 Dec 2026), https://arxiv.org/abs/2608.24455v2. Publicly available.
- Notices: none found on the arXiv abstract page (opened 2026-12-26). No ancillary files. 17 pages: main text and supplement in one PDF.
- Experimental paper with new measurements, so it is in scope for this batch.

## 2. Abstract (verbatim)

"Normal-metal–insulator–superconductor (NIS) tunnel junctions enable electron thermometry and refrigeration in cryogenic and quantum microsystems. However, the limited compatibility of conventional normal-metal electrodes with established superconducting tunnel junction fabrication processes has hindered their scalable integration. Titanium tungsten (TiW), an established material in CMOS manufacturing, remains non-superconducting down to millikelvin temperatures and offers an alternative to conventional normal-metal electrodes. Here, we demonstrate electronic refrigeration and thermometry using TiW–Al–AlOx–Nb NIS tunnel junctions, in which the ultrathin Al interfacial layer facilitates the formation of the AlOx tunnel barrier. Local electron thermometry is demonstrated over a temperature range of 0.5–8.32 K, and electronic cooling of a TiW-based metallic island is achieved at bath temperatures between 0.6 and 3.5 K, with maximum absolute and relative temperature reductions of 217 mK and 27 %, respectively. Calculations using tunnel junction parameters independently extracted from current–voltage characteristics reproduce the measured voltage scale for optimum cooling. These results demonstrate the potential of TiW-based tunnel junction technology for scalable electronic refrigeration and thermometry at temperatures extending well above 1 K."

The arXiv listing abstract has the same content.

## 3. Figures, tables, equations

The figures are vector graphics. Values marked (V) were recovered from the plotted marker coordinates in the PDF (axis ticks as calibration); their reading error is of order the marker-placement precision, well below 1 %.

- **Fig. 1 (p. 3).** (a) SEM with wiring: two long cooler junctions, a small thermometer junction at the bottom, 7 nA rms 66 Hz. (b) R_ZB against T_bath, "R_T = 1239 Ohm, T_c = 8.32 K"; caption says "top junction". (V): 185 points, 0.5 K to 10.85 K; R_ZB(0.5 K) = 22.73 kΩ; jump 16.53 → 13.71 kΩ between 1.30 and 1.40 K (slope about 28 kΩ/K against 12 kΩ/K below and 8.7 kΩ/K above); monotonic below 8.3 K.
- **Fig. 2 (p. 5).** (a) T_N against V_SINIS for 29 bath temperatures. (b) δT_N,max. (c) relative cooling. (V): 27 curves with T_N(0) = 0.80–3.44 K (circles) and two, 0.60 and 0.70 K, that reach the 0.5 K calibration limit (x markers). δT in mK by T_N(0): 0.8: 175; 0.9: 168; 1.0: 180; 1.1: 184; 1.2: 163; 1.3: 125; 1.4: 56; 1.5: 123; 1.6: 198; 1.7: 217; 1.8: 199; 1.9: 165; 2.0: 192; 2.1: 95; 2.2: 111; 2.5: 75; 3.04: 81; 3.44: 24. Relative: 0.70 K: 27.9 % (x marker); 0.80 K: 21.9 %; 0.60 K: 15.9 %.
- **Fig. 3 (p. 7).** V_Opt against T_bath: data, Eq. (1) with Δ = 1.24 meV, and the numerical Dynes calculation. (V): data 0.98–1.40 mV; over 2.5–3.44 K (10 points) mean 1.23 mV, s.d. 0.07 mV; theory curve 0.97 mV at 2.50 K, 1.29 mV at 2.95 K, 1.33 mV at 3.40 K; no curve below 2.5 K.
- **Eq. (1) (p. 5):** V_Opt ≈ Δ/e − 0.66 k_B T_N/e. **Eq. (2) (p. 6):** Dynes density of states. **Eq. (S3), (S4) (pp. 14, 15):** tunnelling current and heat current.
- **Fig. S1 (p. 13).** Nominal dimensions: island 3.8 µm × 16 µm, cooler junction width 1.0 µm, length 12.4 µm, end features 0.8 µm; cross-section.
- **Fig. S2 (p. 14).** Sheet resistance: TiW(100)/Al(7) resistive to 0.3 K, plateau 6.49 Ω/sq (V), text says "approx. 6.4"; Nb/Al superconducting at 8.63 K. Legend says Nb (100 nm), text says Nb (150 nm).
- **Table S1 (p. 15).** Left: R_T 35.47 Ω, Δ 1.235 meV, γ 0.0750; right: 34.82 Ω, 1.145 meV, 0.157 (Fit 1; Fit 2 nearly equal).
- **Fig. S3 (p. 16).** Cooler-junction IVs at 1.5 K with both fits.

## 4. Methods as stated

- One device. Base electrode 100 nm sputtered TiW + 7 nm Al, oxidized; 50 nm Nb counter-electrode; wiring 100 nm Nb + 20 nm Al; side-wall spacer process (p. 4, S1).
- Junction resistance-area 450–500 Ω µm² "for the cooler and thermometer junctions" (p. 4).
- Filtered ³He adsorption cryostat; T_bath from RuOx and Cernox thermometers (p. 4).
- Thermometer: zero-bias resistance, 7 nA rms at 66 Hz, lock-in; calibration against T_bath by linear interpolation (p. 4).
- Cooling: current bias through the SINIS pair, voltage by preamplifier and multimeter (p. 4).
- Cooler junction IVs "measured independently at a bath temperature of 1.5 K", fitted with Eq. (S3) (S3).
- Model: Eq. (S4) for each junction with series-current voltage division, T_bath = T_N = T_S, parameters temperature-independent (S4).
- Left unstated: thermometer and cooler junction areas; number of devices and cooldowns; sweep direction, number of sweeps, averaging; uncertainty of any temperature; calibration point spacing and stability; how V_Opt was located in each curve; how the single-junction IVs were wired; negative-bias cooling data.

## 5. Supplementary material

S1–S4 supplied in the same PDF. Nothing referred to is missing.

## 6. Data and code

"available from the corresponding author upon reasonable request" (p. 9). Code: not mentioned.

## 7. Headline claims

1. TiW(-Al) works as the normal metal in NIS junctions with AlOx and Nb (abstract; tier 2).
2. Local electron thermometry over 0.5–8.32 K (abstract, summary; tier 2).
3. Cooling at bath temperatures 0.6–3.5 K (abstract, summary; tier 2).
4. Maximum absolute reduction 217 mK (abstract, summary; tier 2).
5. Maximum relative reduction 27 % (abstract, summary; tier 2).
6. Calculations with IV-fitted parameters reproduce the voltage scale of optimum cooling (abstract, summary; tier 2).
7. Potential for scalable refrigeration and thermometry well above 1 K (abstract, summary; tier 2).

## 8. Open questions

- Q-1: Does the reduced cooling at 1.3–1.5 K survive when the 1.3–1.4 K calibration jump is allowed for? (p. 5)
- Q-2: How large are the uncertainties on T_N and δT, given the point-to-point scatter of Fig. 2b? (p. 5)
- Q-3: Is Fig. 1(b) the top or the bottom junction? Caption and body differ (pp. 3, 4).
- Q-4: Does a model that predicts no cooling at 1.5 K, its own fit temperature, explain V_Opt? (pp. 6, 7)
- Q-5: Is 450–500 Ω µm² consistent with R_T = 1239 Ω and a 0.8 µm thermometer junction? (p. 4)
- Q-6: The text gives 27 % at 0.7 K; does Fig. 2c show 27 % or 28 %? (p. 4)
- Q-7: 6.4 Ω/sq in the text against Fig. S2? Nb 150 nm in text against 100 nm in legend? (p. 14)

No text addressed to a reviewer or an AI system was found.
