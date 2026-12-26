# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Two-Dimensional Nonequilibrium Spin Dynamics at Strong Spin-Orbit Bi/Bi2O3 Interfaces
- **Authors (as printed):** Roberteau D. Harris, Meghan A. Seibel, and Rakhim R. Rakhimov
- **Venue:** arXiv preprint (cond-mat.mtrl-sci), arXiv:2612.12397v2 (v1 8 Dec 2026, v2 13 Dec 2026); publicly available.
- **Notices:** none shown on https://arxiv.org/abs/2612.12397v2 (checked 2026-12-26). No ancillary files listed.

## 2. Abstract (verbatim, from the PDF)

> Under forward and backward magnetic-field scans, thermally oxidized bismuth (Bi/Bi2O3) hopper crystals exhibit both a broad ferromagnetic resonance (FMR) extending up to 7000 G and a sharp low-field microwave absorption (LFMA) drop near zero field at room temperature. Although measured on macroscopic stepped crystals, the continuous-wave X-band spectra are independent of sample orientation (0° ≤ θ ≤ 180°), confirming that the active spin dynamics are confined to an isotropic, three-dimensionally distributed network of quasi-two-dimensional (2D) Bi/Bi2O3 interfaces. Comparing forward and backward scans (0 → 7000 G → 0) cleanly separates two coexisting dissipation regimes: (i) a nonhysteretic broad FMR wing that overlaps identically on both scan directions and rises into an inflection plateau near 7000 G—characterized by a spin-orbit- broadened linewidth ΔBSOC ≳ 1.1 × 104 G and an effective Gilbert damping parameter αSOC > 1, placing the interfacial spin precession deep in the overdamped spin-orbit regime—and (ii) a scan- direction-asymmetric LFMA drop emerging exclusively during the forward scan (0 → 7000 G) at a characteristic minimum field Bmin ≈ 10–15 G that is completely absent on the backward scan (7000 G → 0). Varying the linear magnetic-field sweep rate V = dB/dt reveals a power-law scaling Bmin = 0.581 V0.734 with a critical exponent β = 0.73 ± 0.02 (R2 = 0.9918 across N = 15 sweep rates), in quantitative agreement with the theoretical 2D overdamped nonequilibrium critical exponent β = 3/4, and yields a macroscopic collective depinning relaxation timescale τrel ≈ 0.18–0.21 s. These results demonstrate how interfacial Rashba spin-orbit coupling and oxygen-vacancy defect spins govern both high-field overdamped FMR and universal 2D low-field nonequilibrium relaxation.

The arXiv listing's abstract differs only in small wording and markup (for example "confirming that active spin dynamics" for "confirming that the active spin dynamics"; "matching" for "in quantitative agreement with"; ">" for the "≳" on the linewidth).

## 3. Figures, tables, equations

Values marked "read" were digitized by this review from the images embedded in the PDF.

- **Fig. 1 (p. 3):** forward scan 0-7000 G, dP/dB, no y-axis labels or units. Read (in y-gridline units above the zero line): -0.08 at 0 G, 1.06 at 700 G, 3.90 at 3500 G, 4.53 at 5000 G, 4.75 at 6000 G, 4.85 at 7000 G (±0.03). No backward trace.
- **Fig. 2 (p. 4):** forward (red) and backward (blue), 0-700 G; no y labels; sweep rate not stated. Read: forward minimum near 21 ± 8 G; blue lies above red by 0.09-0.11 gridline units from 200 to 700 G (noise rms 0.02); total rise over 700 G is 4.6 units.
- **Fig. 3 (p. 4):** 0-100 G, three solid traces (red, green, blue) and a dotted backward trace; no legend, no rates, no y axis. Read minima: red 0.6 G, green 3.6 G, blue 11.6 G (±1 G for blue). Blue stays below the others up to 100 G.
- **Fig. 4 (p. 5):** ln B_min against ln V, 15 points, printed fit y = 0.7342x - 0.5426, R² = 0.9918. Read: ln V from 0 to 4.24, so V = 1 to about 70 G/s; B_min from 0.57 to 15.1 G.
- **Eq. (1), (2), p. 4:** ln B_min = -0.5426 + 0.7342 ln V; B_min = 0.581 V^0.734.
- **Eq. (3), p. 5:** B_min(V) from τ_rel(B) = τ0 (B/B0)^(-zν), β = 1/(1+zν); the text takes zν = 1/3, β = 3/4.
- **Eq. (4)-(6), p. 6:** LLG equation; B_infl = B_res - ΔB/√3; α = γΔB/(2πν). Stated: B_infl ≳ 7000 G, B_res > 10^4 G, ΔB ≳ 1.1×10^4 G, α ≳ 3.1.

## 4. Methods

- **Samples:** abstract: "thermally oxidized bismuth (Bi/Bi2O3) hopper crystals"; Sec. II: Sigma-Aldrich 99.99 % Bi, crystals of ~2-4 mm, extracted hot (~271 °C) into air; "Individual ... hopper crystals were mounted"; results: "a ... hopper crystal". The number of crystals measured and which crystal each figure shows are not stated.
- **Instrument:** Bruker EMX-Plus, ν ≈ 9.8 GHz, 295 K, 100 kHz modulation, modulation amplitude 1 G, 2 mW, time constant 0.01 ms (pp. 2-3).
- **Protocols:** (i) rotation 0-180°; (ii) 0→7000→0 G; (iii) N = 15 rates "spanning 1-200 G/s".
- **Unstated:** conversion time and points per scan; number of averages; how B_min was located (baseline subtraction or raw); field calibration and controller settings; how zero field was reached and magnet history before each scan; empty-resonator or unoxidized-Bi control; any structural, chemical or magnetic characterization; oxide thickness; fit uncertainty method.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data availability

"The data that support the findings of this article are not publicly available. The data are available from the authors upon reasonable request."

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Spectra are independent of sample orientation | Abstract; III | 2 |
| 2 | This confirms confinement to quasi-2D Bi/Bi2O3 interfaces | Abstract; V.1 | 3 |
| 3 | Broad FMR wing is nonhysteretic | Abstract; V.2 | 2 |
| 4 | LFMA dip only on the forward scan | Abstract; V.3 | 2 |
| 5 | Dip at characteristic B_min ≈ 10-15 G | Abstract | 2 |
| 6 | B_min = 0.581 V^0.734 | Abstract; III | 2 |
| 7 | Theoretical 2D exponent is 3/4 | Abstract; IV.A | 2 |
| 8 | Agreement establishes universal 2D nonequilibrium scaling | Abstract; V.4 | 3 |
| 9 | τ_rel ≈ 0.18-0.21 s | Abstract; V.4 | 3 |
| 10 | Forward dip is a depinning transition | III; V.3 | 3 |
| 11 | The wing is ferromagnetic resonance | Abstract | 3 |
| 12 | ΔB_SOC ≳ 1.1×10^4 G | Abstract; V.2 | 3 |
| 13 | α_SOC > 1, overdamped | Abstract; V.2 | 3 |
| 14 | Rashba coupling and vacancy spins govern both regimes | Abstract; IV.B | 3 |

## 8. Open questions

- Q-1: Do the Fig. 4 sweep rates reach the stated 200 G/s? (pp. 3, 5)
- Q-2: Is B_min/V constant across the rates? (p. 5)
- Q-3: Does the dip "vanish" at 1 G/s when Fig. 4 plots B_min there? (pp. 4, 5)
- Q-4: Where are the orientation-dependence data? (p. 3)
- Q-5: Where is the backward scan above 700 G? (pp. 3-4)
- Q-6: Do the forward and backward traces of Fig. 2 coincide? (p. 4)
- Q-7: What theory gives zν = 1/3? (p. 5)
- Q-8: Does ΔB ≳ 1.1×10^4 G follow from Eq. (5) with B_res > 10^4 G? (p. 6)
- Q-9: Is B_res > 10^4 G derived from anything? (p. 6)
- Q-10: Is 0.2 s "eight to ten orders" slower than T1 of 10^-9 to 10^-6 s? (p. 5)
- Q-11: Could field-axis lag or remanence of the magnet produce the direction and rate dependence? (p. 3)
- Q-12: Could the field-dependent microwave loss of metallic Bi produce the rising wing? (pp. 3, 6)
- Q-13: What measurement shows ferromagnetism, oxygen vacancies or Bi2O3 in these crystals? (p. 6)
- Q-14: Does reference [10] exist as cited? (p. 8)
- Text addressed to a reviewer or AI system: none found.
