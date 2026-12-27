# Phase 0: Extraction

Page numbers are the printed page numbers: 1–15 for the main text, S1–S25 for the Supporting Information (SI). The SI is bound into the same 40-page PDF (SI page Sn is PDF page 15+n). Figures were viewed as page renders; the panels that values were read from (Figs. 3, 5; S21, S24) were rendered at 300 dpi (main) or 200 dpi (SI) and enlarged.

## 1. Bibliographic header

- **Title:** Stabilization of LaH10 with Thorium: Superconductivity in (La,Th)H10 up to 232 K near 1 Mbar
- **Authors as printed:** Dmitrii V. Semenok, Mikhail A. Volkov, Andrey V. Sadakov, Alexander T. Daniyarkhodzhaev, Alexey S. Usoltsev, Vladimir M. Pudalov, Mikhail I. Volgin, Iurii M. Nevolin, Toni Helm, Di Zhou, Viktor V. Struzhkin, Ivan A. Troyan. (Three authors marked as contributing equally.)
- **Venue / identifier:** arXiv:2611.20170 [cond-mat.supr-con; cross-list cond-mat.mtrl-sci], doi:10.48550/arXiv.2611.20170 (listed as "pending registration").
- **Version reviewed:** v1, submitted 15 Nov 2026 (PDF, 40 pages: 15 main + SI S1–S25). Retrieved 2026-12-18. Publicly available.
- **Landing-page check (opened 2026-12-18):** the arXiv abstract page shows one version (v1), no comments field, no journal reference, no ancillary files, and no correction, expression of concern or withdrawal notice.

## 2. Abstract (verbatim, from the PDF)

"Ternary lanthanum-based hydrides are among the best high-temperature superconductors. Here we show that substituting La with thorium stabilizes La(Th)H10 clathrate structure at ~1 Mbar while only minimally suppressing superconductivity. The resulting cubic (La,Th)H10 phase, synthesized from relatively air-stable La2Th, La3Th and La5Th alloys, reaches onset Tc = 232 K at 134 GPa, as confirmed by contact resistance measurements. Superconductivity was verified by two independent methods: electrical resistance and contactless radio-frequency measurements under applied magnetic fields at various pressures. Using a record-high pulsed current of 380 mA, we investigated critical phenomena in P63/mmc-(La,Th)H9 at 173 GPa, which allowed for the experimental determination of a single superconducting gap within s-wave model: Δ(0) = 37 ± 4.5 meV and 2Δ(0)/kTc = 4.9 ± 0.6. The La-Th-H system is chemically rich: in addition to the decahydride and nonahydride mentioned above, we also identified nanocrystalline I4/mmm-(La,Th)H4 (5-6 nm grain size), (La,Th)H6, as well as hP13, cF80 and A15 phases with compositions of (La,Th)H5.75-6.25 and Tc ≈ 83 K at 70-80 GPa, and a possible (La,Th)H16 polyhydride."

The arXiv listing's abstract (LaTeX markup removed) differs only in small wording: "reaches an onset Tc = 232 K" (for "reaches onset Tc"), "a single superconducting gap within the s-wave model" (for "within s-wave model"). The numbers are the same.

## 3. Figures, tables and equations

Values read off a plot carry the reading uncertainty the axis allows.

### Main text

- **Fig. 1 (p. 3).** XRD of La–Th (2:1) hydrides. (a) 126 GPa, Le Bail fit of hexagonal XH9 and cubic XH10 (λ = 0.4859 Å): XH9 a = 3.645 Å, c = 5.929 Å, V = 34.11 Å3/(La,Th); XH10 a = 5.190 Å, V = 34.95 Å3/(La,Th); two unassigned peaks marked *. (b) 2D cake. (c) 173 GPa, DAC S3, XH10 + XH9 + XH6 (λ = 0.4143 Å). (e) Unit-cell volume per (La,Th) vs P on decompression of DAC S0 (128 → ~60 GPa); XH10 volume drop and "(?)" region of decomposition at 93–95 GPa. The text (p. 3) says the XRD patterns are at "128 and 176 GPa"; the caption says 126 and 173 GPa.
- **Fig. 2 (p. 4).** (a) DAC S1, 126 GPa: XH10, XH9 and P6/mmm X3H11-x; (c) DAC S4, 180 GPa, I4/mmm-XH4, grain size 5–6 nm (Scherrer/Williamson-Hall, FWHM 0.4–0.5°; instrument FWHM(CeO2) ≈ 0.029°); (d) DAC S5, 70 GPa: hP13, cF80, A15, "distorted cubic XH10-x"; (e, f) Lenz-lens maps.
- **Fig. 3 (p. 6).**
  - (a) DAC S2 R(T): Tc(onset) = 216 K at 123 GPa and 205 K at 140 GPa (kinks; reading ±3 K). R reaches zero at about 180 K for both (±5 K); the 123 GPa curve has a plateau/step at about 185 K. Inset: residual resistance, scatter ±60 µΩ.
  - (b) DAC S3, 173 GPa, 0 to 16 T, 0.1 mA: R50% = 206 K (0 T) → 179 K (16 T) (±2 K); "small step at 190 K" attributed to XH9; R at 230 K ≈ 0.46 Ω; transition spans roughly 170–230 K.
  - (c) V–I curves of the "(La,Th)H9 bridge" at 10–90 K, up to 0.385 A; Ic(10 K) ≈ 0.385 A, Ic(20–30 K) ≈ 0.356–0.358 A, Ic(90 K) ≈ 0.286 A (±0.003 A); voltage jumps to 0.01–0.06 V at Ic.
  - (d) Jc(T): plateau ≈ 1.95×10^10 A/m2 below 30 K, ≈ 1.55×10^10 at 90 K (±0.05×10^10), tail to ~186 K; single-gap curve (2Δ(0)/kTc = 4.9, Δ(0) = 37 ± 4.5 meV) and two-gap curve (2ΔL/kTc = 4.6, 2ΔS/kTc = 1.3), the latter nearer the data. Caption: cross-section 2×7 µm2. Dividing the Ic of panel (c) by the Jc of panel (d) gives 18.2 µm2 at 20 K and 18.5 µm2 at 90 K (calculation: `calc/checks.py` in the work folder), against 14 µm2 stated here and "less than 1.5×7 µm2" in the SI (p. S3).
  - Text values (p. 5–7): RSC ≈ 15 µΩ; dTc/dB = −1.65 K/T; ξ(0) = 1.65 nm (H10), 2.73 nm (H9); "Expected Bc2(0) = 100–120 Tesla"; TD = 1300 K, ωlog ≈ 0.827 TD = 1075 K, λ ≈ 2.45 (173 GPa, DAC S3, Allen–Dynes inversion, µ* = 0.1); λDFT = 2.17–2.55; Tc(offset) = 175 ± 2 K; Δ(0) = 37 ± 4.5 meV; 2Δ(0)/kTc = 4.9 ± 0.6; ΔC/C = 0.8 ± 0.1; λL(0) ≤ 220 ± 20 nm; κ(0) ≤ 80; vF = 4.8×10^5 m/s; two-gap fit: 2Δ(0)L/kTc = 4.6 ± 0.6, ΔCL/CL = 0.9 ± 0.3, 2Δ(0)S/kTc = 1.3 ± 0.3, ΔCS/CS = 0.2 ± 0.1, α = 0.9 ± 0.2.
- **Eq. 1 (p. 7)** Carbotte interpolation for 2Δ(0)/kBTc from Tc and ωlog; text: gives Δ(0) = 36–41 meV for (La,Th)H9 and 41 meV for H3S.
- **Eq. 2 (p. 7)** Bc1(0) = Φ0/(4πλL²)(0.497 + ln(λL/ξ)); text: Bc1(0) = 166 G "> Bp(0)". Recomputed with λ = 220 nm, ξ = 2.73 nm: 166 G.
- **Fig. 4 (p. 8).** RF experiments. (a–c) La2Th matrix with Lenz lens, 32 pixels of 5–7 µm; pressure map 113–123 GPa. (d) DAC SM, 123 GPa, 50 MHz transmission: small step at 203 K; large spiky features between ≈ 240 and 256 K labelled 253 K. (e) DAC S5, reflection, 1.55–4.95 MHz, anomaly at 83 K of amplitude ≈ 0.02–0.05 mV after polynomial-background subtraction. (f) 2nd harmonic, 35 MHz, 200 G: 254 K feature with ΔT = 14 K. (g) 2nd harmonic, 400 G, 195–214 K: ΔT = 17 K, signal amplitude comparable to the noise (smoothed with a 1000-point Savitzky–Golay filter). Text: Bp(0) ≈ Bmax·(Tc/2ΔT) ≈ 0.18–0.25 T (recomputed range for the stated inputs: 0.12–0.29 T, i.e. 1200–2900 G).
- **Fig. 5 (p. 10).**
  - (a) R(T) at 102, 115, 123, 132, 134, 140, 173 GPa. Onset at 134 GPa: 232 K (kink on a shoulder, reading ±3 K), zero resistance near 205 K. At 132 GPa the onset is near 207 K; at 140 GPa near 205 K; at 102 GPa the transition starts near 195 K and R reaches zero near 153 K.
  - (b) Bc2(T): R50% points at 173 GPa (1–15 T, 178–203 K) with a linear fit to Bc2(0) = 120 T; RF points (123 GPa, 0–4 T, ~198–202 K) on the same axes; "XH9 (onset)" stars at about 177, 182, 186, 190 K for 3, 2, 1, 0 T (slope ≈ 0.23 T/K, extrapolating to ≈ 44 T).
  - (c) Tc(onset) vs P, "La-Th-H" red squares at about 190 K (~102 GPa), 208 (~115), 216 (~123), 232 (~134), 205 (~140), 225 (~173) (±3 K, pressures ±5 GPa as read from the plot). The LaH10 points (open circles, from refs. 2, 7) lie at ≈ 235–250 K for 135–170 GPa. The 83 K, 81 GPa point of the text is not visible as a red square in the panel. Lines Tc = P and Tc = 2P.
  - (d) Volume per (La,Th) vs P for the experimental phases against DFT curves; XH10 experimental points lie ≈ 0.5–1 Å3 above the DFT XH10 curve.
- **Eq. 3, 4 (p. 11)** Tc = a'θD ∝ aP^α + b; and V ≈ V0(1 + PB0'/B0)^(−1/B0') → Tc = T0(1 + a''P)^d. Text: "from experimental data it follows that for the best hydride superconductors … a < 2 [K/GPa]"; "superhydrides cannot be stabilized at pressures below 70 GPa while maintaining a critical temperature well above 140 K".

### Supporting Information

- **Table S1 (S2).** Sample list: see Section 4.
- **Eq. S1–S4 (S3–S4).** Self-field Jc of a rectangular bar with 2a = width, 2b = height; superfluid density of an isotropic s-wave gap; Gross interpolation Δ(T). Ic criterion: 2 µV after offset subtraction; cross-section "determined from the geometrical parameters"; SI text (S3): "the actual cross-sectional area … is less than 1.5×7 µm2. Thus … we are coming to a lower bound for the critical current density". Pulse 10–50 µs, interval 10–50 ms; common-mode offset "of several µV" attributed to CMRR.
- **Fig. S1 (S4)** pulsed-current scheme. **Fig. S2 (S5)** EDX of La2Th film with Ga FIB residue; text (S5): the Ga value is an apparent near-surface value, volume average "does not exceed a few at.%"; La:Th "semi-quantitative (standardless)". Table S1 note gives 6–13 at.% Ga.
- **Figs. S3–S9 (S6–S9)** photographs and Raman spectra before/after laser heating (Raman line at 232–242 cm^-1 after heating; H2 vibron present in some).
- **Fig. S10 (S10)** lattice parameters vs P on decompression, DAC S0. **Figs. S11–S13 (S11–S12)** DAC SM XRD: P63/mc or P63/mmc XH6; XH10-x + P6/mmm XH16, or Fmmm XH16/XH18 + XH6; SI text (S10): the cubic phase volume is "less than expected for XH10 at this pressure by 3-4 Å [sic]", "which corresponds to the composition of XH8". **Figs. S14–S19 (S12–S16)** XRD of DAC S1 (126, 133 GPa: XH10 a = 5.186 and 5.201 Å; XH9), S4 (XH4), S5 (cF80, hP13, A15).
- **Table S2 (S16).** Cell parameters, e.g. 126 GPa: XH10 V = 34.86, XH9 V = 34.23 Å3; 173 GPa: XH10 a = 5.11 Å (V = 33.3), XH9 V = 32.8; 123 GPa: XH16 (Fmmm) V = 45.75, XH6 V = 27.45, XH10(-x) V = 31.78.
- **Fig. S20 (S17)** AC voltage of DAC S3 in 0–16 T; low-Tc phases below 75 K. **Fig. S21 (S18)** (a) three van der Pauw channels of DAC S3, Tc(onset) = 225 K, residual resistance ≈ 15 µΩ with scatter of about ±100 µΩ; (b) R(T) of S1 at 102, 115, 123, 134 GPa on a log scale, max Tc(onset) = 232 K; the 134 GPa curve has a first drop near 232 K, a step near 215 K, and reaches the 10^-5 Ω noise floor near 205 K.
- **Fig. S22 (S18).** (a) R(T) of DAC S3 at 240–300 K with a Bloch–Grüneisen fit (TD = 1300 K, λ = 2.45, ωlog ≈ 1075 K) and a deviation of the order of 0.005 Ω in 0.47 Ω (≈ 1%) at 240–250 K; (b) dR/dT, features near 240 K and strong peaks at 190–220 K.
- **Fig. S23 (S19)** Tc(onset) 195–200 K for synthesis at 102 GPa and a second panel at 123 GPa. **Table S3 (S19)** parameter table for H10 and H9 at 173 GPa: λ 2.45 / 2.55; ωlog 1075 / 707 K; Tc 225 (onset) / 190 (onset), 175 (offset); Δ(0) ≈ 51 / 37 meV; Bc2(0) 100–120 / 44 T; 2Δ/kTc ≈ 5.26 / 4.9; λL(0) 17–31 nm (H10, "Estimations based on Hall effect measurements") / 220 nm; κ 10–20 / 80; Jc 1.95×10^10 A/m2 (H9). No Hall-effect data are shown anywhere in the paper or SI.
- **Fig. S24 (S20).** (a–c) V–I curves 178 K to 10 K from two current sources (Keithley 6221A up to 0.1 A; custom booster above); (d) R(T) before and after the Ic measurements: normal-state R at 240 K falls from ≈ 0.47 to ≈ 0.30 Ω, Tc(onset) = 228 K, caption: "some degradation … due to heating and diffusion of hydrogen". 
- **Fig. S25 (S21)** pulsed-field DAC (La3Th, 132 GPa): AC voltage features at 209 K, 223 K, 238 K (2nd harmonic), ~215 K (3rd). **Fig. S26 (S22)** RF transmission of DAC SM vs field: 50% points 202 K (0 T, 75 MHz), 200 K (2 T, 10 MHz), 198.3 K (3 T, 10 MHz), 197.8 K (4 T, 10 MHz) (±0.5 K). **Fig. S27 (S22)** DAC S5 reflection at 1.55–4.95 MHz, anomaly at 83 K; panel label "70 GPa", caption "81 GPa". **Fig. S28 (S23)** broadband-noise transmission of DAC SM: drop between 193 and 213 K. **Fig. S29 (S24)** electron–phonon calculations for ordered LaThH20, LaThH18, YThH18 (180–200 GPa) and ThH9; SI text (S24): "about 185 K at 180 GPa" for LaThH20 from "coarse" k and q grids.

## 4. Methods

### Samples (p. 2, Table S1 on S2)

Eight DACs: S0, S1, S2, S3, S4, S5, SM ("matrix") and one "pulsed field DAC". Starting alloys: La2Th (S0–S4, SM), La3Th (pulsed-field DAC), La5Th (S5); arc-melted and remelted five times; mass loss ≈ 1% (S5); La:Th ratio checked by standardless EDX on the La2Th film (S5). Hydrogen source: NH3BH3 in every DAC. Laser heating: 1 µm IR fibre laser, 50–300 ms pulses; CO2 laser in S4.

| DAC | Start | Culet (µm) | Pressure (±3 GPa) | XRD phases (Table S1) | Data shown |
|---|---|---|---|---|---|
| S0 | La2Th/AB | 50 | decompression 128 → 93 GPa | XH10 + XH9 + side phases | XRD, Fig. 1e |
| S1 | La2Th/AB | 50 | 102–134 | XH10 + XH9 + hP3 X3H11 | R(T) at 102–134 GPa (Fig. 5a, S21b), XRD |
| S2 | La2Th/AB | 50 | 123, 140 | XH10 + XH9 | R(T), Fig. 3a |
| S3 | La2Th/AB | 50 | 173 | XH10 + XH9 + XH6 | R(T) in field, V–I, XRD |
| SM | La2Th(Ga)/AB | 100 | 113–123 | XH10(-x), XH6, XH16 | RF |
| pulsed-field | La3Th/AB | 50 | 137 → 132 | XH10 + XH9 + XH6 | AC voltage only (pulsed-field measurement failed) |
| S4 | La2Th/AB | 50 | 174 → 180 | bct-XH4 | XRD only |
| S5 | La5Th/AB | 75 | 70–81 | cF80, hP13, A15, fcc-XH10-x | XRD; RF reflection |

The abstract's "La2Th, La3Th and La5Th" correspond to these three alloys. The results section (p. 2) says S0 and S5 were XRD DACs, S1 and S2 100–140 GPa, S3 and S4 173–180 GPa. Samples with a resistive Tc: S1, S2, S3 and (AC voltage) the pulsed-field DAC.

### Measurements and processing (as stated)

- Pressure: scale not stated in the text; the SI mentions the diamond-edge Raman line (Fig. S8) and the H2 vibron (Figs. S3, S5); stated uncertainty ±3 GPa, with pressure "not constant" between experiments (S3).
- XRD: synchrotron (Sirius EMA beamline), λ = 0.4143, 0.4859, 0.496 Å; Le Bail refinements with Jana2006; grain size by Scherrer and Williamson–Hall; unit-cell volumes compared with VASP (PAW, PBE, 600 eV) equations of state of ordered Th-substituted La hydrides (25–50% substitution).
- Transport: van der Pauw geometry, Ta/Au electrodes, 0.1 mA DC (delta mode) or 1 mA AC at 33 Hz, cooling 0.5–1 K/min; Tc "onset" taken from a kink or dR/dT; Tc from R50% in field. Field: up to 16 T at HLD Dresden.
- Pulsed current: custom current booster (up to 0.6 A), 10–50 µs pulses, 10–50 ms intervals; Ic at 2 µV after offset subtraction; Jc from "geometrical" cross-section; fit to self-field Jc model (Talantsev–Tallon) with Gross gap interpolation.
- RF: 1.55–160 MHz transmission/reflection with one or two Lenz lenses and microcoils, lock-in detection, low-frequency modulation 19 Hz at 200–400 G for the 2nd harmonic.
- Theory: VASP EOS; Quantum ESPRESSO e–ph for ordered cells with coarse grids.

### Left unstated

- Composition of the synthesised hydrides: no EDX or other measurement of La:Th (or Ga) in any hydride; Th content per phase is not given.
- Pressure scale and the pressure position of the electrodes relative to the XRD spots; temperature calibration of the thermometers.
- Number of samples synthesised and how many gave superconducting transitions; selection of the best sample (max Tc = 232 K) from a family of 7 pressures.
- A control with pure La/LaH10 (or La–Ce) prepared in the same set-up for the Tc, stability and decomposition-pressure comparison.
- Origin of the ± on Δ(0) = 37 ± 4.5 meV and 2Δ(0)/kTc = 4.9 ± 0.6 (fit uncertainty or propagated); the Tc value used in the fit; the data window; fitting code.
- Geometry of the sample bridge (how width and thickness were measured, and how the 2 µm thickness was determined inside the cell at 173 GPa).
- RF control experiments (empty cell, normal-metal sample, non-superconducting hydride) and the sample-specific signal sizes.
- Source of the Hall-effect estimates in Table S3, and of "Bc2(0) = 44 T" for XH9 (it appears to be extrapolated from three points in Fig. 5b).
- Raw data (data are "available from the corresponding author upon reasonable request").

## 5. Supplementary material

- Supplied: the SI (S1–S25) bound in the same PDF; it contains the items the text refers to (Table S1, S3, Figs. S11–S29). No ancillary files exist on the arXiv listing.
- Missing: raw R(T), V–I and XRD files; Hall-effect data cited in Table S3; DFT input and output; the cited unpublished or preprint-only references (refs. 43, 52, 63 in the main list are given without journal).
- Text cross-references that do not point where intended: "Supporting Figure S18" for the 214 K/203 K RF signal (S18 is XRD; the RF figures are S26–S28); "La2Th sample (Figure 5a)" for the sputtered film (the film is in Fig. 4a); "Figure 29d" (S29d).

## 6. Data and code availability

"The main data supporting findings of this study are contained within the paper and the Supporting Information. Data are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

| Id | Claim (verbatim or trimmed) | Location | Tier |
|---|---|---|---|
| HL-1 | "substituting La with thorium stabilizes La(Th)H10 clathrate structure at ~1 Mbar while only minimally suppressing superconductivity" | Abstract, p. 1; Conclusions p. 11 | 2 |
| HL-2 | "reaches onset Tc = 232 K at 134 GPa, as confirmed by contact resistance measurements" | Abstract; Fig. 5a; p. 5 | 2 |
| HL-3 | "Superconductivity was verified by two independent methods … both give a consistent picture of the superconducting transition and its field dependence" | Abstract; p. 11 | 2 |
| HL-4 | "a single superconducting gap within s-wave model: Δ(0) = 37 ± 4.5 meV and 2Δ(0)/kTc = 4.9 ± 0.6" in (La,Th)H9 at 173 GPa | Abstract; p. 6; Fig. 3d | 2 |
| HL-5 | "Using a record-high pulsed current of 380 mA" | Abstract | 1 |
| HL-6 | "replacing cerium with thorium in the (La,Ce)H9-10 leads to the increase of the onset critical temperature by 20-40 K, up to at least Tc = 232 K" | p. 7 | 2 |
| HL-7 | "hP13, cF80 and A15 phases with compositions of (La,Th)H5.75-6.25 and Tc ≈ 83 K at 70-80 GPa" | Abstract; p. 8; Fig. 4e, S27 | 2 |
| HL-8 | "a possible (La,Th)H16 polyhydride", "responsible for a strong signal in RF transmission near 253 K" | Abstract; p. 8, 11 | 2 |
| HL-9 | "nanocrystalline I4/mmm-(La,Th)H4 (5-6 nm grain size)" | Abstract; p. 4; Fig. 2c | 1 |
| HL-10 | "it is still not possible to cross the line max Tc [in K] = 2P [in GPa]"; superhydrides "cannot be stabilized at pressures below 70 GPa while maintaining a critical temperature well above 140 K" | p. 10–11; Fig. 5c; Eq. 3 | 3 |
| HL-11 | La2Th and La3Th films "are air-stable for hours" so "all operations with La-Th can be performed outside a glovebox" | p. 10; p. 12 | 1 |
| HL-12 | "The decahydride persists on decompression to at least 93-95 GPa and the nonahydride to about 90 GPa." | p. 11; Fig. 1e | 1 |

## 8. Open questions

- Q-1. What fraction of Th is actually in the XH10 and XH9 lattices? No composition measurement of the hydrides is shown, and the cell volumes (Fig. 1a, S14, S15; Table S2) are said to be "very close to those of LaH10, ThH10 and ThH9" (p. 3). (p. 3, p. 9)
- Q-2. Is "stabilization … at ~1 Mbar" a statement about a lower pressure limit than LaH10 has? LaH10 is already made near 1 Mbar. The stated decomposition at 93–95 GPa is not compared with pure LaH10 in this set-up. (Abstract, p. 3)
- Q-3. Fig. 5c places the La–Th–H points (about 205–225 K at 140–173 GPa) below the LaH10 points (about 235–250 K) at the same pressures. Does "only minimally suppressing" hold across pressures or only at 134 GPa? (p. 10)
- Q-4. The Tc(P) curve is non-monotonic between neighbouring pressures (≈ 207 K at 132 GPa, 232 K at 134 GPa, 205 K at 140 GPa), within the stated ±3 GPa. Is 232 K a single sample (DAC S1) or reproduced? (Fig. 5a, p. 10)
- Q-5. Fig. 5a shows multi-step transitions; at 134 GPa the 232 K onset is a shoulder and zero resistance occurs near 205 K. What defines "onset" and what produces the 232 → 215 → 205 K sequence? (Fig. 5a, S21b)
- Q-6. The RF data are from DAC SM (123 GPa, Ga-containing start material, XH10-x + XH6 + XH16); they show features at 203 K and 253 K and no feature at 232 K. In what sense are they a second, independent confirmation of the 232 K result in DAC S1? (p. 8, 11)
- Q-7. The RF 2nd-harmonic anomaly in Fig. 4g is about the size of the noise; no control (empty cell, non-superconducting sample) is shown. What is the signal-to-noise ratio? (Fig. 4g)
- Q-8. The 253 K feature (Fig. 4d, 4f) is spiky and is attributed to XH16, whose XRD identification is ambiguous (P6/mmm XH16 or Fmmm XH16/XH18; "unexplained peaks"). Is there field dependence for the 253 K feature? (p. 8–9, S10–S11)
- Q-9. Tc ≈ 83 K at 70–81 GPa rests on one RF reflection anomaly (≈ 10^-4 of the signal) in a four-phase mixture, with no field dependence or resistance; the point is not visible in Fig. 5c. Pressure is given as 70 GPa (Fig. S27 panel), 81 GPa (caption, text) and 70–80 GPa (abstract). (p. 9, S22)
- Q-10. The gap is derived from self-field Ic(T) of a granular, multiphase bridge whose geometry is not measured; the paper says critical currents in polycrystals "are always underestimated due to intergranular barriers". How is the gap of the XH9 phase then fixed by the Ic(T) shape? (p. 6)
- Q-11. The single-gap and two-gap fits are both shown; the text says the two-gap fit is better and that degradation can also change Jc(T). Is the abstract's "single superconducting gap" supported? (p. 7, Fig. 3d, S20)
- Q-12. The cross-section is 2×7 µm2 (text, caption), "less than 1.5×7 µm2" (S3), and about 18 µm2 as implied by Ic/Jc in Fig. 3c–d. Which was used, and how does it move Δ(0) and λL(0)? (p. 6, S3)
- Q-13. "Bc1(0) = 166 Gauss > Bp(0)" while Bp(0) = 0.18–0.25 T (= 1800–2500 G) two paragraphs earlier. (p. 7–8)
- Q-14. Table S3 gives λL(0) = 17–31 nm and κ = 10–20 for H10 "based on Hall effect measurements"; no Hall data appear. (S19)
- Q-15. "Tc(offset) = 175 ± 2 K" is the Tc in 2Δ/kTc = 4.9, while Table S3 gives Tc(onset) = 190 K for XH9. With 190 K the ratio would be 4.5. Which Tc enters the ± 0.6? (p. 6, S19)
- Q-16. The Ic data were taken after temperature cycling with a documented loss of normal-state resistance (0.47 → 0.30 Ω) (Fig. S24d). In what order were temperatures measured? (S20)
- Q-17. The assignment of the zero-resistance current path to XH9 bridges between XH10 grains (Fig. 3d inset) is a proposal; the sample also contains XH10 with Tc(onset) = 225 K and XH6. What shows that the 175 K "offset" belongs to XH9? (p. 6)
- Q-18. The Bloch–Grüneisen fit (TD = 1300 K, λ = 2.45) uses a 60 K window (240–300 K) in which R(T) is almost linear; how well are TD and λ constrained, and where does ωlog = 0.827 TD come from? (p. 5, S18)
- Q-19. The "anomalies" at 238–250 K in R(T) (≈ 1% deviation from the fit) are linked to superconductivity in XH16; what excludes a fit-model artefact or a structural/other transition? (p. 5, S18)
- Q-20. Bc2(0) = 100–120 T and ξ(0) = 1.65 nm come from a linear extrapolation of R50%(B) over 178–206 K, from DAC S3 (173 GPa) and mixed with RF points at 123 GPa on one axis; the WHH value for the same slope is about 86 T. (p. 5, Fig. 5b)
- Q-21. The abstract's "record-high pulsed current of 380 mA": relative to what? (Abstract)
- Q-22. The theory says LaThH20 would have a Tc of about 185 K at 180 GPa from a coarse grid (S24), below the measured 225 K onset; ref. [14] predicted an increase of 20–30 K. Is "agreement" claimed for λ only? (p. 5, S24)
- Q-23. Eq. 3 and the "Tc = 2P" rule: the Taylor expansion is valid for P ≪ B0 (50–150 GPa), while the data used for the rule are at P ≈ B0 or higher. Is the "physical sense of the empirical rule" derived or illustrative? (p. 11)
- Q-24. Table S1 gives 6–13 at.% Ga for DAC SM; the SI text argues the volume average is "a few at.%". Is Ga present in the hydride of SM? (S2, S5)
- Q-25. Cross-reference errors: Fig. 5a cited for the La2Th film; Supporting Figure S18 cited for an RF signal; the text says XRD at 128/176 GPa and the captions say 126/173 GPa. (p. 3, 8)
- Q-26. Tc(onset) of the 173 GPa sample is 225 K (Table S3, Figs. 5a, S21a), 228 K (Fig. S24d) and about 230 K (Fig. 3b). (S18–S20)
- Q-27. Air-stability of the La–Th films "for hours" is asserted; no test (time, atmosphere, characterisation) is shown. (p. 10, 12)
- Q-28. No text addressed to a reviewer or to an AI system was found in the paper or SI.
