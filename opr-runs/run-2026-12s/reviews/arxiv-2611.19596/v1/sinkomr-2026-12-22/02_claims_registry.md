# Phase 2: Claims registry

## Group A: Platform and dataset

### A-01
- **Text (verbatim):** "enabling the preparation and optical evaluation of paints and coatings at a throughput of up to 1,000 samples per day"
- **Location:** Introduction, p. 2; Sec. 2.1
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2.1 cycle time
- **Supplementary material:** not needed
- **Checklist items:** P-15

### A-02
- **Text (verbatim):** "we develop an automated platform that produced and optically characterized 11,520 radiative-cooling coatings spanning nine material and processing parameters"
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1, Fig. 2a, Sec. 4.5
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-17

### A-03
- **Text (verbatim):** "including poorly formed coatings—and we retain this variability in training rather than curating it away"
- **Location:** Introduction, p. 2
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-04
- **Text (verbatim):** "SHAP analysis showed that their contributions to the measured spectra were limited"
- **Location:** Sec. 4.5
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** asserted; no SHAP figure or table
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-12

### A-05
- **Text (verbatim):** "Whether machine learning models trained on such non-ideal experimental data retain the systematic, predictable improvement with dataset size that scaling laws describe remains an open question."
- **Location:** Introduction, p. 1
- **Type:** significance
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** literature summary
- **References cited for it:** [7], [11], [12]
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group B: Optical measurement and processing

### B-01
- **Text (verbatim):** "All pigments used in this study had nominal particle sizes below 1 μm"
- **Location:** Sec. 2.3
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Sec. 4.2
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-02
- **Text (verbatim):** "Employing a 15° incidence angle ensures that only reflection from the coating is detected by capturing diffuse reflection returning in the incident direction."
- **Location:** Sec. 4.4 (iii)
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** geometry argument
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-22

### B-03
- **Text (verbatim):** "Black open circles indicate DMAc peaks, whereas the purple asterisk at 5.75 μm (≈1740 cm⁻¹) indicates a background peak."
- **Location:** Fig. 2b caption
- **Type:** interpretation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b; no reference spectrum
- **Supplementary material:** not needed
- **Checklist items:** P-22

### B-04
- **Text (verbatim):** "it is likely associated with acrylic-based species leached from the adhesive tape used in substrate assembly"
- **Location:** Fig. 2b caption
- **Type:** interpretation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** peak appears in all spectra
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-22

### B-05
- **Text (verbatim):** "the corrected spectrum was converted to absorptance and used for emissivity analysis"
- **Location:** Sec. 4.6
- **Type:** method
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Sec. 4.6
- **References cited for it:** [41]-[45]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11, P-21, P-22

## Group C: Learning curves and scaling

### C-01
- **Text (verbatim):** "For most parameters, the predicted values became increasingly aligned with the corresponding experimental values as the training dataset size increased"
- **Location:** Sec. 2.4
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a,b
- **Supplementary material:** not needed
- **Checklist items:** P-16

### C-02
- **Text (verbatim):** "All models exhibited power-law scaling, with prediction errors decreasing with dataset size."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c,d
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6, P-7, P-19

### C-03
- **Text (verbatim):** "In each case, MAE exhibited an approximately linear relationship with dataset size, indicating power-law scaling"
- **Location:** Sec. 2.4
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c,d
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-16

### C-04
- **Text (verbatim):** "The scaling exponents were nearly identical across model architectures and prediction directions"
- **Location:** Introduction, p. 2
- **Type:** quantity
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4d fits
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-20

### C-05
- **Text (verbatim):** "model performance is governed primarily by the quantity of experimental data"
- **Location:** Introduction, p. 2; also Sec. 2.4, 3
- **Type:** interpretation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** similar slopes of three models
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-20

### C-06
- **Text (verbatim):** "demonstrating that scaling laws established for computational data persist in noisy, process-dependent experimental datasets"
- **Location:** Introduction, p. 2
- **Type:** significance
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [7], [10]-[12]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-19

### C-07
- **Text (verbatim):** "Mean absolute errors (MAEs) of the Forward NN, Inverse NN, and DM as functions of training dataset size."
- **Location:** Fig. 4c caption
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c,d
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-16

### C-08
- **Text (verbatim):** "These results establish scaling laws as a quantitative framework for forecasting the return on experimental data generation"
- **Location:** Introduction, p. 2
- **Type:** significance
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4d fits
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-19

### C-09
- **Text (verbatim):** "Although the DM exhibited larger prediction errors than the Inverse NN"
- **Location:** Sec. 3
- **Type:** comparison
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group D: Inverse design

### D-01
- **Text (verbatim):** "The threshold wavelength of 6 μm was selected because the baseline-corrected spectra exhibit most of their variation above this wavelength"
- **Location:** Sec. 2.5
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **References cited for it:** [46]
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-02
- **Text (verbatim):** "Experimental inverse-design validation showed that larger datasets produced spectra closer to a broadband-emitter target."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5b-e
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14, P-17

### D-03
- **Text (verbatim):** "These results demonstrate that the scaling behavior observed in Fig. 4 directly translates into improved inverse-design performance."
- **Location:** Sec. 2.5
- **Type:** interpretation
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** C-02, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-04
- **Text (verbatim):** "successfully identified experimental parameter sets that reproduced the target spectrum with high fidelity within the current experimental parameter space"
- **Location:** Sec. 2.5
- **Type:** comparison
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-13

### D-05
- **Text (verbatim):** "the inverse-designed coatings did not surpass the best sample already present in the original dataset of 11,520 samples"
- **Location:** Sec. 2.5
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c,e
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-06
- **Text (verbatim):** "The largest remaining mismatch was in the VIS range, where improvement with increasing dataset size was limited."
- **Location:** Sec. 2.5
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c,e
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-07
- **Text (verbatim):** "the solid contents and dispensed volumes used in this study correspond to an estimated thickness of 8–37 µm for the inverse-designed coatings"
- **Location:** Sec. 2.5
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** estimate; thickness not measured
- **Supplementary material:** not needed
- **Checklist items:** P-15

### D-08
- **Text (verbatim):** "Scaling laws in machine learning on non-ideal experimental data enable inverse design of radiative-cooling coatings"
- **Location:** Title
- **Type:** significance
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **References cited for it:** [29]-[36]
- **Depends on:** B-05, C-02, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-21

## Group E: Diffusion-model interpretation

### E-01
- **Text (verbatim):** "This suggests that the generative formulation can mitigate mode collapse in inverse prediction and provide multiple feasible parameter sets"
- **Location:** Sec. 2.6
- **Type:** interpretation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a,b at small D
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-02
- **Text (verbatim):** "The diffusion model generated multiple candidate parameter sets, allowing selection among alternative solutions based on ease of fabrication, cost, and scalability."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13

### E-03
- **Text (verbatim):** "Narrow distributions indicate parameters that are more strongly constrained for achieving the target spectrum, whereas broad distributions indicate greater flexibility."
- **Location:** Fig. 6a caption
- **Type:** interpretation
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a
- **References cited for it:** [48]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-16

### E-04
- **Text (verbatim):** "the generated parameter sets consistently converged toward more concentrated paint compositions with relatively low DMAc contents and high PVDF contents"
- **Location:** Sec. 2.6
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a,b
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-05
- **Text (verbatim):** "suggesting that only a limited number of effective design directions exist within the current parameter space"
- **Location:** Sec. 2.6
- **Type:** interpretation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-06
- **Text (verbatim):** "Violin plots showing the distributions of parameter values suggested by the DM for achieving the target spectrum."
- **Location:** Fig. 6a caption
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a,b
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-16

## Group F: Statements taken from other work

### F-01
- **Text (verbatim):** "has recently been observed in computational materials science, including studies of interatomic potentials,[7, 11, 12] crystal stability"
- **Location:** Sec. 2.4
- **Type:** citation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [7], [11], [12]
- **Supplementary material:** not needed
- **Checklist items:** P-20

### F-02
- **Text (verbatim):** "Many reported high-performance radiative-cooling paints without a back reflector have coating thicknesses of around 100–500 µm or more."
- **Location:** Sec. 2.5
- **Type:** citation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [33], [35], [36]
- **Supplementary material:** not needed
- **Checklist items:** P-21

### F-03
- **Text (verbatim):** "even assuming a porosity of approximately 50%, a value reported for a PVDF-based cast film with deliberately introduced pores"
- **Location:** Sec. 2.5
- **Type:** citation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [33]
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Materials informatics increasingly targets…" | background; A-03 |
| Abstract 2: "Whether machine-learning prediction accuracy…" | A-05 |
| Abstract 3: "Here, we develop an automated platform…" | A-02 |
| Abstract 4: "Forward and inverse neural networks…" | C-02 (description) |
| Abstract 5: "All models exhibited power-law scaling…" | C-02 |
| Abstract 6: "Experimental inverse-design validation…" | D-02 |
| Abstract 7: "The diffusion model generated…" | E-02 |
| Abstract 8: "These results demonstrate predictable…" | C-06, C-08 |
| Conclusion 1-2: "we developed an automated experimental system…" | A-01, A-02 |
| Conclusion 3-5: "The Inverse NN, Forward NN, and DM were trained…" | C-02, C-06 |
| Conclusion 6-7: "Larger datasets also improved…" | D-02, D-03, C-06 |
| Conclusion 8-9: "Although the DM exhibited larger…" | C-09, C-04, C-05 |
| Conclusion 10: "In addition, the DM generated…" | E-02, E-03 |
| Conclusion 11-13: "These results demonstrate the potential…" | D-08, C-08, E-03 |

## Reading list for Phase 4

[7], [11], [12], [33], [35], [36], [50].
