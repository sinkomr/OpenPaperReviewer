# Phase 0: Extraction

Page numbers are PDF pages of `arXiv:2611.09510v1` (19 pages). The main text is pp. 1–9 (the running footer reads "of 20"); the Supplementary Text follows in the same PDF, pp. 10–19. Values "read from" a figure were read from panels cropped and rendered at 300 dpi; the reading uncertainty is given.

## 1. Bibliographic header

- **Title:** Superconducting Fluctuation Driven Quantum Transport in Bi2Sr2CaCu2O8+δ Thin Films
- **Authors, as printed:** Sohini Guin, Naresh Shyaga, Jagadish Rajendran, Aryaman Das, Subhransu Kumar Negi, Saisab Bhowmik, Pankaj Bhardwaj, Chandni Usha, Dhavala Suri
- **Venue:** arXiv preprint, cond-mat.supr-con; the PDF is typeset as a "RESEARCH ARTICLE". Submitted 6 Nov 2026.
- **Identifier:** arXiv:2611.09510, version v1 reviewed (retrieved 2026-12-18 from https://arxiv.org/pdf/2611.09510v1).
- **Publicly available:** yes.
- **Notices on the arXiv listing** (https://arxiv.org/abs/2611.09510v1, read 2026-12-18): no correction, retraction, withdrawal or expression of concern. No ancillary files listed. No journal reference or DOI of a published version. The listing's Comments field reads: "The Central Inferences and Figures of the paper have changed significantly compared to v1 of arXiv:  2511.00803". This is an author comment on the listing, not a notice; this review does not use or look up the earlier entry.
- **Supplementary file named in the paper (p. 7):** "SupportingFile: SuppMat.docx". The PDF itself contains a "Supplementary Text" (pp. 10–19) with Figs. S1–S6 and Tables S1–S3. No separate file was supplied or found (see §5).

## 2. Abstract (verbatim, from the PDF, p. 1)

> Superconducting fluctuations (SF), arising from Cooper-pair-driven interactions and electron-electron interactions within the transition regime, can dominate the magnetoconductance (MC) of superconducting thin films near their transition temperature. In some systems, this fluctuation-dominated regime is preceded by a narrow window in which quantum interference effects are manifested as weak antilocalization (WAL) or weak localization (WL). Here, we report magnetotransport measurements on thin films of the high-temperature superconductor Bi2Sr2CaCu2O8+δ (BSCCO) that establish SF as the dominant mechanism governing MC across the transition regime. In the narrow temperature window well above Tc where SF does not exist, a cusp in MC can be attributed to WAL-like signature well described by the Hikami–Larkin–Nagaoka (HLN) framework. Closer to the transition (TBKT), we observe signatures consistent with Berezinskii–Kosterlitz–Thouless (BKT) correlations, underscoring that the dominant physics is set by collective, pairing-driven behavior rather than single-particle quantum interference. Measurements on non-superconducting control samples show no WAL-like features, indicating that the WAL over narrow temperature window, emerges only in conjunction with superconducting fluctuations. Hall measurements further reveal a concomitant sign reversal of the dominant carrier response, pointing to a substantial reorganization of transverse transport coincident with the onset of superconductivity. Together, these observations establish that magnetotransport in BSCCO thin films near the superconducting transition is primarily governed by superconducting-fluctuation and vortex-dynamics physics, with quantum interference playing at most a subordinate, non-universal role confined to a narrow precursor regime. Our results motivate theoretical treatments that prioritize the interplay between superconducting correlations and collective pairing excitations over quasiparticle interference in describing quantum-coherent transport in cuprate superconductors.

**The abstract on the arXiv listing differs.** It is cut off after "Together, these observations establish that magnetotransport in BSCCO thin film." and has no further sentences. The listing also writes "In the narrow temperature window well above Tc where SF does not exist" identically, and otherwise matches the PDF up to the cut.

## 3. Figures, tables and equations

### Main text

- **Eqs. (1)–(7), pp. 2–3.** Eq. (1): G(T) = G_normal + ΔG_AL + ΔG_MT + ΔG_DOS. Eq. (2): G_normal = 1/(R0 + A T). Eq. (3): ΔG_AL = A_AL / ln(T/Tc). Eq. (4): ΔG_MT = A_MT ln(k_B T τφ/ħ). Eq. (5): ΔG_DOS = A_DOS ln[ |ln(T/Tc)| / |ln(k_B Tc τ/ħ)| ]. Eq. (6): R(T) = 1/[G_normal + ΔG_AL + ΔG_MT + ΔG_DOS]. Eq. (7), Halperin–Nelson: R = A exp(−b/√(T/T_BKT − 1)). A_AL, A_MT, A_DOS are "phenomenological amplitudes absorbing the theoretical prefactors" (p. 3).
- **Fig. 1, p. 3 (sample B18; caption says t = 35 nm).** (a) 2212 unit cell, cross-sectional TEM, Hall-bar optical image (scale bar 2 mm). (b) XRD, peaks labelled (008), (0010), (119), STO, (319); read: (008) ≈ 23°, (0010) ≈ 29°, (119) ≈ 35°, STO ≈ 47°, (319) ≈ 60° (±0.5°); sample not named in the caption. (c) Hall-bar schematic. (d) R(T) with SF fit (red) and HN fit (black).
  - Read from (d): R(100 K) ≈ 222 ± 3 Ω; the arrow labelled T_BKT points at T ≈ 71.7 ± 0.5 K (axis 12.7 px/K at 300 dpi); the black HN curve spans ≈ 68–78 K.
  - Text values for B18: SF fit over 78–88 K gives Tc = 76.19 K, τ = 2.83 × 10⁻¹⁵ s, τφ = 2.06 × 10⁻⁹ s (p. 3); HN fit over ≈ 68–78 K gives T_BKT = 66.85 K (p. 4).
  - (e) V–I on log–log axes; colour bars read 65.0–68.5 K (left) and 72–79 K (right); caption says 65.5–69 K and 71–80 K. The black fit lines on the left panel cover only the high-current end (≈ 1–2.3 mA, V up to 0.1 V). (f) α(T): α = 1.02 ± 0.03 at 80 K, 3.3 ± 0.05 at 64.5 K, crosses α = 3 at T^α_BKT = 66.0 ± 0.3 K (text: ≈ 66.06 K, p. 4). The smooth α(T) rises over ≈ 15 K.
- **Eqs. (8)–(18), pp. 4–6.** Eq. (8): ΔG = ΔG_SF + ΔG_WAL. Eq. (9), HLN: ΔG_WAL = −(α′e²/πh)[ln(h/8πBeℓφ²) − Ψ(1/2 + h/8πBeℓφ²)]. Eq. (10): AL magnetoconductance with B_SF; Eq. (11) B_SF = ħ/(4eDτ_GL); Eq. (12) τ_GL = πħ/(8k_B T ln(T/Tc)); Eq. (13) D = (π/2γ)·k_B Tc/(eB_c2(0)), γ = 1.78. Eq. (14): MT magnetoconductance with G1 = C·β_LdS (Eq. 15), β_LdS = π²/(4(ε − δ)), ε = ln(T/Tc), δ = πħ/(8k_B T τφ) (Eq. 16); "C is an additional fitting coefficient introduced to improve the agreement" (p. 6). Eq. (17): ΔG_SF = ΔG_AL + ΔG_MT. Eq. (18): ℓφ = √(Dτφ).
  - Fit parameters of the SF MC model (p. 6): Tc, C, τφ, D; D "constrained to the range of 10⁻⁴–10⁻⁶ m²/s".
- **Fig. 2, p. 5 (sample B08D).** (a) R(B)/R(2 T) from −2 to +2 T, curves from ≈ 28 K to ≈ 78 K; every curve is 1 at ±2 T by construction; the highest-T curve has R(0)/R(2 T) ≈ 0.92 ± 0.01. (b–d) ΔG vs B with SF fits: 68 K (T/Tc = 1.021, ℓφ = 277.81 nm), 72 K (1.082, 135.69 nm), 78 K (1.166, 28.00 nm). Read: ΔG(0.8 T) ≈ −11.5 ± 0.3 mS at 68 K; ≈ −2.9 ± 0.1 mS at 72 K; ≈ −45 ± 2 µS at 78 K. Panel (b) and (c) y-axes are in mS, (d) in µS. (e) 80 K: SF (red), −B² (magenta) and HLN (black) fits; T/Tc = 1.195, α′ = 3.76, ℓφ = 21.9 nm; the red SF curve lies far below the data; the black HLN curve passes through the data over ±0.8 T. (f) 82 K: α′ = 0.85, ℓφ = 27.5 nm, ΔG(0.8 T) ≈ −2.65 ± 0.05 µS. (g) 90 K: α′ = 0.15, ℓφ = 34.8 nm, ΔG(0.8 T) ≈ −0.78 ± 0.03 µS. In (e)–(g) the maximum of ΔG at B = 0 is rounded (parabolic), not cusp-shaped. T/Tc labels imply Tc = 66.6, 66.5, 66.9 (B–D), 66.95, 66.5, 66.5 K for the six panels (±0.1 K).
  - (h) R(T) of B08D with regime bands: SC (≲ 40 K), BKT (40–66.6 K), SF (66.6–80 K), WAL (80–90 K), NM (> 90 K), band edges read ±1 K. T_BKT arrow at ≈ 40 K, Tc arrow at ≈ 66.5 K where R ≈ 25 ± 5 Ω; R(100 K) ≈ 265 ± 5 Ω; R(80 K) ≈ 228 ± 5 Ω.
  - Text values (pp. 5–6): "Tc ≈ 66.5 K"; τφ rises "from approximately 4 × 10⁻¹¹ s to 4 × 10⁻¹⁰ s as the temperature approaches Tc"; ℓφ "approximately 278 nm at 68 K"; T_BKT ≈ 39.9 K (see SI); WAL prefactor "0.85 at 82 K, 0.15 at 90 K" quoted as "[Fig. 2(e)]". Text on p. 4: "ℓφ ≈ 277 nm" at 68 K; "τ ≈ 1.8 × 10⁻¹⁵ s and … τφ ≈ 2.4 × 10⁻¹⁰ s extracted from the R(T) analysis" (sample not stated).
- **Fig. 3, p. 6 (sample B08D).** (a) R_xy vs B⊥ (±1.7 T), T = 25–95 K; (b) R_xy vs T at fixed B (±1.7 T). Read: |R_xy| ≤ 0.16 ± 0.01 Ω at 1.7 T; all fixed-field curves in (b) cross zero near T = 77 ± 1.5 K; extremum of opposite sign near 68 ± 2 K; R_xy → 0 below ≈ 50 K. Text: "the Hall carrier concentration changes sign from hole-like to electron-like" (p. 6).
- **Hall-signal definition, p. 7:** R_xy = [R_xy(+B) − R_xy(−B)]/2.

### Supplementary text

- **Fig. S1, p. 11.** (a) AFM line profile, step ≈ 35 nm, sample B08D. (b) TEM lattice image, d = 0.264 nm indexed as (119) of 2212; SAED inset shows rings.
- **Fig. S2, p. 12 (B18):** ΔG(B) at 110 K (HLN fit, "α = 0.58", ΔG(0.75 T) ≈ −6.5 µS, point scatter about ±1 µS), 105 K (data only; ΔG ≈ −48 mS at 1 T; first point at B = 0 and next at ±0.05 T ≈ −19 mS), 100 K (SF fit; ΔG(1 T) ≈ −0.31 mS), 95 K (−0.29 mS at 1.5 T), 90 K (−0.22 mS at 1.5 T), 80 K (−0.6 mS at 1.5 T). T/Tc labels imply Tc = 76.2–76.5 K. Text: SF dominates 80–100 K; "Above 100 K … superconducting fluctuations are absent"; a "narrow crossover region between 100 and 110 K still exhibits a low-field cusp … well described by the WAL model"; "Tc ~ 76.19 K", "T_BKT ~ 66.15 K".
- **Fig. S3, p. 13 (B08D):** (a) linear fit R0 = 193.89 Ω, A = 0.7606 Ω/K (caption: 110–300 K; text: 110–130 K); (b) SF fit over 72–80 K, Tc = 66.5 K; (c) HN fit over 55–65 K, T_BKT = 39.9 K; R ≈ 23 ± 2 Ω at 65 K.
- **Fig. S4, p. 14 (B06C):** (a) R(T), R_N ≈ 7 Ω at 100 K, zero resistance below ≈ 78 K, HN fit curve over ≈ 78–84 K. (b–f) R_xx(B) at 90, 85, 82, 80, 72 K; R(B = 0) = 6.864 Ω (90 K), 6.32 Ω (85 K), 5.57 Ω (82 K), 4.6 Ω (80 K), ≈ 0 Ω (72 K). From (a), R(T) at 80, 82, 85, 90 K reads ≈ 0.4 ± 0.3, 2.3 ± 0.3, 4.1 ± 0.3, 6.5 ± 0.3 Ω. No MC fits are shown.
- **Fig. S5, p. 15 (B59g):** (a) R(T) rising on cooling, ≈ 1.9 kΩ at 115 K to ≈ 11.4 kΩ at ≈ 5 K; (b) R_xx(B) at 2 K, peak at B = 0 of ≈ 12.99 kΩ falling to ≈ 12.75 kΩ at ±2 T (about −2 %), described in the text as "a pronounced low-field cusp in R(B) … a dip in the MC … weak localization (WL)". Measured at 2 K only.
- **Fig. S6, p. 16 (B08D, 82 K):** HLN fit and residual; residual amplitude ≈ 0.05 µS, mirror-symmetric in B, positive between about −0.3 and +0.4 T with a dip at 0, negative near ±0.35 T and ±0.55 T. Text: "randomly distributed about zero and does not exhibit any systematic trend".
- **Table S1, pp. 17–18:** literature table. Row 13 "This Work*", year 2025, thickness "≈ 30 nm".
- **Table S2, p. 18 (deposition):** B18: base 1.2 × 10⁻⁷ mbar, dep. 5 × 10⁻³ mbar, 100 W, 40 sccm Ar, O2 anneal 880 °C 1 h. B08D: 2.2 × 10⁻⁷, 5 × 10⁻³, 50 W, 850 °C 1 h. B59g: 1.43 × 10⁻⁷, 5 × 10⁻³, 100 W, 830 °C 3 h. B06C: 4.2 × 10⁻⁷, 5 × 10⁻³, 100 W, 850 °C 3 h. All "STO", 300 K, target–substrate ≈ 7.5 cm, O2 1 sccm.
- **Table S3, p. 19:** thickness (nm), T_BKT (K), Tc0 (K), "Coexistence of SF and WAL": B18 40, 67, 79, Yes; B08D 35, 33, 74, Yes; B59g 120, –, –, No (non-superconducting; WL at 2 K); B06C 100, 78, 82, Yes.

## 4. Methods

### Samples as stated in each place

| Where | Samples |
|---|---|
| Abstract (p. 1) | "thin films"; "non-superconducting control samples" (plural) |
| Experimental section (p. 7) | thicknesses "ranging from 35 nm to 100 nm"; RF sputtering; (100) SrTiO3, 5 mm × 5 mm; no sample names or number |
| Fig. 1 (p. 3) | B18, t = 35 nm (caption) |
| Fig. 2, 3 (pp. 5–6) | B08D (captions) |
| Fig. S1 (p. 11) | B08D, step ≈ 35 nm |
| Figs. S2–S6 (pp. 12–16) | B18 (S2); B08D (S3, S6); B06C (S4); B59g (S5) |
| Table S2 (p. 18) | B18, B08D, B59g, B06C |
| Table S3 (p. 19) | B18 (40 nm), B08D (35 nm), B59g (120 nm, control), B06C (100 nm) |
| Table S1 row 13 (p. 18) | "≈ 30 nm" |

Superconducting samples: three (B18, B08D, B06C). Non-superconducting control: one (B59g). Data shown for each: B18 — R(T), I–V, α(T) (Fig. 1), MC at six temperatures (Fig. S2, no fit parameters except α = 0.58 at 110 K); B08D — R(T), MC at 68–90 K, Hall (Figs. 2, 3, S3, S6); B06C — R(T) and raw R(B) at five temperatures only (Fig. S4); B59g — R(T) and R(B) at 2 K only (Fig. S5).

### Stated procedures and settings (with pages)

- RF sputtering from a target (not named), base pressure ≈ 10⁻⁸ mbar, ~10⁻³ mbar Ar at 40 sccm, 100 W, ≈ 8–10 nm min⁻¹, substrate at room temperature, then O2 anneal at 850 °C for 1 h (p. 7).
- Thickness by AFM (p. 7, Fig. S1). Hall bars by mechanical scribing (p. 7). Four-point Hall-bar configuration (p. 2).
- Keithley 6221 source and 2182 nanovoltmeter in delta mode; cryogen-free system with superconducting magnet, out-of-plane field (p. 7). Anti-symmetrised Hall signal (p. 7).
- Normal-state conductance from a linear fit to the high-temperature R(T) (p. 3; Fig. S3a).
- SF R(T) fit: six adjustable quantities (A_AL, A_MT, A_DOS, Tc, τ, τφ), with τ and τφ "constrained to physically reasonable ranges" (p. 3). SF MC fit: Tc, C, τφ, D, D constrained to 10⁻⁶–10⁻⁴ m²/s (p. 6). HLN fit: α′, ℓφ, over −0.8 to +0.8 T (p. 5). Quadratic comparison: one parameter a, same field interval (p. 5).
- BKT: HN fit of R(T); I–V power law V ∝ I^α from linear fits of log V vs log I; T_BKT^α where α = 3 (pp. 3–4).

### Not stated

Source and composition of the sputter target; Hall-bar length, width and voltage-contact spacing (so sheet resistance and sheet conductance cannot be computed); measuring current for R(T), R(B) and Hall; field-sweep rate and temperature stabilisation; temperature sensor and its calibration; thermal anchoring and heating limits for the I–V data; which sample the XRD (Fig. 1b) is from; any uncertainty on any fitted parameter; goodness-of-fit measures other than one residual plot; the fit windows for the MC fits in field (given only as ±0.8 T for HLN); how field-symmetrisation of R_xx was done; the number of cool-downs per sample; the origin of the "T/Tc" values (Tc per fit or fixed); sample names behind Table S1's "This work" row; what the "Tc0" of Table S3 denotes; the sample of the τ ≈ 1.8 × 10⁻¹⁵ s, τφ ≈ 2.4 × 10⁻¹⁰ s values (p. 4); the values of the fitted amplitudes A_AL, A_MT, A_DOS and C.

## 5. Supplementary material

Supplied: the "Supplementary Text" inside the arXiv PDF (pp. 10–19). Referred to by the main text and not supplied: the file "SuppMat.docx" as a separate item (the content in the PDF may be the same; this was not checked, as no separate file is on the listing); no data files, no fit-parameter tables for A_AL, A_MT, A_DOS, C, no MC data for B06C beyond raw R(B), no MC or HLN analysis of B59g beyond one R(B) at 2 K, no TEM data over "multiple regions (see SI)" (p. 2), and no R(T) behind "(refer to SI)" for the linear normal-state behaviour beyond Fig. S3a. Searched for: ancillary files on the arXiv listing (none).

## 6. Data and code availability

No data or code availability statement is given anywhere in the paper.

## 7. Headline claims

| # | Claim (verbatim, trimmed) | Location | Tier |
|---|---|---|---|
| H1 | "establish SF as the dominant mechanism governing MC across the transition regime" | Abstract; Conclusion p. 7 | 3 |
| H2 | "a cusp in MC can be attributed to WAL-like signature well described by the Hikami–Larkin–Nagaoka (HLN) framework" | Abstract; p. 5 | 2 |
| H3 | "In the narrow temperature window well above Tc where SF does not exist" | Abstract; Fig. 2h | 2 |
| H4 | "we observe signatures consistent with Berezinskii–Kosterlitz–Thouless (BKT) correlations" | Abstract; Fig. 1d–f, p. 3–4 | 2 |
| H5 | "Measurements on non-superconducting control samples show no WAL-like features" | Abstract; p. 2, p. 5; Fig. S5 | 2 |
| H6 | "Hall measurements further reveal a concomitant sign reversal of the dominant carrier response" | Abstract; Fig. 3; p. 6–7 | 2 |
| H7 | "the BSCCO thin film can be treated as a quasi two-dimensional superconductor" | p. 4; Conclusion p. 7 | 2 |
| H8 | "quantum interference playing at most a subordinate, non-universal role confined to a narrow precursor regime" | Abstract | 3 |
| H9 | "The results … are in excellent agreement with those obtained for sample B18, demonstrating … highly reproducible across different samples" | SI p. 13 | 2 |
| H10 | "Our results motivate theoretical treatments that prioritize the interplay between superconducting correlations and collective pairing excitations over quasiparticle interference" | Abstract; Conclusion | 3 |

## 8. Open questions

- Q-1 (p. 3, Fig. 1d): the T_BKT arrow on Fig. 1d points at ≈ 71.7 K, while the text gives T_BKT = 66.85 K for the same sample (B18); the SI gives 66.15 K and Table S3 gives 67 K. Which value is the fit result?
- Q-2 (p. 19): Table S3 gives for B08D T_BKT = 33 K and Tc0 = 74 K, while the text and Fig. S3 give 39.9 K and 66.5 K; for B18, 79 K vs 76.19 K. What is "Tc0", and why do the values differ?
- Q-3 (p. 3 vs Table S3): Fig. 1 caption gives t = 35 nm for B18, Table S3 gives 40 nm (35 nm is B08D); Table S1 says "≈ 30 nm" and the Methods say 35–100 nm, but B59g is 120 nm.
- Q-4 (p. 3): fitted τφ = 2.06 × 10⁻⁹ s lies above the range "~10⁻¹¹ to 10⁻⁹ s" the paper says the fit was constrained to; and p. 4 quotes τ ≈ 1.8 × 10⁻¹⁵ s and τφ ≈ 2.4 × 10⁻¹⁰ s "from the R(T) analysis". Which sample and fit?
- Q-5 (p. 6): ℓφ ≈ 278 nm at 68 K with τφ ≲ 4 × 10⁻¹⁰ s and D ≤ 10⁻⁴ m²/s: does √(Dτφ) reach 278 nm (the product allowed by the stated bounds gives ≤ 200 nm)?
- Q-6 (p. 5, Fig. 2e–g): the HLN ℓφ values rise with temperature (21.9, 27.5, 34.8 nm at 80, 82, 90 K). Is that the expected behaviour for a dephasing length, and what does α′ = 0.15–3.76 mean for a single WAL channel?
- Q-7 (p. 12, Fig. S2f): ΔG ≈ −48 mS at 105 K for B18 exceeds the sample's total conductance (G ≈ 4.5 mS); is the unit or sample right?
- Q-8 (pp. 2, 5, 15): the main text says control films "show no such cusp"; Fig. S5b shows "a pronounced low-field cusp". Over what temperature range were controls measured, and why only 2 K?
- Q-9 (p. 16): is the Fig. S6b residual random, given its mirror-symmetric, oscillating form?
- Q-10 (p. 6, Fig. 3b): the Hall sign change is at ≈ 77 K, 10 K above the stated Tc of 66.5 K; is it "in the vicinity of" the transition, and is it a change of carrier type?
- Q-11 (p. 7): the Hall-bar dimensions are not given: how were conductance (S) values compared with e²/h and with 2D AL/MT amplitudes that apply to sheet conductance?
- Q-12 (pp. 12–14): B06C (R_N ≈ 7 Ω) shows R(B = 0) at 80–85 K larger than R(T) at the same temperatures in Fig. S4a; B06C has no fits. Is it a reproduction of the B08D sequence?
- Q-13 (p. 2): the claim that SF in BSCCO have been reported "spectroscopic rather than via electronic transport [25, 26]" sits beside Ref. [34] (SF conductivity in Bi-2212 whiskers) in the same paper.
- Q-14 (pp. 3, 6): the SF R(T) fit region (78–88 K for B18, 72–80 K for B08D) lies above the fitted Tc; the HN fit window for B08D (55–65 K) lies below its fitted Tc (66.5 K) and far above T_BKT (39.9 K). How were windows chosen?
- Q-15 (p. 7): no data or code availability statement.
- Q-16 (p. 5): the paper writes α′ below unity "[Fig. 2(e)]", but the values are in Figs. 2f, g.
- Q-17: no text addressed to a reviewer or an AI system was found in the paper.
