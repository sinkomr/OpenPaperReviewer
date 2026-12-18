# Phase 0: Extraction map

Paper reviewed from the arXiv PDF (20 pages, v2) as text extracted with `pdftotext` and the figure pages rendered as images (panels cropped at 400 dpi for readings). The supplementary material was not supplied (see section 5).

## 1. Bibliographic header

- **Title:** Emergence of quantum transport in SnTe films upon structural refinement
- **Authors (as printed):** Shrinkhala Sharma, Rabindra Basnet, Thomas Parker, Afolabi Akinfaderin, Alexander Samokhvalov, Rajeswari Kolagani, Ramesh C. Budhani
- **Venue:** arXiv preprint, cond-mat.mtrl-sci (cross-list cond-mat.mes-hall)
- **Identifier:** arXiv:2610.14233, DOI 10.48550/arXiv.2610.14233
- **Version reviewed:** v2 (submitted 9 Oct 2026, revised 16 Oct 2026). Publicly available.
- **Notices:** the arXiv abstract page for v2 (opened 2026-12-18, https://arxiv.org/abs/2610.14233v2) shows no correction, expression of concern, retraction or withdrawal notice, no journal reference, and no ancillary files.

## 2. Abstract (verbatim)

Topological crystalline insulators are distinguished from the conventional Z2 topological insulators by crystalline symmetry protection of the surface states. Quantitative characterization of these states requires magneto-transport measurements from which the phase coherence length and number of independent coherent channels can be extracted. Here we report such measurements on textured thin films of SnTe grown on Bi2Te3 buffered c-plane sapphire (Al2O3) by pulsed laser ablation. A post deposition annealing protocol was implemented to control the crystallographic texture, which reveals improved crystallinity and enhanced epitaxial alignment along the [111] direction in films annealed at elevated temperatures. The higher carrier density and lower resistivity seen in films annealed at 100 oC are suggestive of Sn vacancies which act as native acceptor defects, while films annealed at 200 oC approach the 1:1 stoichiometry. The magnetoresistance of all samples at T < 10 K characterized by a cusp centered around zero-field is suggestive of weak antilocalization and interpreted in the framework of the Hikami-Larkin-Nagaoka theory in the strong spin-orbit coupling limit. At T > 20 K, the MR is small and positive, and deviates from conventional Kohler scaling. An approximate collapse of the MR curves between 50 and 250 K is obtained using an empirical temperature-dependent scaling factor, indicating that changes in the Hall-derived carrier density alone cannot account for the observed scaling behavior. These results demonstrate that post growth annealing strongly influences the interplay between stoichiometry, crystallinity, and coherent transport in SnTe thin films.

The abstract on the arXiv listing is the same as in the PDF (compared by text: one stray space differs).

## 3. Figures, tables and equations

Readings from plots were made on panels cropped at 400 dpi; the stated uncertainty is what the axis and line width allow.

**Fig. 1 (p. 4).** (a) rock-salt SnTe structure. (b) XRD ω–2θ patterns, 100/150/200 °C films, with Al2O3 (diamond) and Bi2Te3 (triangle) markers and JCPDS 08-0487 SnTe lines. (c) Raman spectra at room temperature.
- XRD: all three patterns show Al2O3 peaks at ≈20.5° and ≈41.6° (±0.2°) and a SnTe (222) peak at ≈50°. The 100 °C pattern also shows labelled peaks (006) ≈17.3°, (101) ≈22.8°, (015) ≈26.7°, (200) ≈28.5°, (220) ≈40.3°, (0015) ≈44.8° (the (006), (101), (015), (0015) are assigned to Bi2Te3 by the triangle markers; ±0.3°), a SnTe (222) peak, and unlabelled sharp peaks near 56° and 63.5°. The 150 °C pattern shows (200), (220), (222), (422). The 200 °C pattern shows only (222) besides the substrate peaks. Intensity is in arbitrary units with the three patterns offset; no normalisation is stated. Height of the (222) peak relative to the Al2O3 peak at 41.6°, read from the plot (±0.1): 100 °C ≈ 0.4, 150 °C ≈ 0.25, 200 °C ≈ 0.7 (re-read in Phase 7 from the embedded 200 ppi image: 0.42, 0.25, 0.72). The (222) peak of the 100 °C pattern is visibly broader (about 0.9° at half height, ±0.2°, 0.17° per pixel) than that of the 200 °C pattern (about 0.5°). No (111) peak (expected near 24.4° for a = 0.631 nm) is plotted or labelled. No peak widths, rocking curves or in-plane (φ) scans are reported.
- Raman: peaks labelled 77 cm⁻¹, E_TO = 91 cm⁻¹, A1 = 119.3 cm⁻¹, E_TO = 139.2 cm⁻¹, nearly identical in shape and relative intensity for all three films; reference ticks from refs [38,39] at about 77, 90, 119 and 139 cm⁻¹. Laser power is not stated.

**Fig. 2 (p. 7).** (a) ρxx(T) 2.5–300 K for the three films. (b) 200 °C film, enlarged, with inset ρxx(T) at 0.02–9 T. (c) 200 °C film, 90–170 K, data and fits to ρ = a − b ln T + γT^2.5. (d) Hall resistivity of the 200 °C film. (e) n3D(T). (f) μ(T).
- ρxx (units 10⁻⁴ Ω cm, ±0.1 from the axis): 100 °C: 3.6 at 2.5 K, 5.3 at 300 K; 150 °C: 10.4 and 13.1; 200 °C: 13.0 and 14.5. RRR from these readings: 1.48 ± 0.05, 1.26 ± 0.02, 1.12 ± 0.01 (text: 1.4, 1.25, 1.1).
- 200 °C film (Fig. 2b): ρ has a local maximum near 30 K, a minimum of about 12.6 near 115–120 K (text: near 125 K), and a rise below about 8–10 K (the inset shows about +1 % between 10 K and 5 K at 9 T).
- Fig. 2c plots the 200 °C film between 90 and 170 K on a y axis of 14.70–14.90 (10⁻⁴ Ω cm); Fig. 2b and 2a show about 12.6–12.9 over the same range.
- n3D (10²⁰ cm⁻³, ±0.05): 100 °C: 5.55 (2.5 K), 5.07 (300 K); 150 °C: 3.6 and 3.3; 200 °C: 3.0 and 2.52. μ (cm² V⁻¹ s⁻¹, ±0.3): 100 °C: 31.5 and 23.1; 150 °C: 16.7 and 14.5; 200 °C: 16.0 and 17.1. Text values agree.
- Hall ρxy of the 200 °C film ≈ 20 μΩ cm at 9 T, linear at all temperatures.

**Eq. (1) (p. 8).** HLN: ΔG = −(αe²/πh)[ψ(ħ/(4eLφ²B) + ½) − ln(ħ/(4eLφ²B))] + βB². α per channel = 0.5; N = 2α.
**Eq. (2) (p. 9).** β_q B² = −(e²/24πh)[B/(B_SO+B_e)]² + (3e²/48πh)[B/((4/3)B_SO+Bφ)]²; β_c = μ²B²; B_n = ħ/(4eL_n²); B_tr = ħ/(2eL_e²).

**Fig. 3 (p. 9).** (a–c) ΔG(B) in units e²/h, ±2 T, 2.5–10 K, data and HLN fits, for 200, 150, 100 °C. (d) Lφ(T) with power-law fits.
- ΔG at ±2 T and 2.5 K, ±0.02 e²/h: 200 °C ≈ −0.60; 150 °C ≈ −0.70; 100 °C ≈ −0.92. At ±2 T the 2.5 K trace of the 200 °C film is nearly flat (a fall of about 0.06 e²/h between 1 and 2 T).
- Lφ at 2.5 K (±3 nm): 100 °C ≈ 134; 150 °C ≈ 133; 200 °C ≈ 123. At 10 K (±3 nm): 100 °C ≈ 48; 150 °C ≈ 47; 200 °C ≈ 43. The three curves differ by less than about 5 nm above 6 K. Exponents p = 0.697 ± 0.027 (200 °C), 0.711 ± 0.023 (150 °C), 0.723 ± 0.033 (100 °C). Fit range 2.5–10 K.
- Text: Lφ = 134 nm (100 °C, 2.5 K); 123 nm at 2.5 K to 47 nm at 10 K (200 °C). Le "in the range of 8–9 nm" for all three films, B_tr ≈ 4–5 T, field range 2 T.

**Fig. 4 (p. 11).** (a) 2α(T), three films. (b) Lφ(T) and L_so(T) for the 200 °C film.
- 2α at 2.5 K (±0.03): 100 °C 3.50; 150 °C 2.84; 200 °C 2.74 (text agrees). At 10 K: 3.08, 2.24, 2.36. Point-to-point scatter of the 100 °C curve ≈ ±0.1 (for example 3.30 at 4.5 K, 3.46 at 8 K).
- (b) Lφ ≈ 120 nm at 2.4 K and ≈ 40 nm at 9.9 K (±2 nm). L_so ≈ 14.3 nm at 2.4 K falling to ≈ 11 nm at 9.9 K (±1 nm). The text gives L_so = 16.54 nm (one value, no temperature, no uncertainty).

**Fig. 5 and Table I (pp. 13–14).** MR(B) at 20–250 K for each film (a, e, i); Kohler plots MR vs H/ρ0 (b, f, j); with n_Hall(T)/n_Hall(250 K) (c, g, k); with empirical n_T (d, h, l), with power-law fits m = 1.54 (200 °C), 2.36 (150 °C), 1.42 (100 °C).
- MR at 9 T (%, ±0.03): 20 K: ≈0.33 (200 °C), ≈0.36 (150 °C), ≈0.23 (100 °C); at 250 K ≈ 0.18–0.22 (200 and 150 °C), ≈0.18 (100 °C). The log-scale panels show scatter of about a decade below about 10⁻³ % for the 100–200 K curves at low field.
- n_Hall(T)/n_Hall(250 K), from Fig. 2e: 200 °C 1.11 (20 K) to 1.0; 150 °C 1.06 to 1.0; 100 °C 1.06 to 1.0.
- Table I (n_T, 20/50/100/150/200/250 K): 200 °C: 0.6, 0.9, 1.4, 1.5, 0.95, 1; 150 °C: 0.45, 0.95, 1, 1, 1, 1; 100 °C: 1.25, 2.05, 2.55, 2.1, 1.12, 1. No uncertainties. Table I and the text describe the 250 K curve as the reference (n_T = 1 by construction).
- Supplementary-only: Fig. S1 (XPS), S2 (SEM-EDS), S3 (Hall, 150 and 100 °C; fits of the 125 K minimum), S4 (scaling attempts with shared exponent, m = 0.9, 2.1, 0.8), Note S1.

**Eq. (3) (p. 11)** MR% definition. **Eq. (4) (p. 12)** extended Kohler: MR = f(H/(n_T ρ0)).

## 4. Methods (pages in brackets)

- **Growth [p. 3].** KrF laser (248 nm) PLD; c-plane Al2O3, ultrasonic acetone/isopropanol clean, 1000 °C 4 h in oxygen anneal; 10 nm Bi2Te3 buffer deposited in situ by thermal evaporation at 0.4 Å/s ("lattice mismatch between the substrate and SnTe from approximately 6% to 2%"); target "100 % dense, melt-grown ... nominal composition of SnTe2.2 ... 99.999 %"; 3 Hz, ~2 J/cm², growth rate ≈ 0.5 Å/s, 2 mTorr argon, substrate rotated 4 Hz, target 20 Hz; deposition at room temperature, nominal thickness 50 nm, then annealed at 100, 150, 200 °C under argon; "Significant film loss" at 250 °C, complete evaporation at 300 °C.
- **Characterisation [pp. 3–4].** Rigaku SmartLab XRD; JEOL JCM-7000 SEM-EDS at 15 kV, working distance 13.8 mm; PHI Gemini XPS (Al Kα, 100 × 100 μm², 54.7° take-off, pass energy 27 eV); Horiba Raman, 532 nm, 50×; PPMS with 9 T magnet; Hall-bar patterned samples.
- **Analysis [pp. 6–12].** Single-carrier Hall analysis (n_H = 1/e|R_H|, μ_H = |R_H|/ρxx); ΔG(B) = 1/R_s(B) − 1/R_s(0) fitted to Eq. (1) with α, Bφ, β free; β_c = μ²B² from Hall mobility, β_q = β − β_c, B_SO solved from Eq. (2); L_e from Hall n and μ; power-law fit of Lφ(T); Kohler and extended-Kohler scaling; n_T chosen by collapsing each curve onto the 250 K curve over 0–9 T.
- **Samples.** One sample at each of three annealing temperatures: 100, 150, 200 °C (abstract, methods, results and conclusion give the same three). Data for all three are shown in Figs. 2a, 2e, 2f, 3, 4a, 5; Fig. 2b–d and 4b show only the 200 °C film. The conclusion names the same three. The paper does not state how many samples or Hall bars were measured per condition; no replicate is shown.
- **Left unstated:** actual film thickness after growth and after annealing (all 3D quantities use a nominal 50 nm); how thickness enters n3D and ρ; Hall-bar dimensions and contact geometry; anneal duration and ramp; how L_e was computed (formula, effective mass, dimensionality); fit procedure for Eq. (1), including the field range, weighting and parameter uncertainties; uncertainties on Lφ, 2α, L_so, p and n_T (only p has them); the field step and noise floor of MR data; Raman laser power; XRD scan parameters; EDS quantification method and uncertainty; whether the Bi2Te3 buffer was characterised alone or after the same annealing; whether any films were measured twice or after a second thermal cycle; sample count behind each figure.

## 5. Supplementary material

- **Supplied:** none. The reference list entry [42] reads "See Supplemental Material at [URL will be inserted by the publisher]".
- **Searched for:** the arXiv listing shows no ancillary files; the paper has no published version or DOI other than the arXiv-issued one.
- **Referred to in the main text and not available:** Fig. S1 (XPS), Fig. S2 (SEM-EDS), Fig. S3(a–c) (the fits of the 125 K minimum; Hall data of the 150 °C and 100 °C films), Note S1 (granular-metal fit), Fig. S4(a–f) (scaling attempts; n_T versus n_Hall).

## 6. Data and code availability

No data or code availability statement. The acknowledgement names a US Department of Defense grant.

## 7. Headline claims (with tiers)

1. Title: "Emergence of quantum transport in SnTe films upon structural refinement" (p. 1). Tier 3.
2. "improved crystallinity and enhanced epitaxial alignment along the [111] direction in films annealed at elevated temperatures" (abstract). Tier 2.
3. "The higher carrier density and lower resistivity seen in films annealed at 100 oC are suggestive of Sn vacancies ... while films annealed at 200 oC approach the 1:1 stoichiometry" (abstract). Tier 2.
4. Quantitative characterisation of the surface states: "Quantitative characterization of these states requires magneto-transport measurements ... Here we report such measurements" (abstract). Tier 2.
5. A cusp at T < 10 K "suggestive of weak antilocalization and interpreted in the framework of the Hikami-Larkin-Nagaoka theory" (abstract). Tier 1.
6. The number of coherent channels, 2α ≈ 2.7–3.5, and its dependence on annealing (Fig. 4a; conclusion). Tier 2.
7. "At T > 20 K, the MR is small and positive, and deviates from conventional Kohler scaling" (abstract). Tier 1.
8. "indicating that changes in the Hall-derived carrier density alone cannot account for the observed scaling behavior" (abstract). Tier 2.
9. "An approximate collapse of the MR curves between 50 and 250 K is obtained using an empirical temperature-dependent scaling factor" (abstract). Tier 2.
10. "These results demonstrate that post growth annealing strongly influences the interplay between stoichiometry, crystallinity, and coherent transport" (abstract). Tier 2.

## 8. Open questions

- **Q-1.** Does Eq. (1) as printed reproduce the plotted fit curves with the reported 2α and Lφ? A read of the 2.5 K curve of Fig. 3a at 0.1 T gives ΔG ≈ −0.16 e²/h, while Eq. (1) with 2α = 2.74 and Lφ = 123 nm gives about −0.31 e²/h (pp. 8–10).
- **Q-2.** How was L_e = 8–9 nm obtained for all three films, which differ in n and μ by factors of 1.8 and 2? A free-electron estimate gives about 2 nm (200 °C) to 5 nm (100 °C) (p. 10).
- **Q-3.** L_so is 16.54 nm in the text and about 11–14 nm in Fig. 4b; which is the value used, and at which temperature (pp. 10–11)?
- **Q-4.** Lφ of the 200 °C film at 10 K is 47 nm in the text, about 43 nm in Fig. 3d and about 40 nm in Fig. 4b (pp. 10, 9, 11).
- **Q-5.** The ρxx values on the axis of Fig. 2c (14.70–14.90 × 10⁻⁴ Ω cm near 120 K) differ from those in Fig. 2a/2b (about 12.6 × 10⁻⁴ Ω cm at 120 K) for the same film (p. 7).
- **Q-6.** Is a Te:Sn ratio of about 2:1 in the 100 °C film (p. 5) compatible with the Hall density of 5.5 × 10²⁰ cm⁻³ and with phase-pure rock-salt SnTe?
- **Q-7.** The Raman peaks at 91, 119.3 and 139.2 cm⁻¹ (Fig. 1c) are close to the three first-order modes of elemental trigonal Te; can SnTe and Te be told apart in these spectra (p. 5)?
- **Q-8.** The 100 °C XRD pattern has non-(00l) peaks assigned to Bi2Te3 (101, 015) and unlabelled peaks near 56° and 63.5°; what are they (Fig. 1b)?
- **Q-9.** Was the 10 nm Bi2Te3 buffer measured alone, and how much of the current and of the WAL does it carry (p. 3)?
- **Q-10.** Is the target composition "SnTe2.2" (p. 3) as intended, and how was the Te excess lost on annealing?
- **Q-11.** Resistivity is said to increase monotonically with temperature for all films (p. 6), but Fig. 2b shows a minimum near 120 K and an upturn below about 8 K for the 200 °C film.
- **Q-12.** β_c = μ²B² (p. 9) is dimensionless and positive-signed in a conductance expression, and a single-carrier model has no classical orbital magnetoresistance; how was β_c entered into Eq. (1)?
- **Q-13.** How many samples were measured per annealing temperature, and is any difference between films larger than sample-to-sample variation?
- **Q-14.** The actual thickness after annealing is not given, although film loss is reported at 250 °C and an excess of Te is lost between 100 and 200 °C by the paper's own EDS numbers.
- **Q-15.** The (111) reflection is cited (p. 5) but only (222) is shown in Fig. 1b; are the peak intensities comparable between samples?
- **Q-16.** Uncertainties are not given for Lφ, 2α, L_so or n_T (Table I), and no fit field range is stated.
- **Q-17.** Data and code availability are not stated.
