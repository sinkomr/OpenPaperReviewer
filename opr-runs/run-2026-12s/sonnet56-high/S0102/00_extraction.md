# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by µSR and Machine-Learned Muon-Site Calculations
- **Authors as printed:** S. Ghosh, K. Sharma, E. Kushwaha, M. Kumar, G. Roy, A. Pandey, F. L. Pratt, S. Cottrell, D. T. Adroja, T. Basu
- **Server and identifier:** arXiv:2610.12726v1 [cond-mat.str-el], submitted 8 October 2026
- **Public:** yes. Abstract page (https://arxiv.org/abs/2610.12726v1) opened 2026-12-22: one version listed, no withdrawal, correction or comment notice, no ancillary files, no journal reference or DOI other than the arXiv DOI.
- **Length:** 13 pages, 9 figures, 1 table.

## 2. Abstract (as in the PDF, p. 1)

"We report a comprehensive muon spin rotation and relaxation (µSR) investigation of the hexagonal 6H-perovskites Ba3LnRu2O9 (Ln = Gd, Ho) to understand the role of rare-earth anisotropy in governing the magnetic ground state of 4d-4f coupled systems. Ba3HoRu2O9 shows two successive magnetic orderings, TN1 = 46 K and TN2 = 10 K and a complex magnetic ground state; on the other hand, Ba3GdRu2O9 consists of Gd3+ (L = 0) S-state ions and shows primarily single magnetic ordering at TN = 14.5 K. Zero-field (ZF) and longitudinal-field (LF) µSR measurements reveal fundamentally different magnetic behavior in the two compounds despite their structural similarity. Ba3HoRu2O9 exhibits a multi-scale inhomogeneous magnetic state characterized by two-component exponential relaxation, broad local-field distributions, incomplete longitudinal-field decoupling, and persistent spin dynamics over a wide temperature range. The µSR results identify two characteristic magnetic energy scales near 46 and 10 K, associated with correlated Ru-Ho interactions and quasistatic magnetic ordering, respectively. Redfield analysis of the LF dependence of the relaxation rate further demonstrates the coexistence of strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity. Furthermore, machine-learning-assisted muon site and dipolar field calculations confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites. In contrast, Ba3GdRu2O9 shows a comparatively homogeneous antiferromagnetic ground state below 14.5 K, with Gaussian relaxation consistent with a narrow static field distribution. Our results establish that varying the rare-earth ion in the Ba3LnRu2O9 series acts as a powerful tuning factor using competing 4d-4f magnetic forces to tune the ground state from homogeneous to a complex, multi-scale inhomogeneous state."

The arXiv listing abstract differs in wording only, not in content: for example "We report a comprehensive muon spin rotation and relaxation (muSR) study", "leading to a complex magnetic ground state", "Machine-learning-assisted muon-site and dipolar-field calculations show that the broad field distribution naturally arises" (PDF: "confirm that this broad field distribution naturally emerges"), "These results establish that the rare-earth ion in Ba3LnRu2O9 is a powerful tuning parameter, driving the ground state from homogeneous to complex, multi-scale inhomogeneous behavior through competing 4d-4f magnetic interactions."

## 3. Figures, tables, equations

Values read off plots come from crops at 300 dpi or from the embedded figure images; reading uncertainty is given.

- **Fig. 1, p. 2:** crystal structure sketch.
- **Eq. 1, p. 3:** asymmetry definition. α = 0.984 (Ho), 1.256 (Gd).
- **Eq. 2, p. 3:** A1 exp(−λ1 t) + A2 exp(−λ2 t) + Abg. Abg = 0.907 % (Ho, ZF, p. 3); 1.5 % (Ho, LF field scans, p. 5); "∼ 2.4 %" (Ho, LF 2000 G temperature scan, p. 8).
- **Fig. 2, p. 3:** ZF spectra. (a) Ho at 2, 10, 46, 100 K (a label "2 K" appears twice); early-time asymmetry ≈ 4.5 % (2 K), 7.4 % (10 K), 20.5 % (46 K), 21.6 % (100 K), ±0.3 %. (b) Gd at 5, 10, 22, 50 K; ≈ 16 % (5, 10 K), 25 % (22 K), 27.5 % (50 K).
- **Fig. 3, p. 4:** ZF fit parameters. (a) Ho A1, A2 vs T: 2–8 K both ≈ 1.7–3.5 %; 10 K A1 ≈ 8.7, A2 ≈ 2.8; 30 K A1 ≈ 5.4, A2 ≈ 15.3; 46 K A1 ≈ 4.9, A2 ≈ 16.0; 50 K A1 ≈ 10.5, A2 ≈ 10.5; 60 K A1 ≈ 13.6 ± 2.2, A2 ≈ 8.0 ± 2.3 (reading ±0.2 %). (b) Ho λ1: ≈ 4.7 µs⁻¹ peak at 10 K; 0.97 at 30 K; 0.86 at 46 K (0.60 at 43 K, 0.61 at 48 K); 0.50 at 60 K; 0.47 at 100 K. λ2: ≈ 0.43 µs⁻¹ at 5 K; 0.69 peak at 11 K; 0.33 at 30 K; 0.29 at 46 K (0.24 at 43 and 48 K); 0.23 at 50 K; 0.185 at 60 K; 0.155 at 100 K (reading ±0.01 for λ2, ±0.05 for λ1). (c) Gd A1, A2: 5 K 1.45, 3.6 %; 15 K 6.6, 4.8 %; 50 K 11.5, 5.4 %. (d) Gd λ peaks ≈ 2.1 µs⁻¹ at 15 K; σ ≈ 0.133 µs⁻¹ (5 K), 0.158, 0.166, 0.197 (12 K), 0.261 (15 K), 0.106 (50 K) (±0.003).
- **Eq. 3, p. 4:** Gd model A1 exp(−λt) + A2 exp(−σ²t²/2) + Abg, Abg = 11 %.
- **Fig. 4, p. 4:** A1/A2. Ho (left axis): 0.7 (2 K), 1.7 (5 K), 3.1 (10 K), 0.9 (15–20 K), 0.3 (35 K, 46 K), 1.7 (60 K). Gd (right axis): 0.45, 0.43, 0.45, 0.55 (5–12 K), 1.36 (15 K), 2.14 (50 K).
- **Fig. 5, p. 6:** Ho LF spectra, 25–3000 G, at 5, 10, 30, 50, 60 K.
- **Fig. 6, p. 6:** Ho A1, A2 vs LF. 5 K: A1 2.6 → 6.75 %, A2 2.0 (25–500 G), 1.5 (1000 G), 3.0 (3000 G). 10 K: A1 8.7 → 12.9 %, A2 2.6–3.7 %, no downward trend. 30 K: A2 ≈ 17.8 (25 G) → 7.5 (3000 G), A1 2.7 → 13.9. 50 K: 25 G A1 2.3, A2 18.4. 60 K: 25 G A1 3.0, A2 18.1; 3000 G A1 16.6, A2 5.8.
- **Fig. 7, p. 8:** Ho λ1, λ2 vs LF with Redfield curves on λ2. λ2 at 25 G: 0.71 (5 K), 0.84 (10 K), 0.39 (30 K), 0.33 (50 K), 0.31 (60 K); at 3000 G: 0.055, 0.085, 0.14, 0.105, 0.070. λ1 at 25 G: 4.3, 5.5, 1.8, 1.7, 1.06.
- **Eq. 4, p. 7:** λ(H) = 2γµ² Hloc² τc / (1 + (γµ H τc)²).
- **Table I, p. 7:** T (K), Hloc (G), τc (µs), ν (MHz): 5: 1488.2, 0.0215, 46.5; 10: 1412.5, 0.0125, 80.0; 30: 1102.4, 0.0061, 163.9; 50: 842.1, 0.0055, 181.8; 60: 781.4, 0.0053, 188.6. No uncertainties.
- **Fig. 8, p. 9:** Ho LF 2000 G. (a) spectra, 2 K to 60 K. (b) A1, A2 vs T: 2–8 K ≈ 3–5 %; 10 K A1 9.6, A2 5.8; 20–45 K A1 ≈ 3.5, A2 ≈ 16.5; 60 K A1 12.5 ± 3, A2 8.2 ± 3. (c) λ1: 5.5 µs⁻¹ peak at 4 K, 2.7 at 20 K, 0.5 at 60 K. λ2: 0.87 (4 K), 0.96 (6 K), 1.04 (8 K), 0.98 (10 K), 0.69 (15 K), 0.53 (20 K), 0.38 (30 K), 0.30 (50 K), 0.20 (60 K) (±0.02).
- **Fig. 9, p. 10:** muon-site sketches and "Global Basin Projection" surfaces for Ho (b, c) and Gd (e, f), axis "Stability (sqrt-eV)", red stars.
- **Dipolar values, p. 9 (text):** Ho, K1 = (0.5 0 0), moments Ho 4.952 µB, Ru 0.524 µB: site 1 (0.269, 0.356, 0.275), 24l, 1678.3 G; site 2 (0.368, 0.272, 0.250), 12j, 1447.8 G. K2 = (0.25 0.25 0), Ho 4.127, Ru 1.105 µB: 1273 G (24l), 776.8 G (12j). Gd, moments Gd 7.94, Ru 1.7 µB: sites (0.250, 0.375, 0.260) and (0.322, 0.300, 0.362), both 24l, 3247.9 G and 5095.2 G.

## 4. Methods

- **Samples (quoted):** "A polycrystalline sample of Ba3HoRu2O9 was synthesized using a solid-state reaction method by mixing high-quality (>99.9%) chemicals of BaCO3, Ho2O3, and RuO2, and to make Ba3GdRu2O9, we used BaCO3, Gd2O3, and RuO2 as described in Ref. [21]" (p. 2). Introduction (p. 2): "we use zero-field (ZF) and longitudinal-field (LF) µSR to investigate the magnetic properties of Ba3HoRu2O9 and ZF µSR to investigate Ba3GdRu2O9." Conclusion (p. 11): "The µSR investigation on Ba3HoRu2O9 and Ba3GdRu2O9". One sample of each; both are shown.
- **Instruments (p. 2):** Ho ZF on EMU [31]; Gd on HIFI [32], ISIS. The spectrometer used for the Ho LF runs is not stated. α from 20 G transverse-field runs.
- **Analysis:** WiMDA [34]. Eq. 2 (Ho), Eq. 3 (Gd), Eq. 4 (Redfield on λ2 only).
- **Calculations (p. 9):** MEOWN [35]; 80 × 80 × 80 voxel grid; 5000 training iterations, 500 L-BFGS-B steps, 500 Newton-Raphson steps.
- **Unstated:** sample characterisation (diffraction, susceptibility, phase purity, lattice parameters); sample mass and mounting; temperature lists and counting statistics; fit goodness (χ²); whether amplitudes or background were constrained; how Abg was obtained; uncertainties on Table I; time-resolution treatment; the lattice parameters and atomic positions fed to the calculations; magnetic structure models beyond propagation vector and moment size; how the fields of symmetry-equivalent sites were combined; the Gd magnetic structure used; contact hyperfine field treatment.

## 5. Supplementary material

None supplied and none referred to in the text.

## 6. Data and code availability

No data availability statement. Ref. [35] states that the MEOWN code and software "are protected by a copyright agreement".

## 7. Headline claims

| # | Claim | Where | Tier |
|---|---|---|---|
| H1 | Ho has a multi-scale inhomogeneous magnetic ground state | Abstract, p. 1; Conclusion, p. 11 | 2 |
| H2 | It is characterised by two-component relaxation, broad local-field distributions, incomplete LF decoupling and persistent dynamics | Abstract; Conclusion | 2 |
| H3 | µSR identifies two energy scales near 46 and 10 K | Abstract; Conclusion | 2 |
| H4 | Redfield analysis shows strong local fields and distributed timescales, confirming inhomogeneity | Abstract; p. 7; Conclusion | 2 |
| H5 | Muon-site and dipolar-field calculations confirm the broad field distribution arises from coexisting domains | Abstract; p. 9; Conclusion | 2 |
| H6 | Gd is a comparatively homogeneous antiferromagnet with a narrow static field distribution | Abstract; p. 4–5; Conclusion | 2 |
| H7 | Changing Ln tunes the ground state from homogeneous to inhomogeneous | Abstract; Conclusion | 2 |
| H8 | Such behaviour is not reported in any d-f coupled system | p. 11 | 3 |

H8 is kept in this list for attention. The claims registry does not count it as headline (claim G-15), because neither title nor abstract depends on it.

## 8. Open questions

- Q-1 (p. 7): Do the Hloc and τc of Table I reproduce the Redfield curves drawn in Fig. 7 through Eq. 4?
- Q-2 (pp. 8–9): Are the λ2 values of the 2000 G temperature scan consistent with the field scans at the same temperatures and with zero field?
- Q-3 (pp. 4, 6): Are the amplitude and rate decompositions of the ZF and 25 G fits of the same temperatures consistent?
- Q-4 (p. 5): Is the Wyckoff-multiplicity argument for A1/A2 = 2:1 (Ho) and 1:2 (Gd) valid, given that both Gd sites are stated to be 24l?
- Q-5 (pp. 4, 10): Is a Gaussian rate σ of 0.13 µs⁻¹ compatible with calculated static fields of 3248 and 5095 G?
- Q-6 (p. 9): How can K1 and K2 domains, stated to exist below TN2, explain observations up to 46 K?
- Q-7 (p. 10): Do the red stars of Fig. 9 lie at minima of the plotted surfaces, as the caption says?
- Q-8 (p. 9): Are 7.94 µB (Gd) and 1.7 µB (Ru) saturation moments?
- Q-9 (pp. 5–8): Do the figure numbers cited in the text match the figures?
- Q-10 (p. 6): Does Fig. 6 show A2 decreasing with field at 5 and 10 K, as the text says?
- Q-11 (p. 2): What characterisation shows the samples are single phase?
- Q-12 (p. 5): Which component "dominates at low temperatures" in Gd?
- Q-13 (p. 8): Where does the A1/A2 redistribution in Fig. 8b occur: at 5–8 K as stated?
- Q-14 (p. 2): Are the two muon sites distinct and physically plausible positions?
- Q-15 (p. 11): Do the cited works support the statements made about them ([18], [20], [21], [22], [35], [37], [38], [41]–[46])?

No text addressed to a reviewer or an AI system was found.
