# Extraction

## 1. Header

- Title: Universal scaling of brine migration in ice
- Authors (as printed): Natanaël Braos–d’Urso, Nicolas Bain, Bruno Issenmann and Sylvain Deville
- Venue: arXiv preprint, cond-mat.soft; arXiv:2611.22765v1 (submitted 17 Nov 2026; dated November 18, 2026 on the paper). Publicly available. 12 pages, 7 figures.
- Notices: none found on the arXiv abstract page (one version, no withdrawal or comment beyond page count; no ancillary files).

## 2. Abstract (verbatim)

"Sea ice hosts mobile brine inclusions whose migration influences salt redistribution, microstructure and transport within the ice. Although their motion under temperature gradient is commonly described as a diffusion-limited process, experimental evidence has remained rare and insufficient because migration is slow and controlled inclusion seeding is challenging. Here we introduce an experimental method to trap and monitor hundreds of inclusions in ice under controlled temperature gradients. Using four solutes, three imposed gradients and two order of magnitude in initial concentration, we quantify migration dynamics over a broad range of conditions. We find that, except close to the ice front, inclusion migration is consistent with a regime limited by solute diffusion. After applying a universal scaling, both our data and previous measurements collapse onto a master curve, providing a general framework for describing solute transport in ice."

The listing abstract is the same.

## 3. Figures, tables, equations

Values marked "extracted" were recovered from the vector drawing commands of the PDF (marker and error-bar coordinates, calibrated on the tick marks); reading uncertainty below 1% on linear axes and a few % on log axes.

- Fig. 1 (p. 2): confocal images of KCl inclusions; full field (scale bar 100 µm) and three time steps at 0, 7, 14 s. Many inclusions elongated along the gradient.
- Fig. 2a (p. 3): v_b against T0−T for NaCl, c0 = 1e-2 and 1e-3 M, G0 = 15, 25, 35 K/mm; 169 points; T0−T from 0.25 to 19.7 K; v_b from 0.6 to 7.4 µm/s (extracted).
- Fig. 2b (p. 3): v_b/G_i against T0−T, log–log, with a slope −1 guide.
- Eq. (1) (p. 3): v_b/G_i = A_λ² D/(T0−T).
- Fig. 3 (p. 5): v_b/(G_i D) for four salts plus literature NaCl [9], NaCl [2], KCl [2]. Chloride data: ordinate × (T0−T) ≈ 1.3 (extracted). NaCl [2] and MgSO4 lie below the chlorides above ~6 K.
- Fig. 4 (p. 6): setup schematic; Peltier gap 2 mm, cell gap 100 µm.
- Eq. (2) (p. 7): G_i = (λi+λl)/(2λi) G0 = 0.63 G0.
- Eqs. (3), (4) (p. 7): gradient inside the inclusion, G_b = A_λ G_i (latent-heat term neglected).
- Fig. 5 (p. 8): averaging method, 0.5 K bins.
- Eqs. (5)–(8) (p. 8): phase-change time and transverse Péclet number.
- Methods 6 (p. 9): derivation of v_b = (G_b²/G_i) D/(T0−T).
- Table I (p. 9): D_eff (µm²/s): KCl 316±8, NaCl 241±8, CaCl2 196±9, MgSO4 86±7. Extrapolated at 253/263/273 K: KCl 582/788/1043; NaCl 436|435, 607|588, 824|778; CaCl2 85/163/298; MgSO4 147/209/289.
- Fig. 6 (p. 10): v_b/G_i for each salt with fixed-slope −1 lines; 251 KCl, 169 NaCl, 84 CaCl2, 121 MgSO4 points (extracted). MgSO4 curves steeply downward.
- Fig. 7 (p. 11): Arrhenius fits to literature diffusivities.
- Data and code statement (p. 12).

## 4. Methods

- Samples: Hele-Shaw cells, two glass slides, 100 µm tape gap; thickness of slides not stated. Sulforhodamine B 1e-5 M.
- Sample lists: Methods 1.1: "either 10−1 , 10−2 or 10−3 M" (salts not specified per concentration). Main text NaCl: "c0 = 10−2 and 10−3 M". Abstract: "four solutes, three imposed gradients and two order of magnitude in initial concentration". Supplementary movie: KCl 1e-2 M, 15 K/mm. Figures show data for NaCl at 1e-2 and 1e-3 M; concentrations behind the KCl, CaCl2, MgSO4 panels are not stated. No figure is labelled 1e-1 M.
- Freezing: Peltiers at ±15 °C, translation at 30 or 50 µm/s over 4 mm, then gradient set to 15, 25 or 35 K/mm.
- Imaging: Leica SP8, 10×, 912 µm field, 512 px, 1.78 µm/pixel, 0.7–0.8 frame/s; 15–20 min. Trackpy.
- Analysis: frame-to-frame velocities, 0.5 K bins, per-trajectory then across-trajectory mean, standard error. Fits of slope −1 for T0−T > 1.5 K per experiment, D averaged over experiments; spherical A_λ for MgSO4, cylindrical for the others.
- Constants: λi = 2.2, λl = 0.6 W/m/K; ρi = 920 kg/m3; L ≈ 3e5 J/kg.
- Not stated: number of experiments per salt, gradient and concentration; number of trajectories per bin; measurement of temperature in the sample; slide thickness and material; inclusion shapes and sizes per salt; how the ice-front position is determined; tracking parameters and exclusions (merging, pinning, elongated films).

## 5. Supplementary material

Supplementary Movie referred to (pp. 1, 10); not supplied and no ancillary files on arXiv.

## 6. Data and code

"Data and code will be made available in a public GitHub repository upon publication."

## 7. Headline claims

1. Method to trap and monitor hundreds of inclusions (abstract; tier 2).
2. Range covered: four solutes, three gradients, two orders in concentration (abstract; tier 1).
3. Diffusion-limited migration except near the front (abstract, p. 4; tier 2).
4. Collapse of present and previous data onto a master curve (abstract, p. 5; tier 2).
5. Same scaling for many solutes regardless of phase diagrams (p. 5; tier 2).
6. Migration velocity informs directly on the diffusion coefficient (conclusion, p. 5; tier 2).

## 8. Open questions

- Q-1: Does the salt balance give A_λ or A_λ² in Eq. (1)? (p. 9)
- Q-2: Is G_i = 0.63 G0 valid with glass slides carrying heat in parallel with the 100 µm sample? (p. 7)
- Q-3: Is the ordinate of Fig. 3 consistent with Table I and Fig. 6? (p. 5)
- Q-4: Does v_b follow (T0−T)^-1 above 1.5 K, or only approximately? (pp. 4, 10)
- Q-5: KCl and MgSO4 data extend below their eutectic temperatures; is equilibrium c*(T) defined there? (p. 10)
- Q-6: Where are the 1e-1 M data? (pp. 1, 6)
- Q-7: Are the D values "close to" the extrapolations of Table I? (pp. 4, 11)
- Q-8: Is D_T/D really ~1e4? (p. 2)
- Q-9: Were inclusions in the MgSO4 and literature "secondary branch" experiments shown to be spherical? (p. 4)
