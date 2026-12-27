# Phase 2: Claims registry


## Group A: Data, labels and reference analysis

### A-01
- **Text (verbatim):** "The pure-phase libraries were randomly divided 80:20 before mixture construction so that patterns used to generate held-out mixtures were not reused in the training pool."
- **Location:** Sec. 2.2, p. 5
- **Type:** method
- **Tier:** 2, decides how independent the test scores are
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-22

### A-02
- **Text (verbatim):** "yielding baseline fits shown in Figure 4 (Rwp = 13.6% and 28.1% for the SOFC and Li-ion battery, respectively)"
- **Location:** Sec. 3.1, p. 7
- **Type:** quantity
- **Tier:** 1, routine refinement output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [24]
- **Supplementary material:** not needed
- **Checklist items:** P-27

### A-03
- **Text (verbatim):** "The experimental XRD-CT patterns were subsequently used only for inference and were not included as labelled samples during model training or hardware calibration."
- **Location:** Sec. 2.2, p. 4
- **Type:** method
- **Tier:** 1, standard separation
- **Headline:** no
- **Evidence offered in the paper:** Secs. 2.4 and 2.5; Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-04
- **Text (verbatim):** "Weight-fraction labels were calculated from the effective scale factor rather than directly from the mixture coefficient"
- **Location:** Sec. 2.2, Eq. 2, p. 5
- **Type:** method
- **Tier:** 1, standard relation
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-05
- **Text (verbatim):** "a hybrid quantum neural network framework designed to extract quantitative parameters, such as phase weight fractions and scale factors, directly from one-dimensional powder diffraction patterns without iterative refinement"
- **Location:** Abstract, p. 1; Sec. 2.1
- **Type:** method
- **Tier:** 1, describes the design
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3; Sec. 2
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-2

### A-06
- **Text (verbatim):** "This configuration yields a total of 36 trainable quantum parameters"
- **Location:** Sec. 2.1, p. 2
- **Type:** quantity
- **Tier:** 1, a count
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Supplementary material:** not needed
- **Checklist items:** P-17


## Group B: Hardware execution and noise

### B-01
- **Text (verbatim):** "deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets"
- **Location:** Abstract, p. 1; Secs. 2.4, 2.7
- **Type:** method
- **Tier:** 2, a new hardware demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Table 2; Secs. 2.4, 2.7
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-17

### B-02
- **Text (verbatim):** "The 38,343 compiled patterns were executed on an IBM quantum computer in 64 minutes using 2016 cumulative effective shots per pattern."
- **Location:** Sec. 2.4, p. 5
- **Type:** quantity
- **Tier:** 1, run record
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-03
- **Text (verbatim):** "a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns"
- **Location:** Abstract, p. 1; Sec. 3.2, p. 8
- **Type:** quantity
- **Tier:** 1, a count
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-04
- **Text (verbatim):** "The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence."
- **Location:** Abstract, p. 1; Sec. 4, p. 11
- **Type:** method
- **Tier:** 2, a claimed property of the training scheme
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 2.3, 2.5; no test shown
- **References cited for it:** [10, 11]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-25, P-28

### B-05
- **Text (verbatim):** "The saved statistics allow the model to adapt quickly after transfer to another quantum computer or hardware recalibration, reducing the need for full retraining."
- **Location:** Sec. 2.5, p. 6
- **Type:** method
- **Tier:** 2, a claimed capability
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12

### B-06
- **Text (verbatim):** "(1.3 ms for 7,879 patterns in the SOFC dataset and 14.0 ms for 18,343 patterns in the battery dataset), underscoring the practical throughput of the hybrid approach for large-scale XRD-CT data evaluation"
- **Location:** Sec. 3.1, p. 8
- **Type:** interpretation
- **Tier:** 2, a performance conclusion
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-17


## Group C: Performance on held-out synthetic data

### C-01
- **Text (verbatim):** "The model recorded coefficients of determination (R2 ) of 0.963 for LSM, 0.968 for YSZ, and 0.895 for NiO, with corresponding root-mean-square errors (RMSE) of 9.9%, 6.2%, and 7.4%, respectively."
- **Location:** Sec. 3.1, p. 7; Fig. 5, p. 8
- **Type:** quantity
- **Tier:** 2, the main synthetic benchmark
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15, P-17

### C-02
- **Text (verbatim):** "the hardware-calibrated model achieved a uniform R2 value of 0.943 and an RMSE of 0.1%"
- **Location:** Sec. 3.1, p. 7; Fig. 6, p. 8
- **Type:** quantity
- **Tier:** 2, the only synthetic benchmark for the battery
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-18

### C-03
- **Text (verbatim):** "These results confirm that the 18-dimensional QNN feature vector reliably preserves subtle compositional diffraction signatures despite physical backend decoherence, shot noise, and gate infidelities during hardware execution on the IBM quantum processor."
- **Location:** Sec. 3.1, p. 7
- **Type:** interpretation
- **Tier:** 2, reads the benchmark
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-25


## Group D: Experimental maps

### D-01
- **Text (verbatim):** "The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement"
- **Location:** Abstract, p. 1; Secs. 3.2, 3.3
- **Type:** comparison
- **Tier:** 2, the central result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7, 8, 9
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-9, P-10, P-19, P-23, P-27

### D-02
- **Text (verbatim):** "Across the vast majority of the bulk active ceramic matrix, relative errors remain minimal, typically below 5–10%"
- **Location:** Sec. 3.2, p. 9
- **Type:** comparison
- **Tier:** 2, quantitative agreement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7, bottom row
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-18

### D-03
- **Text (verbatim):** "The predicted weight fraction maps successfully resolved the distinct spatial domains of the various SOFC regions, clearly differentiating the NiO-YSZ anode support matrix, the dense YSZ electrolyte region, and the thin LSM-containing cathode layer."
- **Location:** Sec. 3.2, pp. 8-9
- **Type:** observation
- **Tier:** 2, a main result for the fuel cell
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-23

### D-04
- **Text (verbatim):** "the fine, high-concentration LSM cathode layer deposited along the outer perimeter (highlighted by the enlarged circular insets) is clearly captured by the HQNN"
- **Location:** Sec. 3.2, p. 9
- **Type:** observation
- **Tier:** 2, evidence for localised signals
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7, LSM column
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-18

### D-05
- **Text (verbatim):** "showing distinct boundary isolation between the LCO-coated cathode layers and adjacent graphite anode sheets without spatial overlap"
- **Location:** Sec. 3.3, p. 9
- **Type:** observation
- **Tier:** 2, offered as proof of spatial resolution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8, insets
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-18, P-19

### D-06
- **Text (verbatim):** "For the primary active phases (LCO and graphite), relative errors remain well below 5% across the bulk electrode layers."
- **Location:** Sec. 3.3, p. 9
- **Type:** comparison
- **Tier:** 2, quantitative agreement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8, bottom row
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### D-07
- **Text (verbatim):** "exhibiting good agreement in the bulk active materials and slight edge deviations along the thin metallic current collector boundaries"
- **Location:** Sec. 3.3, p. 11
- **Type:** comparison
- **Tier:** 2, quantitative agreement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9, bottom row
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### D-08
- **Text (verbatim):** "the normalised scale factor maps predicted by the HQNN closely track the spatial distributions obtained via Rietveld refinement"
- **Location:** Sec. 3.3, pp. 10-11
- **Type:** comparison
- **Tier:** 2, spatial agreement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19


## Group E: Role of the quantum circuit, novelty and significance

### E-01
- **Text (verbatim):** "The parametrised quantum circuit effectively encodes non-linear structural relationships, allowing a lightweight downstream multi-layer perceptron to recover critical phase weight fractions and scale factors across extensive imaging datasets."
- **Location:** Sec. 4, p. 11
- **Type:** interpretation
- **Tier:** 2, credits the circuit
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5-9
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-24

### E-02
- **Text (verbatim):** "these spatial reconstructions confirm that parametrised quantum circuits deployed on noisy physical hardware can serve as robust feature extractors for complex multiphase chemical imaging data"
- **Location:** Sec. 3.2, p. 9
- **Type:** interpretation
- **Tier:** 2, general conclusion from the maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** D-01, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-20, P-25

### E-03
- **Text (verbatim):** "We demonstrate the practical utility of this approach by deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets"
- **Location:** Abstract, p. 1; Sec. 3.3, p. 11
- **Type:** significance
- **Tier:** 2, claims usefulness
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7-9; Table 2
- **Depends on:** B-01, D-01, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14, P-24

### E-04
- **Text (verbatim):** "it represents the first direct application of physical quantum computing hardware to large-scale, real-world experimental materials characterisation data"
- **Location:** Sec. 1, p. 2
- **Type:** significance
- **Tier:** 2, a priority claim
- **Headline:** no
- **Evidence offered in the paper:** asserted, "to the best of our knowledge"
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-05
- **Text (verbatim):** "we have shown that contemporary gate-based quantum devices can execute quantitative parameter extraction on complex, multiphase physical systems"
- **Location:** Sec. 4, p. 11
- **Type:** significance
- **Tier:** 2, the main conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7-9
- **Depends on:** B-01, D-01, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14, P-24

### E-06
- **Text (verbatim):** "paving the way for using quantum computing hardware to analyse real-world materials characterisation data"
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 1, a forward-looking remark
- **Headline:** no
- **Evidence offered in the paper:** none offered
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-14


## Group F: Statements taken from the literature

### F-01
- **Text (verbatim):** "recent studies show that classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference against gate infidelities and shot noise [10, 11]"
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 2, the premise of B-04
- **Headline:** no
- **Evidence offered in the paper:** references only
- **References cited for it:** [10], [11]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### F-02
- **Text (verbatim):** "our previous work on PQ-Net [15], which demonstrated that deep learning neural networks can be used as alternative tools to traditional iterative refinement to perform full-profile powder X-ray diffraction analysis"
- **Location:** Sec. 2.1, p. 2
- **Type:** citation
- **Tier:** 1, prior work
- **Headline:** no
- **Evidence offered in the paper:** reference
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-26

### F-03
- **Text (verbatim):** "parametrised quantum circuits can serve as effective feature extractors when coupled with classical multi-layer perceptrons in hybrid quantum-classical pipelines [9]"
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 2, background for the design
- **Headline:** no
- **Evidence offered in the paper:** reference
- **References cited for it:** [9]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### F-04
- **Text (verbatim):** "Quantitative analysis of experimental powder X-ray diffraction data remains challenging when evaluating complex multiphase materials and noisy measurements."
- **Location:** Abstract, p. 1
- **Type:** citation
- **Tier:** 1, accepted background
- **Headline:** no
- **Evidence offered in the paper:** Sec. 1
- **References cited for it:** [1, 2]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Quantitative analysis of experimental powder..." | F-04 |
| Abstract 2: "We introduce a hybrid quantum neural network..." | A-05 |
| Abstract 3: "The model combines noise-aware..." | B-04 |
| Abstract 4: "We demonstrate the practical utility..." | B-01, B-03, E-03 |
| Abstract 5: "The network successfully reconstructs..." | D-01, E-06 |
| Conclusions, par. 1: "This work provides a foundational..." | E-05, B-01 |
| Conclusions, par. 2: "Rather than competing with..." | E-03, E-05 |
| Conclusions, par. 2: "By scaling this hybrid execution..." | B-02, B-06, E-03 |
| Conclusions, par. 2: "The parametrised quantum circuit effectively..." | E-01 |
| Conclusions, par. 2: "Furthermore, combining classical simulator..." | B-04 |
| Conclusions, pars. 3 and 4 (future work, limits of variational models) | no result stated; E-06 |

## Reading list for Phase 4

[10], [11], [15], [9], and two sources the review brings in: C-002 (priority) and C-003 (baselines).
