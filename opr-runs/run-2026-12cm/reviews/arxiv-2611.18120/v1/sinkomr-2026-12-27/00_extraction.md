# Phase 0: Extraction

## 1. Bibliographic header

- Title: Making Plasticity Visible: A Case Study for High-Temperature Exposed Aluminum Alloy
- Authors as printed: Bakhtiyar Mammadli, Karol Frydrych, Casim Yazici, Azad Mammadli, Kazimierz Skrobas, Siddharth Suman, F. Javier Dominguez-Gutierrez
- Server: arXiv, cond-mat.mtrl-sci. Identifier arXiv:2611.18120, version v1 (13 Nov 2026), 15 pages, public.
- Notices: the abstract page (https://arxiv.org/abs/2611.18120v1) shows no withdrawal, correction or comment; no ancillary files.
- The paper reports new tensile and DIC measurements, so it is within the batch scope.

## 2. Abstract (verbatim)

"Understanding the onset of plastic deformation and the early development of strain localization is essential for characterizing material behavior and identifying failure-prone regions. However, these transitions are not always distinguishable from conventional full-field strain measurements. This study investigates a data- driven framework combining Digital Image Correlation (DIC) and Principal Component Analysis (PCA) to extract temporal and spatial deformation signatures during uniaxial tensile loading. The methodology is evaluated using AA6063-T5 aluminum alloy specimens in the as-received condition and following thermal exposure at 100 °C, 200 °C, and 300 °C. PCA applied to sequential strain fields reveals a characteristic peak in the second principal component projection near the yielding transition, showing agreement with the conventional 0.2% offset criterion across the investigated conditions. Furthermore, principal component maps extracted from high-temporal-resolution strain fields preceding this transition highlight localized deformation features associated with subsequent failure regions. These features are more clearly distinguishable than competing strain concentrations in the corresponding instantaneous strain maps. The results indicate that PCA-derived deformation signatures remain identifiable despite thermally induced variations in mechanical response. This approach demonstrates the potential of unsupervised dimensionality reduction for extracting physically interpretable information on plastic deformation and early strain localization from experimental full-field measurements."

The listing's abstract matches.

## 3. Figures, tables, equations

- Table 1 (p. 3): composition; Al 98.689, Mg 0.396, Si 0.4147 wt.%.
- Fig. 1 (p. 4): specimen (350 mm long, parallel length 63 mm, width 13 mm, 4 mm thick, R25), furnace, speckled specimen with region of interest.
- Eq. 1 (p. 4): DIC cost function.
- Fig. 2 (p. 5): workflow. "120 strain maps produced between m-2 and m second".
- Eqs. 2-4 (p. 5): per-map standardization followed by absolute value; SVD X = U Σ W^T; projections s_j·X_k / sqrt(σ_j). Text: "uncentered second-moment decomposition".
- Fig. 3 (p. 7): engineering stress-strain. UTS about 223 (reference, 100 °C), 217 (300 °C), 215 MPa (200 °C), ±2; failure strain about 3.87, 3.90, 4.17, 3.60 % (reference, 100, 200, 300 °C), ±0.03. Initial slope: about 185 MPa at 0.47 %, i.e. about 40 GPa.
- Fig. 4 (p. 8): Eyy, Exx, Exy maps at "1%", "2%", "3%" and failure. Region of interest 78-84 mm long, about 8 mm wide. Mean Eyy recovered from the embedded image through each row's colour bar (reading uncertainty about ±0.003; values as re-read in Phase 7): reference 0.012, 0.035, 0.059; 100 °C 0.014, 0.038, 0.062; 200 °C 0.014, 0.038, 0.062; 300 °C 0.017, 0.040, 0.065.
- Eq. 5 (p. 8): yield strain from arg max of PCA2.
- Fig. 5 (p. 9): (a) curves to UTS; (b) cumulative explained variance, first component 0.622, 0.68, 0.706, 0.66 and first two 0.733, 0.785, 0.775, 0.795 (reference, 100, 200, 300; ±0.005); (c) PCA1 runs from -1 to +1; (d) PCA2, scaled to [-1, 1], samples about 0.044 % strain apart; (e) offset yield strain 0.656, 0.638, 0.654, 0.626 % against PCA value 0.657, 0.613, 0.651, 0.532 % (±0.003).
- Fig. 6 (p. 11): PC1 and PC2 maps (colour scale -1 to 1), Eyy at the PCA2 peak (scale maxima 0.007-0.011), Eyy at failure, boxes ±5 mm on each map's maximum. Recovered from the embedded image (position uncertainty about ±1 mm), y of the maximum in mm:

| Specimen | failure | PC1 max | PC1 min | PC2 max | Eyy max at peak |
|---|---|---|---|---|---|
| Reference | 10.5 | 11.9 | 14.7 | 9.5 | 10.7 (66.2 nearly equal) |
| 100 °C | 17.6 | 19.0 | 21.2 | 13.4 | 0.6 |
| 200 °C | 20.2 | 19.7 | 6.5 | 31.9 | 13.2 |
| 300 °C | 69.3 | 69.8 | 53.4 | 64.8 | 66.5 (61.3 nearly equal) |

  PC1 map pixel values: mean -0.09 to +0.03, median -0.12 to +0.05, both signs, extrema near -1 and +1 (every PC map and every projection curve spans -1 to 1, so a rescaling was applied). Eyy at the peak: map mean 0.0034-0.0047, standard deviation 0.0009-0.0025.

## 4. Methods

- Samples: the paper says "five conditions" and then lists reference, 100, 200 and 300 °C (p. 4). Abstract, figures and conclusions show four. One specimen per condition (p. 4).
- Heat treatment: 20 °C/min to target, 30 min hold, still-air cooling.
- Test: INSTRON 5982, 2 mm/min crosshead; strain from crosshead displacement (p. 4).
- DIC: one face, DICe, virtual strain gauge; camera video at 60 frames/s; frames every 2 s up to UTS, then 120 frames in the 2 s before the PCA2 peak (p. 6).
- PCA: Eyy only, Eqs. 2-4.
- Not stated: subset size, step size, strain window, noise floor, pixel size, the gauge length used to convert crosshead displacement to strain, any scaling of projections or maps to [-1, 1], how the sign of a component was chosen, mean-centring, how the 0.2 % offset line's modulus was fitted.

## 5. Supplementary material

None supplied; the text refers to none.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. PCA2 peak near the yielding transition (abstract; tier 2).
2. Agreement with the 0.2 % offset criterion (abstract; tier 2).
3. PC maps before the transition highlight features associated with failure regions (abstract; tier 2).
4. Those features are more clearly distinguishable than in instantaneous maps (abstract; tier 2).
5. Signatures remain identifiable despite thermally induced variations (abstract, conclusion; tier 2).
6. Potential for physically interpretable information (abstract; tier 2).

## 8. Open questions

- Q-1: Does the crosshead strain of Figs. 3 and 5 agree with the DIC strain of Fig. 4? (pp. 7-8)
- Q-2: Can an uncentred SVD of non-negative data give the signed projections and maps shown? (pp. 5, 9, 11)
- Q-3: Which sign of each component was used, and would the other sign locate failure? (p. 11)
- Q-4: How much does strain change across the 2 s window compared with the map noise? (p. 8)
- Q-5: Are the periodic horizontal Exy stripes deformation bands or a measurement artefact? (p. 8)
- Q-6: Five conditions or four? (p. 4)
- Q-7: "substantially coarser than the overage condition": what was meant? (p. 10)
- Q-8: Is the window's end at UTS available from strain fields alone? (p. 6)
- Q-9: Reference [7] is printed without authors (p. 14).
