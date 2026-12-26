# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Layer-Selective Interlayer Exciton-Polarons in a 2H-MoS2 bilayer
- **Authors (as printed):** Seongwon Gim, Dianne Lee, Hyunjun Jo, Yongju Jeong, Kenji Watanabe, Takashi Taniguchi, Hyeonjun Baek
- **Venue:** arXiv preprint, cond-mat.mes-hall
- **Identifier:** arXiv:2611.41021v1 (submitted 30 November 2026), 22 pages
- **Public:** yes
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2611.41021v1). No ancillary files listed.

## 2. Abstract (verbatim)

"Exciton-Fermi polarons in two-dimensional (2D) semiconductors provide a platform for exploring quantum many-body interactions between bosons and fermions. While exciton-polaron physics has been extensively investigated in monolayer transition-metal dichalcogenides, the role of the layer degree of freedom in bilayer systems remains largely unexplored. Here, we investigate interlayer exciton (IX) polarons in electrically gated 2H-stacked bilayer MoS₂ using reflectance spectroscopy. Through layer-selective electron doping, we reveal a counterintuitive dependence of the polaron response on the spatial configuration of the interacting particles. When excess electrons occupy the electron layer of an IX, the attractive polaron branch becomes dominant, whereas electrons occupying the hole layer give rise to a predominantly repulsive polaron response, despite the stronger Coulomb attraction expected in the latter configuration. Calculations based on the ladder T-matrix approximation attribute this contrasting spectral-weight redistribution to the interplay between the binding energy of the underlying IX-electron bound state and the Fermi energy. Furthermore, the attractive polaron exhibits a pronounced energy splitting under hole-side doping, suggesting enhanced exchange interactions within the underlying IX-electron bound states. Our findings establish the layer degree of freedom as a control parameter for exciton-Fermi sea interactions, opening opportunities to explore spatially engineered many-body interactions in 2D quantum systems."

"Hole-side doping" here means electrons in the IX's hole layer, not hole doping.

## 3. Figures, tables and equations

Readings are from 440 dpi crops.

- **Fig. 1 (p. 16).** a-c schematics. d: d²(ΔR/R0)/dE² map against V_G, zero field implied. XA 1.94 eV, IX 2.01 eV, 2s/3s at 2.09/2.10 eV; neutral window V_G ≈ -5 to +0.3 V. Below V_G ≈ -5 V no feature is visible at the IX energy although an arrow is labelled IX^RP+. e: IX enlargement. f: fitted IX AP (onset ≈ 2.0015 ± 0.001 eV) and RP from neutral IX ≈ 2.0077 eV.
- **Fig. 2 (p. 17).** F_z = 33 mV/nm, V_T = V_G + 2 V, V_B = V_G - 2 V. a: full map. b: IX region. c: fitted energies: IX↑ 2.0275 eV, IX↓ 1.9865 eV; RP↑ rises to 2.049 eV (trace ends near 1.8e12 cm⁻²), RP↓ to 2.000 eV (ends near 1.4e12), AP↓ stays 1.980-1.982 eV (to 3.4e12); uncertainties about 0.001-0.002 eV. d: normalised weights at n = 0.4-0.9e12 cm⁻² (V_G 0.6-1.0 V):

| n (1e12 cm⁻²) | AP↓ | RP↓ | RP↑ |
|---|---|---|---|
| 0.38 | 0.49 ± 0.11 | 0.89 ± 0.37 (+0.5 bar) | 0.79 ± 0.05 |
| 0.51 | 0.59 ± 0.08 | 0.67 ± 0.35 | 0.78 ± 0.05 |
| 0.64 | 0.63 ± 0.06 | 0.50 ± 0.25 | 0.74 ± 0.03 |
| 0.77 | 0.64 ± 0.05 | 0.38 ± 0.20 | 0.72 ± 0.05 |
| 0.89 | 0.64 ± 0.06 | 0.30 ± 0.15 | 0.68 ± 0.06 |

(error bars read from the plot, about ± 0.03)

- **Fig. 3 (p. 18).** F_z maps at neutrality (a), 0.9e12 (b), 2.2e12 cm⁻² (c). a: linear Stark shifts of IX, 2s, 3s; X_B feature near 2.11 eV; IX↑ curves as it approaches it. b, c: yellow arrow marks a weak dipolar line (IX↑ AP). After contrast stretching of the embedded image, two faint parallel traces are visible in b for F_z > 0 and their mirrors for F_z < 0, separation about 11-13 meV; no line cut or fit is shown.
- **Fig. 4 (p. 19).** a: calculated spectral function; AP↓ moves from about 1.981 eV to about 1.969 eV at 4.7e12 cm⁻². b: calculated AP↓, RP↓ weights (AP↓ 0.81, RP↓ 0.19 at 4.7e12). c: IX↑: AP inter 0.68, AP intra 0.09, RP 0.22 at 4.7e12. d: experiment against calculation with n_cal = 1.23 n_exp, RP↓ not shown.
- **Methods equations (pp. 13-14).** Dispersive Lorentzian RC(E); F_z = (ε_hBN/ε_MoS2)(V_T - V_B)/(d_T + d_B); n = (ε0 ε_hBN/e)(V_T/d_T + V_B/d_B); ε_hBN ≈ 3, ε_MoS2 ≈ 7, d_T = d_B = 26 nm.

Text values: trion binding 21 meV (electron) and 14 meV (hole) (p. 5); IX-electron binding 6 meV (p. 5); XA(L1) redshift 7 meV (p. 5); AP↑ doublet 12 meV (p. 8); E_T,h = 58 and 70 meV (p. 11); E_F = 4-5 meV at 1e12 cm⁻² (p. 10-11).

## 4. Methods

Samples: one bilayer MoS2 dual-gated device for the main figures (hBN encapsulated, graphite gates); "another device" for Supplementary Fig. S1b, c (hole doping). Stated: mechanical exfoliation and PC/PDMS dry transfer in Ar; confocal reflectance, halogen lamp, NA 0.90, 4 K, 500 mm spectrometer, LN2 CCD, 20-50 repeats; first or second energy derivative; dispersive Lorentzian fits; capacitor model.

Unstated: how spectral weight is computed from the fit; whether fits are to ΔR/R0 or a derivative; numerical differentiation and smoothing parameters; reference region; excitation intensity; meaning of error bars; twist/stacking confirmation; number of devices measured; V_G offset used for n = 0.

## 5. Supplementary material

Not supplied and no ancillary files on arXiv. Referred to: Fig. S1b, c (hole doping, second device), Sections S2 (other offsets), S3, S4 (AP splitting), S5 (model), S6 (unscaled calculation).

## 6. Data and code availability

"Data described in this paper and presented in the Supplementary Information are available online." No repository or identifier; no code statement.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| IX polarons form and are resolved in reflectance | abstract 3; p. 5 | 2 |
| Electrons in the electron layer: AP dominant | abstract 5; p. 6 | 2 |
| Electrons in the hole layer: RP predominant, no discernible AP | abstract 5; p. 6 | 2 |
| Layer configuration, not only density, governs the response | p. 6, conclusion | 2 |
| Calculation attributes the contrast to E_T against E_F | abstract 6; p. 11 | 2 |
| Calculated weights agree quantitatively with experiment | p. 10 | 2 |
| Stronger attraction need not give a stronger AP | abstract 5; p. 11 | 2 |
| AP splits by 12 meV for hole-side doping | abstract 7; p. 8 | 2 |
| The splitting indicates enhanced exchange | abstract 7; p. 9 | 3 (assigns a many-body fine-structure mechanism) |

## 8. Open questions

- Q-1: How is spectral weight extracted, and why does AP↓ + RP↓ equal 1.39 at the lowest density (p. 17)?
- Q-2: Does field-dependent admixture with the B exciton change the normalised weights as branches shift (pp. 4, 17)?
- Q-3: Is the 12 meV doublet distinct from the side lobes of a second-derivative lineshape, and where is its fit (p. 8)?
- Q-4: How were E_T = 58 and 70 meV obtained, and which is intravalley (p. 11)?
- Q-5: Why does the calculated AP↓ redshift while the measured one is flat (pp. 17, 19)?
- Q-6: Is the scale factor 1.23 consistent with a spin-valley degeneracy argument (p. 10)?
- Q-7: Where is the IX RP+ under hole doping in Figs. 1d and 2a (pp. 16-17)?
- Q-8: How do the results compare with Duan et al. [45] (p. 12)?
- Q-9: Do refs. 35-37 concern the intralayer XA trion (p. 5)?
- Q-10: Does ref. 44 report a 12 meV electron-hole exchange energy (p. 9)?
