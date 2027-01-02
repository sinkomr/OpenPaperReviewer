# Phase 2: Claims registry

## Group A: Specimen and acquisition

### A-01
- **Text (verbatim):** "A needle-shaped, pyramidal specimen fabricated by laser ablation and focused ion beam milling enables both modalities to image the same region."
- **Location:** Abstract; Figs. 1, 2, S2
- **Type:** method
- **Tier:** 1, established preparation
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 2, S2; Sec. 4.2
- **Supplementary material:** partly needed, available

### A-02
- **Text (verbatim):** "Within this shared volume, 360°-ET provides a missing-wedge-free, high-resolution 3D experimental reference."
- **Location:** Abstract; Sec. 4.4
- **Type:** method
- **Tier:** 1, standard on-axis tomography
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 4.4; Table 2; Fig. S4
- **Supplementary material:** partly needed, available
- **Checklist items:** P-4

### A-03
- **Text (verbatim):** "The HR nano-CT data exhibits a 16.09 nm voxel size, which satisfies the Nyquist-Shannon sampling theorem [67] given the 3D FSC resolutions of 72.4 nm (one-bit) and 62.8 nm (half-bit)…"
- **Location:** Sec. 4.6.1; Table 2
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Table 2, Fig. S4
- **References cited for it:** [67], [81]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-4

## Group B: ET-informed segmentation

### B-01
- **Text (verbatim):** "…the ET-informed nano-CT result (Figure 3c; Supplementary Video 9), obtained with adapted parameters (Table 3), more closely follows ET-resolved boundaries and suppresses halo-induced over-segmentation."
- **Location:** Sec. 2.2; abstract ("improving pore delineation")
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Fig. S5, Supplementary Videos 7–9
- **Supplementary material:** partly needed; videos not available
- **Checklist items:** P-5, P-6, P-9, P-20

### B-02
- **Text (verbatim):** "…improving pore delineation and pore-size estimates relative to uninformed thresholding."
- **Location:** Abstract (the pore-size part); Secs. 2.2, 3
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. S6, FWHM values
- **Depends on:** B-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-11, P-14, P-21

### B-03
- **Text (verbatim):** "…a narrower pore size distribution (full width at half maximum 587 nm vs. 722 nm for the uninformed case…"
- **Location:** Sec. 2.2; Fig. S6
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3

### B-04
- **Text (verbatim):** "In the mesopore range, the ET-derived pore size distribution matches well with nitrogen physisorption (black)."
- **Location:** Supplementary Sec. 5
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6
- **Supplementary material:** fully needed, available

### B-05
- **Text (verbatim):** "In the macropore range, ET and nano-CT agree with mercury intrusion porosimetry (red)."
- **Location:** Supplementary Sec. 5
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6
- **Supplementary material:** fully needed, available
- **Checklist items:** P-14, P-21

## Group C: Super-resolution data and procedure

### C-01
- **Text (verbatim):** "…only pairs with s(i) ≥ 0.70 are retained, which results in n = 17074 pairs."
- **Location:** Sec. 4.6.3
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13

### C-02
- **Text (verbatim):** "Since patches from neighboring sections of the specimen are similar, a random partition would yield validation and test data that are highly correlated with the training data. Therefore, the partition is based on the positions of the patches within the specimen."
- **Location:** Sec. 4.7.1
- **Type:** method
- **Tier:** 2, the independence of the evaluation rests on it
- **Headline:** no
- **Evidence offered in the paper:** description of the cuboid split
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-17

### C-03
- **Text (verbatim):** "For illustration, we chose a single GAN checkpoint – the 75-epoch model – that achieved the highest validation IoU (Figure 7)."
- **Location:** Sec. 2.3.2
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7, Sec. 4.7.4
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-18

## Group D: Super-resolution results

### D-01
- **Text (verbatim):** "Second, a generative adversarial network (GAN) trained on paired grayscale nano-CT inputs and high-resolution ET targets produces super-resolved 2D images with ET-like contrast, reduced halos, and sharper pore-material interfaces."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 6, 8c, S16–S18
- **Supplementary material:** partly needed, available

### D-02
- **Text (verbatim):** "…the IoU(SuperRes, HighRes) is in 73% of the tested image pairs higher than IoU(LowRes, HighRes), indicating substantial improvements in morphological agreement."
- **Location:** Sec. 2.3.2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8a
- **Depends on:** C-01, C-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-5, P-9, P-16

### D-03
- **Text (verbatim):** "Next, SRC(SuperRes, HighRes) is higher than SRC(LowRes, HighRes) in 97% of the test image pairs…"
- **Location:** Sec. 2.3.2
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a, Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-04
- **Text (verbatim):** "…SSIM improves in 96% of image pairs and ESSIM improves in 98% of image pairs."
- **Location:** Sec. 2.3.2
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a, Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-05
- **Text (verbatim):** "…the proposed super-resolution method consistently delivers substantial gains in grayscale fidelity and interfacial sharpness."
- **Location:** Sec. 2.3.2; Sec. 3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** D-03, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-7, P-19

### D-06
- **Text (verbatim):** "…from LowRes to HighRes and SuperRes, the interface width decreases (from 47.93 nm to 32.47 nm and 32.34 nm)…"
- **Location:** Sec. 2.3.2; Figs. S17, S18
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. S16–S18
- **References cited for it:** [38]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3, P-6

### D-07
- **Text (verbatim):** "Mesopore-like textures below the resolving power of nano-CT reflect learned microstructural priors rather than experimentally verified features."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 1, a caution
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 9, 10, S11
- **Supplementary material:** not needed

### D-08
- **Text (verbatim):** "Given the limited dynamic range – SRC 74.09-98.12% (only 4/120 below 90%) and SSIM 93.24-98.12%…"
- **Location:** Sec. 2.3.3
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-09
- **Text (verbatim):** "This indicates robust generalization to larger ROIs despite domain shifts…"
- **Location:** Sec. 2.3.4; Fig. 11
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11 (one image, no ground truth)
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-15

## Group E: Novelty and scope

### E-01
- **Text (verbatim):** "This study introduces electron-tomography-informed nano-CT (ETiCT), a two-part strategy that uses high-resolution electron tomography (ET) to improve lower-resolution nano-CT images of larger volumes."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 2.2, 2.3
- **References cited for it:** [2]
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "…methods to generate grayscale super-resolution nano-CT directly from grayscale high-resolution ET – particularly under Zernike phase-contrast conditions – are still lacking."
- **Location:** Sec. 1
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** literature summary in Sec. 1
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "Together, these ETiCT workflows improve segmentation fidelity and interface sharpness, supporting quantitative, scale-bridging 3D characterization of hierarchical porous and particulate materials."
- **Location:** Abstract; Sec. 3
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 2.2, 2.3
- **Depends on:** B-01, B-02, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-15

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1–2: "Correlative, scale-bridging…", "In X-ray nanotomography…" | background, no claim of this paper |
| Abstract 3: "This study introduces…" | E-01 |
| Abstract 4: "A needle-shaped…" | A-01 |
| Abstract 5: "Within this shared volume…" | A-02 |
| Abstract 6: "First, co-registered…" | B-01, B-02 |
| Abstract 7: "Second, a generative…" | D-01 |
| Abstract 8: "Mesopore-like textures…" | D-07 |
| Abstract 9: "Together, these…" | E-03 |
| Conclusion: "First, ET-guided segmentation…" | B-01, B-02, B-03 |
| Conclusion: "Second, an ET-informed super-resolution…" | D-01, D-05, D-07 |
| Conclusion: "as shown in Figure 11…" | D-09 |
| Conclusion: "In this work, both workflows…", "Overall…" | E-03 |
| Conclusion: sample-preparation and registration advice | recommendations, not claims of a result |

## Reading list

[2] (novelty, E-01); [73] (method basis); plus, for claims: [55] (introduction claim), Zhang et al. (porosimetry, B-05), Kapoor and Narayanan (C-02).
