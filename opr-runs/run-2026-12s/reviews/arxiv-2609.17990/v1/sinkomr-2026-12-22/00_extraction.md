# 00 Extraction

## 1. Bibliographic header

- **Title:** Experimental assessment of the Wiedemann–Franz law in thin metal films using thermoreflectance and electrical measurements
- **Authors as printed:** Zhiwei Deng, Jinlong Ma, Puqing Jiang
- **Server:** arXiv:2609.17990v1 (cond-mat.mes-hall), 16 Sep 2026; 24 pages, 6 figures. The PDF is the authors' accepted manuscript.
- **Published:** J. Appl. Phys. 140, 115101 (2026), doi:10.1063/5.0341686
- **Publicly available:** yes
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2609.17990v1); the Crossref record of the DOI lists no correction or retraction. The publisher's page returned HTTP 403 and was not read.

## 2. Abstract (as in the PDF; the arXiv listing carries the same text in LaTeX markup)

> Accurate thermal properties of metal thin films are essential for microelectronic thermal modeling and for interpreting thermoreflectance measurements when signals are sensitive to film thermal transport. In practice, film thermal conductivity is commonly inferred from electrical resistivity via the Wiedemann–Franz (WF) law with the Sommerfeld-Lorenz number 𝐿0 , neglecting phonon contributions and microstructuredependent scattering. Here, we combine square-pulsed source (SPS) thermoreflectance with van der Pauw measurements to characterize thermal and electrical transport in Al, Ti, and Ta thin films prepared by thermal evaporation, e-beam evaporation, and magnetron sputtering. SPS measurements from 80 to 300 K yield the film thermal conductivity 𝑘𝑚 and volumetric heat capacity 𝐶𝑚 , with 𝐶𝑚 agreeing with bulk values within ±8%. Compared with WF-based estimates using 𝐿0 and a modeled resistivity, 𝜌model (𝑇) = 𝜌bulk (𝑇) + 𝜌0 , 𝑘𝑚 deviates by 5–20% for Al and Ti and up to 40% for sputtered Ta at 300 K. While the smaller deviations are comparable to experimental uncertainty, the large mismatch for Ta demonstrates the limitation of applying the bulk 𝐿0 to highly resistive metal films. Apparent Lorenz numbers 𝐿app = 𝑘𝑚 𝜌meas /𝑇 from 150 to 300 K further reveal that deposition-induced disorder, grain-boundary scattering, and possible phase-related effects can modify the correlation between heat and charge transport in thin metal films. These results clarify the applicability of the WF law to deposited metal thin films and offer practical guidance for thermal modeling and thermoreflectance analysis.

## 3. Figures, tables, equations

- **Fig. 1 (p.4):** SPS setup and the two-layer model.
- **Fig. 2 (p.10):** e-beam Al waveforms at 2 kHz, 100 kHz, 2 MHz (r0 = 15 µm) and sensitivities. No curve for G.
- **Fig. 3 (p.12):** Ta waveforms at 1 kHz, 500 kHz (14.4 µm), 24 kHz (7.2 µm) and sensitivities. No curve for G.
- **Fig. 4 (p.14):** Al films: k_m, C_m, rho, L_app. **Fig. 5 (p.15):** sputtered Ti. **Fig. 6 (p.16):** sputtered Ta.
- **Table 1 (p.8):** five films, thickness 100±10, 100±10, 110±5, 140±7, 170±8 nm (thermal Al, e-beam Al, sputtered Al, Ti, Ta).
- **Table 2 (p.13):** e-beam Al k 108 [97.2, 118.8], C 2.44 [2.26, 2.62]; Ta k 8.0 [6.79, 9.20], C 2.33 [2.25, 2.41].
- **Eqs. (1)-(6) (p.5):** sensitivity definitions. **Eqs. (7)-(9) (p.17):** Mayadas-Shatzkes.

### Values read from Figs. 4-6

The figures are vector graphics. Marker centres and curve vertices were read from the PDF drawing coordinates and calibrated on the axis ticks. Reading uncertainty is about 0.5% of a linear axis span, 1-2% on log axes.

| Film | T (K) | k_m (W/mK) | dashed k_WF | rho (µΩ cm) | dashed rho_model | L_app plotted (1e-8 WΩ/K²) |
|---|---|---|---|---|---|---|
| Thermal Al | 150 | 131 | 117 | 2.4 | 3.1 | 2.08 |
| Thermal Al | 300 | 171 (293 K) | 150 | 4.9 | 4.9 | 2.68 |
| E-beam Al | 150 | 74 | 68 | 4.0 | 5.45 | 1.90 |
| E-beam Al | 300 | 108 | 101 | 7.2 | 7.1 | 2.58 |
| Sputtered Al | 150 | 36.7 | 32.4 | 10.2 | 11.5 | 2.25 |
| Sputtered Al | 300 | 58.1 | 55.2 | 13.3 | 13.2 | 2.60 |
| Ti | 150 | 7.5 | 6.9 | 52.9 | 53.5 | 2.82 |
| Ti | 300 | 13.0 | 9.0 | 81 (295 K) | about 81 | 3.56 |
| Ta | 150 | 3.7 | 2.75 | 81.7 | 133 | 1.96 |
| Ta | 300 | 8.0 | 5.2 | 139 | 140 | 3.72 |

(150 K values of k_m and k_WF are interpolated between plotted points.)

Bulk reference curves as plotted, and L = k*rho/T computed from them (not a curve in the paper):

| Bulk | T (K) | k_b (W/mK) | rho_b (µΩ cm) | k_b rho_b / T |
|---|---|---|---|---|
| Al | 150 / 300 | 248 / 237 | 1.00 / 2.73 | 1.66 / 2.16 |
| Ti | 150 / 300 | 27.0 / 21.9 | 19.6 / 47.0 | 3.53 / 3.43 |
| Ta | 150 / 300 | 58.0 / 57.7 | 6.19 / 13.49 | 2.39 / 2.60 |

Ratios, as percent of k_WF and (in brackets) of k_m, at 300 K: thermal Al +15 (13, at 293 K); e-beam Al +6.5 (6.1); sputtered Al +5.3 (5.0); Ti +45 (31); Ta +54 (35). Over 80-300 K: thermal Al +12 to +30; e-beam Al +7 to +14; sputtered Al +5 to +22; Ti -29 to +45; Ta +23 to +60.

Resistivity slopes, 150-300 K, µΩ cm/K (film / bulk): thermal Al 0.0160/0.0115 = 1.39; e-beam Al 0.0224/0.0115 = 1.94; sputtered Al 0.0213/0.0115 = 1.85; Ti 0.196/0.182 = 1.08; Ta 0.399/0.049 = 8.2.

C_m against the TPRC curve: all points within -4.1% to +0.2%; per-film means between -0.35% and -1.1%.

## 4. Methods

- Samples (Sec. II.B, Table 1): "Five metal films": Al by thermal evaporation, e-beam evaporation and magnetron sputtering; Ti and Ta by magnetron sputtering; all on fused silica. The abstract names "Al, Ti, and Ta thin films prepared by thermal evaporation, e-beam evaporation, and magnetron sputtering"; Figs. 4-6 show all five. One film of each kind.
- SPS (Sec. II.A): 458 nm pump, 785 nm probe; 80-300 K; normalized amplitude fitted by least squares with particle swarm. Fixed inputs: h (SEM, 5-10%), C_sub (TPRC, 3%), r0 (SDTR, 2%), G = 200 MW/m²K (50%).
- Electrical (Sec. II.C): van der Pauw, four In contacts, < 0.1 mA, 150-300 K; rho = R_s h.
- WF estimate: k_WF = L0 T / rho_model with rho_model = rho_bulk + rho0.
- Not stated: values of rho0 and how chosen; G at other temperatures; uncertainty budget for rho and L_app (deferred or absent); contact-placement or sheet-resistance uncertainty; thermometry of the probe station; number of repeat measurements.

## 5. Supplementary material

Referred to: S1 (SEM thickness), S2 (thermal model), S3 (uncertainty), S4 (G perturbation), S5 (validation). None supplied: no arXiv ancillary files; publisher page HTTP 403; figshare not reachable from this environment. Not obtained. The run is automated, so it could not be asked for.

## 6. Data and code availability

"Available from the corresponding author upon reasonable request"; no code statement.

## 7. Headline claims

1. SPS yields k_m and C_m of five films, 80-300 K (tier 1).
2. C_m agrees with bulk within ±8% (tier 1).
3. k_m depends strongly on deposition route (tier 1).
4. WF estimate deviates 5-20% for Al and Ti (tier 2).
5. and up to 40% for Ta at 300 K (tier 2).
6. Smaller deviations comparable to uncertainty; Ta shows limitation of bulk L0 for highly resistive films (tier 2).
7. L_app shows disorder, grain boundaries, phase modify heat-charge correlation (tier 2).
8. L_app varies with route, temperature, disorder (tier 2).
9. WF useful to 10-20% for low-resistivity weakly disordered films (tier 2).
10. Direct measurement preferable for highly resistive films (tier 1).

## 8. Open questions

- Q-1 (p.14-20): Do the Ti points in Fig. 5 agree with "5-20% for Al and Ti"?
- Q-2 (p.14): Is sputtered Al "50-60% of the bulk value"?
- Q-3 (p.16-18): Which Al films have resistivity parallel to bulk?
- Q-4 (p.14-16): What is rho0, and was it set from the film's 300 K value?
- Q-5 (p.19): Do the paper's bulk curves give L = L0?
- Q-6 (p.18): Can elastic scattering suppress L below L0?
- Q-7 (p.16): Is the Ta dρ/dT compatible with beta-Ta at about 100 µΩ cm?
- Q-8 (p.13): Why is the C_m interval narrower than the thickness uncertainty?
- Q-9 (p.14, 16): Why does C_m scatter less than thickness uncertainty?
- Q-10 (p.9, 14): Why are there resistivity points below 150 K?
- Q-11 (p.9, 14): "Lapp = Lapp + ..." and "Leff" in the Fig. 4 caption: typos?
- No text addressed to a reviewer or AI system was found.
