# Phase 2: Claims registry

## Group A: Motivation and cited background

### A-01
- **Text (verbatim):** "Rhombohedral (ABC) graphene and its moiré heterostructures offer platforms for correlated and topological phenomena"
- **Location:** Abstract; Introduction
- **Type:** citation
- **Tier:** 1, established literature
- **Headline:** no
- **Evidence offered in the paper:** citations [1]–[11]
- **References cited for it:** [1]–[11]
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "Mechanical strain and shear introduced during fabrication can alter stacking order, potentially converting ABC to Bernal (ABA) stacking."
- **Location:** Introduction, p. 3
- **Type:** citation
- **Tier:** 1, established
- **Headline:** no
- **Evidence offered in the paper:** citations [15]–[18]
- **References cited for it:** [15], [16], [17]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "In few-layer graphene, the Raman 2D-band line shape is sensitive to the stacking configuration, enabling nondestructive mapping"
- **Location:** Introduction, p. 3
- **Type:** citation
- **Tier:** 1, established
- **Headline:** no
- **Evidence offered in the paper:** citations [14], [19]
- **References cited for it:** [14], [19]
- **Supplementary material:** not needed
- **Checklist items:** P-15

### A-04
- **Text (verbatim):** "because the 2D-band linewidth can also vary with strain and its spatial inhomogeneity, FWHM may contain contributions from local strain"
- **Location:** Introduction, p. 3
- **Type:** citation
- **Tier:** 1, known effect, stated cautiously
- **Headline:** no
- **Evidence offered in the paper:** citation [24]
- **References cited for it:** [24]
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "An alternative stacking-sensitive descriptor is Raman 2D-band skewness, which quantifies line-shape asymmetry and has been used to distinguish Bernal- and rhombohedral-stacked regions."
- **Location:** Introduction, p. 3
- **Type:** citation
- **Tier:** 2, the descriptor on which the whole study rests
- **Headline:** no
- **Evidence offered in the paper:** citation [25]
- **References cited for it:** [25]
- **Supplementary material:** not needed
- **Checklist items:** P-15

### A-06
- **Text (verbatim):** "these studies have not directly addressed the recovery of stacking-sensitive Raman information from low-S/N measurements"
- **Location:** Introduction, p. 3
- **Type:** significance
- **Tier:** 2, novelty statement
- **Headline:** no
- **Evidence offered in the paper:** citations [20]–[23]
- **References cited for it:** [20]–[23]
- **Supplementary material:** not needed

### A-07
- **Text (verbatim):** "their Raman spectra contain additional background signals from PDMS"
- **Location:** Section 3.2, p. 11
- **Type:** observation
- **Tier:** 1, visible in the raw spectra
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c spectra; citation [28]
- **References cited for it:** [28]
- **Supplementary material:** not needed

## Group B: Descriptor, data and design

### B-01
- **Text (verbatim):** "we develop a convolutional neural network (CNN) approach to estimate stacking-sensitive Raman 2D-band skewness from short-acquisition, low-S/N spectra"
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, defines what the study delivers
- **Headline:** yes
- **Evidence offered in the paper:** Eq. 1; Figs. 3, 5b
- **References cited for it:** [25]
- **Depends on:** A-05
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-15

### B-02
- **Text (verbatim):** "In each fold, one entire physical sample was held out for evaluation, and the model was trained using only the remaining data."
- **Location:** Section 2.3, p. 7
- **Type:** method
- **Tier:** 1, standard design
- **Headline:** no
- **Evidence offered in the paper:** procedure text
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-03
- **Text (verbatim):** "Independent of the evaluation with simulated Gaussian noise, C1 and C3 were evaluated using high-S/N reference and short-acquisition Raman maps"
- **Location:** Section 2.4, p. 8
- **Type:** method
- **Tier:** 1, design statement
- **Headline:** no
- **Evidence offered in the paper:** p. 5, 7, 8
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-04
- **Text (verbatim):** "a measurement condition of 1.5 s × 5 accumulations was selected as the high-S/N reference based on the acquisition-time dependence of skewness MAE"
- **Location:** Section 3.2, p. 10
- **Type:** method
- **Tier:** 1, routine choice
- **Headline:** no
- **Evidence offered in the paper:** Figure S2
- **Supplementary material:** fully needed, not available

### B-05
- **Text (verbatim):** "The selection of the smoothing window is described in the Supporting Information, Section S3."
- **Location:** Section 2.2, p. 6
- **Type:** method
- **Tier:** 1, routine choice
- **Headline:** no
- **Evidence offered in the paper:** Section S3
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-7

## Group C: Simulated-noise evaluation

### C-01
- **Text (verbatim):** "For both sample types, C1, which uses only the central spectrum, yielded the lowest MAE without added noise."
- **Location:** Section 3.1, p. 9
- **Type:** observation
- **Tier:** 1, read from Fig. 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-02
- **Text (verbatim):** "At moderate to high noise levels, however, C3 and C5, which incorporate neighboring spectra, achieved lower MAEs than C1."
- **Location:** Section 3.1, p. 9; abstract
- **Type:** observation
- **Tier:** 2, a main result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-18

### C-03
- **Text (verbatim):** "expanding the input patch from 3 × 3 to 5 × 5 did not consistently improve performance"
- **Location:** Section 3.1, p. 9; abstract
- **Type:** observation
- **Tier:** 2, a main result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-2

### C-04
- **Text (verbatim):** "Among the models tested, C3 with a 3 × 3 spatial input patch provided a favorable balance between MAE and regression slope at moderate to high noise levels."
- **Location:** Conclusions, p. 17
- **Type:** comparison
- **Tier:** 1, a model-selection judgement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Depends on:** C-02, C-03
- **Supplementary material:** not needed

### C-05
- **Text (verbatim):** "The favorable performance of C3 under noisy conditions may reflect a trade-off between the benefit of incorporating neighboring spectra and the potential for greater spectral variation"
- **Location:** Section 3.1, p. 9
- **Type:** interpretation
- **Tier:** 2, mechanism proposed
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group D: Measured short acquisitions, C1

### D-01
- **Text (verbatim):** "At Racq = 10 (0.25 s × 3 accumulations), the MAE was 0.0141 ± 0.0019 for direct calculation and 0.0100 ± 0.0015 for C1"
- **Location:** Section 3.2, p. 10; abstract
- **Type:** quantity
- **Tier:** 2, headline number
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a,b
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-17, P-18

### D-02
- **Text (verbatim):** "At Racq ≈ 10 (1.66 s × 3 accumulations), the MAE was 0.0148 ± 0.0026 (mean ± SD) for direct calculation and 0.0097±0.0018 for C1"
- **Location:** Section 3.2, p. 11; abstract
- **Type:** quantity
- **Tier:** 2, headline number
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c,d
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-17

### D-03
- **Text (verbatim):** "In contrast, C1 suppressed these fluctuations and more clearly reproduced the locations of high-skewness regions and other major spatial features."
- **Location:** Section 3.2, p. 10
- **Type:** observation
- **Tier:** 2, supports map usability
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-14

### D-04
- **Text (verbatim):** "representative C1 maps retained the approximate locations of high-skewness regions observed in the high-S/N reference maps"
- **Location:** Section 3.2, p. 11; also p. 13 and Conclusions
- **Type:** observation
- **Tier:** 2, basis for the screening suggestion
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 4
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-14

## Group E: Neighbouring spectra, C3

### E-01
- **Text (verbatim):** "C3 also achieved lower mean MAEs at all six acquisition conditions"
- **Location:** Section 3.3, p. 13
- **Type:** observation
- **Tier:** 1, read from Fig. 4
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c,d
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-02
- **Text (verbatim):** "Incorporating neighboring spectra using a CNN with a 3 × 3 spatial input patch (C3) further reduced MAEs by 15.5% and 9.4% relative to C1."
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2, headline number
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c,d; p. 13
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-17

### E-03
- **Text (verbatim):** "C3 achieving mean MAEs close to those between repeated high-S/N measurements at approximately tenfold shorter spectral acquisition times per measurement point"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, the claim that the faster measurement is good enough
- **Headline:** yes
- **Evidence offered in the paper:** p. 13; Fig. 4c,d
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-13

### E-04
- **Text (verbatim):** "the measured C1–C3 comparisons demonstrate the additional reduction in mean MAE achieved with the neighboring-spectrum CNN, although improvements in regression slope are not consistent"
- **Location:** Section 3.3, p. 13
- **Type:** observation
- **Tier:** 1, read from Fig. 4
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c,d
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group F: Sensitivity analyses

### F-01
- **Text (verbatim):** "This correspondence suggests that the CNN uses spectral information associated with 2D-band asymmetry."
- **Location:** Section 3.4, p. 15
- **Type:** interpretation
- **Tier:** 2, mechanistic reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a,b
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-02
- **Text (verbatim):** "Replacing the 50 high-sensitivity channels increased the MAE by 0.0059, whereas replacing the 50 low-sensitivity channels produced a negligible change."
- **Location:** Section 3.4, p. 15
- **Type:** observation
- **Tier:** 1, direct perturbation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "Replacing the spectra at these eight positions increased the MAE by 0.0018, with an increase observed for all 11 samples."
- **Location:** Section 3.4, p. 15
- **Type:** observation
- **Tier:** 1, direct perturbation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "Replacing the 50 high-sensitivity channels increased the MAE by 0.0040, whereas replacing the eight neighboring spectra increased it by 0.0011"
- **Location:** Section 3.4, p. 15–16
- **Type:** quantity
- **Tier:** 1, replication on second type
- **Headline:** no
- **Evidence offered in the paper:** Figure S4
- **Supplementary material:** fully needed, not available

### F-05
- **Text (verbatim):** "Sensitivity and input-replacement analyses further supported the contributions of selected Raman-shift channels within the 2D band and neighboring spectra to estimation accuracy."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, abstract claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** F-02, F-03
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-6

## Group G: Implications

### G-01
- **Text (verbatim):** "CNN-based skewness estimation from low-S/N Raman spectra can reduce estimation errors relative to direct calculation for both sample types"
- **Location:** Section 3.2, p. 11
- **Type:** interpretation
- **Tier:** 2, summary of the measured results
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** D-01, D-02
- **Supplementary material:** not needed

### G-02
- **Text (verbatim):** "This approach offers a potential route to more efficient verification of ABC-stacked regions during graphene device fabrication."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, the stated purpose and title
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4
- **Depends on:** B-01, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-15

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Rhombohedral (ABC) graphene…" | A-01 |
| Abstract 2: "Studying these states…" | A-02 |
| Abstract 3: "However, fabrication-induced…" | A-02 |
| Abstract 4: "Raman mapping enables…" | A-03 |
| Abstract 5: "Here, we develop…" | B-01 |
| Abstract 6: "Evaluation using measured…" | C-02, C-03 |
| Abstract 7: "We validated the approach…" | B-03 |
| Abstract 8: "With approximately tenfold…" | D-01, D-02 |
| Abstract 9: "Incorporating neighboring spectra…" | E-02 |
| Abstract 10: "Sensitivity and input-replacement…" | F-05 |
| Abstract 11: "Together, these findings…" | G-01, E-03 |
| Abstract 12: "This approach offers…" | G-02 |
| Conclusions 1: "In this study, we experimentally…" | B-01, G-01 |
| Conclusions 2: "Sample-wise LOSO…" | B-02, C-02, C-03 |
| Conclusions 3: "Among the models tested…" | C-04 |
| Conclusions 4: "Experimental validation showed…" | D-01, D-02 |
| Conclusions 5: "At approximately tenfold…" | D-01, D-02 |
| Conclusions 6: "C3 further reduced…" | E-02, E-03 |
| Conclusions 7: "Across-sample SDs…" | E-02, D-03 |
| Conclusions 8: "At larger acquisition-time…" | D-04 |
| Conclusions 9: "Sensitivity and input-replacement…" | F-05 |
| Conclusions 10: "These results provide…" | F-05 |
| Conclusions 11: "The shorter spectral acquisition…" | G-02 |

## Reading list for Phase 4

[25], [14], [19], [24], [17], [15], [16], [22], [28].
