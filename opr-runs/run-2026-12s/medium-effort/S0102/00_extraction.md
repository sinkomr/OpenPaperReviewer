# Phase 0: Extraction

Page numbers are the printed page numbers of the PDF (13 pages). Values read off plots were read from panels cropped and rendered at 300 dpi; reading uncertainty is about ±0.2 on the asymmetry axes (units %), ±0.03 µs⁻¹ on λ2 and σ, ±0.1 µs⁻¹ on λ1, and ±1 K on temperature, unless stated.

## 1. Bibliographic header

- Title: Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by µSR and Machine-Learned Muon-Site Calculations
- Authors as printed: S. Ghosh, K. Sharma, E. Kushwaha, M. Kumar, G. Roy, A. Pandey, F. L. Pratt, S. Cottrell, D. T. Adroja, T. Basu
- Preprint server: arXiv, cond-mat.str-el, identifier arXiv:2610.12726, version v1, submitted 8 Oct 2026. Reviewed: v1. DOI (arXiv-issued): 10.48550/arXiv.2610.12726.
- Publicly available: yes.
- Landing page (https://arxiv.org/abs/2610.12726v1, opened 2026-12-19): no correction, expression of concern or retraction notice; no ancillary files listed; no journal reference.

## 2. Abstract (verbatim, from the paper)

"We report a comprehensive muon spin rotation and relaxation (µSR) investigation of the hexagonal 6H-perovskites Ba3LnRu2O9 (Ln = Gd, Ho) to understand the role of rare-earth anisotropy in governing the magnetic ground state of 4d-4f coupled systems. Ba3HoRu2O9 shows two successive magnetic orderings, TN1 = 46 K and TN2 = 10 K and a complex magnetic ground state; on the other hand, Ba3GdRu2O9 consists of Gd3+ (L = 0) S-state ions and shows primarily single magnetic ordering at TN = 14.5 K. Zero-field (ZF) and longitudinal-field (LF) µSR measurements reveal fundamentally different magnetic behavior in the two compounds despite their structural similarity. Ba3HoRu2O9 exhibits a multi-scale inhomogeneous magnetic state characterized by two-component exponential relaxation, broad local-field distributions, incomplete longitudinal-field decoupling, and persistent spin dynamics over a wide temperature range. The µSR results identify two characteristic magnetic energy scales near 46 and 10 K, associated with correlated Ru-Ho interactions and quasi-static magnetic ordering, respectively. Redfield analysis of the LF dependence of the relaxation rate further demonstrates the coexistence of strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity. Furthermore, machine-learning-assisted muon site and dipolar field calculations confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites. In contrast, Ba3GdRu2O9 shows a comparatively homogeneous antiferromagnetic ground state below 14.5 K, with Gaussian relaxation consistent with a narrow static field distribution. Our results establish that varying the rare-earth ion in the Ba3LnRu2O9 series acts as a powerful tuning factor using competing 4d-4f magnetic forces to tune the ground state from homogeneous to a complex, multi-scale inhomogeneous state."

The arXiv listing abstract differs only in wording (e.g. "reveal markedly different magnetic behavior", "Ba3HoRu2O9 displays", "Machine-learning-assisted muon-site and dipolar-field calculations show that…" in place of "confirm that…", "These results establish that the rare-earth ion … is a powerful tuning parameter, driving the ground state … through competing 4d-4f magnetic interactions"). The listing's "show that" is weaker than the paper's "confirm that".

## 3. Figures, tables and equations

- **Fig. 1 (p. 2).** Crystal structure of Ba3LnRu2O9 (face-sharing Ru2O9 dimers, corner-sharing LnO6). Schematic.
- **Eq. 1 (p. 3).** A(t) = A0 P(t) = (NF − αNB)/(NF + αNB). α = 0.984 (Ho, EMU), 1.256 (Gd, HIFI), from 20 G transverse-field runs (p. 3).
- **Eq. 2 (p. 3).** Ho ZF/LF model: A(t) = A1 e^(−λ1 t) + A2 e^(−λ2 t) + Abg. Abg = 0.907 % (ZF), 1.5 % (LF scans), ~2.4 % (2000 G temperature scan) (pp. 3, 5, 7).
- **Eq. 3 (p. 4).** Gd ZF model: A(t) = A1 e^(−λt) + A2 e^(−σ²t²/2) + Abg. Abg = 11 % ("relatively large"; p. 4).
- **Eq. 4 (p. 7).** Redfield: λ(H) = 2γµ² Hloc² τc / (1 + (γµ H τc)²). Applied to λ2 only.
- **Fig. 2 (p. 3).** ZF asymmetry spectra, 0–12 µs, with fits. (a) Ho at 2, 10, 46, 100 K: initial asymmetry ≈ 22 % at 100 K and 46 K, ≈ 7 % at 10 K, ≈ 4.5 % at 2 K. (b) Gd at 5, 10, 22, 50 K: initial value ≈ 27 % at 50 K, ≈ 16 % at 5 and 10 K; spectra sit on a baseline of about 11 % at 12 µs.
- **Fig. 3 (p. 4).** ZF fit parameters vs T.
  - (a) Ho A1, A2 (%): 2–8 K: both ≈ 2–3.4 (A1 + A2 ≈ 4.4 ± 0.4 at 2 K); sharp rise at 8–12 K to A1 ≈ 10, A2 ≈ 8.5–10; 20 K: A1 ≈ 9.5, A2 ≈ 10.6; 25–45 K: A2 ≈ 13.7–15.8 and A1 ≈ 4.8–6.8 (A1 + A2 ≈ 20–21); one-point excursions at 43–46 K (A1 ≈ 9.4 at 43 K, ≈ 4.9 at 46 K; A2 ≈ 11.3 at 43 K, ≈ 16.0 at 46 K); 54–100 K: A1 ≈ 11–13.6, A2 ≈ 8–10.3 with error bars of ±2–3 (A1 + A2 ≈ 22 ± 3 at 100 K).
  - (b) Ho λ1: peak ≈ 4.7 ± 0.3 µs⁻¹ at ≈ 10 K, ≈ 1.0 at 20 K, ≈ 0.45–0.6 at T ≥ 43 K; small bump ≈ 0.85 at 46 K. λ2: peak ≈ 0.69 µs⁻¹ at ≈ 11 K, ≈ 0.36 at 20 K, ≈ 0.28 at 40 K, ≈ 0.19 at 60 K, ≈ 0.15 at 90–100 K. No feature at 46 K stands out of the smooth decay except a ≈ 0.28 vs ≈ 0.24 µs⁻¹ bump at 46 K.
  - (c) Gd A1 (exponential), A2 (Gaussian) (%): 5–12 K: A1 ≈ 1.3–1.9, A2 ≈ 3.4–3.8; step at 12–15 K; 20 K: A1 ≈ 7.8, A2 ≈ 5.9; 30 K: 9.4, 5.9; 50 K: A1 ≈ 11.5, A2 ≈ 5.4 ± 0.7.
  - (d) Gd λ: ≈ 0.9 at 5 K, peak ≈ 2.3 at 15 K, ≈ 0.55 at 30 K, ≈ 0.4 at 50 K (blue). σ: ≈ 0.133 µs⁻¹ at 5 K, peak ≈ 0.26 at 15 K, ≈ 0.133 at 30 K, ≈ 0.105 at 50 K.
- **Fig. 4 (p. 4).** A1/A2 vs T. Ho (left axis): ≈ 0.7 at 2 K, up to ≈ 1.8 near 7 K, sharp peak ≈ 3.1 at 10 K, ≈ 0.9 at 15–20 K, minimum ≈ 0.3 at 35 K and at 46 K, ≈ 1.7 at 60 K, ≈ 1.1 at 70–80 K, ≈ 1.5 at 90 K, ≈ 1.2 at 100 K. Gd (right axis): ≈ 0.45 at 5–10 K, ≈ 1.4 at 15 K, rising to ≈ 2.1 at 50 K.
- **Fig. 5 (p. 6).** Ho LF spectra at 25 G and 3000 G (as labelled on the panels), at 5, 10, 30, 50, 60 K, with fits. Maximum applied field on the panels is 3000 G.
- **Fig. 6 (p. 6).** Ho A1, A2 vs LF field (25–3000 G) at the same five temperatures. 5 K: A1 ≈ 2.5 → 6.8, A2 ≈ 2 → 3 (A1 + A2 ≈ 4.5 at 25 G, ≈ 9.8 at 3000 G). 10 K: A1 ≈ 8.8 → 13, A2 ≈ 3.2–3.7. 30, 50, 60 K: A2 ≈ 17–18 at low field falling to ≈ 7.5, 7, 5.7 at 3000 G, A1 rising from ≈ 2.5–3 to ≈ 14–16.7 at 3000 G; at 60 K the points between 100 and 1000 G scatter by ±4–5 with error bars of ±3–5.
- **Fig. 7 (p. 8).** Ho λ2(H) and λ1(H) at 5, 10, 30, 50, 60 K, with Redfield curves on λ2 only. λ2 (low-field plateau → 3000 G): 5 K ≈ 0.62 → 0.05 µs⁻¹; 10 K ≈ 0.85 → 0.08; 30 K ≈ 0.39 → 0.14; 50 K ≈ 0.31 → 0.10; 60 K ≈ 0.27 → 0.10. At 50 and 60 K the data are flat to ≈ 1000 G and drop at the last point only (3000 G). λ1 ≈ 3–6 (5 K), 4–6 (10 K), 0.8–2 (30 K), 0.5–1.8 (50 K), 0.4–1.1 (60 K); λ1 is not fitted. Fit curves carry no parameter uncertainties.
- **Table I (p. 7).** Redfield parameters (T; Hloc for λ2; τc; ν): 5 K: 1488.2 G, 0.0215 µs, 46.5 MHz, "Ordered"; 10 K: 1412.5 G, 0.0125 µs, 80.0 MHz, "Ordered (TN2)"; 30 K: 1102.4 G, 0.0061 µs, 163.9 MHz, "Spin reorientation"; 50 K: 842.1 G, 0.0055 µs, 181.8 MHz, "Paramagnetic"; 60 K: 781.4 G, 0.0053 µs, 188.6 MHz, "Paramagnetic". No uncertainties.
- **Fig. 8 (p. 9; the text calls this "Fig. 7a-c", while the caption of Fig. 7 is the λ(H) figure).** Ho at 2000 G LF. (a) Spectra at 2–60 K, initial asymmetry ≈ 22 % at 60 K, ≈ 7 % at 2 K. (b) A1, A2 vs T: at 2–6 K A1 ≈ 3–4.7 and A2 ≈ 2.8–3.6 (A1 + A2 ≈ 6–8 ± 0.5); a rise near 5–8 K; at ≈ 8–40 K A2 ≈ 16.2–16.8, A1 ≈ 3.4–4.5 (A1 + A2 ≈ 20); above ≈ 43 K the points scatter (A2 ≈ 8–17, A1 ≈ 3.7–12.5, errors up to ±4–7). (c) λ1 ≈ 2.6 (2 K), peak ≈ 5.5 (≈ 3 K) and λ2 peak ≈ 1.05 µs⁻¹ (≈ 5 K), both ≈ 1–1.5 and ≈ 0.3–0.4 above ≈ 15 K, ≈ 0.5 and 0.2 at the highest T.
- **Fig. 9 (p. 10).** MEOWN muon sites: Ho (μ1⁺, μ2⁺ in the cell) and Gd (μ1⁺, μ2⁺), and "global basin projections" (colour scale "stability index" 0.05–0.35; no energies in eV, bond lengths or relative site energies labelled).
- **Muon-site numbers in the text (pp. 9–10).** Ho, K1 phase (Ho 4.952 µB, Ru 0.524 µB): site 1 (0.269, 0.356, 0.275), 24l, 1678.3 G; site 2 (0.368, 0.272, 0.250), 12j, 1447.8 G. Ho, K2 phase (Ho 4.127 µB, Ru 1.105 µB): 1273 G (24l), 776.8 G (12j). Gd (Gd 7.94 µB, Ru 1.7 µB): sites (0.250, 0.375, 0.260) and (0.322, 0.300, 0.362), both 24l, 3247.9 G and 5095.2 G. Grid 80 × 80 × 80; 5000 training iterations, 500 L-BFGS-B and 500 Newton-Raphson steps.
- **No equations numbered beyond Eq. 4.**

Recomputed from the figures (calculations, not paper values): in Fig. 2/3 the Ho sample asymmetry A1 + A2 falls from ≈ 22 % (100 K) to ≈ 4.4 % (2 K), a drop of ≈ 80 % (text: "nearly a 2/3 drop", p. 3). The Gd sample asymmetry A1 + A2 falls from ≈ 16.9 % (50 K) to ≈ 5.1 % (5 K), a drop of ≈ 70 %.

## 4. Methods (as stated)

- Samples (p. 3): polycrystalline Ba3HoRu2O9 (solid-state reaction from BaCO3, Ho2O3, RuO2, ">99.9%" chemicals) and Ba3GdRu2O9 ("as described in Ref. [21]"). Two samples, one per compound. No sample characterization (XRD, impurity phases, bulk magnetization or specific heat) in this paper; transition temperatures taken from earlier work ([18], [21]).
- µSR (p. 3): ISIS pulsed source. Ho: EMU spectrometer, ZF 2–100 K, LF scans at 25–3000 G at 5, 10, 30, 50, 60 K, and a 2000 G temperature scan 2–60 K. Gd: HIFI spectrometer, ZF only, 5–50 K. Silver sample holder background. α from 20 G transverse field. Analysis with WiMDA (no versions, binning, fit ranges, or whether parameters were shared or fixed). Sample mass, geometry and mounting (e.g. flat plate, mapping of the full sample area) not stated.
- Fits: Ho two exponentials (Eq. 2), Gd exponential + Gaussian (Eq. 3); Abg fixed per data set (values above); parameter uncertainties plotted in Fig. 3 but not tabulated; goodness of fit not given.
- Redfield fit (p. 7): Eq. 4 to λ2(H) only, five temperatures, about 7–9 field points each (Fig. 7); γµ value and units not stated; fit uncertainties not given.
- Muon-site calculation (pp. 9–10): MEOWN [35] (an arXiv preprint by an author group overlapping with the paper's authors, arXiv:2609.17063), 80³ voxel grid, electrostatic-potential-based, with optimization steps; dipolar fields from "saturation effective magnetic moments" for the neutron-derived K1 and K2 structures of Ho [18]; for Gd, moments Gd = 7.94 µB, Ru = 1.7 µB.
- Not stated: magnetic structure and propagation vector used for the Gd calculation; whether dipolar sums include powder averaging or the width of the field distribution; how the "2:1" and "1:2" amplitude-ratio expectations were derived; instrument time resolution; the stopping fraction in the holder; the muon-site occupation fractions; fit uncertainties of Table I; how the Gd moment structure was obtained; relative energies of the predicted sites; any comparison of the MEOWN sites with DFT+µ or with a measured quantity in these compounds other than the Hloc of Table I.

## 5. Supplementary material

None referred to in the main text; none supplied; the arXiv page lists no ancillary files. Nothing to look for. (Proposal data sets [47] RB2510553 and [48] XB2590019 are cited as DOIs-by-title entries in the reference list, not as supplementary files.)

## 6. Data and code availability

No statement of data or code availability. The raw µSR data are cited as ISIS beamtime proposals [47], [48] (references without a DOI or link in the text); MEOWN is said to be "protected by a copyright agreement" [35].

## 7. Headline claims

H1. "Ba3HoRu2O9 exhibits a multi-scale inhomogeneous magnetic state characterized by two-component exponential relaxation, broad local-field distributions, incomplete longitudinal-field decoupling, and persistent spin dynamics over a wide temperature range." (Abstract) — tier 3.
H2. "The µSR results identify two characteristic magnetic energy scales near 46 and 10 K, associated with correlated Ru-Ho interactions and quasi-static magnetic ordering, respectively." (Abstract) — tier 2.
H3. "Redfield analysis of the LF dependence of the relaxation rate further demonstrates the coexistence of strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity." (Abstract) — tier 2.
H4. "machine-learning-assisted muon site and dipolar field calculations confirm that this broad field distribution naturally emerges from muons sensing distinct, coexisting magnetic domains across different structural sites." (Abstract) — tier 3.
H5. "Ba3GdRu2O9 shows a comparatively homogeneous antiferromagnetic ground state below 14.5 K, with Gaussian relaxation consistent with a narrow static field distribution." (Abstract) — tier 2.
H6. "Our results establish that varying the rare-earth ion in the Ba3LnRu2O9 series acts as a powerful tuning factor using competing 4d-4f magnetic forces to tune the ground state from homogeneous to a complex, multi-scale inhomogeneous state." (Abstract) — tier 3.
H7. (supporting argument for H1; treated in the registry as non-headline) The A1/A2 amplitude-ratio test: "As the data clearly shows, Ba3HoRu2O9 completely violates this rule" (p. 5) — tier 2 (supports H1).

## 8. Open questions

- Q-1. p. 7, Table I and Fig. 7: with γµ = 2π × 135.5 MHz/T (0.0852 rad µs⁻¹ G⁻¹), Hloc = 1488 G and τc = 0.0215 µs give a zero-field λ of order 10² µs⁻¹ from Eq. 4, while Fig. 7a shows λ2 ≈ 0.6 µs⁻¹ at low field. Which units and which γµ were used?
- Q-2. pp. 6–8: LF fields reach only 3000 G. Is incomplete decoupling at 3000 G distinguishable from static fields larger than 3 kG, given that Fig. 2a shows that ≈ 80 % of the asymmetry is lost in ZF at 2 K?
- Q-3. p. 5: Why is a fixed A1/A2 = 2 expected for Ho (site multiplicity 24l:12j = 2:1, or powder average 2/3:1/3) and A1/A2 = 1/2 for Gd, whose two predicted sites are both 24l (p. 10)? Why is it informative in the paramagnetic range 20–100 K, where Fig. 4 shows swings between 0.3 and 1.7?
- Q-4. p. 4, Fig. 3d: the Gd Gaussian width is σ ≈ 0.13–0.26 µs⁻¹, which is ≈ 1.6–3 G, while the calculated dipolar fields are 3248–5095 G (p. 10). How can the same data be "aligned perfectly" with these fields?
- Q-5. pp. 9–10: is the MEOWN "benchmark" for Ba3HoRu2O9 and Ba3GdRu2O9 independent of this paper's data (the cited preprint cites this paper as the experimental reference)?
- Q-6. p. 10: do the K1 and K2 moments used (Ho 4.952 / 4.127 µB, Ru 0.524 / 1.105 µB, called "saturation effective magnetic moments") agree with the neutron paper [18]? (Resolved in Phase 4: they match Table 1 of [18] at 8.1 K, which is not the saturated 1.5 K value; see ref_18.md.)
- Q-7. p. 4: the 46 K scale — is there any feature at 46 K in λ1(T), λ2(T) beyond a one-point bump? (Fig. 3a,b)
- Q-8. p. 3 vs p. 10: the paper attributes the two components to "multiple muon sites" (p. 9) and to "heterogeneous" magnetism (p. 3); can the two be separated by any measurement shown?
- Q-9. pp. 3–4: Ho and Gd were measured on different spectrometers (EMU, HIFI), with different backgrounds (0.9 % vs 11 %), temperature ranges (2–100 K vs 5–50 K), and Gd has no LF data. Is the Ho/Gd contrast one of the sample or of the experiment?
- Q-10. pp. 11–12: the discussion says the inhomogeneity "is not just a basic result of Ho being anisotropic", but the abstract and conclusion say rare-earth anisotropy governs the ground state. Which is claimed?
- Q-11. p. 3: no sample characterization, no uncertainties on Table I, no fit quality, no sample mass or mounting. Is the sample single-phase?
- Q-12. p. 8: the text refers to "Fig. 7a-c" for the 2000 G data on p. 7; the figure is numbered 8 (p. 9). Fig. 7 is the λ(H) figure. Cosmetic.
- Q-13. p. 12: "Such a unique phenomenon is not reported in any d-f coupled magnetic systems" — what survey supports this?
- Q-14. p. 4: the abstract gives TN1 = 46 K, with no source for 46 K; the cited neutron paper [18] gives TN1 ~ 50 K.
