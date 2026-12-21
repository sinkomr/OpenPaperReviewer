# Phase 0: Extraction

Page numbers are those of the arXiv PDF (13 pages). Values "read from" a figure were read from the panel cropped and rendered at 300 dpi or more; the uncertainty given is the reading uncertainty of the axis, not the paper's error bar.

## 1. Bibliographic header

- **Title:** Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by µSR and Machine-Learned Muon-Site Calculations
- **Authors as printed:** S. Ghosh, K. Sharma, E. Kushwaha, M. Kumar, G. Roy, A. Pandey, F. L. Pratt, S. Cottrell, D. T. Adroja, T. Basu
- **Venue:** arXiv preprint, cond-mat.str-el (cross-list physics.comp-ph)
- **Identifier:** arXiv:2610.12726; DOI 10.48550/arXiv.2610.12726
- **Version reviewed:** v1, submitted 8 October 2026 (the only version on the listing on 2026-12-20)
- **Publicly available:** yes
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2610.12726v1, opened 2026-12-20) carries no withdrawal, correction or comment line, no journal reference and no ancillary files.

## 2. Abstract

### As printed in the paper (p. 1)

"We report a comprehensive muon spin rotation and relaxation (µSR) investigation of the hexagonal 6H-perovskites Ba3LnRu2O9 (Ln = Gd, Ho) to understand the role of rare-earth anisotropy in governing the magnetic ground state of 4d-4f coupled systems. Ba3HoRu2O9 shows two successive magnetic orderings, TN1 = 46 K and TN2 = 10 K and a complex magnetic ground state; on the other hand, Ba3GdRu2O9 consists of Gd3+ (L = 0) S-state ions and shows primarily single magnetic ordering at TN = 14.5 K. Zero-field (ZF) and longitudinal-field (LF) µSR measurements reveal fundamentally different magnetic behavior in the two compounds despite their structural similarity. Ba3HoRu2O9 exhibits a multi-scale inhomogeneous magnetic state characterized by two-component exponential relaxation, broad local-field distributions, incomplete longitudinal-field decoupling, and persistent spin dynamics over a wide temperature range. The µSR results identify two characteristic magnetic energy scales near 46 and 10 K, associated with correlated Ru-Ho interactions and quasistatic magnetic ordering, respectively. Redfield analysis of the LF dependence of the relaxation rate further demonstrates the coexistence of strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity. Furthermore, machine-learning-assisted muon site and dipolar field calculations confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites. In contrast, Ba3GdRu2O9 shows a comparatively homogeneous antiferromagnetic ground state below 14.5 K, with Gaussian relaxation consistent with a narrow static field distribution. Our results establish that varying the rare-earth ion in the Ba3LnRu2O9 series acts as a powerful tuning factor using competing 4d-4f magnetic forces to tune the ground state from homogeneous to a complex, multi-scale inhomogeneous state."

### As on the arXiv listing

The listing abstract is a lightly reworded version of the same nine sentences ("study" for "investigation", "markedly different" for "fundamentally different", "show that the broad field distribution naturally arises" for "confirm that this broad field distribution naturally emerges", "is a powerful tuning parameter, driving the ground state" for "acts as a powerful tuning factor ... to tune the ground state"). No number or claim differs between the two. The review quotes the abstract as printed in the PDF.

## 3. Figures, tables and equations

- **Fig. 1 (p. 2).** Crystal structure of Ba3LnRu2O9: face-sharing Ru2O9 dimers linked by corner-sharing LnO6 octahedra. No values.
- **Eq. (1) (p. 3).** Asymmetry A(t) = A0 P(t) = (NF − αNB)/(NF + αNB). α = 0.984 (Ho compound) and 1.256 (Gd compound), "determined from transverse-field measurements with a 20 G field" (p. 3).
- **Eq. (2) (p. 3).** Ho fit function: A(t) = A1 exp(−λ1 t) + A2 exp(−λ2 t) + Abg. Abg = 0.907 % (ZF, p. 3); 1.5 % (LF field scans, p. 5); ~2.4 % (2000 G temperature scan, p. 7).
- **Fig. 2a (p. 3).** ZF spectra of Ba3HoRu2O9 at 100, 46, 10 and 2 K, 0–12 µs, with fits. Read from the panel: asymmetry at the first time bin ≈ 21.5 % (100 K), ≈ 20.5 % (46 K), ≈ 7.5 % (10 K), ≈ 4.5 % (2 K), each ± 0.5 %. No oscillation at any temperature.
- **Fig. 2b (p. 3).** ZF spectra of Ba3GdRu2O9 at 50, 22, 10 and 5 K with fits. Read: first-bin asymmetry ≈ 27.5 % (50 K), ≈ 25 % (22 K), ≈ 16 % (10 K and 5 K), ± 0.5 %; the 5 K and 10 K curves decay from ≈ 16 % to ≈ 11–12 % at 12 µs. No oscillation.
- **Eq. (3) (p. 4).** Gd fit function: A(t) = A1 exp(−λt) + A2 exp(−σ²t²/2) + Abg, Abg = 11 %.
- **Fig. 3a (p. 4).** Ba3HoRu2O9 ZF amplitudes vs T (2–100 K), with error bars. Read (± 0.3 %): 2 K: A1 ≈ 1.95, A2 ≈ 2.4; 8 K: 3.4, 1.95; 10 K: 8.7, 2.8; 11 K: 9.95, 5.2; 12 K: 9.9, 6.9; 20 K: 9.5, 10.6; 30 K: 5.4, 15.3; 35 K: 4.8, 15.8; 43 K: 9.4, 11.3; 46 K: 4.9, 16.0; 48 K: 8.6, 12.2; 60 K: 13.6, 8.0; 100 K: 12.0, 9.8. Sum A1 + A2 ≈ 4.4 % at 2 K, 5.4 % at 8 K, 11.5 % at 10 K, ≈ 20–21 % from 20 K to 100 K. Error bars on A1 and A2 above 40 K are ≈ ±1 to ±2.5 %. Vertical axis label reads "Initial asimmetry %".
- **Fig. 3b (p. 4).** Ba3HoRu2O9 ZF rates vs T. Read: λ1 peaks at ≈ 4.7 µs⁻¹ at 10 K; λ2 peaks at ≈ 0.69 µs⁻¹ at 11 K; λ1 ≈ 1.06 (20 K), 0.96 (30 K), 0.6 (43 K), 0.85 (46 K), 0.6 (48 K), 0.5 (60 K), 0.45 (90 and 100 K) µs⁻¹ (± 0.05); λ2 ≈ 0.36 (20 K), 0.33 (30 K), 0.24 (43 K), 0.285 (46 K), 0.245 (48 K), 0.185 (60 K), 0.155 (90 and 100 K) µs⁻¹ (± 0.01).
- **Fig. 3c (p. 4).** Ba3GdRu2O9 amplitudes vs T (5–50 K). Legend: A1 blue, A2 red. Read (± 0.2 %): 5 K: A1 ≈ 1.4, A2 ≈ 3.6; 8 K: 1.3, 3.8; 10 K: 1.6, 3.6; 12 K: 1.85, 3.4; 15 K: 6.6, 4.8; 17 K: 7.2, 5.75; 20 K: 7.8, 5.9; 30 K: 9.4, 5.95; 50 K: 11.5, 5.4. Sum ≈ 5.0 % (5 K), 11.4 % (15 K), 13.7 % (20 K), 16.9 % (50 K).
- **Fig. 3d (p. 4).** Ba3GdRu2O9 rates vs T. Read: λ peaks at ≈ 2.1 µs⁻¹ at 15 K, ≈ 0.7 at 5 K, ≈ 0.4 at 50 K (axis bottom, ± 0.1); σ peaks at ≈ 0.26 µs⁻¹ at 15 K, ≈ 0.13 at 5 K, ≈ 0.105 at 50 K (± 0.005).
- **Fig. 4 (p. 4).** A1/A2 vs T for both compounds; no error bars. Read: Ho (left axis, ± 0.05): 0.71 (2 K), 1.27 (3 K), 1.68 (5 K), 1.43 (6 K), 1.77 (8 K), 3.07 (10 K), 1.9 (11 K), ≈ 0.9 (15–20 K), 0.3–0.5 (25–46 K, except 0.83 at 43 K; 0.70 at 48 K), 1.0–1.7 (50–100 K). Gd (right axis, ± 0.03): 0.45 (5 K), 0.43 (8 K), 0.46 (10 K), 0.55 (12 K), 1.37 (15 K), rising to 2.14 (50 K).
- **Fig. 5 (p. 6).** LF spectra of Ba3HoRu2O9 at 5, 10, 30, 50, 60 K for fields labelled from 25 G to 3000 G. Read: at 5 K the first-bin asymmetry is ≈ 5 % at 25 G and ≈ 9 % at 3000 G; at 30, 50 and 60 K the 25 G and 3000 G curves start at ≈ 21–22 % and differ by ≈ 1–2 % at late times.
- **Fig. 6 (p. 6).** Field dependence of A1, A2 (caption). Fields: 25, 50, 75, 100, 200, 500, 1000, 3000 G (eight points per temperature). Read: 5 K: A1 ≈ 2.6 → 6.75, A2 ≈ 2.0 (25–500 G), 1.5 (1000 G), 3.05 (3000 G); 10 K: A1 ≈ 8.7 → 12.9, A2 ≈ 2.6–3.7 with no trend; 30 K: A1 ≈ 2.7 → 13.9, A2 ≈ 17.8 → 7.5; 50 K: A1 2.4 → 15, A2 18.4 → 7.1; 60 K: A1 and A2 cross twice with error bars up to ± 4 %.
- **Fig. 7 (p. 8).** Field dependence of λ1 and λ2 with "Redfield fits to λ2(H)" (caption). Read, low-field plateau of the fitted curve: ≈ 0.60 µs⁻¹ (5 K), 0.83 (10 K), 0.385 (30 K), 0.313 (50 K), 0.275 (60 K), each ± 0.02; fitted curve at 3000 G: ≈ 0.05 (5 K), 0.08 (10 K), 0.15 (30 K), 0.12 (50 K), 0.075 (60 K). At 30 K and 50 K only the 3000 G point lies clearly below the plateau. Field at which the fitted curve falls to half its plateau (Lorentzian fitted to the drawn curve, read in Phase 7): ≈ 900 G (5 K), 1075 G (10 K), 2450 G (30 K), 2400 G (50 K), 1870 G (60 K). λ1 at 5 K scatters between ≈ 3.3 and 6.3 µs⁻¹ below 500 G and is ≈ 2.2 at 3000 G.
- **Eq. (4) (p. 7).** λ(H) = 2γµ²Hloc²τc / [1 + (γµHτc)²].
- **Table I (p. 7).** "Parameters obtained from the Redfield analysis": T (K), Hloc (G) for λ2, τc (µs), ν (MHz), State: 5, 1488.2, 0.0215, 46.5, Ordered; 10, 1412.5, 0.0125, 80.0, Ordered (TN2); 30, 1102.4, 0.0061, 163.9, Spin reorientation; 50, 842.1, 0.0055, 181.8, Paramagnetic; 60, 781.4, 0.0053, 188.6, Paramagnetic. No uncertainties.
- **Fig. 8 (p. 9).** LF 2000 G: (a) spectra from 60 K to 2 K; (b) A1, A2 vs T; (c) λ1, λ2 vs T. Read: A1 ≈ 3.0 (2 K), 4.4–4.8 (4–8 K), 9.6 (10 K), 7.9 (12 K), 5.8 (15 K), 3.4 (20–45 K); A2 ≈ 2.9–3.6 (2–8 K), 5.8 (10 K), 9.3 (12 K), 13.0 (15 K), 16.5 (20–50 K); λ1 maximum ≈ 5.5 µs⁻¹ at 4 K; λ2 maximum ≈ 1.04 µs⁻¹ at 8 K; at 60 K λ1 ≈ 0.5, λ2 ≈ 0.2 µs⁻¹.
- **Fig. 9 (p. 10).** Predicted muon sites µ1+, µ2+ drawn in the unit cell of each compound (only Ho or Gd and Ru atoms drawn), and four "Global Basin Projection" surface plots with axes "X (Frac)", "Y (Frac)" and "Stability (sqrt-eV)", colour bar "Stability Index".
- **Muon-site and dipolar-field values (text, p. 9).** Ho compound, K1 phase (Ho = 4.952 µB, Ru = 0.524 µB): site 1 (0.269, 0.356, 0.275), Wyckoff 24l, 1678.3 G; site 2 (0.368, 0.272, 0.250), 12j, 1447.8 G. K2 phase (Ho = 4.127 µB, Ru = 1.105 µB): 1273 G (24l), 776.8 G (12j). Gd compound (Gd = 7.94 µB, Ru = 1.7 µB): sites (0.250, 0.375, 0.260) and (0.322, 0.300, 0.362), both 24l, 3247.9 G and 5095.2 G. Calculation settings: 80 × 80 × 80 voxel grid, 5000 training iterations, 500 L-BFGS-B steps, 500 Newton-Raphson steps.

## 4. Methods

As stated:

- **Samples (p. 2).** "A polycrystalline sample of Ba3HoRu2O9 was synthesized using a solid-state reaction method by mixing high-quality (>99.9%) chemicals of BaCO3, Ho2O3, and RuO2, and to make Ba3GdRu2O9, we used BaCO3, Gd2O3, and RuO2 as described in Ref. [21]."
- **Lists of samples.** Abstract: "Ba3LnRu2O9 (Ln = Gd, Ho)". Introduction (p. 2): "zero-field (ZF) and longitudinal-field (LF) µSR to investigate the magnetic properties of Ba3HoRu2O9 and ZF µSR to investigate Ba3GdRu2O9". Conclusion (p. 11): "The µSR investigation on Ba3HoRu2O9 and Ba3GdRu2O9". Data are shown for both: Ho in Figs. 2a, 3a,b, 4, 5–8 and Table I; Gd in Figs. 2b, 3c,d, 4. One sample of each compound.
- **Instruments (p. 2).** ISIS Neutron and Muon Source; "ZF µSR measurements on Ba3HoRu2O9 were carried out using the EMU spectrometer [31], whereas the measurements on Ba3GdRu2O9 were performed on the HIFI spectrometer [32]." Acknowledgments give proposal numbers RB2510553 (EMU) and XB2590019 (HIFI).
- **Calibration (p. 3).** α from transverse-field measurements in 20 G.
- **Temperatures and fields.** Ho ZF: 2–100 K (Fig. 3a,b). Gd ZF: 5–50 K (Fig. 3c,d). Ho LF field scans at 5, 10, 30, 50, 60 K, 25–3000 G (Figs. 5–7). Ho LF 2000 G temperature scan, 2–60 K (Fig. 8). No LF data for the Gd compound.
- **Analysis (p. 3).** "The µSR data analysis was carried out using the WiMDA software package [34]." Fit functions Eq. (2) (Ho) and Eq. (3) (Gd); Redfield fit Eq. (4) to λ2(H) only.
- **Muon-site calculations (pp. 3, 9).** "machine learning-based MEOWN software to determine the muon stopping sites and the electric dipolar fields" [35]; settings as in section 3.

Left unstated:

- Sample characterization for the samples measured here (X-ray or neutron phase purity, impurity fractions, magnetization, heat capacity); only Ref. [21] is given for the synthesis.
- Sample mass, mounting (holder and geometry are implied only by "silver holder"), cryostat, counting statistics, fit time window, time binning.
- Which instrument the LF measurements on the Ho compound were made on.
- Goodness of fit (χ²) for any fit; any comparison with alternative fit functions (stretched exponential, exponential plus Gaussian for Ho, two exponentials for Gd, Kubo-Toyabe forms).
- Whether Abg, A1 + A2 or any other parameter was fixed or shared between temperatures; why Abg differs between the ZF, LF and 2000 G data sets of the same compound.
- Uncertainties on Hloc, τc and ν in Table I; the value of γµ used; whether Eq. (4) was fitted with an additional constant term.
- How the temperatures 46 K and 14.5 K were determined (the Gd data have points at 12, 15 and 17 K only near the transition; the Ho data have a single point at 46 K).
- The crystal-structure input (lattice parameters, atomic positions, temperature) for the muon-site calculation; the magnetic structure assumed for Ba3GdRu2O9 and its source; moment directions; how the K1 and K2 moments were assigned; whether lattice relaxation around the muon was included; site energies; the number of magnetically inequivalent positions per crystallographic site; whether contact hyperfine fields were considered.
- Volume fractions of the K1 and K2 phases.

## 5. Supplementary material

None supplied and none referred to in the main text. The arXiv listing has no ancillary files. Nothing is missing.

## 6. Data and code availability

The paper has no data-availability statement; for the code, Ref. [35] is annotated "the code and software are protected by a copyright agreement (SW-2026023675, Copyright Office, Govt. of India)" (p. 13). No repository is given for data or code.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Ba3HoRu2O9 has a multi-scale inhomogeneous magnetic state, characterized by two-component exponential relaxation, broad local-field distributions, incomplete LF decoupling and persistent spin dynamics | Abstract; pp. 7, 9, 11 | 2 |
| H2 | The µSR results identify two magnetic energy scales near 46 K and 10 K | Abstract; pp. 3–4, 11 | 2 |
| H3 | Redfield analysis shows strong local fields (≈ 1.4–1.5 kG at low T, ≈ 0.8 kG at 50–60 K) coexisting with distributed fluctuation timescales, confirming inhomogeneity | Abstract; p. 7, Table I | 2 |
| H4 | Machine-learning-assisted muon-site and dipolar-field calculations confirm that the broad field distribution comes from muons at different sites sensing coexisting K1 and K2 domains, in "excellent quantitative agreement" with the Redfield Hloc | Abstract; pp. 9, 11 | 2 |
| H5 | Ba3GdRu2O9 has a comparatively homogeneous antiferromagnetic ground state below 14.5 K, with Gaussian relaxation consistent with a narrow static field distribution | Abstract; pp. 4–5, 11 | 2 |
| H6 | The two compounds show fundamentally different magnetic behaviour despite structural similarity | Abstract; p. 5 | 2 |
| H7 | The A1/A2 ratio distinguishes the two: locked at the 1:2 geometric value for Gd, strongly temperature dependent for Ho, confirming magnetic phase coexistence in Ho | p. 5, Fig. 4 | 2 |
| H8 | Changing the rare-earth ion tunes the ground state from homogeneous to multi-scale inhomogeneous through competing 4d-4f interactions | Abstract; pp. 10–11 | 2 |

## 8. Open questions

- Q-1 (p. 7, Table I; Fig. 7): Do the tabulated Hloc and τc reproduce the plotted λ2(H) when put into Eq. (4)? No uncertainties are given.
- Q-2 (p. 7): Is the Redfield (fast-fluctuation) form applicable when γµHlocτc is of order one or larger, as the tabulated values would imply at 5 and 10 K?
- Q-3 (pp. 3–4, Figs. 2a, 3a): About three quarters of the initial asymmetry is absent below ≈ 10 K in the Ho compound. What do the two fitted exponentials describe, given that most of the signal is outside the time window?
- Q-4 (Figs. 2b, 3c): The Gd compound also loses about two thirds of its relaxing asymmetry below ≈ 12–15 K and shows no oscillation. In what measured respect do the two compounds then differ?
- Q-5 (p. 4, Fig. 3d): The Gaussian rate σ ≈ 0.13 µs⁻¹ corresponds to what field width, and how does that compare with the 3.2 and 5.1 kG calculated for the same compound on p. 9?
- Q-6 (p. 5, Fig. 4): What is the basis of the "2:1" and "1:2" expectations for A1/A2? For Gd both calculated sites are 24l (p. 9). Why has Fig. 4 no error bars?
- Q-7 (p. 5 vs Fig. 3c): The text says "the fast relaxing component dominates at low temperatures" for Gd; the figure shows the Gaussian (slow) amplitude larger below 12 K. Which is meant?
- Q-8 (pp. 3–4, Fig. 3a,b): What in the µSR data singles out 46 K? The feature at 46 K is one temperature point; total asymmetry is unchanged through 46 K.
- Q-9 (p. 5 vs Fig. 6a,b): The text says A2 decreases with field at 5 K and 10 K; does Fig. 6 show that?
- Q-10 (pp. 5–8): The text cites "Fig. 5a" for amplitudes, "Fig. 6" for rates and Redfield fits and "Fig. 7a-c" for the 2000 G scan; the captions put these in Figs. 6, 7 and 8. Which numbering is intended?
- Q-11 (p. 5, p. 7): The maximum longitudinal field is 3000 G, about twice the quoted Hloc. Is incomplete decoupling at that field evidence of dynamics, or what a static field of that size would give?
- Q-12 (p. 9): Which magnetic structure was assumed for Ba3GdRu2O9 in the dipolar calculation? "Gd = 7.94 µB" equals the paramagnetic effective moment of Gd3+, not gS = 7 µB.
- Q-13 (p. 9): Are the Ho and Ru moments used ("saturation effective magnetic moments") the saturation values of Ref. [18]?
- Q-14 (p. 9): Four discrete calculated fields (777–1678 G) are compared with Hloc from the Redfield fit. Is a static dipolar field in the ordered state the same quantity as a fluctuating-field amplitude, and does the comparison hold at 30–60 K?
- Q-15 (p. 9, Ref. [35]): Has the muon-site method been validated on oxides, and against what, at the time of this paper?
- Q-16 (p. 8): The paper states its conclusions do not depend on the A1/A2 covariance; is that consistent with the argument of p. 5, which rests on the A1/A2 ratio?
- Q-17 (p. 2): Is there any characterization of the two samples actually measured?
- Q-18 (Abstract, p. 3): The abstract gives TN1 = 46 K; Ref. [18] is cited for a transition "below 50 K". Which value is the reported one?
- Q-19 (p. 3): "the electric dipolar fields" and (p. 9) "electronic dipolar field" — magnetic dipolar fields of electronic moments are evidently meant; is "electric" a slip?
- Q-20 (p. 11): Is the statement that such inhomogeneity "is not reported in any d-f coupled magnetic systems" supported by the five references cited for it?

No text addressed to a reviewer or to an AI system was found in the paper.
