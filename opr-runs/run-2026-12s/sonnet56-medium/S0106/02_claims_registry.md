# Claims registry

## Group A: Method and data

### A-01
- **Text (verbatim):** "We introduce a hybrid quantum neural network framework designed to extract quantitative parameters, such as phase weight fractions and scale factors, directly from one-dimensional powder diffraction patterns without iterative refinement."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2; a known regression approach with a new feature extractor
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 2, Figs. 1-3, released code
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7

### A-02
- **Text (verbatim):** "This configuration yields a total of 36 trainable quantum parameters (6 qubits × 3 rotations × 2 repetitions)."
- **Location:** Sec. 2.1
- **Type:** method
- **Tier:** 1; counting
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "The experimental XRD-CT patterns were subsequently used only for inference and were not included as labelled samples during model training or hardware calibration."
- **Location:** Sec. 2.2
- **Type:** method
- **Tier:** 1; protocol statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2, released code
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-04
- **Text (verbatim):** "The pure-phase libraries were randomly divided 80:20 before mixture construction so that patterns used to generate held-out mixtures were not reused in the training pool."
- **Location:** Sec. 2.2
- **Type:** method
- **Tier:** 1; standard leakage protection
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-14

### A-05
- **Text (verbatim):** "yielding baseline fits shown in Figure 4 (Rwp = 13.6% and 28.1% for the SOFC and Li-ion battery, respectively)"
- **Location:** Sec. 3.1, Fig. 4
- **Type:** quantity
- **Tier:** 1; routine refinement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-18

## Group B: Simulated test sets

### B-01
- **Text (verbatim):** "The model recorded coefficients of determination (R2 ) of 0.963 for LSM, 0.968 for YSZ, and 0.895 for NiO, with corresponding root-mean-square errors (RMSE) of 9.9%, 6.2%, and 7.4%, respectively."
- **Location:** Sec. 3.1, Fig. 5
- **Type:** quantity
- **Tier:** 2; main accuracy numbers
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-11, P-12

### B-02
- **Text (verbatim):** "These results confirm that the 18-dimensional QNN feature vector reliably preserves subtle compositional diffraction signatures despite physical backend decoherence, shot noise, and gate infidelities during hardware execution"
- **Location:** Sec. 3.1
- **Type:** interpretation
- **Tier:** 2; robustness claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-15

### B-03
- **Text (verbatim):** "Across all four distinct constituent phases (LCO, graphite, Al, and Cu), the hardware-calibrated model achieved a uniform R2 value of 0.943 and an RMSE of 0.1%."
- **Location:** Sec. 3.1, Fig. 6
- **Type:** quantity
- **Tier:** 2; main accuracy numbers
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-11, P-12

### B-04
- **Text (verbatim):** "This confirms that the parameterised quantum circuit successfully encodes essential structural spectral features into low-dimensional observable space"
- **Location:** Sec. 3.1
- **Type:** interpretation
- **Tier:** 2; attributes performance to the circuit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-15

## Group C: SOFC maps

### C-01
- **Text (verbatim):** "The predicted weight fraction maps successfully resolved the distinct spatial domains of the various SOFC regions"
- **Location:** Sec. 3.2
- **Type:** observation
- **Tier:** 1; visible in the maps
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-12

### C-02
- **Text (verbatim):** "Across the vast majority of the bulk active ceramic matrix, relative errors remain minimal, typically below 5–10%"
- **Location:** Sec. 3.2
- **Type:** quantity
- **Tier:** 2; quantitative agreement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7, bottom row
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-12

### C-03
- **Text (verbatim):** "confirming that the hybrid QNN reliably outputs compositionally sound weight fractions (Σ wi = 1) under physical quantum computer execution"
- **Location:** Sec. 3.2
- **Type:** interpretation
- **Tier:** 1; logic
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-04
- **Text (verbatim):** "Crucially, the fine, high-concentration LSM cathode layer deposited along the outer perimeter (highlighted by the enlarged circular insets) is clearly captured by the HQNN"
- **Location:** Sec. 3.2
- **Type:** observation
- **Tier:** 1; visible in the maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed

## Group D: Battery maps

### D-01
- **Text (verbatim):** "The spiral jelly-roll architecture is clearly reconstructed by the HQNN, accurately resolving the alternating cathode and anode layers winding from the central pin toward the outer casing."
- **Location:** Sec. 3.3
- **Type:** observation
- **Tier:** 1; visible in the maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed

### D-02
- **Text (verbatim):** "For the primary active phases (LCO and graphite), relative errors remain well below 5% across the bulk electrode layers."
- **Location:** Sec. 3.3
- **Type:** quantity
- **Tier:** 2; quantitative agreement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8, bottom row
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-12

### D-03
- **Text (verbatim):** "Minor, localized error increases are restricted to the narrow metallic current collector foils and layer interfaces"
- **Location:** Sec. 3.3
- **Type:** observation
- **Tier:** 2; spatial error claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8, bottom row
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-04
- **Text (verbatim):** "the normalised scale factor maps predicted by the HQNN closely track the spatial distributions obtained via Rietveld refinement"
- **Location:** Sec. 3.3
- **Type:** comparison
- **Tier:** 2; second output quantity
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 9
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-12

### D-05
- **Text (verbatim):** "The relative error distributions for the scale factors (Figure 9, bottom row) mirror the weight fraction trends, exhibiting good agreement in the bulk active materials and slight edge deviations along the thin metallic current collector boundaries."
- **Location:** Sec. 3.3
- **Type:** comparison
- **Tier:** 2; quantitative agreement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9, bottom row
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group E: Performance, stability and timing

### E-01
- **Text (verbatim):** "The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2; robustness of the method
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5-9
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-9

### E-02
- **Text (verbatim):** "feature acquisition on physical IBM quantum hardware required only 47 minutes for the SOFC dataset and 64 minutes for the battery dataset"
- **Location:** Sec. 3.1, Table 2
- **Type:** quantity
- **Tier:** 1; timing
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "underscoring the practical throughput of the hybrid approach for large-scale XRD-CT data evaluation"
- **Location:** Sec. 3.1
- **Type:** significance
- **Tier:** 2; practicality
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-16

### E-04
- **Text (verbatim):** "The saved statistics allow the model to adapt quickly after transfer to another quantum computer or hardware recalibration, reducing the need for full retraining."
- **Location:** Sec. 2.5
- **Type:** method
- **Tier:** 2; portability
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-05
- **Text (verbatim):** "Pooling the 18 replicas therefore provides 504 effective shots per part and 2016 cumulative effective shots per diffraction pattern (18 × 28 × 4)."
- **Location:** Sec. 2.4
- **Type:** method
- **Tier:** 1; settings
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 caption
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-2

## Group F: Headline conclusions, citations, availability

### F-01
- **Text (verbatim):** "deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets from a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery"
- **Location:** Abstract
- **Type:** method
- **Tier:** 2; hardware demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 2.4, Table 2, Figs. 7-9
- **Supplementary material:** not needed
- **Checklist items:** P-11

### F-02
- **Text (verbatim):** "We demonstrate the practical utility of this approach"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2; usefulness
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5-9, Table 2
- **Depends on:** F-01, F-03
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-9, P-15, P-16

### F-03
- **Text (verbatim):** "The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2; central result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7-9
- **Depends on:** C-02, D-02, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-12

### F-04
- **Text (verbatim):** "this study provides evidence towards the utility of physical quantum processors for processing large chemical imaging datasets"
- **Location:** Sec. 4
- **Type:** significance
- **Tier:** 3; would establish use of quantum hardware for real data
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5-9, Table 2
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-15, P-16, P-17

### F-05
- **Text (verbatim):** "recent studies show that classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference against gate infidelities and shot noise"
- **Location:** Sec. 1
- **Type:** citation
- **Tier:** 1; attribution
- **Headline:** no
- **Evidence offered in the paper:** references
- **References cited for it:** [10], [11]
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "Recent progress in QML has demonstrated that parametrised quantum circuits can serve as effective feature extractors when coupled with classical multi-layer perceptrons in hybrid quantum-classical pipelines"
- **Location:** Sec. 1
- **Type:** citation
- **Tier:** 1; background
- **Headline:** no
- **Evidence offered in the paper:** reference
- **References cited for it:** [9]
- **Supplementary material:** not needed

### F-07
- **Text (verbatim):** "The Python code for the HQNN is provided through the following GitHub repository"
- **Location:** Code Availability
- **Type:** method
- **Tier:** 1; availability
- **Headline:** no
- **Evidence offered in the paper:** repository
- **Supplementary material:** not needed
- **Checklist items:** P-2

### F-08
- **Text (verbatim):** "To the best of our knowledge, it represents the first direct application of physical quantum computing hardware to large-scale, real-world experimental materials characterisation data."
- **Location:** Sec. 1
- **Type:** significance
- **Tier:** 2; priority claim
- **Headline:** yes
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-9

### F-09
- **Text (verbatim):** "The parametrised quantum circuit effectively encodes non-linear structural relationships, allowing a lightweight downstream multi-layer perceptron to recover critical phase weight fractions and scale factors across extensive imaging datasets."
- **Location:** Sec. 4
- **Type:** interpretation
- **Tier:** 2; concluding explanation
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5-9
- **Depends on:** B-04, F-03, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-15

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Quantitative analysis of experimental…" | background, no claim |
| Abstract 2: "We introduce a hybrid quantum…" | A-01 |
| Abstract 3: "The model combines noise-aware…" | E-01 |
| Abstract 4: "We demonstrate the practical utility…" | F-02, F-01 |
| Abstract 5: "The network successfully reconstructs…" | F-03; the closing 'paving the way' phrase is a prospect, covered by F-04 |
| Conclusions: "This work provides a foundational…" and "By deploying…" | F-01 |
| Conclusions: "Rather than competing…" | disclaimer, context for F-02 |
| Conclusions: "By scaling this hybrid execution…" | F-04 |
| Conclusions: "The parametrised quantum circuit effectively encodes…" | F-09, B-04 |
| Conclusions: "Furthermore, combining classical…" | E-01 |
| Conclusions: future work and limits of QML | prospect, no claim |

## Reading list for Phase 4

[9], [10], [11], [14], [15]
