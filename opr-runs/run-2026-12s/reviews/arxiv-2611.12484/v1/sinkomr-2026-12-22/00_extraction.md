# Extraction

## 1. Bibliographic header

- **Title:** Schottky barrier height modulation and memristive behavior in a mechanically exfoliated MoS2 flake with multiple lateral electrodes
- **Authors (as printed):** Gabriel Caballero, Ramón Bernardo-Gavito, Mariela Menghini, Daniel Granados
- **Server:** arXiv, cond-mat.mtrl-sci; arXiv:2611.12484v1, 9 Nov 2026; publicly available
- **Listing comment:** "To be published in Advanced Electronic Materials". No published version found in this run.
- **Notices:** none on https://arxiv.org/abs/2611.12484v1 (no withdrawal, no ancillary files)

## 2. Abstract

"Van de Waals materials possess great potential as core active materials for novel electronics, optoelectronics, and sensing applications. In particular, transition metal dichalcogenides (TMDs) and other low-dimensional materials, such as hexagonal boron nitride and binary oxides exhibit memristive behavior, making them attractive candidates as building blocks for resistive memories and neuromorphic computing devices. In this work, we investigate two-terminal lateral memristors based on mechanically exfoliated few layer MoS2 flakes. We study the influence of the Schottky barrier height (SBH) as a function of the contact area. We report different SBHs from 60 meV up to 208 meV in the same MoS2 flake and analyze the effect of the SBH in the memristive-like J − VDS curves and the observed nonvolatile/volatile resistance switching. Our results highlight the importance of contact engineering to obtain different memristive properties in MoS2 -based devices."

The listing abstract has the same content (spelling "non-volatile", TeX markup).

## 3. Figures, tables, equations

| Item | p. | Shows | Values that claims rest on |
|---|---|---|---|
| Table 1 | 1 | Literature SBHs | Ti/MoS2 50, 95, 250; Au/MoS2 55, 150; Ti/TiO2 107; Au/TiO2 212 meV |
| Eq. 1 | 1 | qΦB = W_metal − χ | |
| Fig. 1a,c | 2 | Micrograph; geometry | L 5.1 µm; W 4.3 / 2.5 / 1.4 µm; area 21.93 / 12.75 / 7.14 µm²; d 1.5 µm |
| Fig. 1b | 2 | AFM step | 3.92 ± 0.2 nm |
| Fig. 1d | 2 | Raman, PL | E2g ≈383.7, A1g ≈404.8 (±0.5) cm⁻¹ read from the plot; text 383.83 and 406. PL A 1.84, B 1.98 eV; B/A peak height ≈0.8 |
| Eq. 2 | 2 | Thermionic emission | exponent printed as −q(−ΦB − √(qE/4πε))/kT |
| Fig. 2a | 3 | J–V, ±2 V | at −2 / +2 V (±15%): A 3.9e3 / 5.0e3; B 5.2e4 / 7.8e4; C 1.7e5 / 1.8e5 A/m² |
| Fig. 2b | 3 | Device B J–V, 280–100 K | at −2 V: 280 K 5.2e4, 270 K 2.8e4, 100 K 2.9e2 A/m²; current zero moves to ≈−0.3 V at 100 K |
| Fig. 2c | 3 | ln(J/T²) vs 1000/T, B, V<0 | points start at 1000/T ≈ 3.7 (270 K); −2 V line from (3.7, −1.2) to (10, −3.5) |
| Eq. 3 | 3 | Π = α qΦB + β √E | |
| Fig. 3a,b | 4 | SBH vs area | V<0: A 208.5 ± 6, B 63.6, C 63 meV; V>0: A 128.4, B 109, C 68.7 meV |
| Fig. 3c | 4 | Poisson–Boltzmann bands | ideal Ti/MoS2 413.3 meV; channel flat at ≈0.11 eV above E_F |
| Fig. 4a–c | 6 | 50 sweeps to ±15 V | hysteresis; current minimum ≈ −2 V (A), ≈ −0.5 V (B), 0 V (C) |
| Eq. 4, Fig. 4d,e | 4, 6 | Symmetry ratio | at 15 V: A ≈50 (LRS), ≈51 (HRS); B LRS ≈7; B HRS peaks ≈13.6 near 8 V, ≈7 at 15 V; C 0.75–1 |
| Eq. 5, Fig. 4f | 5, 6 | Switching window at +2 V | A 17–29 (≈22–28 early, ≈17–21 late); B 7–9; C 1.1–2.3; 49 points |

## 4. Methods

- One natural-crystal MoS2 flake; PDMS dry transfer onto 290 nm SiO2 on n++ Si; e-beam lithography, Ti(5 nm)/Au(50 nm); optical lithography Ti/Au(80 nm) (p. 6).
- Samples: abstract "the same MoS2 flake"; results: "five different devices" measured, A, B, C shown; D (endurance) and other flakes (volatility, retention) in supplement or "not shown"; conclusion "three lateral MoS2 devices". Figures 1–4 show A, B, C only.
- Low-bias: Oxford cryostat, Keithley 2450, 2-wire, ±2 V, 0.1 V steps, every 10 K (p. 6).
- Memristive sweeps: probe station, Keithley 2614B, 0 → 15 → 0 → −15 → 0 V, 50 cycles.
- SPCM, Raman/PL (488 nm), AFM and EFM descriptions (p. 6–7). No EFM result appears in the main text.
- **Unstated:** sweep rate, dwell time, voltage step for ±15 V sweeps; current compliance; ambient or vacuum; back-gate condition; ε_r and definition of E; A* or prefactor; fit voltage and temperature windows; criterion for volatile/non-volatile.

## 5. Supplementary material

Not supplied; no arXiv ancillary files; no publisher version found. Referenced and unavailable: Tables S1, S2; Figs. S1–S12.

## 6. Data and code availability

"The data supporting the findings of this study are available upon reasonable request." Simulation code: modified "eq_band_diagram"; modifications not supplied.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | SBHs from 60 to 208 meV in one flake | Abstract | 2 |
| 2 | SBH tends to increase with contact area | p. 3 | 2 |
| 3 | SBH at Ti/MoS2 is lower than the theoretical value | Conclusions | 1 |
| 4 | Non-volatile and volatile switching; type 1 and type 3 | p. 4 | 2 |
| 5 | Smaller device volatile | Conclusions | 2 |
| 6 | Non-volatility of larger devices confirmed by endurance | Conclusions | 2 |
| 7 | SBHs (and defect concentration) are the main reason for differing memristive behaviour | p. 5 | 2 |
| 8 | Contact engineering gives different memristive properties | Abstract | 2 |

## 8. Open questions

- Q-1 (p. 1–2): Is L×W the area through which current is injected in a lateral top-contact device?
- Q-2 (p. 3): Do the fitted barriers reproduce the ordering of the measured currents?
- Q-3 (p. 3): Why does Fig. 2c start at 270 K when data extend to 280 K?
- Q-4 (p. 2–3): Are the signs in Eqs. 2 and 3 as intended?
- Q-5 (p. 2): Do the Raman separation and the 3.9 nm AFM step agree on the layer number?
- Q-6 (p. 2): Is A1g at 406 cm⁻¹ (text) consistent with Fig. 1d?
- Q-7 (p. 3–4): What time-domain measurement defines volatile and non-volatile?
- Q-8 (p. 4): "10⁻⁴ A/m²" against Fig. 4b?
- Q-9 (p. 5): Does Fig. 4f drift with cycle number?
- Q-10 (p. 5): Can endurance cycling establish non-volatility?
- Q-11 (p. 4): Was any barrier measured after SET or RESET?
- Q-12 (p. 1): Does "endurance as large as 10³" agree with cited Ref. [17]?

No text addressed to a reviewer or an AI system was found.
