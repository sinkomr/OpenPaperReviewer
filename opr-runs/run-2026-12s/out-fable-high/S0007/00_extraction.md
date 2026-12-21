# Phase 0: Extraction

Page numbers are PDF pages of arXiv:2611.09510v1 (19 pages: main text pp. 1–9, supplementary text pp. 10–19). Values marked "read" were measured on panels cropped from the PDF rendered at 400–600 dpi; the ± is the reading uncertainty the axis allows.

## 1. Bibliographic header

- **Title:** Superconducting Fluctuation Driven Quantum Transport in Bi2Sr2CaCu2O8+δ Thin Films
- **Authors as printed:** Sohini Guin, Naresh Shyaga, Jagadish Rajendran, Aryaman Das, Subhransu Kumar Negi, Saisab Bhowmik, Pankaj Bhardwaj, Chandni Usha, Dhavala Suri
- **Venue:** arXiv preprint, cond-mat.supr-con; the PDF is typeset as a "RESEARCH ARTICLE" with running footers "n of 20". No journal reference or DOI on the listing.
- **Identifier and version:** arXiv:2611.09510v1, submitted 6 Nov 2026. Publicly available.
- **Landing page** (https://arxiv.org/abs/2611.09510v1, opened 2026-12-21): no correction, withdrawal or retraction notice. The Comments field reads: "The Central Inferences and Figures of the paper have changed significantly compared to v1 of arXiv: 2511.00803". arXiv:2511.00803 is listed under a different title ("Time Reversal Symmetry Broken Electronic Phases in Thin Films of Bi2Sr2CaCu2O8+δ"); its own comment reads "Central conclusions/inferences of the paper have changed significantly". That earlier preprint was not read; this review is of 2611.09510v1 only.
- **Ancillary files:** none on the listing. The supplementary text is bound into the PDF (pp. 10–19). The main text names the supporting file as "SuppMat.docx".

## 2. Abstract

In the paper (p. 1), verbatim (the doubled first letter is as printed):

> SSuperconducting fluctuations (SF), arising from Cooper-pair-driven interactions and electron-electron interactions within the transition regime, can dominate the magnetoconductance (MC) of superconducting thin films near their transition temperature. In some systems, this fluctuation-dominated regime is preceded by a narrow window in which quantum interference effects are manifested as weak antilocalization (WAL) or weak localization (WL). Here, we report magnetotransport measurements on thin films of the high-temperature superconductor Bi2Sr2CaCu2O8+δ (BSCCO) that establish SF as the dominant mechanism governing MC across the transition regime. In the narrow temperature window well above Tc where SF does not exist, a cusp in MC can be attributed to WAL-like signature well described by the Hikami–Larkin–Nagaoka (HLN) framework. Closer to the transition (TBKT), we observe signatures consistent with Berezinskii–Kosterlitz–Thouless (BKT) correlations, underscoring that the dominant physics is set by collective, pairing-driven behavior rather than single-particle quantum interference. Measurements on non-superconducting control samples show no WAL-like features, indicating that the WAL over narrow temperature window, emerges only in conjunction with superconducting fluctuations. Hall measurements further reveal a concomitant sign reversal of the dominant carrier response, pointing to a substantial reorganization of transverse transport coincident with the onset of superconductivity. Together, these observations establish that magnetotransport in BSCCO thin films near the superconducting transition is primarily governed by superconducting-fluctuation and vortex-dynamics physics, with quantum interference playing at most a subordinate, non-universal role confined to a narrow precursor regime. Our results motivate theoretical treatments that prioritize the interplay between superconducting correlations and collective pairing excitations over quasiparticle interference in describing quantum-coherent transport in cuprate superconductors.

On the arXiv listing the abstract is the same text up to "…establish that magnetotransport in BSCCO thin film." and stops there: the listing version is cut off in mid-sentence and lacks the last sentence and a half.

## 3. Figures, tables and equations

**Eqs. (1)–(6), pp. 2–3.** Model for R(T) above Tc: G = G_normal + ΔG_AL + ΔG_MT + ΔG_DOS, with G_normal = 1/(R0 + A·T), ΔG_AL = A_AL/ln(T/Tc), ΔG_MT = A_MT·ln(kB·T·τφ/ħ), ΔG_DOS = A_DOS·ln[|ln(T/Tc)|/|ln(kB·Tc·τ/ħ)|]. Free quantities: Tc, A_AL, A_MT, A_DOS, τ, τφ (R0 and A from a separate linear fit).

**Eq. (7), p. 3.** Halperin–Nelson form R = A·exp(−b/√(T/T_BKT − 1)).

**Eq. (8)–(9), p. 4.** ΔG = ΔG_SF + ΔG_WAL; HLN form ΔG_WAL = −(α′e²/πh)[ln(h/(8πBe·lφ²)) − Ψ(1/2 + h/(8πBe·lφ²))].

**Eqs. (10)–(18), pp. 5–6.** AL and MT magnetoconductance; B_SF = ħ/(4eDτ_GL); τ_GL = πħ/(8kB·T·ln(T/Tc)); D = (π/2γ)·kB·Tc/(e·Bc2(0)), γ = 1.78; G1 = C·β_LdS, β_LdS = π²/(4(ε − δ)), "in the limit ε ≪ 1"; C "an additional fitting coefficient introduced to improve the agreement"; lφ = √(D·τφ).

**Fig. 1, p. 3 (sample B18).**
- (a) Crystal-structure drawing; cross-sectional TEM image (5 nm bar); optical image of the scribed Hall cross (2 mm bar). No channel length or width is stated anywhere.
- (b) XRD, 2θ = 20–80°, peaks labelled (008), (0010), (119), STO, (319).
- (d) R(T), 62–100 K. Read: R(100 K) ≈ 222 ± 3 Ω; R(80 K) ≈ 137 ± 3 Ω; R(79 K) ≈ 116 ± 3 Ω; R(76.2 K) ≈ 35–40 Ω; R falls to the axis (< ~2 Ω) near 72 K. "SF Fit" line drawn 78–100 K; "BKT Fit" line drawn ≈ 68–78 K. The arrow labelled T_BKT points at 71.7 ± 0.5 K. Caption: "thickness t = 35 nm".
- Text values, p. 3–4: SF fit "over 78–88 K" gives "Tc = 76.19 K", "τ = 2.83 × 10−15 s", "τφ = 2.06 × 10−9 s"; "transport in the range 78–100 K is governed primarily by SF"; HN fit "over ≈ 68–78 K yields T_BKT = 66.85 K".
- (e) log–log I–V. Left panel colour bar 65.0–68.5 K, I ≈ 0.1–2.6 mA; right panel colour bar 72–79 K, I = 0.08–1 mA. Caption gives 65.5–69 K and 71–80 K. Left panel: curves bend upward over the whole range; the black fit lines cover only I ≈ 1.3–2.6 mA (about 0.3 decade), the steepest part. Right panel, top curve: V ≈ 5 × 10⁻² V at 1 mA (± 15%), i.e. V/I ≈ 50 Ω.
- (f) α(T), 20 points from 64.5 to 80 K, no error bars. α = 3 crossing at ≈ 66 K; α ≈ 2.15 at 69 K, 1.5 at 72 K, 1.1 at 76 K, 1.02 at 80 K. Text: "T_BKT^α ≈ 66.06 K"; "α ≈ 1 for T > 77 K".

**Fig. 2, p. 5 (sample B08D).**
- (a) R(B)/R(2 T) for T ≈ 30–75 K.
- (b)–(d) ΔG(B) with "SF" fits, fit range ±0.8 T. Panel labels: 68.0 K, T/Tc = 1.021, lφ = 277.81 nm, ΔG to −11.5 mS; 72.0 K, T/Tc = 1.082, lφ = 135.69 nm, ΔG to −3 mS; 78.0 K, T/Tc = 1.166, lφ = 28.00 nm, ΔG to −38 µS at 0.8 T.
- (e) 80 K: T/Tc = 1.195, HLN fit α′ = 3.76, lφ = 21.9 nm; ΔG ≈ −6.7 µS at 0.8 T; the SF curve misses the data.
- (f) 82 K: T/Tc = 1.233, α′ = 0.85, lφ = 27.5 nm; ΔG ≈ −2.65 µS at 0.8 T. (g) 90 K: T/Tc = 1.353, α′ = 0.15, lφ = 34.8 nm; ΔG ≈ −0.82 µS at 0.8 T. Magenta dashed curve: −B² comparison.
- (h) R(T) 20–100 K with shaded regimes: SC (< 40 K), BKT (40–66.5 K), SF (66.5–80 K), WAL (80–90 K), NM (> 90 K). Read: R(100 K) = 266 ± 3 Ω; R(90 K) = 255 ± 3 Ω; R(82 K) = 234 ± 3 Ω; R(80 K) = 225 ± 3 Ω; R(72 K) ≈ 88 ± 5 Ω; R(68 K) ≈ 46 ± 5 Ω; R at the "Tc" arrow (66.5 K) ≈ 35 ± 5 Ω. The spacing of the data points changes at 80 K.
- Text values, pp. 4–6: "Tc ≈ 66.5 K"; "lφ ≈ 277 nm" at 68 K (p. 4) and "approximately 278 nm at 68 K" (p. 6); "τ ≈ 1.8 × 10−15 s", "τφ ≈ 2.4 × 10−10 s" "extracted from the R(T) analysis" (p. 4); τφ from MC "from approximately 4 × 10−11 s to 4 × 10−10 s"; D "constrained to the range of 10−4–10−6 m2/s"; Hc2(0) "in the range of 50 and 150 T"; "T_BKT ≈ 39.9 K (see SI)"; prefactor "0.85 at 82 K, 0.15 at 90 K".

**Fig. 3, p. 6 (sample B08D).** (a) R_xy(B) to ±1.9 T, colour bar 25–95 K. (b) R_xy(T), 35–95 K, colour bar −1.7 to +1.7 T. Read from (b): at +1.7 T, R_xy ≈ +0.16 Ω at 95 K, crosses zero at 78 ± 1 K, minimum ≈ −0.17 Ω at 70 ± 1 K, |R_xy| < 0.02 Ω below 55 K. Read from (a) by matching curve colour to the colour bar: at +1.7 T, R_xy ≈ +0.15 Ω for 80–95 K, ≈ +0.11 Ω at ≈ 72 K, changes sign between ≈ 57 and 62 K, ≈ −0.14 to −0.16 Ω at 40–50 K, ≈ −0.05 Ω at 30 K, ≈ 0 at 25 K (colour-to-temperature reading ± 3 K).

**Fig. S1, p. 11.** (a) AFM step, B08D: 35 ± 4 nm. (b) TEM lattice image with "0.264 nm" spacing; SAED inset shows rings.

**Fig. S2, p. 12 (B18 MC).** Panels: 110 K (T/Tc = 1.444, HLN fit, "α = 0.58", ΔG to −6.5 µS at 0.75 T, visibly noisy; no lφ given); 100 K (T/Tc = 1.309, SF fit, ΔG to −0.31 mS at 1 T); 95 K (1.244, SF, −0.30 mS at 1.5 T); 90 K (1.179, SF, −0.22 mS at 1.5 T); 80 K (1.050, SF, −0.6 mS at 1.5 T); 105 K (T/Tc = 1.373, no fit, axis in mS, ΔG to −48 at 1 T with a sharp cusp). Text: "T_BKT ~ 66.15 K using the HN fit"; SF model "80-100 K"; WAL "between 100 and 110K".

**Fig. S3, p. 13 (B08D R(T)).** (a) linear fit, legend "R0 = 193.89 Ω, A = 0.7606 Ω/K"; caption range 110–300 K, text range "110-130 K"; the data fall below the line under ≈ 100 K. (b) SF fit 72–80 K, "Tc = 66.5 K". (c) HN fit drawn over 55–65 K, "T_BKT = 39.9 K"; R reaches the axis (< 0.3 Ω) near 45 K.

**Fig. S4, p. 14 (B06C).** (a) R(T) 60–100 K with "BKT Fit" drawn ≈ 78–84 K; read R(80 K) ≈ 0.6 ± 0.3 Ω, R(82 K) ≈ 2.2 ± 0.3 Ω, R(85 K) ≈ 4.7 ± 0.3 Ω, R(90 K) ≈ 6.4 ± 0.2 Ω, R(100 K) ≈ 7.4 Ω. (b)–(f) R_xx(B) at 90, 85, 82, 80, 72 K; zero-field values read 6.864, 6.318, 5.57, 4.62 and 0 Ω. No fits to these curves.

**Fig. S5, p. 15 (B59g, non-superconducting).** (a) R(T) from ≈ 1.9 kΩ at 117 K to ≈ 11.5 kΩ at ≈ 4 K. (b) R_xx(B) at 2 K only: 12 990 Ω at B = 0 falling to ≈ 12 750 Ω at ±2 T (a peak in R at zero field).

**Fig. S6, p. 16.** HLN fit at 82 K and its residual, ±0.05 µS, mirror-symmetric in B, with maxima at ±0.17 T and minima at ±0.55 T.

**Table S1, pp. 17–18.** Prior BKT and magnetoresistance work on BSCCO; includes transport studies described as "Suppressed superconducting fluctuations" (Heine et al. 1999) and "Suppressed 2D superconducting fluctuations" (Latyshev et al. 1995). "This Work" row: thickness "≈ 30 nm", year 2025.

**Table S2, p. 18.** Deposition: base pressure 1.2–4.2 × 10⁻⁷ mbar; RF power 100 W (B18, B59g, B06C), 50 W (B08D); anneal 880 °C 1 h (B18), 850 °C 1 h (B08D), 830 °C 3 h (B59g), 850 °C 3 h (B06C).

**Table S3, p. 19.** Sample / thickness (nm) / T_BKT (K) / Tc0 (K) / "Coexistence of SF and WAL": B18 / 40 / 67 / 79 / Yes; B08D / 35 / 33 / 74 / Yes; B59g / 120 / — / — / No, "Non-superconducting; shows WL at 2 K; no SC, no WAL like cusp in MC"; B06C / 100 / 78 / 82 / Yes.

## 4. Methods

As stated (pp. 7, 18):
- Films by RF sputtering on (100) SrTiO3, 5 mm × 5 mm, at room temperature; "base pressure of ≈ 10−8 mbar"; working pressure ~10⁻³ mbar, Ar 40 sccm; "RF power was maintained at 100 W"; rate 8–10 nm/min; anneal "in an oxygen atmosphere at 850 ◦C for 1 h".
- Thickness by AFM. Hall bars by mechanical scribing.
- Transport: Keithley 6221 source and 2182 nanovoltmeter in delta mode; cryogen-free system with a superconducting magnet, field out of plane. Hall signal antisymmetrized in B.
- Fits: linear normal state; six-quantity SF fit to R(T); HN fit; HLN fit over ±0.8 T; AL+MT fit with Tc, C, τφ and D free; −B² comparison over the same field range.

Sample lists, as given:
- Abstract: "thin films"; "non-superconducting control samples" (plural).
- Experimental section (p. 7): "thicknesses ranging from 35 nm to 100 nm".
- Fig. 1 caption: B18, "t = 35 nm". Fig. 2 and Fig. 3 captions: B08D.
- Table S3 (p. 19): B18 (40 nm), B08D (35 nm), B59g (120 nm), B06C (100 nm). Table S1: "≈ 30 nm".
- Data shown: B18 — R(T), I–V, α(T) (Fig. 1), MC (Fig. S2). B08D — MC, regime map, Hall (Figs. 2, 3), R(T) fits (Fig. S3), AFM (Fig. S1a). B06C — R(T) and unfitted R(B) (Fig. S4). B59g — R(T) and one R(B) curve at 2 K (Fig. S5). One non-superconducting sample is shown.

Left unstated:
- Hall-bar dimensions (channel width, voltage-probe spacing), so no sheet resistance, resistivity or sheet conductance can be formed from R or ΔG.
- Measurement currents for R(T), MC and Hall; whether I–V used pulsed or dc current; sweep rates; thermometry and its placement.
- Whether ΔG(B) was symmetrized in B (the residual in Fig. S6 is exactly even in B).
- Uncertainties on every fitted quantity (Tc, T_BKT, τ, τφ, lφ, α′, α); fit-quality measures; the fitted values of A_AL, A_MT, A_DOS, C, D and of the HN parameters A, b.
- Which samples the TEM, SAED and XRD belong to; oxygen content or doping level; number of films grown and how the four shown were chosen.
- How many cooldowns or contact pairs the data come from.

## 5. Supplementary material

Supplied (bound into the PDF): Figs. S1–S6, Tables S1–S3 and text. Every supplementary item the main text refers to ("see SI" for TEM regions, AFM, Fig. S3, T_BKT of B08D, control films) is present, except that the main text says TEM was done "over multiple regions (see SI)" and the SI shows one TEM image.

## 6. Data and code availability

Not stated: the paper has no data- or code-availability statement.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Magnetotransport measurements "establish SF as the dominant mechanism governing MC across the transition regime" | Abstract; p. 6; Conclusion | 2 |
| H2 | "In the narrow temperature window well above Tc where SF does not exist, a cusp in MC can be attributed to WAL-like signature well described by the … HLN framework" | Abstract; p. 5–6; Fig. 2f,g | 3 |
| H3 | A smooth crossover from WAL-like MC to an SF-dominated regime, with coexistence near 80 K | p. 2; p. 6; Fig. 2e,h | 2 |
| H4 | "signatures consistent with … BKT correlations": HN fit and α = 3 give T_BKT = 66.85 K and 66.06 K (B18) | Abstract; p. 3–4; Fig. 1d–f | 2 |
| H5 | The film is a quasi-two-dimensional superconductor, shown by the BKT transition | p. 4; Conclusion | 2 |
| H6 | "non-superconducting control samples show no WAL-like features, indicating that the WAL … emerges only in conjunction with superconducting fluctuations" | Abstract; p. 2; p. 5; Fig. S5 | 2 |
| H7 | Hall sign reversal "coincident with the onset of superconductivity", read as "a substantial reorganization of transverse transport" | Abstract; p. 6–7; Fig. 3 | 2 |
| H8 | MC near the transition is "primarily governed by superconducting-fluctuation and vortex-dynamics physics", quantum interference "at most a subordinate, non-universal role" | Abstract; Conclusion | 2 |
| H9 | The regime sequence is "highly reproducible across multiple samples" | pp. 12–14 (SI); Table S3 | 2 |
| H10 | The transport study of SF in BSCCO fills a gap, earlier work being spectroscopic | p. 2 | 2 |

H2 is tier 3 because weak antilocalization persisting to 82–110 K in a cuprate film would be well outside what is established for quantum-interference corrections, as the paper's own introduction says.

## 8. Open questions

- Q-1 (p. 3–4, 12, 19): Which is the T_BKT of B18 from the HN fit: 66.85 K (main text), 66.15 K (SI text), 67 K (Table S3), or ≈ 71.7 K where the arrow in Fig. 1d points?
- Q-2 (p. 6, 13, 19): For B08D, is T_BKT 39.9 K or 33 K, and is Tc 66.5 K or 74 K?
- Q-3 (p. 3, 19): Is B18 35 nm (Fig. 1 caption) or 40 nm (Table S3) thick? Does "35 nm to 100 nm" (p. 7) cover the 120 nm sample?
- Q-4 (p. 7, 18): Do the stated growth conditions (base pressure 10⁻⁸ mbar, 100 W, 850 °C for 1 h) match Table S2 for any of the samples shown?
- Q-5 (p. 3): Can τ and τφ be determined separately from Eq. (6), given how they enter Eqs. (4) and (5)?
- Q-6 (p. 3, 4): Why are two different pairs (τ = 2.83 × 10⁻¹⁵ s, τφ = 2.06 × 10⁻⁹ s; τ ≈ 1.8 × 10⁻¹⁵ s, τφ ≈ 2.4 × 10⁻¹⁰ s) both described as extracted from the R(T) analysis, and why does 2.06 × 10⁻⁹ s lie outside the stated constraint range?
- Q-7 (p. 6): Does Hc2(0) = 50–150 T correspond, through Eq. (13), to D = 10⁻⁴–10⁻⁶ m²/s?
- Q-8 (p. 5, Fig. 2e–g): Why does the fitted lφ rise with temperature (21.9, 27.5, 34.8 nm at 80, 82, 90 K), and is lφ larger than the film thickness in the window fitted with a 2D formula?
- Q-9 (p. 5): Is ΔG a sheet conductance? If not, what do α′ values mean?
- Q-10 (p. 5, 13): Does the measured R(T) in the 80–90 K window sit on the fitted normal-state line, as "SF does not exist" there would require?
- Q-11 (p. 12): Can ΔG reach −48 mS at 105 K in B18 (Fig. S2f) when the zero-field conductance is about 4.5 mS?
- Q-12 (p. 12, 5): At the same T/Tc the two fitted samples are assigned different regimes (B18: SF up to T/Tc = 1.31; B08D: WAL from 1.23). Is that reproducibility?
- Q-13 (p. 15): The only control measurement is at 2 K. Is there any control data at 80–110 K, where the WAL-like cusp is claimed?
- Q-14 (p. 6, Fig. 3): Do panels (a) and (b) of Fig. 3 give the same temperature for the Hall sign change?
- Q-15 (p. 3, Fig. 1e): Are the power-law fits taken in the low-current limit, and is Joule heating excluded in the 1.3–2.6 mA range fitted?
- Q-16 (p. 3, Fig. 1d,e): Why is V/I at the top of the I–V set (≈ 50 Ω) well below R(T) at the same nominal temperature (116–137 Ω)?
- Q-17 (p. 14, Fig. S4): Why do the zero-field resistances in the R(B) panels of B06C differ from R(T) at the same nominal temperatures?
- Q-18 (p. 16): Is the HLN residual "randomly distributed"?
- Q-19 (p. 5): Does Eq. (9), with the positive α′ reported, give the negative magnetoconductance observed?
- Q-20 (p. 2, refs): Are refs. [6] and [7] the same paper? Does ref. [24] report a WAL/WL-to-SF crossover in NbN?
- Q-21 (p. 13): The HN fit for B08D is over 55–65 K but returns T_BKT = 39.9 K, 15 K below the fitted window. How well is it determined?
- Q-22 (p. 2, 17): Is it correct that SF in BSCCO had been studied spectroscopically and not by transport, given the transport entries in Table S1 and ref. [34]?

No text addressed to a reviewer or to an AI system was found in the paper or on its listing.
