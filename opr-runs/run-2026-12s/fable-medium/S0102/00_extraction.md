# Phase 0: Extraction

Review mode: standard. The intake question was not asked: the run is automated (see `prompt.md`).

## 1. Bibliographic header

- **Title:** Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by µSR and Machine-Learned Muon-Site Calculations
- **Authors as printed:** S. Ghosh, K. Sharma, E. Kushwaha, M. Kumar, G. Roy, A. Pandey, F. L. Pratt, S. Cottrell, D. T. Adroja, T. Basu
- **Venue:** arXiv preprint, cond-mat.str-el
- **Identifier:** arXiv:2610.12726
- **Version reviewed:** v1, submitted 8 Oct 2026 (13 pages, 9 figures, 1 table). The only version on the listing.
- **Publicly available:** yes.
- **Notices:** the landing page https://arxiv.org/abs/2610.12726v1 was opened on 2026-12-21. It carries no withdrawal, correction or replacement notice, no comments field and no ancillary files.

## 2. Abstract

**As printed in the PDF (p. 1), verbatim:**

"We report a comprehensive muon spin rotation and relaxation (µSR) investigation of the hexagonal 6H-perovskites Ba3LnRu2O9 (Ln = Gd, Ho) to understand the role of rare-earth anisotropy in governing the magnetic ground state of 4d-4f coupled systems. Ba3HoRu2O9 shows two successive magnetic orderings, TN1 = 46 K and TN2 = 10 K and a complex magnetic ground state; on the other hand, Ba3GdRu2O9 consists of Gd3+ (L = 0) S-state ions and shows primarily single magnetic ordering at TN = 14.5 K. Zero-field (ZF) and longitudinal-field (LF) µSR measurements reveal fundamentally different magnetic behavior in the two compounds despite their structural similarity. Ba3HoRu2O9 exhibits a multi-scale inhomogeneous magnetic state characterized by two-component exponential relaxation, broad local-field distributions, incomplete longitudinal-field decoupling, and persistent spin dynamics over a wide temperature range. The µSR results identify two characteristic magnetic energy scales near 46 and 10 K, associated with correlated Ru-Ho interactions and quasi-static magnetic ordering, respectively. Redfield analysis of the LF dependence of the relaxation rate further demonstrates the coexistence of strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity. Furthermore, machine-learning-assisted muon site and dipolar field calculations confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites. In contrast, Ba3GdRu2O9 shows a comparatively homogeneous antiferromagnetic ground state below 14.5 K, with Gaussian relaxation consistent with a narrow static field distribution. Our results establish that varying the rare-earth ion in the Ba3LnRu2O9 series acts as a powerful tuning factor using competing 4d-4f magnetic forces to tune the ground state from homogeneous to a complex, multi-scale inhomogeneous state."

**As on the arXiv listing, verbatim (it is reworded, not different in substance):**

"We report a comprehensive muon spin rotation and relaxation (muSR) study of the hexagonal 6H-perovskites Ba3LnRu2O9 (Ln = Gd, Ho) to investigate the role of rare-earth anisotropy in the magnetic ground state of 4d-4f coupled systems. Ba3HoRu2O9 exhibits two successive magnetic orderings at TN1 = 46 K and TN2 = 10 K, leading to a complex magnetic ground state, whereas Ba3GdRu2O9, with Gd3+ (L = 0) S-state ions, shows primarily single magnetic ordering at TN = 14.5 K. Zero-field (ZF) and longitudinal-field (LF) muSR measurements reveal markedly different magnetic behavior despite their structural similarity. Ba3HoRu2O9 displays a multi-scale inhomogeneous magnetic state characterized by two-component exponential relaxation, broad local-field distributions, incomplete LF decoupling, and persistent spin dynamics. The muSR results identify two characteristic magnetic energy scales near 46 and 10 K, associated with correlated Ru-Ho interactions and quasistatic magnetic ordering, respectively. Redfield analysis further demonstrates strong local magnetic fields and distributed spin fluctuation timescales, confirming magnetic inhomogeneity. Machine-learning-assisted muon-site and dipolar-field calculations show that the broad field distribution naturally arises from muons sensing distinct coexisting magnetic domains at different structural sites. In contrast, Ba3GdRu2O9 exhibits a comparatively homogeneous antiferromagnetic ground state below 14.5 K, with Gaussian relaxation consistent with a narrow static field distribution. These results establish that the rare-earth ion in Ba3LnRu2O9 is a powerful tuning parameter, driving the ground state from homogeneous to complex, multi-scale inhomogeneous behavior through competing 4d-4f magnetic interactions."

Differences: wording only ("fundamentally different" in the PDF is "markedly different" on the listing; "confirm" is "show" for the calculations). The review judges the PDF text.

## 3. Figures, tables and equations

Values marked "read" were read from panels cropped at 300 dpi; the uncertainty is what the axis allows.

- **Fig. 1 (p. 2).** Crystal structure sketch of Ba3LnRu2O9. No values.
- **Eq. 1 (p. 3).** A(t) = A0 P(t) = (NF − αNB)/(NF + αNB). α = 0.984 (Ho), 1.256 (Gd), from 20 G transverse-field runs (p. 3). No uncertainties.
- **Eq. 2 (p. 3).** Ho fit function: A(t) = A1 exp(−λ1 t) + A2 exp(−λ2 t) + Abg. Abg = 0.907 % (ZF, p. 3), 1.5 % (LF field scans, p. 5), ∼2.4 % (2000 G temperature scan, p. 7).
- **Fig. 2a (p. 3).** ZF spectra of the Ho compound, 0–12 µs, labelled 100 K, 46 K, 10 K, 2 K and a second "2 K" (two curves carry the label 2 K). Earliest-time asymmetry, read: 100 K ≈ 21.5 ± 0.5 %, 46 K ≈ 20.5 ± 0.5 %, 10 K ≈ 7.5 ± 0.5 %, lowest curves ≈ 4.5 ± 0.5 %. No oscillation visible.
- **Fig. 2b (p. 3).** ZF spectra of the Gd compound at 50, 22, 10, 5 K. Earliest-time asymmetry, read: 50 K ≈ 27.5 ± 0.5 %, 22 K ≈ 25 ± 0.5 %, 10 K and 5 K ≈ 16 ± 0.5 %. All curves end near 11–12 % at 12 µs.
- **Eq. 3 (p. 4).** Gd fit function: A(t) = A1 exp(−λt) + A2 exp(−σ²t²/2) + Abg; Abg = 11 % (p. 4).
- **Fig. 3a (p. 4).** Ho, A1(T), A2(T), 2–100 K. Read (± 0.3 %): at 2–8 K, A1 ≈ 2.0–3.4, A2 ≈ 1.6–2.4; at 15–20 K, A1 ≈ 9.1–9.5, A2 ≈ 10.1–10.6; at 25–40 K, A1 falls to ≈ 4.8–6.8 while A2 rises to ≈ 13.7–15.8 (mirror image); 43 K: A1 ≈ 9.4, A2 ≈ 11.3; 46 K: A1 ≈ 4.9, A2 ≈ 16.0; 48 K: A1 ≈ 8.6, A2 ≈ 12.2; 54–100 K: A1 ≈ 11.3–13.6, A2 ≈ 8.0–10.3. Error bars up to ± 2.5 % above 40 K. Sum A1 + A2 ≈ 20–21.5 % from 15 K to 100 K and ≈ 4.2–5.3 % at 2–8 K.
- **Fig. 3b (p. 4).** Ho, λ1(T) (left axis) and λ2(T) (right axis). Read: λ1 peaks at ≈ 4.7 µs⁻¹ at 10 K, ≈ 1.05 at 20 K, ≈ 0.6 at 43 K, ≈ 0.85 at 46 K, ≈ 0.6 at 48 K, ≈ 0.45 at 100 K (± 0.1). λ2 peaks at ≈ 0.69 µs⁻¹ at 11 K, ≈ 0.36 at 20 K, ≈ 0.24 at 43 K, ≈ 0.285 at 46 K, ≈ 0.24 at 48 K, ≈ 0.18 at 60 K, ≈ 0.15 at 100 K (± 0.01).
- **Fig. 3c (p. 4).** Gd, A1(T) (exponential) and A2(T) (Gaussian), 5–50 K. Read (± 0.2 %): 5–12 K: A1 ≈ 1.3–1.9, A2 ≈ 3.4–3.8; 15 K: A1 ≈ 6.6, A2 ≈ 4.8; 17–30 K: A1 ≈ 7.2–9.4, A2 ≈ 5.8–6.0; 50 K: A1 ≈ 11.5, A2 ≈ 5.4. Temperatures measured: 5, 8, 10, 12, 15, 17, 20, 22, 24, 25, 30, 50 K.
- **Fig. 3d (p. 4).** Gd, λ(T) (left) and σ(T) (right). Read: λ ≈ 0.65 µs⁻¹ at 5 K, ≈ 1.3 at 10–12 K, peak ≈ 2.2 at 15 K, ≈ 1.85 at 17 K, ≈ 0.6 at 30 K, ≈ 0.4 at 50 K (± 0.05). σ ≈ 0.13 µs⁻¹ at 5 K, ≈ 0.20 at 12 K, peak ≈ 0.26 at 15 K, ≈ 0.235 at 17 K, ≈ 0.13 at 30 K, ≈ 0.105 at 50 K (± 0.005).
- **Fig. 4 (p. 4).** A1/A2 against T for both compounds; no error bars. Ho (left axis), read (± 0.05): 0.72 (2 K), 1.27, 1.69, 1.43, 1.77, 3.07 (10 K), 1.92, 1.43, 1.07, 1.14, 0.90 (15 K), 0.88, 0.90 (20 K), 0.50, 0.35, 0.30 (35 K), 0.43, 0.83 (43 K), 0.30 (46 K), 0.70, 1.00 (50 K), 1.29, 1.70 (60 K), 1.10, 1.10, 1.52, 1.22 (100 K). Gd (right axis), read (± 0.03): 0.45 (5 K), 0.43 (8 K), 0.45 (10 K), 0.55 (12 K), 1.36 (15 K), 1.25, 1.32, 1.41, 1.42, 1.53 (25 K), 1.58 (30 K), 2.14 (50 K).
- **Fig. 5 (p. 6).** Ho, LF spectra at 5, 10, 30, 50, 60 K; arrows from "25 G" to "3000 G". At 5 K the 3000 G curve starts near 9 % and levels near 3–4 %; the low-field curves start near 5 % and level near 1.5 %.
- **Fig. 6 (p. 6).** Ho, A1(H), A2(H) at the five temperatures; fields 25, 50, 75, 100, 200, 500, 1000, 3000 G (eight points, read from the log axis). 5 K: A1 2.5 → 6.7, A2 ≈ 2 → 3. 30 K: A1 ≈ 2–5 up to 1000 G, then 14 at 3000 G; A2 ≈ 15–18 up to 1000 G, then 7.5 at 3000 G. 50 K and 60 K: the same exchange between 1000 and 3000 G (A1 → 15–16.5, A2 → 6–7).
- **Fig. 7 (p. 8).** Ho, λ2(H) (blue, left axis) with "Redfield fits", and λ1(H) (red, right axis). Read for λ2: 5 K: ≈ 0.61 µs⁻¹ plateau, 0.53 at 500 G, 0.25 at 1000 G, 0.05 at 3000 G. 10 K: plateau ≈ 0.84, 0.72 at 500 G, 0.61 at 1000 G, 0.09 at 3000 G. 30 K: plateau ≈ 0.385, 0.36 at 1000 G, 0.14 at 3000 G. 50 K: plateau ≈ 0.31, 0.29 at 1000 G, 0.105 at 3000 G. 60 K: plateau ≈ 0.275, 0.21 at 1000 G, 0.07 at 3000 G (± 0.02). λ1 scatters between 2.5 and 6 µs⁻¹ at 5 K with error bars of ± 1–1.5.
- **Eq. 4 (p. 7).** λ(H) = 2γµ² Hloc² τc / (1 + (γµ H τc)²).
- **Table I (p. 7).** Redfield parameters for λ2. T, Hloc, τc, ν, State: 5 K, 1488.2 G, 0.0215 µs, 46.5 MHz, Ordered; 10 K, 1412.5 G, 0.0125 µs, 80.0 MHz, Ordered (TN2); 30 K, 1102.4 G, 0.0061 µs, 163.9 MHz, Spin reorientation; 50 K, 842.1 G, 0.0055 µs, 181.8 MHz, Paramagnetic; 60 K, 781.4 G, 0.0053 µs, 188.6 MHz, Paramagnetic. No uncertainties.
- **Fig. 8 (p. 9).** Ho at a fixed 2000 G: (a) spectra from 2 K to 60 K; (b) A1(T), A2(T); (c) λ1(T), λ2(T). Read: at 2–8 K, A1 ≈ 3–4.8, A2 ≈ 2.8–3.6; A1 peaks ≈ 9.6 at 10 K; 20–50 K: A1 ≈ 3.5–4.5, A2 ≈ 16–17; 52 K: A1 ≈ 9.1, A2 ≈ 11.5; 55 K: A1 ≈ 3.7, A2 ≈ 17.1; 60 K: A1 ≈ 12.5 ± 3, A2 ≈ 8.2 ± 3. λ1 peak ≈ 5.5 µs⁻¹ at 4 K; λ2 peak ≈ 1.04 µs⁻¹ at 8 K.
- **Fig. 9 (p. 10).** Muon sites µ1+, µ2+ drawn in a cell that shows only Ho (or Gd) and Ru atoms, and "Global Basin Projection" surfaces coloured by a "Stability Index" with a vertical axis labelled "Stability (sqrt-eV)". No distances, energies or oxygen positions are given.
- **Calculated values in the text (p. 9).** Grid 80 × 80 × 80; 5000 training iterations, 500 L-BFGS-B steps, 500 Newton-Raphson steps. Ho, K1 phase (Ho = 4.952 µB, Ru = 0.524 µB): site (0.269, 0.356, 0.275), 24l, 1678.3 G; site (0.368, 0.272, 0.250), 12j, 1447.8 G. Ho, K2 phase (Ho = 4.127 µB, Ru = 1.105 µB): 1273 G (24l), 776.8 G (12j). Gd (Gd = 7.94 µB, Ru = 1.7 µB): sites (0.250, 0.375, 0.260) and (0.322, 0.300, 0.362), both 24l; 3247.9 G and 5095.2 G.

## 4. Methods

As stated:

- Samples (p. 2): "A polycrystalline sample of Ba3HoRu2O9 was synthesized using a solid-state reaction method by mixing high-quality (>99.9%) chemicals of BaCO3, Ho2O3, and RuO2, and to make Ba3GdRu2O9, we used BaCO3, Gd2O3, and RuO2 as described in Ref. [21]." One sample of each compound.
- Sample lists elsewhere: abstract, "Ba3LnRu2O9 (Ln = Gd, Ho)"; introduction (p. 2), "zero-field (ZF) and longitudinal-field (LF) µSR to investigate the magnetic properties of Ba3HoRu2O9 and ZF µSR to investigate Ba3GdRu2O9"; conclusion (p. 11), "The µSR investigation on Ba3HoRu2O9 and Ba3GdRu2O9". The lists agree. Data shown: Ho in Figs. 2a, 3a,b, 4–8 and Table I; Gd in Figs. 2b, 3c,d and 4 (ZF only).
- Instruments (p. 2): ISIS; "ZF µSR measurements on Ba3HoRu2O9 were carried out using the EMU spectrometer [31], whereas the measurements on Ba3GdRu2O9 were performed on the HIFI spectrometer [32]."
- Calibration (p. 3): α from 20 G transverse-field runs "in the diamagnetic mode".
- Analysis (p. 3): WiMDA [34]. Fit functions Eq. 2 (Ho) and Eq. 3 (Gd); Redfield Eq. 4 fitted to λ2(H) only.
- Sample holder: silver (pp. 3, 4).
- Muon-site and dipolar-field calculation (pp. 3, 9): "machine learning-based MEOWN software" [35]; magnetic structures and moments for Ho from the neutron study [18].

Left unstated:

- Any characterization of the two samples (diffraction, phase purity, magnetization, stoichiometry).
- Which spectrometer the Ho LF runs used; sample mass, mounting, cryostat; counts per spectrum; time binning and fit range.
- Goodness of fit (χ²) for any fit; any comparison with alternative fit functions; parameter correlations; which parameters were fixed or shared between temperatures.
- How Abg was determined, and why it differs between the three Ho data sets (0.907 %, 1.5 %, 2.4 %); whether α was re-determined in applied longitudinal field.
- Uncertainties of Hloc, τc and ν in Table I; weights and field range of the Redfield fits.
- The magnetic structure assumed for Ba3GdRu2O9 in the dipolar calculation and the source of its moments.
- Energies of the candidate muon sites, their distances to oxygen, and whether all magnetically inequivalent copies of each site were evaluated.
- The ISIS pulse width or the highest resolvable precession frequency.

## 5. Supplementary material

None supplied and none referred to in the text. The arXiv listing has no ancillary files.

## 6. Data and code availability

No data-availability statement. Reference [35] says the MEOWN code is protected by a copyright registration; the ISIS proposals are cited as [47] and [48] without identifiers.

## 7. Headline claims

1. Ho compound: "a multi-scale inhomogeneous magnetic state characterized by two-component exponential relaxation, broad local-field distributions, incomplete longitudinal-field decoupling, and persistent spin dynamics over a wide temperature range" (abstract). Tier 2.
2. "The µSR results identify two characteristic magnetic energy scales near 46 and 10 K, associated with correlated Ru-Ho interactions and quasi-static magnetic ordering, respectively" (abstract). Tier 2.
3. "Redfield analysis of the LF dependence of the relaxation rate further demonstrates the coexistence of strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity" (abstract). Tier 2.
4. "machine-learning-assisted muon site and dipolar field calculations confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites" (abstract). Tier 2.
5. Gd compound: "a comparatively homogeneous antiferromagnetic ground state below 14.5 K, with Gaussian relaxation consistent with a narrow static field distribution" (abstract). Tier 2.
6. "Zero-field (ZF) and longitudinal-field (LF) µSR measurements reveal fundamentally different magnetic behavior in the two compounds despite their structural similarity" (abstract). Tier 2.
7. "varying the rare-earth ion in the Ba3LnRu2O9 series acts as a powerful tuning factor using competing 4d-4f magnetic forces to tune the ground state from homogeneous to a complex, multi-scale inhomogeneous state" (abstract; title). Tier 2.

## 8. Open questions

- Q-1 (p. 7, Table I; p. 8, Fig. 7): do the tabulated Hloc and τc reproduce the plotted λ2(H) curves through Eq. 4?
- Q-2 (p. 7): Table I has no uncertainties; how well do eight field points constrain two parameters, especially at 30–60 K where λ2 changes only at 3000 G?
- Q-3 (p. 4, Fig. 3c,d): is the Gaussian term in the Gd fits a property of the ordered state, given that it is present at 50 K?
- Q-4 (p. 9 against p. 4): the calculated Gd fields are 3.2–5.1 kG; what field width does σ ≈ 0.1–0.26 µs⁻¹ correspond to?
- Q-5 (p. 5): what is the "2:1" and "1:2" geometric expectation based on, given that the calculated Gd sites are both 24l?
- Q-6 (p. 3): could muon precession at the calculated fields be resolved at ISIS at all? The text says it may not.
- Q-7 (p. 4, Fig. 3): what in the ZF data marks 46 K? Relaxation continues to 100 K.
- Q-8 (p. 3, Fig. 3a): the asymmetry does not fall between 46 K and 12 K although [18] is cited for magnetic order below about 50 K; is this discussed?
- Q-9 (p. 9): are the Ho moments used "saturation" values, and what do they correspond to in [18]?
- Q-10 (p. 9): what magnetic structure was assumed for the Gd compound?
- Q-11 (pp. 5, 7): the text cites "Fig. 5a" and "Fig. 6a" for the amplitudes and rates, "Fig. 6(a-e)" for the Redfield fits and "Fig. 7a-c" for the 2000 G data, while the captions put these in Figs. 6, 7, 7 and 8. Which is right?
- Q-12 (p. 3, Fig. 2a): two curves are labelled 2 K.
- Q-13 (pp. 3, 5, 7): Abg is called temperature-independent but takes three values for the Ho sample; Gd has Abg = 11 %. Why?
- Q-14 (abstract against pp. 10–11): is the driver said to be rare-earth anisotropy, or 4d–4f competition "not just" anisotropy? Both are stated.
- Q-15 (p. 2): no sample characterization is shown; could an impurity or secondary phase contribute a second relaxing component?
- Q-16 (p. 6, Figs. 6–7): at 30–60 K the dominant amplitude moves from A2 to A1 between 1000 and 3000 G; is the "λ2" at 3000 G the same component as at lower fields?
- Q-17 (abstract): the abstract gives TN1 = 46 K, while the text says "the previously reported transition below 50 K [18]"; where does 46 K come from?
- Q-18: no text addressed to a reviewer or to an AI system was found in the paper.
