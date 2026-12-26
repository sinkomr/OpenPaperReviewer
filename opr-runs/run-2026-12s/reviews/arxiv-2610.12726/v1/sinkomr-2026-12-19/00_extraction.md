# Phase 0: Intake and extraction

Review started 2026-12-19 (system clock). Standard review; the intake question was not asked because the run is automated (see `prompt.md`). Scope check: the paper reports new µSR measurements of its own (ZF and LF µSR on Ba3HoRu2O9, ZF µSR on Ba3GdRu2O9, both measured at ISIS), so it is in scope. The PDF (13 pages) was read in full as text and page images; figure panels were enlarged at 300 dpi where values were read off.

## 1. Bibliographic header

- Title: "Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by µSR and Machine-Learned Muon-Site Calculations"
- Authors as printed: S. Ghosh, K. Sharma, E. Kushwaha, M. Kumar, G. Roy, A. Pandey, F. L. Pratt, S. Cottrell, D. T. Adroja, T. Basu
- Venue: arXiv preprint, cond-mat.str-el (cross-list physics.comp-ph); submitted 8 Oct 2026
- Identifier: arXiv:2610.12726; version reviewed: v1 (only version listed on 2026-12-19)
- Publicly available: yes (https://arxiv.org/abs/2610.12726v1)
- Notices: the arXiv abstract page (opened 2026-12-19) shows no correction, expression of concern, retraction or comment; no ancillary files are listed. No published journal version was found listed on the page.

## 2. Abstract (verbatim, from the paper's first page)

"We report a comprehensive muon spin rotation and relaxation (µSR) investigation of the hexagonal 6H-perovskites Ba3 LnRu2 O9 (Ln = Gd, Ho) to understand the role of rare-earth anisotropy in governing the magnetic ground state of 4d-4f coupled systems. Ba3 HoRu2 O9 shows two successive magnetic orderings, TN 1 = 46 K and TN 2 = 10 K and a complex magnetic ground state; on the other hand, Ba3 GdRu2 O9 consists of Gd3+ (L = 0) S-state ions and shows primarily single magnetic ordering at TN = 14.5 K. Zero-field (ZF) and longitudinal-field (LF) µSR measurements reveal fundamentally different magnetic behavior in the two compounds despite their structural similarity. Ba3 HoRu2 O9 exhibits a multi-scale inhomogeneous magnetic state characterized by two-component exponential relaxation, broad local-field distributions, incomplete longitudinal-field decoupling, and persistent spin dynamics over a wide temperature range. The µSR results identify two characteristic magnetic energy scales near 46 and 10 K, associated with correlated Ru-Ho interactions and quasi-static magnetic ordering, respectively. Redfield analysis of the LF dependence of the relaxation rate further demonstrates the coexistence of strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity. Furthermore, machine-learning-assisted muon site and dipolar field calculations confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites. In contrast, Ba3 GdRu2 O9 shows a comparatively homogeneous antiferromagnetic ground state below 14.5 K, with Gaussian relaxation consistent with a narrow static field distribution. Our results establish that varying the rare-earth ion in the Ba3 LnRu2 O9 series acts as a powerful tuning factor using competing 4d-4f magnetic forces to tune the ground state from homogeneous to a complex, multi-scale inhomogeneous state."

The abstract on the arXiv listing differs in wording. Differences that matter: the listing says "Ba3HoRu2O9 exhibits two successive magnetic orderings at TN1 = 46 K and TN2 = 10 K, leading to a complex magnetic ground state"; "reveal markedly different magnetic behavior" (paper: "fundamentally different"); "Redfield analysis further demonstrates strong local magnetic fields and distributed spin fluctuation timescales, confirming magnetic inhomogeneity" (paper: "...demonstrates the coexistence of strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity"); "calculations show that the broad field distribution naturally arises from muons sensing distinct coexisting magnetic domains at different structural sites" (paper: "confirm that this broad field distribution naturally emerges"); and "These results establish that the rare-earth ion in Ba3LnRu2O9 is a powerful tuning parameter, driving the ground state from homogeneous to complex, multi-scale inhomogeneous behavior through competing 4d-4f magnetic interactions" (paper: "Our results establish that varying the rare-earth ion ... acts as a powerful tuning factor using competing 4d-4f magnetic forces to tune the ground state ..."). Claims are judged on the paper's wording.

## 3. Figures, tables and equations

Pages are PDF pages. Readings from enlarged panels (300 dpi) carry the reading uncertainty given.

- **Fig. 1 (p. 2).** Crystal structure of Ba3LnRu2O9 (face-sharing Ru2O9 dimers, corner-sharing LnO6). No values.
- **Eq. (1) (p. 3).** A(t) = A0 P(t) = (NF − αNB)/(NF + αNB). Text (p. 3): α = 0.984 (Ho compound), 1.256 (Gd compound), from 20 G transverse-field runs.
- **Eq. (2) (p. 3).** A(t) = A1 e^(−λ1 t) + A2 e^(−λ2 t) + Abg, used for ZF and LF data of Ba3HoRu2O9. Text: Abg = 0.907 % (ZF, p. 3); 1.5 % (LF field scans, p. 5); ~2.4 % (2000 G temperature scan, p. 8).
- **Eq. (3) (p. 4).** A(t) = A1 e^(−λt) + A2 e^(−σ²t²/2) + Abg, for Ba3GdRu2O9 ZF data. Text: Abg = 11 %.
- **Eq. (4) (p. 7).** Redfield form λ(H) = 2γμ² Hloc² τc / (1 + (γμ H τc)²), fitted to λ2(H) only.
- **Fig. 2 (p. 3).** ZF spectra with fits. (a) Ho: 100, 46, 10, 2 K; initial asymmetry ≈ 21.5 ± 0.5 % at 100 K and 46 K, ≈ 7 % at 10 K, ≈ 3–5 % at 2 K. (b) Gd: 50, 22, 10, 5 K; initial total ≈ 27 ± 1 %, with 5 K and 10 K traces starting ≈ 16 % and flattening near 11 % at 12 µs.
- **Fig. 3 (p. 4).** Fit parameters vs T. (a) Ho initial asymmetries: at 60–100 K A1 ≈ 11–13.5 (±2 %) and A2 ≈ 8–10 (±2 %), sum ≈ 21–22 %; at 10–20 K A1 ≈ 9–10, A2 ≈ 8.4–10.6, sum ≈ 19–20 %; at 2–7 K A1 ≈ 2.0–2.8 (±0.3), A2 ≈ 1.6–2.4 (±0.3), sum ≈ 4.3–5.0 ± 0.5 %. Between 20 and 45 K A2 rises to ≈ 15.8 (35 K) while A1 falls to ≈ 4.8 (35 K), the sum staying near 20–21 %; single points at 43 and 46 K break the trend (A1 9.4, 4.9; A2 11.3, 16.0). (b) Ho rates: λ1 peaks at 4.7 ± 0.3 µs⁻¹ at 10 K and is 0.45–0.5 µs⁻¹ at 60–100 K; λ2 peaks at 0.69 ± 0.02 µs⁻¹ at 11 K, 0.18–0.2 µs⁻¹ at 60–100 K; both show a one-point bump at 46 K (λ1 ≈ 0.86 vs ≈ 0.60 at 43 and 48 K; λ2 ≈ 0.285 vs ≈ 0.24). Neither rate returns to zero up to the highest temperature measured, 100 K. (c) Gd: at ≤ 12 K A1 ≈ 1.3–1.9, A2 ≈ 3.4–3.8, sum ≈ 5.0–5.3 %; at 50 K A1 ≈ 11.5, A2 ≈ 5.4, sum ≈ 16.9 % (all ±0.3 %, ±0.7 % at 50 K); the step in both occurs between 12 and 15 K. (d) Gd: λ peaks at ≈ 2.3 µs⁻¹ at 15 K; σ ≈ 0.13 µs⁻¹ at 5 K, peaks at 0.262 ± 0.005 µs⁻¹ at 15 K, 0.106 µs⁻¹ at 50 K.
- **Fig. 4 (p. 4).** A1/A2 vs T. Ho: ≈ 0.7 (2 K), 1.3–1.8 (3–9 K), 3.1 (10 K), ≈ 1–1.9 (11–17 K), ≈ 0.3–0.9 (20–46 K), 1.1–1.7 (50–100 K). Gd: ≈ 0.34–0.55 for T ≤ 12 K ("settles right around 0.5"), rising to ≈ 2.1 at 50 K. (±0.1 at low T.)
- **Fig. 5 (p. 6).** LF spectra of Ho at 5, 10, 30, 50, 60 K, 25 G and 3000 G (and intermediate fields). At 5 K, initial asymmetry ≈ 5 % at 25 G and ≈ 9 % at 3000 G; at 30–60 K ≈ 21–22 % at both. Spectra extend to 12 µs.
- **Fig. 6 (p. 6).** A1, A2 vs LF (25–3000 G, 8 values). 5 K: A1 ≈ 2.5 → 6.8 %, A2 ≈ 2.0 → 3.0 % (A2 flat within error, then rising at 3000 G). 10 K: A1 ≈ 8.8 → 13, A2 ≈ 3.2–3.7 flat. 30, 50, 60 K: A2 ≈ 18 → 7.5, 5.7 and A1 ≈ 2.5–3 → 14–16.5 %; A1 + A2 ≈ 20–22 % throughout.
- **Fig. 7 (p. 8).** λ2(H) and λ1(H) with Redfield curves on λ2. 5 K: λ2 plateau ≈ 0.62 ± 0.03 µs⁻¹ below 200 G, ≈ 0.25 ± 0.02 at 1000 G, ≈ 0.06 ± 0.02 at 3000 G (curve; the data point at 3000 G is ≈ 0.05); λ1 ≈ 2.3–6.3 µs⁻¹ with large scatter. 50 K: λ2 plateau ≈ 0.31 µs⁻¹, ≈ 0.12 at 3000 G.
- **Table I (p. 7).** Redfield parameters: T (K) / Hloc (G) / τc (µs) / ν (MHz) / state: 5 / 1488.2 / 0.0215 / 46.5 / Ordered; 10 / 1412.5 / 0.0125 / 80.0 / Ordered (TN2); 30 / 1102.4 / 0.0061 / 163.9 / Spin reorientation; 50 / 842.1 / 0.0055 / 181.8 / Paramagnetic; 60 / 781.4 / 0.0053 / 188.6 / Paramagnetic. No uncertainties are given. ν = 1/τc.
- **Fig. 8 (p. 9).** LF = 2000 G temperature scan, 2–60 K. (a) spectra; at 2 K the asymmetry starts ≈ 7 % and sits near the fitted Abg (≈ 2.4 %) by 12 µs; at 60 K it starts ≈ 22 %. (b) A1 ≈ 3.5–4.5 (T ≤ 8 K), ≈ 9.6 (11 K), ≈ 3.5 (20–45 K); A2 ≈ 3 (T ≤ 8 K), ≈ 16.5 (20–45 K); sum ≈ 20 % for 20–45 K, ≈ 7.5 % at ≤ 8 K. (c) λ1 ≈ 5.5 (4 K), ≈ 3 (15 K), ≈ 0.5 µs⁻¹ (60 K); λ2 ≈ 0.95 at ≈ 8 K and 0.15–0.3 at ≥ 20 K.
- **Fig. 9 (p. 10).** MEOWN-predicted muon sites and "electrostatic energy global basin projections" (3D surfaces with "Stability Index" colour scale 0–0.35, no energies in eV given) for Ho and Gd compounds.
- **Values in the text (p. 9).** Calculation settings: 80×80×80 voxel grid, 5000 training iterations, 500 L-BFGS-B steps, 500 Newton-Raphson steps. Ho, K1 = (0.5 0 0) with Ho = 4.952 µB, Ru = 0.524 µB: site 1 (0.269, 0.356, 0.275), Wyckoff 24l, 1678.3 G; site 2 (0.368, 0.272, 0.250), 12j, 1447.8 G. K2 = (0.25 0.25 0), Ho = 4.127 µB, Ru = 1.105 µB: 1273 G (24l), 776.8 G (12j). Gd: Gd = 7.94 µB, Ru = 1.7 µB; two 24l sites (0.250, 0.375, 0.260), (0.322, 0.300, 0.362); 3247.9 G and 5095.2 G.

## 4. Methods (as stated)

Samples (p. 2, 3): one polycrystalline Ba3HoRu2O9 (solid-state reaction from BaCO3, Ho2O3, RuO2, ">99.9%" chemicals; no temperatures, atmosphere or durations); one Ba3GdRu2O9 "as described in Ref. [21]". Instruments (p. 2): ZF µSR on Ba3HoRu2O9 on EMU; the Gd compound on HIFI (ISIS). The instrument for the Ho LF runs is not stated. Holder: silver (p. 3). Asymmetry from forward/backward detector groups, α from 20 G transverse-field runs; analysis with WiMDA [34]; time window displayed to 12 µs. Ho ZF: 2–100 K; Ho LF: 5, 10, 30, 50, 60 K at 25–3000 G; 2000 G scan 2–60 K; Gd ZF: ≈ 5–50 K only. Calculations: MEOWN [35], a physics-informed neural muon-site code by the authors, described in a separate preprint; dipolar fields from point-dipole sums using "saturation effective magnetic moments".

Left unstated: sample characterisation of any kind (X-ray/neutron pattern, phase purity, Ru valence, oxygen content, impurity phases such as Ho2O3, BaRuO3, RuO2); sample mass, geometry and the fraction of muons stopping in silver; the spectrometer for Ho LF; time binning, fit range and starting values; whether Abg, α and amplitudes were free or fixed in each fit; any fit-quality statistic (χ²) or how the error bars were obtained; the reason for different Abg between data sets (0.907, 1.5, ≈ 2.4 % Ho; 11 % Gd); the temperature of the neutron moments used in the calculation and the source of the "saturation effective" moments; the uncertainties on Table I; muon site energies, relaxation and zero-point treatment, and benchmarking in this paper; sample environment (cryostat) and temperature stability; run counts and numbers of independent samples.

## 5. Supplementary material

None supplied, and the main text does not refer to any ("Supplemental Material" is not mentioned). No ancillary files on the arXiv listing.

## 6. Data and code availability

No data or code availability statement; MEOWN code "protected by a copyright agreement (SW-2026023675, Copyright Office, Govt. of India)" (ref. [35]); beam-time proposals RB2510553 (EMU) and XB2590019 (HIFI) are cited as refs [47], [48] with no data identifiers.

## 7. Headline claims

- H-1: "Ba3 HoRu2 O9 exhibits a multi-scale inhomogeneous magnetic state characterized by two-component exponential relaxation, broad local-field distributions, incomplete longitudinal-field decoupling, and persistent spin dynamics over a wide temperature range." (Abstract, p. 1) Tier 2.
- H-2: "The µSR results identify two characteristic magnetic energy scales near 46 and 10 K, associated with correlated Ru-Ho interactions and quasi-static magnetic ordering, respectively." (Abstract) Tier 2.
- H-3: "Redfield analysis ... demonstrates the coexistence of strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity." (Abstract; Sec. III, p. 7) Tier 2.
- H-4: "machine-learning-assisted muon site and dipolar field calculations confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites." (Abstract; p. 9) Tier 2.
- H-5: "Ba3 GdRu2 O9 shows a comparatively homogeneous antiferromagnetic ground state below 14.5 K, with Gaussian relaxation consistent with a narrow static field distribution." (Abstract; p. 4–5) Tier 2.
- H-6: "Our results establish that varying the rare-earth ion in the Ba3 LnRu2 O9 series acts as a powerful tuning factor using competing 4d-4f magnetic forces to tune the ground state from homogeneous to a complex, multi-scale inhomogeneous state." (Abstract; Conclusion) Tier 3: a general statement about a series from two members.
- H-7: Persistent spin dynamics and incomplete LF decoupling in the ordered state of the Ho compound (Sec. III, p. 5–8; Conclusion). Tier 2.
- H-8: "The strong spin-orbit coupling and rare earth anisotropy of Ho3+ stabilize distributed magnetic dynamics, whereas the isotropic Gd3+ moments favor conventional magnetic order." (Conclusion, p. 12) Tier 2.

## 8. Open questions

- Q-1 (p. 3, 4): The Ho ZF asymmetry sums to ≈ 21–22 % above 50 K but ≈ 4.5 % below 7 K (Fig. 3a): ≈ 78 % of the sample signal is not in the fitted spectra at low T, more than the "2/3" stated. What does the fitted tail say about the field distribution that carries the "broad local-field distribution" claim?
- Q-2 (p. 3): Abg is called "temperature-independent" yet is 0.907 %, 1.5 % and ≈ 2.4 % in three fits of the same sample, and 11 % for the Gd sample. Was it free in each fit?
- Q-3 (p. 3, Fig. 3): Is the A1/A2 anti-correlation between 20 and 50 K (sum conserved at ≈ 21 %, single-point excursions at 43 and 46 K larger than the error bars) a physical redistribution or the degeneracy of two exponentials with a rate ratio of only 2–3?
- Q-4 (p. 3, 4): Finite relaxation is stated to persist "up to nearly TN1 ~ 46 K", yet Fig. 3b shows λ1 ≈ 0.5 and λ2 ≈ 0.2 µs⁻¹ constant out to 100 K. What does the 46 K scale rest on, besides one data point?
- Q-5 (p. 3): The paper itself says the missing oscillation may lie beyond the ISIS pulse-width limit. Is "absence of oscillations suggests broadly distributed fields" then testable?
- Q-6 (p. 7, Table I; p. 8, Fig. 7): With γμ = 2π × 135.5 MHz/T, Table I values (Hloc = 1488 G, τc = 0.0215 µs) in Eq. (4) give a zero-field rate λ(0) ≈ 690 µs⁻¹, against ≈ 0.6 µs⁻¹ plotted in Fig. 7a. How were Hloc and τc obtained?
- Q-7 (p. 7): λ2 only is fitted by a single Lorentzian (one τc per temperature); what in this shows "distributed spin fluctuation timescales"?
- Q-8 (p. 7): γμHlocτc = 2.7 at 5 K from Table I; Redfield/BPP form requires γμHlocτc ≪ 1. Is the model valid there?
- Q-9 (p. 4, 5, Fig. 3c, 4): Gd: the sum A1 + A2 falls from ≈ 17 % to ≈ 5 % through TN, yet A1:A2 = 1:2 is read as the 1/3:2/3 static split. Which part of the signal carries the 2/3?
- Q-10 (p. 4, Fig. 3d; p. 9): The Gd Gaussian rate σ = 0.11–0.26 µs⁻¹ corresponds to a field width of ≈ 1.2–3.1 G; the calculated Gd fields are 3248 and 5095 G. How do these "align perfectly"?
- Q-11 (p. 9): The moments used (Ho 4.952/4.127 µB) vs the neutron values in the cited ref. [18]: where do they come from?
- Q-12 (p. 9): No benchmark or validation of MEOWN on these compounds is given in the paper; the cited preprint [35] cites the present paper as the experimental reference for its Ho and Gd sites. Is there an independent check?
- Q-13 (p. 5, 6, 8): Text says A2 decreases with LF at 5 and 10 K; Fig. 6a,b shows A2 flat. Text refers to Fig. 7a-c, 7b, 7c for the 2000 G scan, which is Fig. 8, and to Fig. 6(a-e) for the Redfield fits, which are in Fig. 7. Which figures are meant?
- Q-14 (p. 4, 5): Ho (EMU) and Gd (HIFI) were measured on different spectrometers, Gd only in ZF over 5–50 K and Ho over 2–100 K with LF. Is the Gd/Ho contrast partly instrumental or a result of the unequal data?
- Q-15 (p. 2): No sample characterisation is shown for either compound. Could an impurity (e.g. Ho2O3) contribute a second relaxation component?
- Q-16 (p. 12): The Conclusion says rare-earth anisotropy "controls" the ground state; the Discussion (p. 10) says the state "is not just a basic result of Ho being anisotropic". Which is intended?
- Q-17 (p. 12): No text addressed to a reviewer or to an AI system was found in the paper.
