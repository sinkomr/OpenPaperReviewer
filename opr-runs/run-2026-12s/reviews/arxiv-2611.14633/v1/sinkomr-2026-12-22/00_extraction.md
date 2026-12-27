# Extraction

## 1. Bibliographic header

- Title: Quantum Hall Fabry–Pérot Interferometry in Monolayer WSe₂
- Authors: Himadri Chakraborti, Charles L. Tschirhart, James Fang, Saisab Bhowmik, Chengrui Yu, Shujian Cao, William Caro, Kenji Watanabe, Takashi Taniguchi, Jie Shan, Kin Fai Mak
- Server: arXiv:2611.14633v1 [cond-mat.mes-hall], submitted 10 Nov 2026. Public. 24 pages (main text, methods, supplement S1–S7).
- Notices: none found on https://arxiv.org/abs/2611.14633v1. No ancillary files; no published version found.

## 2. Abstract

"Electronic Fabry–Pérot interferometers provide a powerful probe of coherent quantum Hall edge transport, yet the presence of multiple spin and valley degrees of freedom in existing van der Waals material platforms can complicate their interpretation. Monolayer WSe₂ offers a distinct opportunity because strong spin–orbit coupling and spin–valley locking lift these degeneracies, producing intrinsically single-component Landau levels. Here we realize the first gate-defined quantum Hall Fabry-Pérot interferometer in monolayer WSe₂. By continuously tuning the cavity size in a single device, we observe robust Aharonov–Bohm (AB) interference of quantum Hall edge channels across the interferometer; the observed predominance in the AB regime is consistent with a weak bulk–edge coupling (Δ ≈ 0.034) estimated by electrostatics. Moreover, temperature and bias dependence measurements consistently yield an edge velocity v ≈ (4.9 ± 0.2) × 10⁴ m s⁻¹. Our results establish monolayer WSe₂ as a clean, flavor-resolved platform for quantum Hall interferometry and provide a foundation for future studies of single-component fractional quantum Hall states and interferometric probes of anyonic statistics in transition-metal dichalcogenides."

The arXiv listing abstract is the same apart from TeX formatting.

## 3. Figures, tables, equations

- **Fig 1** (p.3): A cross-section; B SEM of split gates (scale bar 200 nm; dashed 500 nm square); C schematic; D,E QPC conductance maps vs (V_QPC, V_TG), 12 T, 50 mK, right axis n (10¹² cm⁻²), n ≈ −0.90 ± 0.03 at V_TG = −2.1 V; F line cuts at −2.1 V: north plateaus ≈2.0, 1.0 e²/h, south ≈2.6, 1.85, 0.95, 0.77; operating dots G ≈ 0.67 (N), 0.88 (S) (± 0.02).
- **Fig 2** (p.5): A G vs V_PG 0–2.3 V, G falls from 0.24 to 0.14 e²/h. B–D windows, annotated visibility 6.3, 6.0, 8.2 %; peak spacing ≈7.9, 11.4, 12.5 mV (± 0.2). E–G G(V_PG, B), B = 11.70–12.00 T, positive slope.
- **Fig 3** (p.7): A–C G(V_PG, T); D FFT visibility vs T, 0.05–1.0 K, fit curves, v = (4.9 ± 0.2)×10⁴ m/s. At 50 mK: 2.95, 3.45, 5.8 % (± 0.1) for large, medium, small.
- **Fig 4** (p.8): A,C,E G(V_DC, V_PG); B,D,F FFT visibility and phase (plotted on −π/2…+π/2). Zero-bias visibility 3.0, 4.0, 3.1–3.2 % (± 0.1). Fit curves: exponential (grey solid), Gaussian (red dashed).
- **Table S1** (p.22): ΔB 85.7, 100, 120 mT; L 0.439, 0.407, 0.371 µm; ΔV_exp 277, 295, 296 µV; χ 0.42, 0.48, 0.53; ΔV_Gau 289, 311, 302 µV; V0 183, 173, 162 µV; E_Th 554, 589, 591 µeV; v 5.88, 5.80, 5.30 (10⁴ m/s); T0 163, 173, 174 mK.
- **Eqs 1–3** (p.10–11): thermal averaging x/sinh x, x = L/L_T, L_T = hv/(2π²k_BT), argument 2L/L_T; V0(L) = V0 exp(−2L/L_φ); f = R_dev/(R_dev + R_s).
- **Eqs 4–7** (p.11–12): asymmetric bias model, lobe envelope, exponential and Gaussian damping.
- **Eqs S1–S11**: QPC width; T from G; V0 (S4) = 2√((1−T_S)(1−T_N))/(T_N + T_S − 1) ≈ 0.63; bias energy scales.
- **Fig S1** optical micrograph; **S2** zero-field QPC plateaus, lever arm α ≈ 5.8×10⁻³, W_eff; **S3** QPC traces (same as 1F); **S4** data vs simulation with x = 0.25; **S5** exp(−2L/L_φ).

## 4. Methods

- Sample: one device (hBN 17 nm top / monolayer WSe₂ / hBN 10 nm bottom; graphite top gate; Cr/Pd 2/10 nm split gates under the bottom hBN; Ti/Pd contact gates; Pt contacts) (p.10). Sample list in abstract: "a single device"; in results: "a single device through three cavity sizes"; conclusion: "a single device". Figures show this device (Fig S1 says "an interferometer device").
- Measurement: Bluefors, base electron temperature ≈50 mK (how determined: not stated), 12 T, four-terminal voltage bias, 50 µV a.c. excitation, lock-in; G = I/V between V_A and V_B (p.10).
- Bias divider: R4p ≈ 137 kΩ, R2p ≈ 312 kΩ, f ≈ 0.44 (p.11).
- Analysis: FFT amplitude at fringe frequency divided by mean conductance (p.6, p.21).
- Unstated: FFT window, normalisation (peak or half amplitude), background removal; fit weights and free parameters of Fig 3D; how ΔB was extracted and its uncertainty; west-gate and QPC settings during the sweeps beyond "2.0 V"; lock-in frequency; a.c. excitation as applied or dropped; electron-temperature calibration; number of cool-downs.

## 5. Supplementary material

Supplied in the PDF (S1–S7). All items referred to in the main text are present.

## 6. Data and code availability

Data and code "available from the corresponding author upon reasonable request" (p.12).

## 7. Headline claims

1. First gate-defined QH Fabry–Pérot interferometer in monolayer WSe₂ (abstract) — tier 2.
2. Robust AB interference in one tunable device (abstract) — tier 2.
3. AB predominance consistent with Δ ≈ 0.034 (abstract) — tier 2.
4. Temperature and bias consistently give v ≈ (4.9 ± 0.2)×10⁴ m/s (abstract) — tier 2.
5. Compact cavities, perimeters 740–880 nm (p.2, conclusion) — tier 2.
6. Common thermal-averaging description (p.6, conclusion) — tier 2.
7. Phase-coherence length ≈300 nm (p.6, conclusion) — tier 2.
8. Bias-derived velocity and ballistic Thouless energy (p.9, conclusion) — tier 2.
9. Clean, flavor-resolved platform (abstract, conclusion) — tier 2.

## 8. Open questions

- Q-1 (p.3, 5): Do QPC transmissions of 0.65 and 0.91 reproduce the interferometer conductance of 0.14–0.24 e²/h?
- Q-2 (p.4–5): Is the number of gate-voltage fringes between windows consistent with the change in area from ΔB?
- Q-3 (p.5): What definition of visibility gives 6.3, 6.0, 8.2 %?
- Q-4 (p.6, 20–21): Where does the expression for V0 come from?
- Q-5 (p.6): Is L_T ≈ 2.4 µm at 50 mK for v = 4.9×10⁴ m/s? (Checked in Phase 7: yes, with the definition on p.6.)
- Q-6 (p.7): Do the three temperature datasets individually give one velocity?
- Q-7 (p.7–8): Are there visibility minima on both sides of zero bias, and π steps in the phase?
- Q-8 (p.3): Does n at V_TG = −2.1 V correspond to ν = −4 at 12 T?
- Q-9 (p.7, 8): Why do small-cavity visibilities at base temperature differ between Fig 3D and Fig 4F?
- Q-10 (p.5): Is there a control with one QPC fully open?
- Q-11 (p.19–20): Why does the Δ estimate omit gates below the 10 nm hBN?
- No text addressed to a reviewer or an AI system was found.
