# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Visible-NIR-Frequency Hyperbolic Response in Nodal-Line Semimetal PbTaSe2
- **Authors:** Vivian J. Santamaria-Garcia, Morgan G. Blevins, Simo Pajovic, Carolina Orona-Navar, Svetlana V. Boriskina
- **Server and identifier:** arXiv:2605.12611v1 [physics.optics], 12 May 2026. Publicly available.
- **Notices:** none found on https://arxiv.org/abs/2605.12611v1 (one version, no withdrawal or comment, no ancillary files; checked 2027-01-02).

## 2. Abstract (verbatim, from the PDF)

> Natural hyperbolic materials offer a powerful platform for light–matter interactions by supporting highly anisotropic electromagnetic modes without the need for artificial patterning. In this work, we experimentally demonstrate that the nodal-line semimetal PbTaSe2 exhibits robust hyperbolic optical behavior in the visible to near-infrared spectral range, which arises intrinsically from its spin-orbit-coupled electronic structure and layered crystal symmetry. By combining first-principles calculations, ellipsometry, Drude-Lorentz modeling, and reflectance measurements, we establish a consistent and experimentally validated picture of bulk hyperbolicity in this material. This hyperbolicity is of plasmonic origin and is characterized by a competitive quality factor (Qmax ≈ 2.8) and a very large anisotropy parameter (|R| ≈ 231) at 0.78 eV.

## 3. Figures, tables, equations

- **Fig. 1** (p. 7): crystal structure; DFT Fermi surface with and without SOC; in-plane orbital projections (Ta dxy/dx2−y2, Pb and Se px/py) of bands and DOS; SOC splitting.
- **Fig. 2** (p. 8): (A) flake micrograph and stack (PbTaSe2 59 nm / SiO2 288 nm / Si); (B, C) Ψ, Δ at 40°, 50°, 60°, 0.73–2.58 eV, data, DL fit, DFT; (D, E) Re and Im of εab, εc, fit with 95 % bands and DFT; (F) Re σ, 0.1–0.8 eV.
  - Re εc 95 % band: lower edge above zero only from ≈0.95 ± 0.02 to ≈1.34 ± 0.02 eV (read from the Fig. 3A raster).
- **Fig. 3** (p. 9): Re ε with shaded Type-II regions. Fit: ≈0.78–1.43 and 1.93–2.58 eV. DFT: ≈0.81–1.13 eV. DFT Re εab and Re εc nearly coincide below ≈0.7 eV.
  - Fit band at 2.0–2.4 eV: Re εab from about −6 to +1.5; Re εc from about −2 to +4.
- **Fig. 4** (pp. 10): (A) hyperbolic windows of many vdW materials; (B) Qmax; (C) Qmax of plasmonic materials; (D) |R| at Qmax (PbTaSe2 ≈231, log scale).
- **Table 1** (p. 4): DL parameters. ab: ε∞ 0.500; Lorentz (E0, A, Γ) = (0.935, 0.059, 0.104), (2.542, 70.013, 3.050); Drude A 22.089, Γ 0.100. c: ε∞ 3.369; (1.410, 6.944, 0.350), (2.051, 0.745, 0.559), (2.475, 3.890, 0.573); Drude A 5.628, Γ 0.100. No uncertainties.
- **Eq. (1)** uniaxial tensor; **Eq. (2)** DL model (p. 4); **Eq. (3)** Q = |Re ε|/Im ε (p. 6).
- **SI:** Fig. S1 Brillouin zone; S2 SiO2 fit (288 nm); S3 AFM step 59 nm; S4 tilt; S5 + Table S1 isotropic DL fit (three Lorentz, one Drude), FTIR reflectance (measured ≈0.86, model ≈0.98, 0.1–0.5 eV); S6 DFT ε with and without SOC; S7 635 nm reflectance (measured 0.35; modelled 0.44 fit, 0.38 DFT; stack drawn as 200 nm PbTaSe2 on 300 nm SiO2); Table S2 literature sources for Fig. 4. Eqs. S2–S15: transfer matrix and Monte Carlo confidence bands.

## 4. Methods

- Samples: bulk crystals from 2D Semiconductors Inc.; tape exfoliation onto SiO2 (285 nm nominal)/Si after plasma cleaning (p. 10). Ellipsometry data come from one 59 nm flake. The 635 nm reflectance was taken on a flake with Au/Ti electrodes (SI S8); its thickness is drawn as 200 nm in Fig. S7B. The FTIR flake and its thickness are not identified.
- AFM: Asylum Jupiter XR, tapping mode (p. 10).
- Ellipsometry: Accurion EP4 imaging ellipsometer, 20× objective, 480–900 nm in 1 nm steps and 900–1700 nm in 5 nm steps, 40°, 50°, 60°; no Mueller matrix (pp. 3, 10–11).
- Optical model: Si/SiO2 (287 nm, p. 3; 288 nm, p. 11)/PbTaSe2 (59 nm fixed), c along the normal; unweighted least squares (Eq. S12); Monte Carlo 95 % bands from the local covariance matrix (SI S7).
- FTIR: Nicolet iS50 with microscope, MCT-A, gold reference (p. 11).
- DFT: VASP, PAW, PBE, 520 eV, DFT-D3(BJ), 15×15×9 mesh, SOC (p. 11).
- Not stated: parameter uncertainties and correlations, fit residuals or MSE, which parameters were fixed or bounded, starting values, ellipsometry spot size and region of interest, Si and SiO2 constants' source (shown only as curves in Fig. S2), DFT optical broadening and Drude parameters.

## 5. Supplementary material

Supplied in the same PDF (pp. 14–25). No item referred to in the text is missing.

## 6. Data and code availability

"All data needed to evaluate the conclusions in the paper are present in the paper and/or the Supplementary Materials." (p. 11). No data files or code.

## 7. Headline claims

1. NIR Type-II hyperbolicity measured (abstract; pp. 2, 5): tier 2.
2. Visible-range Type-II hyperbolicity measured (title, abstract; p. 2): tier 2.
3. Consistent, experimentally validated bulk hyperbolicity (abstract): tier 2.
4. Intrinsic origin in SOC electronic structure and layered symmetry (abstract): tier 2.
5. Plasmonic origin (abstract): tier 1.
6. Qmax ≈ 2.8 at 0.78 eV (abstract): tier 2.
7. |R| ≈ 231 at 0.78 eV (abstract): tier 3.

## 8. Open questions

- Q-1: Do Ψ and Δ determine εc, given that an isotropic model is also said to suffice (SI S4)? (p. S18)
- Q-2: How sensitive is |R| to the energy at which Re εc crosses zero? (p. 6)
- Q-3: Is the 1.9–2.6 eV window resolved by the 95 % bands? (Fig. 3A)
- Q-4: Does a 0.35 vs 0.44 reflectance count as agreement, and is it the same flake? (pp. S23–S24)
- Q-5: Why does the model lie above the FTIR data by about 0.12? (Fig. S5C)
- Q-6: SiO2 thickness is given as 285, 287 and 288 nm; which was used? (pp. 3, 10, 11)
- Q-7: Are Drude Γ = 0.100 eV (both axes) and ε∞ = 0.500 fitted, fixed or at bounds? (Table 1)
- Q-8: Does ref. [20] support the extraction it is cited for? (p. 4)
- Q-9: Fig. S6 caption assigns panels B and C differently from the panels; "Fig. S1" is cited for SOC splitting but shows the Brillouin zone. (pp. 3, S21)
- No text addressed to a reviewer or an AI system was found.
