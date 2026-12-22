# Phase 0: Extraction

## Bibliographic header

- Title: Critical current anisotropy of practical superconductors: analysis methods and application cases
- Authors: V.V. Guryev, I.V. Kulikov, S.V. Shavkin (NRC «Kurchatov Institute»)
- Server and identifier: arXiv:2609.12512v1 [cond-mat.supr-con], submitted 11 Sep 2026; public. 23 pages.
- The PDF says it is "the author's translation of an article published in Russian", citing doi:10.1134/S1063778825130034 (Physics of Atomic Nuclei 88, S79 (2025) per Crossref).
- Notices: none shown on the arXiv abstract page (opened in this run); the Crossref record of the published DOI lists no update. No ancillary files are listed.

## Abstract (as in the PDF)

"The analysis of the critical current anisotropy holds significant importance in the process of enhancing the efficiency of devices that rely on superconductors. The article delivers a concise yet critical evaluation of contemporary techniques utilized for analyzing the critical current angular dependence of practical superconductors, with a specific focus on second-generation high-temperature superconducting tapes (coated conductors). These techniques are based either on the scaling model, the vortex path model, or the anisotropic pinning model. The paper presents findings from an empirical investigation into the critical current angular dependencies of coated conductors with different chemical compositions. Several distinctive features are highlighted, including the intricate impact of substituting the rare-earth element in the HTS composition on the pinning landscape, the asymmetry of the peaks, and the dependence of the critical current value on the Lorentz force direction at fixed magnetic field direction. Then, the described analysis techniques are applied to the experimental dataset to derive meaningful insights. A refined version of the anisotropic pinning model is introduced to accurately depict certain observed phenomena. The accuracy of approximations produced by various models is evaluated using the coefficient of determination, adjusted to account for the number of variables used for fitting. The fundamental disparity in the interpretation of angular dependencies when employing different models is underscored. The lack of a universal methodology that can comprehensively explain all features while establishing a connection with the defective structure of the HTS material is stated. This signifies a critical gap in the existing understanding of the behavior of superconductors under varying conditions and highlights the need for further research and development in this area of study."

The arXiv listing carries a shorter, reworded abstract with the same content (it says "A refined anisotropic pinning model is introduced to accurately describe certain observed phenomena" and "No universal methodology yet comprehensively explains all features or links them to the defective structure of the HTS material").

## Figures, tables, equations

- Fig. 1 (p.2): computed field around a double pancake. Fig. 2 (p.3): vortex path sketch.
- Eq. (1) (p.3): f(θ) = (cos²θ + sin²θ/γ²)^(-1/2). Eqs. (2),(3) (p.4): angular Gaussian, angular Lorentzian J0Γ/(π(cos²θ+Γ²sin²θ)). Eqs. (4),(5a),(5b) (pp.5-6): pinning force, ellipsoids.
- Eq. (6) (p.6): Jc(θ) = Jc(90°)·sqrt(((kL cosθ)²+sin²θ)/((kU cosθ)²+sin²θ)); "kU/kL = Jc(90°)/Jc(0°)"; "The angle θ is measured from the plane of the sample."
- Table 1 (p.7): YBCO (282, 1.40 µm, Ic self-field 84 A), GdBCO (365, 1.05 µm, 148 A), SmBCO (372-2, 1.39 µm, 143 A), (Y+Sm)BCO (393-2, 1.60 µm, 101 A). Fields 0.1, 0.3, 0.5, 1, 1.5 T; (Y+Sm)BCO 1 T only.
- Figs. 3-5 (pp.8-9): Ic(θ), both current polarities (closed/open), YBCO, GdBCO, SmBCO; polar insets at 0.3 T.
- Fig. 6 (p.9): Ic/Ic(self-field) at 1 T for SmBCO, YBCO, (Sm+Y)BCO. Read (±0.003): YBCO max ≈0.35-0.36, min ≈0.042; (Sm+Y) 0.13-0.19.
- Fig. 7 (p.10): YBCO with fits of Eq. (1); γ = 2.9, 4.9, 6.2, 9.2, 11.2.
- Fig. 8 (p.11): Ic vs H/f(θ); caption says γ = 6.7. Read: smallest abscissae ≈0.030, 0.089, 0.147, 0.29, 0.44 for 0.1-1.5 T.
- Table 2 (pp.11-12): γ and R per tape and field; (Y+Sm) "-".
- Figure captioned "Fig. 8" a second time (p.12): GdBCO 0.3 T, two Lorentzians plus constant (28.48); narrow component peaks ≈60 A, broad ≈18.3 A.
- Figure captioned "Fig. 9" (p.13): (Y+Sm)BCO 1 T with two Lorentzians plus constant.
- Table 3 (pp.14-15): vortex-path parameters I0, I1, θ1, Γ1, I2, θ2, Γ2, R. GdBCO 0.3 T: I0=28.48, I1=47.74, Γ1=4.54, I2=32.17, Γ2=1.79.
- Fig. 11 (p.16): YBCO APM fits. Eq. (7) (p.16): Ic(θ) = Ic0·sqrt(((kL cosθ)²+sin²θ)/((kU cos(θ−θ0))²+sin²(θ−θ0))).
- Fig. 12 (p.17): sketch of θ0 and "egg-shaped" modifications. Figs. 13, 14 (p.18): APM fits for GdBCO, SmBCO.
- Table 4 (p.19): APM parameters Ic0, θ0, kL (k1L, k2L for SmBCO), kU, R.

## Methods (as stated)

- Four-probe I-V in a split magnet up to 1.5 T, liquid nitrogen, ~77.4 K, maximum Lorentz force geometry (p.6). Sample 80 mm × 4 mm × ~0.15 mm, voltage taps 10 mm; criterion 1 µV/cm; polarity reversed at fixed position where needed; 360° rotation; angle precision "no less than 0.5º" (pp.6-7).
- Samples from long-length pilot-line tapes: stainless steel / YSZ / CeO2 / REBCO / Ag / Cu (p.7).
- Fit quality: coefficient of determination "adjusted for the quantity of fitting parameters".
- Sample lists: abstract "different chemical compositions"; methods Table 1 (four tapes); results Figs. 3-5 (YBCO, GdBCO, SmBCO), Fig. 6 (YBCO, SmBCO, (Sm+Y)BCO), fits (all four); conclusion "four REBCO tapes".
- Not stated: uncertainty of Ic; number of samples per tape; how θ = 0 was set for each sample; angle offset/remounting; definition of the adjusted R; fitting algorithm and weights; which polarity data were fitted for YBCO/GdBCO; the formula of the "egg-shaped" model; substrate side relative to the Lorentz force; microstructure or texture data for these samples.

## Supplementary material

None supplied; none referred to.

## Data and code availability

No statement.

## Headline claims

1. A-05: Ic depends on Lorentz-force direction at fixed field direction (tier 2).
2. B-05: the scaling method applied to strong-pinning practical superconductors has neither theoretical justification nor agreement with experiment (tier 2).
3. D-05: the refined APM accurately describes the observed asymmetry and polarity dependence (tier 2).
4. D-08: the APM gives the highest coefficient of determination for single-peak data (tier 2).
5. E-01: RE substitution significantly changes Ic(θ) (tier 2).
6. E-02: Ic(θ) is governed by the pinning-centre configuration rather than crystal anisotropy (tier 2).
7. E-04: no universal methodology explains all features (tier 1).

## Open questions

- Q-1: Is θ in Eqs. (6),(7) measured from the plane or the normal? (p.6)
- Q-2: Does Eq. (7) as printed reproduce Table 4 and Figs. 13, 14? (p.16)
- Q-3: Which γ was used in Fig. 8? (p.11)
- Q-4: Does the YBCO 1 T ratio of 6.9 agree with Figs. 3 and 6? (p.7)
- Q-5: Do Table 3 values reproduce the plotted components? (pp.12-14)
- Q-6: Is APM's R higher than the other models in every single-peak case? (p.21)
- Q-7: What is the formula of the egg-shaped model, and what does Ic0 mean for SmBCO? (p.17)
- Q-8: Do refs [33] and [34] discuss c-axis tilt and demagnetisation? (p.16)
- Q-9: Figure numbers 8 is used twice; text cites "Fig. 4, YBCO tape" and "Figures 9 and 10"; is numbering consistent? (pp.10-13)
- Q-10: Where are uncertainties on Ic and on fitted parameters? (throughout)
No text addressed to a reviewer or an AI system was found.
