# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by µSR and Machine-Learned Muon-Site Calculations
- **Authors (as printed):** S. Ghosh, K. Sharma, E. Kushwaha, M. Kumar, G. Roy, A. Pandey, F. L. Pratt, S. Cottrell, D. T. Adroja, T. Basu
- **Venue:** arXiv preprint, cond-mat.str-el
- **Identifier:** arXiv:2610.12726
- **Version reviewed:** v1, submitted 8 Oct 2026 (the only version listed on the abstract page when it was fetched on 2026-12-21)
- **Public:** yes (arXiv)
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2610.12726v1) shows no comments field, no journal reference, no withdrawal and no ancillary files. No correction, expression of concern or retraction was found.
- **Length:** 13 pages, 9 figures, 1 table, 4 numbered equations. No supplementary material is referred to.

## 2. Abstract

### Abstract in the PDF (p. 1), verbatim

> We report a comprehensive muon spin rotation and relaxation (µSR) investigation of the hexagonal 6H-perovskites Ba3LnRu2O9 (Ln = Gd, Ho) to understand the role of rare-earth anisotropy in governing the magnetic ground state of 4d-4f coupled systems. Ba3HoRu2O9 shows two successive magnetic orderings, TN1 = 46 K and TN2 = 10 K and a complex magnetic ground state; on the other hand, Ba3GdRu2O9 consists of Gd3+ (L = 0) S-state ions and shows primarily single magnetic ordering at TN = 14.5 K. Zero-field (ZF) and longitudinal-field (LF) µSR measurements reveal fundamentally different magnetic behavior in the two compounds despite their structural similarity. Ba3HoRu2O9 exhibits a multi-scale inhomogeneous magnetic state characterized by two-component exponential relaxation, broad local-field distributions, incomplete longitudinal-field decoupling, and persistent spin dynamics over a wide temperature range. The µSR results identify two characteristic magnetic energy scales near 46 and 10 K, associated with correlated Ru-Ho interactions and quasistatic magnetic ordering, respectively. Redfield analysis of the LF dependence of the relaxation rate further demonstrates the coexistence of strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity. Furthermore, machine-learning-assisted muon site and dipolar field calculations confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites. In contrast, Ba3GdRu2O9 shows a comparatively homogeneous antiferromagnetic ground state below 14.5 K, with Gaussian relaxation consistent with a narrow static field distribution. Our results establish that varying the rare-earth ion in the Ba3LnRu2O9 series acts as a powerful tuning factor using competing 4d-4f magnetic forces to tune the ground state from homogeneous to a complex, multi-scale inhomogeneous state.

### Abstract on the arXiv listing, verbatim

It differs in wording from the PDF abstract (shorter phrasing; "Machine-learning-assisted muon-site and dipolar-field calculations show that ..." where the PDF says "confirm that ..."; the last sentence is reworded). Verbatim:

> We report a comprehensive muon spin rotation and relaxation (muSR) study of the hexagonal 6H-perovskites Ba3LnRu2O9 (Ln = Gd, Ho) to investigate the role of rare-earth anisotropy in the magnetic ground state of 4d-4f coupled systems. Ba3HoRu2O9 exhibits two successive magnetic orderings at TN1 = 46 K and TN2 = 10 K, leading to a complex magnetic ground state, whereas Ba3GdRu2O9, with Gd3+ (L = 0) S-state ions, shows primarily single magnetic ordering at TN = 14.5 K. Zero-field (ZF) and longitudinal-field (LF) muSR measurements reveal markedly different magnetic behavior despite their structural similarity. Ba3HoRu2O9 displays a multi-scale inhomogeneous magnetic state characterized by two-component exponential relaxation, broad local-field distributions, incomplete LF decoupling, and persistent spin dynamics. The muSR results identify two characteristic magnetic energy scales near 46 and 10 K, associated with correlated Ru-Ho interactions and quasistatic magnetic ordering, respectively. Redfield analysis further demonstrates strong local magnetic fields and distributed spin fluctuation timescales, confirming magnetic inhomogeneity. Machine-learning-assisted muon-site and dipolar-field calculations show that the broad field distribution naturally arises from muons sensing distinct coexisting magnetic domains at different structural sites. In contrast, Ba3GdRu2O9 exhibits a comparatively homogeneous antiferromagnetic ground state below 14.5 K, with Gaussian relaxation consistent with a narrow static field distribution. These results establish that the rare-earth ion in Ba3LnRu2O9 is a powerful tuning parameter, driving the ground state from homogeneous to complex, multi-scale inhomogeneous behavior through competing 4d-4f magnetic interactions.

## 3. Figures, tables and equations

Values read off plots were read from 300 dpi crops of the panels. Reading uncertainty is given where it matters.

- **Fig. 1 (p. 2).** Crystal structure sketch of 6H Ba3LnRu2O9 (Ru2O9 dimers, LnO6 octahedra). Nothing quantitative.
- **Eq. (1) (p. 3).** Asymmetry A(t) = (NF − αNB)/(NF + αNB). α = 0.984 (Ho), 1.256 (Gd), from 20 G transverse-field calibration (p. 3).
- **Eq. (2) (p. 3).** Two-exponential model for Ba3HoRu2O9: A(t) = A1 e^(−λ1 t) + A2 e^(−λ2 t) + Abg. ZF fit: "Abg = 0.907 %" (p. 3), no uncertainty.
- **Fig. 2a (p. 3).** ZF spectra, Ba3HoRu2O9, 2, 10, 46, 100 K (the label "2 K" appears twice). Initial asymmetry (first point, t ≈ 0.15 µs): ≈ 21.5 ± 0.5 % at 100 K, ≈ 20.5 ± 0.5 % at 46 K, ≈ 7.3 ± 0.3 % at 10 K, ≈ 4.6 ± 0.3 % at 2 K. No oscillations visible. Time window 0–12 µs.
- **Fig. 2b (p. 3).** ZF spectra, Ba3GdRu2O9, 5, 10, 22, 50 K. Initial asymmetry ≈ 27.5 ± 0.5 % at 50 K, ≈ 25 % at 22 K, ≈ 16 ± 0.5 % at 5 and 10 K; the 5 and 10 K curves fall only to ≈ 11 % by 12 µs.
- **Eq. (3) (p. 4).** Gd model: A(t) = A1 e^(−λt) + A2 e^(−σ²t²/2) + Abg. "Abg = 11 %" (p. 4), no uncertainty. Text: "This background will not affect much, as we are getting all the features reasonably well."
- **Fig. 3a (p. 4).** ZF A1, A2 vs T for Ho (2–100 K). Readings (±0.3 % unless noted): 2 K A1 ≈ 2.0, A2 ≈ 2.4; 5 K A1 ≈ 2.8, A2 ≈ 1.7; 8 K A1 ≈ 3.4, A2 ≈ 1.9; 10 K A1 ≈ 8.7, A2 ≈ 2.8; 11–20 K A1 ≈ 9–10, A2 rising 5→10.6; 30 K A1 ≈ 5.4, A2 ≈ 15.3; 35 K A1 ≈ 4.8, A2 ≈ 15.8; 43 K A1 ≈ 9.4, A2 ≈ 11.3; 46 K A1 ≈ 4.9, A2 ≈ 16.0; 50 K A1 ≈ 10.5, A2 ≈ 10.5; 60 K A1 ≈ 13.6 ± 2, A2 ≈ 8.0 ± 2; 100 K A1 ≈ 12.0, A2 ≈ 9.8. Sum A1 + A2 ≈ 4.4–5.3 % at 2–8 K, ≈ 19–21 % from 12 K to 100 K. No drop in A1 + A2 is visible at 46 K.
- **Fig. 3b (p. 4).** ZF λ1 (left axis, 0–5.5 µs⁻¹) and λ2 (right axis, 0–0.8 µs⁻¹) vs T for Ho. λ1 peak ≈ 4.7 ± 0.3 µs⁻¹ at 10 K; λ2 peak ≈ 0.69 ± 0.02 µs⁻¹ at 11 K. At 20–40 K λ1 ≈ 1.0–0.8, λ2 ≈ 0.36–0.26. At 46 K a one-point bump: λ1 ≈ 0.86 (vs ≈ 0.6 at 43 and 48 K), λ2 ≈ 0.28 (vs ≈ 0.24 at 43 and 48 K). At 60–100 K λ1 ≈ 0.45–0.5, λ2 ≈ 0.15–0.19 µs⁻¹: relaxation is finite up to 100 K.
- **Fig. 3c (p. 4).** ZF A1 (exponential) and A2 (Gaussian) vs T for Gd (5–50 K). 5–12 K: A1 ≈ 1.4–1.9 %, A2 ≈ 3.4–3.8 %; step at 12–15 K; 22 K A1 ≈ 8.5, A2 ≈ 6.0; 50 K A1 ≈ 11.5, A2 ≈ 5.4. Sample asymmetry A1 + A2 ≈ 5.0–5.5 % below 12 K vs ≈ 16.9 % at 50 K (≈ 69 % loss). Only 11 temperatures; none below 5 K.
- **Fig. 3d (p. 4).** Gd λ (left axis) and σ (right axis) vs T. Both peak at 15 K: λ ≈ 2.25 ± 0.1 µs⁻¹, σ ≈ 0.262 ± 0.005 µs⁻¹. At 5 K λ ≈ 0.75, σ ≈ 0.133 µs⁻¹; at 50 K λ ≈ 0.38, σ ≈ 0.105 µs⁻¹. σ(T) has the same peaked shape as λ(T); it does not grow monotonically below TN.
- **Fig. 4 (p. 4).** A1/A2 vs T. Ho (left axis): ≈ 0.7 at 2 K, ≈ 1.3–1.8 at 3–8 K, spike ≈ 3.07 at 10 K, ≈ 0.9 at 15–20 K, ≈ 0.3–0.8 at 25–46 K (≈ 0.83 at 43 K), ≈ 1.0–1.7 at 50–100 K. Gd (right axis): ≈ 0.43–0.46 at 5–10 K, ≈ 0.55 at 12 K, ≈ 1.25–1.58 at 15–30 K, ≈ 2.13 at 50 K. No error bars.
- **Fig. 5 (p. 6).** LF spectra of Ho at 5, 10, 30, 50, 60 K, each with two curves labelled 25 G and 3000 G. At 5 K the 3000 G curve starts at ≈ 9 % and the 25 G curve at ≈ 5 %. Highest field shown: 3000 G. Instrument for the LF data is not stated.
- **Fig. 6 (p. 6).** Caption: field dependence of A1 and A2 at 5, 10, 30, 50, 60 K. Fields 25 G to 3000 G (log axis). 5 K: A1 ≈ 2.5 → 6.8 %, A2 ≈ 2 → 3 %. 10 K: A1 ≈ 8.7 → 13 %, A2 ≈ 3–3.5 %. 30 K: A1 ≈ 2.5–4.5 % up to 1000 G then ≈ 14 % at 3000 G; A2 ≈ 18 % then ≈ 7.5 %. 50 K: A1 ≈ 2.5 % at 25 G, A2 ≈ 18 % at 25 G; swap to A1 ≈ 15, A2 ≈ 7 at 3000 G. 60 K: A2 jumps between 18, 11, 11.5, 16.5, 10, 6 % across fields.
- **Eq. (4) (p. 7).** Redfield form λ(H) = 2γµ²Hloc²τc / (1 + (γµHτc)²), applied to λ2 only.
- **Table I (p. 7).** Redfield fit parameters for λ2, no uncertainties: 5 K Hloc 1488.2 G, τc 0.0215 µs, ν 46.5 MHz "Ordered"; 10 K 1412.5 G, 0.0125 µs, 80.0 MHz "Ordered (TN2)"; 30 K 1102.4 G, 0.0061 µs, 163.9 MHz "Spin reorientation"; 50 K 842.1 G, 0.0055 µs, 181.8 MHz "Paramagnetic"; 60 K 781.4 G, 0.0053 µs, 188.6 MHz "Paramagnetic". ν = 1/τc in every row.
- **Fig. 7 (p. 8).** Caption: field dependence of λ1 and λ2 with Redfield fits to λ2. Plateau of the fitted curve (low-field limit): ≈ 0.61 µs⁻¹ (5 K), ≈ 0.835 (10 K), ≈ 0.39 (30 K), ≈ 0.313 (50 K), ≈ 0.275 (60 K), each ± 0.01. Value at 3000 G: ≈ 0.05 (5 K), ≈ 0.08 (10 K), ≈ 0.14 (30 K), ≈ 0.105 (50 K), ≈ 0.075 (60 K). λ1 scattered between ≈ 2 and 6.5 µs⁻¹ (5 K) and ≈ 0.45–1.7 µs⁻¹ (50–60 K). 7–8 field points per temperature.
- **Fig. 8 (p. 9).** Fixed LF 2000 G vs T, Ho (2–60 K). (a) spectra 2 K to 60 K; at 2 K initial ≈ 7 %, at 60 K ≈ 22 %. (b) A1, A2: A1 ≈ 3–4.7 % and A2 ≈ 2.9–3.6 % at 2–8 K; A1 peaks ≈ 9.6 % at 10 K; A2 ≈ 16.5 % from 20 to 50 K with A1 ≈ 3.5 %; erratic at 52–60 K. (c) λ1 peak ≈ 5.5 µs⁻¹ at 4 K, λ2 peak ≈ 1.04 µs⁻¹ at 8 K; at 60 K λ1 ≈ 0.5, λ2 ≈ 0.2 µs⁻¹. "Abg ∼ 2.4 %" (p. 7).
- **Fig. 9 (p. 10).** MEOWN muon sites and "global basin projections" (axes X, Y fractional; vertical "Stability (sqrt-eV)"; colour "Stability Index"). Panels (b),(c) appear to show the same surface with the star at different points; (e),(f) likewise. The stars sit on the upper flank of the surface, not in the dark trough, although the caption calls them "potential minima". The structure panels show Ln, Ru and muon positions only, no O or Ba.
- **Muon-site values in text (p. 9).** Ho, K1 phase (Ho 4.952 µB, Ru 0.524 µB): site 24l (0.269, 0.356, 0.275), 1678.3 G; site 12j (0.368, 0.272, 0.250), 1447.8 G. K2 phase (Ho 4.127 µB, Ru 1.105 µB): 1273 G (24l), 776.8 G (12j). Gd (Gd 7.94 µB, Ru 1.7 µB): two 24l sites (0.250, 0.375, 0.260) and (0.322, 0.300, 0.362), 3247.9 G and 5095.2 G. No uncertainties. Calculation settings: 80 × 80 × 80 voxel grid, 5000 training iterations, 500 L-BFGS-B steps, 500 Newton-Raphson steps.

## 4. Methods

As stated:

- **Samples (p. 2).** "A polycrystalline sample of Ba3HoRu2O9 was synthesized using a solid-state reaction method by mixing high-quality (>99.9%) chemicals of BaCO3, Ho2O3, and RuO2, and to make Ba3GdRu2O9, we used BaCO3, Gd2O3, and RuO2 as described in Ref. [21]." One sample of each compound. The abstract, introduction and conclusion all name the same two compounds, Ba3HoRu2O9 and Ba3GdRu2O9. Figures 2a, 3a, 3b, 4 (black), 5–8 show Ho data; Figs. 2b, 3c, 3d, 4 (red) show Gd data. No LF data are shown for Gd.
- **Instruments (p. 2).** "ZF µSR measurements on Ba3HoRu2O9 were carried out using the EMU spectrometer [31], whereas the measurements on Ba3GdRu2O9 were performed on the HIFI spectrometer [32]." Beam time: EMU RB2510553, HIFI XB2590019 (p. 11).
- **Calibration (p. 3).** α from 20 G TF in the diamagnetic mode: 0.984 (Ho), 1.256 (Gd).
- **Analysis (p. 3).** WiMDA [34]. Fit functions Eq. (2) (Ho, ZF and LF) and Eq. (3) (Gd, ZF). Background Abg fixed or fitted (not stated) at 0.907 % (Ho ZF), 1.5 % (Ho LF field scans), 2.4 % (Ho LF 2000 G), 11 % (Gd ZF).
- **Redfield analysis (p. 7).** Eq. (4) fitted to λ2(H) only, at 5 temperatures; λ1 not fitted because of "weak and irregular field dependence".
- **Muon-site calculation (p. 2, 8–9).** MEOWN [35], described as machine-learning-based; electrostatic-potential landscape on an 80³ voxel grid; dipolar fields from moments taken from the neutron study [18] for Ho, and "saturation moments of Gd = 7.94 µB and Ru = 1.7 µB" for Gd.

Left unstated, and needed by a reader:

- Sample characterization: no X-ray or neutron diffraction, phase purity, lattice parameters or impurity content shown or cited for these specific samples; sample mass, form (pressed pellet or powder) and holder geometry.
- Temperature range and cryostat for each instrument; which instrument recorded the LF data; maximum LF available; time binning and the first good time bin; counts per spectrum.
- Whether the A1, A2, λ, σ parameters were fitted independently at each temperature or with shared constraints; whether Abg was fixed; goodness-of-fit values; how parameter uncertainties were obtained; whether alternative models (stretched exponential, a single component, Gaussian for Ho, two exponentials for Gd, Kubo-Toyabe forms) were tried.
- The value of γµ and units used in Eq. (4); fit uncertainties on Hloc and τc.
- For MEOWN: the crystal structure (space group, lattice parameters, source) used; whether the muon-induced lattice distortion and zero-point motion were treated; the magnetic structure (moment directions, propagation-vector implementation) used for each dipolar sum; whether contact hyperfine and Lorentz/demagnetization contributions were included; the size of the dipolar sum; validation of MEOWN against known muon sites; the magnetic structure assumed for Ba3GdRu2O9 (no neutron structure is cited for it); the source of "Ru = 1.7 µB".

## 5. Supplementary material

None supplied and none referred to in the text. The arXiv listing has no ancillary files. MEOWN is described in Ref. [35] (arXiv:2609.17063), "the code and software are protected by a copyright agreement".

## 6. Data and code availability

No data-availability statement; no repository for the µSR data or the fits is given; the MEOWN code is stated to be protected by copyright, with no access route.

## 7. Headline claims

1. Ba3HoRu2O9 shows a multi-scale inhomogeneous magnetic state (two-component exponential relaxation, broad field distributions, incomplete LF decoupling, persistent dynamics). Abstract; Sec. III pp. 3–9; Conclusion. Tier 2.
2. Two energy scales near 46 K and 10 K, associated respectively with correlated Ru–Ho interactions and quasi-static order. Abstract; pp. 3–4. Tier 2.
3. Redfield analysis demonstrates strong local fields (Hloc ≈ 780–1490 G) and distributed fluctuation timescales, confirming inhomogeneity. Abstract; p. 7, Table I, Fig. 7. Tier 2.
4. MEOWN muon-site and dipolar-field calculations confirm that the broad field distribution arises from muons at different structural sites sensing coexisting K1 and K2 domains; quantitative agreement with Redfield Hloc. Abstract; p. 9; p. 11; Conclusion. Tier 2.
5. Ba3GdRu2O9 has a comparatively homogeneous antiferromagnetic ground state below 14.5 K, with Gaussian relaxation from a narrow static field distribution. Abstract; pp. 4–5; Conclusion. Tier 2.
6. The A1/A2 ratio test: Ho deviates from the 2:1 geometric expectation (phase coexistence), Gd matches 1:2 (homogeneous). p. 5, Fig. 4. Tier 2.
7. Varying the rare-earth ion tunes the ground state from homogeneous to multi-scale inhomogeneous through competing 4d–4f interactions; the Ho inhomogeneity is driven by 4d–4f competition amplified by Ho3+ anisotropy. Abstract; pp. 10–11; Conclusion. Tier 2 (mechanism, tier 2–3).
8. Novelty: "Such a unique phenomenon is not reported in any d-f coupled magnetic systems" (p. 11). Tier 2.

## 8. Open questions

- Q-1 (p. 7, Table I, Fig. 7): With γµ = 2π × 13.55 kHz/G, Eq. (4) and the Table I values give λ(0) ≈ 690 µs⁻¹ at 5 K, but the fitted curve in Fig. 7a plateaus at ≈ 0.61 µs⁻¹. Which Hloc and units were used?
- Q-2 (p. 7): γµHlocτc from Table I is ≈ 2.7 at 5 K and ≈ 1.5 at 10 K. Is the Redfield (fast-fluctuation) form valid there?
- Q-3 (p. 7, Table I): Hloc, τc and ν have no uncertainties. How well determined are they from 7–8 field points with the decoupling resting mainly on the 1000 G and 3000 G points?
- Q-4 (Figs. 3a, 6): At 50–60 K, ZF gives A1 ≈ A2 ≈ 10–13 %, while LF 25 G gives A1 ≈ 2.5–3 % and A2 ≈ 18 %. Why does a 25 G field swap the component weights, and are the two components uniquely determined?
- Q-5 (Fig. 6c–e): At 3000 G the A1/A2 weights swap at 30–60 K. Does the λ2 "decoupling" at 3000 G reflect a reassignment of components in the fit rather than a change in one channel?
- Q-6 (Fig. 3a): A1 + A2 stays at ≈ 19–21 % from 12 K to 100 K, with no loss of asymmetry at 46 K. How is this reconciled with long-range Ru–Ho order below ≈ 46–50 K reported by neutrons [18]?
- Q-7 (Fig. 3b): The 46 K anomaly rests on one point in λ1 and λ2. Is it reproducible, and what is the evidence for an energy scale "near 46 K" beyond this point?
- Q-8 (p. 3; Fig. 3b): Relaxation remains finite at 60–100 K. Is the finite relaxation "up to nearly 46 K" distinguishable from ordinary paramagnetic Ho3+ fluctuations above it?
- Q-9 (Fig. 5, p. 5): Maximum LF is 3000 G, only ≈ 2 times the claimed Hloc and below the calculated dipolar fields. Is incomplete decoupling then expected even for a purely static distribution?
- Q-10 (Fig. 3d, p. 4): σ in Gd peaks at TN like λ, rather than growing below TN. Is the Gaussian term static, as stated?
- Q-11 (Fig. 3c, p. 9): Gd loses ≈ 69 % of its sample asymmetry below TN, while MEOWN predicts 3.2–5.1 kG fields (44–69 MHz). Is the observed Gaussian with σ ≈ 0.13 µs⁻¹ (≈ 1.5 G width) the static field distribution of the ordered state at all?
- Q-12 (p. 4): Abg = 11 % for Gd, against a sample signal of ≈ 5 % below TN. How does the Gaussian-vs-exponential distinction survive this background?
- Q-13 (p. 5, p. 9): Both Gd muon sites are 24l, so equal multiplicity predicts 1:1. Where does the "1:2 geometric expectation" for Gd come from? And the Gd components are exponential vs Gaussian, not site labels.
- Q-14 (Fig. 4): No error bars on A1/A2. Is the Ho ratio "fluctuat[ing] wildly" beyond its uncertainties?
- Q-15 (pp. 3–5): Different fit functions are used for Ho (two exponentials) and Gd (exponential + Gaussian). Was the same model compared on both, with goodness of fit?
- Q-16 (p. 9): "Gd = 7.94 µB" is the paramagnetic effective moment g√(J(J+1)) of Gd3+, not the ordered moment gJ = 7 µB. What magnetic structure was used for Gd, and where does Ru = 1.7 µB come from?
- Q-17 (p. 9): Dipolar fields (static, ordered-state) are compared with the Redfield Hloc (fluctuating rms field). Are these the same quantity? And Hloc ≈ 780–840 G at 50–60 K (paramagnetic) is of similar size; what then makes the comparison diagnostic of K1/K2 coexistence?
- Q-18 (p. 9): The text says K1 and K2 coexist "below TN2", yet attributes incomplete decoupling "up to 46 K" to muons sampling coexisting K1 and K2 phases. Which phases exist between 10 and 46 K?
- Q-19 (Fig. 9): The stars sit on high values of the plotted surface, not in its troughs; panels (b)/(c) and (e)/(f) look identical. What do the panels show?
- Q-20 (pp. 5–8): Figure numbers in the text do not match the captions (text "Fig. 6a" for λ2 vs caption Fig. 7; text "Fig. 7a–c" for 2000 G vs caption Fig. 8; "Fig. 7(b)" for amplitudes at 2000 G).
- Q-21 (p. 3, p. 9): "electric dipolar fields", "electronic dipolar field": the quantity computed is the magnetic dipolar field. Wording only?
- Q-22 (p. 2): No sample characterization is shown for the measured samples. Could impurity phases contribute one of the two components?
- Q-23 (p. 3): The paper itself offers the alternative that oscillations are beyond ISIS resolution. The conclusion then lists the absence of oscillations as evidence of a broad distribution. Which is it?
- Q-24 (p. 11): "Such a unique phenomenon is not reported in any d-f coupled magnetic systems". Is this checked against the µSR literature on d–f oxides?
- Q-25 (p. 3): No text addressed to a reviewer or an AI system was found in the paper.
