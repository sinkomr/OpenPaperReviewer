# Phase 2: Claims registry

53 claims in six groups. Headline claims: C-01, F-01, F-02, F-03, F-06 (the title, the abstract's method, stability, deployment and agreement sentences, and the closing capability statement of the introduction and conclusions). The Phase 0 list H1–H9 was narrowed here: the test-set metrics (H6, H7) are supporting results that the abstract does not quote, so B-01 and B-02 are not headline; "first direct application" (H5, F-05) and "paving the way" (H9, F-04) are not what the title or abstract's results depend on, so they are not headline either.

## Group A: Model, synthetic data and training protocol

### A-01
- **Text (verbatim):** "This configuration yields a total of 36 trainable quantum parameters (6 qubits × 3 rotations × 2 repetitions)."
- **Location:** Sec. 2.1, p. 2
- **Type:** method
- **Tier:** 1, arithmetic on a stated architecture
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1, Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-02
- **Text (verbatim):** "resulting in an 18-dimensional QNN feature vector (6 qubits × 3 observables)"
- **Location:** Sec. 2.1, p. 2
- **Type:** method
- **Tier:** 1, arithmetic on a stated architecture
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1, Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-03
- **Text (verbatim):** "Pooling the 18 replicas therefore provides 504 effective shots per part and 2016 cumulative effective shots per diffraction pattern (18 × 28 × 4)."
- **Location:** Sec. 2.4, p. 5
- **Type:** method
- **Tier:** 1, arithmetic on a stated protocol
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2.4; Fig. 2 caption
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### A-04
- **Text (verbatim):** "Same IBM QPU circuit 2,048 effective shots"
- **Location:** Fig. 2, Stage 4 box, p. 3 (Stage 2 box: "Frozen trained circuit 2,048 effective shots"; Stage 1 box: "2,048 effective shots per circuit evaluation")
- **Type:** method
- **Tier:** 1, a stated protocol value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-05
- **Text (verbatim):** "Executing 10 training epochs using this simulated noise environment requires approximately 2 hours on classical simulation hardware."
- **Location:** Sec. 2.3, p. 5
- **Type:** quantity
- **Tier:** 1, a measured run time
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-06
- **Text (verbatim):** "Following each single-qubit gate, an X, Y, or Z error operator is applied with probability p1q = 5 × 10−4 . For two-qubit CX operations, depolarising Pauli errors are injected with probability p2q = 5 × 10−3 ."
- **Location:** Sec. 2.3, p. 5
- **Type:** method
- **Tier:** 1, a description of what was done
- **Headline:** no
- **Evidence offered in the paper:** asserted (method description)
- **Supplementary material:** not needed
- **Checklist items:** P-25, P-26

### A-07
- **Text (verbatim):** "Weight-fraction labels were calculated from the effective scale factor rather than directly from the mixture coefficient [16]"
- **Location:** Sec. 2.2, p. 5, Eq. 2
- **Type:** method
- **Tier:** 1, the standard quantitative-phase-analysis relation
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-27

### A-08
- **Text (verbatim):** "The pure-phase libraries were randomly divided 80:20 before mixture construction so that patterns used to generate held-out mixtures were not reused in the training pool."
- **Location:** Sec. 2.2, p. 5
- **Type:** method
- **Tier:** 1, a description of the data split
- **Headline:** no
- **Evidence offered in the paper:** asserted (method description)
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-09
- **Text (verbatim):** "The experimental XRD-CT patterns were subsequently used only for inference and were not included as labelled samples during model training or hardware calibration."
- **Location:** Sec. 2.2, p. 4; repeated Secs 2.4, 2.5
- **Type:** method
- **Tier:** 1, a description of the data split
- **Headline:** no
- **Evidence offered in the paper:** asserted; Eq. 3 statistics from the training subset only
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-10
- **Text (verbatim):** "The intensity maximum is therefore used only by the scale-factor tower and is never amplitude-encoded into the quantum circuit."
- **Location:** Sec. 2.1, p. 3
- **Type:** method
- **Tier:** 1, a description of the architecture
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3; Sec. 2.7
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-11
- **Text (verbatim):** "Parametrised quantum circuits serve as compact, non-linear feature extractors, mapping normalised spectral vectors into a compressed quantum state space [5]."
- **Location:** Sec. 2.1, p. 2
- **Type:** model
- **Tier:** 2, a characterisation of what the circuit computes
- **Headline:** no
- **Evidence offered in the paper:** asserted; [5]
- **References cited for it:** [5]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-24

### A-12
- **Text (verbatim):** "recent studies show that classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference against gate infidelities and shot noise [10, 11]."
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 2, the premise of the training scheme
- **Headline:** no
- **Evidence offered in the paper:** references only
- **References cited for it:** [10], [11]
- **Supplementary material:** not needed
- **Checklist items:** P-26

### A-13
- **Text (verbatim):** "Recent progress in QML has demonstrated that parametrised quantum circuits can serve as effective feature extractors when coupled with classical multi-layer perceptrons in hybrid quantum-classical pipelines [9]."
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 2, imported support for the architecture
- **Headline:** no
- **Evidence offered in the paper:** reference only
- **References cited for it:** [9]
- **Supplementary material:** not needed
- **Checklist items:** P-24

### A-14
- **Text (verbatim):** "yielding baseline fits shown in Figure 4 (Rwp = 13.6% and 28.1% for the SOFC and Li-ion battery, respectively)"
- **Location:** Sec. 3.1, p. 7, Fig. 4
- **Type:** quantity
- **Tier:** 1, reported fit statistics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [24]
- **Supplementary material:** not needed
- **Checklist items:** P-28

## Group B: Simulated test performance

### B-01
- **Text (verbatim):** "The model recorded coefficients of determination (R2 ) of 0.963 for LSM, 0.968 for YSZ, and 0.895 for NiO, with corresponding root-mean-square errors (RMSE) of 9.9%, 6.2%, and 7.4%, respectively."
- **Location:** Sec. 3.1, p. 7; Fig. 5
- **Type:** quantity
- **Tier:** 2, a new performance result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** A-07, A-08
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15, P-17, P-18, P-23

### B-02
- **Text (verbatim):** "Across all four distinct constituent phases (LCO, graphite, Al, and Cu), the hardware-calibrated model achieved a uniform R2 value of 0.943 and an RMSE of 0.1%."
- **Location:** Sec. 3.1, p. 7; Fig. 6
- **Type:** quantity
- **Tier:** 2, a new performance result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-17, P-18, P-19, P-23

### B-03
- **Text (verbatim):** "These results confirm that the 18-dimensional QNN feature vector reliably preserves subtle compositional diffraction signatures despite physical backend decoherence, shot noise, and gate infidelities during hardware execution on the IBM quantum processor."
- **Location:** Sec. 3.1, p. 7
- **Type:** interpretation
- **Tier:** 2, an interpretation of the test result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-26

### B-04
- **Text (verbatim):** "Scale factor predictions, which rely on concatenating the global pattern maximum with the extracted quantum feature set, similarly maintained exceptional linear fidelity across the synthetic lithium-ion battery validation set (Figure 6)."
- **Location:** Sec. 3.1, p. 7
- **Type:** observation
- **Tier:** 2, a new performance result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-23

### B-05
- **Text (verbatim):** "This confirms that the parameterised quantum circuit successfully encodes essential structural spectral features into low-dimensional observable space"
- **Location:** Sec. 3.1, p. 7
- **Type:** interpretation
- **Tier:** 2, an interpretation of the test result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** B-02, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-24

## Group C: Hardware execution and throughput

### C-01
- **Text (verbatim):** "We demonstrate the practical utility of this approach by deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets from a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns)."
- **Location:** Abstract, sentence 4; Secs 2.4, 2.7
- **Type:** method
- **Tier:** 2, a hardware demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Secs 2.4, 2.7; Table 2; Figs 7–9
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-16, P-20

### C-02
- **Text (verbatim):** "The 38,343 compiled patterns were executed on an IBM quantum computer in 64 minutes using 2016 cumulative effective shots per pattern."
- **Location:** Sec. 2.4, p. 5; Table 2
- **Type:** quantity
- **Tier:** 1, a measured run time
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### C-03
- **Text (verbatim):** "Crucially, feature acquisition on physical IBM quantum hardware required only 47 minutes for the SOFC dataset and 64 minutes for the battery dataset"
- **Location:** Sec. 3.1, p. 8; Table 2
- **Type:** quantity
- **Tier:** 1, a measured run time
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Supplementary material:** not needed
- **Checklist items:** P-16

### C-04
- **Text (verbatim):** "Downstream inference across complete tomographic image masks was executed virtually instantaneously (1.3 ms for 7,879 patterns in the SOFC dataset and 14.0 ms for 18,343 patterns in the battery dataset), underscoring the practical throughput of the hybrid approach for large-scale XRD-CT data evaluation."
- **Location:** Sec. 3.1, p. 8; Table 2
- **Type:** interpretation
- **Tier:** 1, run times and what they show
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Depends on:** C-02, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-05
- **Text (verbatim):** "Processing the ca. 10,000 experimental powder diffraction patterns through the IBM quantum processor yielded spatial reconstructions of phase distributions across the monolithic device cross-section."
- **Location:** Sec. 3.2, p. 8
- **Type:** quantity
- **Tier:** 1, a pattern count
- **Headline:** no
- **Evidence offered in the paper:** Table 2 (7,879 patterns); Sec. 2.6.1 (147 × 147 pixels)
- **Supplementary material:** not needed
- **Checklist items:** P-16

### C-06
- **Text (verbatim):** "The saved statistics allow the model to adapt quickly after transfer to another quantum computer or hardware recalibration, reducing the need for full retraining."
- **Location:** Sec. 2.5, p. 6
- **Type:** method
- **Tier:** 2, a performance property of the procedure
- **Headline:** no
- **Evidence offered in the paper:** asserted; Sec. 2.7 mentions an SOFC "cross-backend calibration subset" without results
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-26

## Group D: SOFC experimental maps

### D-01
- **Text (verbatim):** "The predicted weight fraction maps successfully resolved the distinct spatial domains of the various SOFC regions, clearly differentiating the NiO-YSZ anode support matrix, the dense YSZ electrolyte region, and the thin LSM-containing cathode layer."
- **Location:** Sec. 3.2, pp. 8–9; Fig. 7
- **Type:** observation
- **Tier:** 1, visible in the maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-02
- **Text (verbatim):** "Comparison between the quantum network outputs and conventional Rietveld refinement spatial maps demonstrates strong structural alignment across the entire imaging slice."
- **Location:** Sec. 3.2, p. 9; Fig. 7
- **Type:** comparison
- **Tier:** 2, agreement with a reference analysis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-21, P-28

### D-03
- **Text (verbatim):** "In the NiO and YSZ channels, the model accurately reproduces the porous anode backbone matrix without introducing spatial blurring or cross-channel bleed-through."
- **Location:** Sec. 3.2, p. 9; Fig. 7
- **Type:** observation
- **Tier:** 1, visible in the maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-04
- **Text (verbatim):** "the fine, high-concentration LSM cathode layer deposited along the outer perimeter (highlighted by the enlarged circular insets) is clearly captured by the HQNN"
- **Location:** Sec. 3.2, p. 9; Fig. 7
- **Type:** observation
- **Tier:** 1, visible in the maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-22

### D-05
- **Text (verbatim):** "demonstrating that subtle, localised diffraction signals are successfully preserved within the compressed 18-dimensional quantum feature space"
- **Location:** Sec. 3.2, p. 9
- **Type:** interpretation
- **Tier:** 2, an interpretation of D-04
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7 insets
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-06
- **Text (verbatim):** "Across the vast majority of the bulk active ceramic matrix, relative errors remain minimal, typically below 5–10%"
- **Location:** Sec. 3.2, p. 9; Fig. 7 bottom row
- **Type:** comparison
- **Tier:** 2, a quantitative agreement statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7 relative-error maps
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21, P-23

### D-07
- **Text (verbatim):** "confirming that the hybrid QNN reliably outputs compositionally sound weight fractions"
- **Location:** Sec. 3.2, p. 9
- **Type:** interpretation
- **Tier:** 1, an inference from D-06
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-14

### D-08
- **Text (verbatim):** "Minor localised discrepancies are primarily confined to sharp structural interfaces and exterior sample boundaries, where low signal-to-noise ratios and partial volume effects present challenging diffraction profiles for both classical and quantum feature extractors."
- **Location:** Sec. 3.2, p. 9
- **Type:** interpretation
- **Tier:** 2, a location and its cause
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7 bottom row
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-28

### D-09
- **Text (verbatim):** "Overall, these spatial reconstructions confirm that parametrised quantum circuits deployed on noisy physical hardware can serve as robust feature extractors for complex multiphase chemical imaging data."
- **Location:** Sec. 3.2, p. 9
- **Type:** interpretation
- **Tier:** 2, a general conclusion from one dataset
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** D-02, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-20

## Group E: Battery experimental maps

### E-01
- **Text (verbatim):** "The spiral jelly-roll architecture is clearly reconstructed by the HQNN, accurately resolving the alternating cathode and anode layers winding from the central pin toward the outer casing."
- **Location:** Sec. 3.3, p. 9; Fig. 8
- **Type:** observation
- **Tier:** 1, visible in the maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-18

### E-02
- **Text (verbatim):** "showing distinct boundary isolation between the LCO-coated cathode layers and adjacent graphite anode sheets without spatial overlap"
- **Location:** Sec. 3.3, p. 9; Fig. 8 insets
- **Type:** observation
- **Tier:** 1, visible in the maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-22

### E-03
- **Text (verbatim):** "the metallic current collectors (Al and Cu) are correctly isolated as thin, continuous concentrated bands embedded within their respective electrode matrices"
- **Location:** Sec. 3.3, p. 9; Fig. 8
- **Type:** observation
- **Tier:** 1, visible in the maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-18

### E-04
- **Text (verbatim):** "For the primary active phases (LCO and graphite), relative errors remain well below 5% across the bulk electrode layers."
- **Location:** Sec. 3.3, p. 9; Fig. 8 bottom row
- **Type:** comparison
- **Tier:** 2, a quantitative agreement statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8 relative-error maps
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21, P-23

### E-05
- **Text (verbatim):** "Minor, localized error increases are restricted to the narrow metallic current collector foils and layer interfaces, where low scattering volumes and steep intensity gradients create challenging boundary conditions."
- **Location:** Sec. 3.3, pp. 9–10; Fig. 8 bottom row
- **Type:** comparison
- **Tier:** 2, a quantitative agreement statement and its cause
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8 relative-error maps
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-21

### E-06
- **Text (verbatim):** "Nevertheless, the network maintains robust performance across all four phases simultaneously, confirming that the 18-dimensional quantum feature space effectively captures multi-phase structural interference."
- **Location:** Sec. 3.3, p. 10
- **Type:** interpretation
- **Tier:** 2, a general performance statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** E-04, E-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-21

### E-07
- **Text (verbatim):** "As shown in Figure 9, the normalised scale factor maps predicted by the HQNN closely track the spatial distributions obtained via Rietveld refinement."
- **Location:** Sec. 3.3, pp. 10–11; Fig. 9
- **Type:** comparison
- **Tier:** 2, agreement with a reference analysis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-18, P-21

### E-08
- **Text (verbatim):** "The model successfully accounts for the vast differences in scattering power between the strongly scattering crystalline LCO and metallic Cu components versus the weakly scattering carbonaceous graphite matrix."
- **Location:** Sec. 3.3, p. 11
- **Type:** interpretation
- **Tier:** 2, an interpretation of Fig. 9
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **Depends on:** E-07
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-09
- **Text (verbatim):** "The relative error distributions for the scale factors (Figure 9, bottom row) mirror the weight fraction trends, exhibiting good agreement in the bulk active materials and slight edge deviations along the thin metallic current collector boundaries."
- **Location:** Sec. 3.3, p. 11; Fig. 9 bottom row
- **Type:** comparison
- **Tier:** 2, a quantitative agreement statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9 relative-error maps
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-21

### E-10
- **Text (verbatim):** "Successfully extracting both compositionally constrained weight fractions and unconstrained scale factors across a complex, real-world four-phase battery system demonstrates the practical utility of parametrised quantum circuits for processing noisy chemical imaging data."
- **Location:** Sec. 3.3, p. 11
- **Type:** significance
- **Tier:** 2, a significance statement
- **Headline:** no
- **Evidence offered in the paper:** Figs 8, 9
- **Depends on:** E-06, E-07
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-14, P-24

## Group F: Headline method, agreement and significance

### F-01
- **Text (verbatim):** "We introduce a hybrid quantum neural network framework designed to extract quantitative parameters, such as phase weight fractions and scale factors, directly from one-dimensional powder diffraction patterns without iterative refinement."
- **Location:** Abstract, sentence 2; Secs 2.1, 2.5
- **Type:** method
- **Tier:** 2, a new method
- **Headline:** yes
- **Evidence offered in the paper:** Figs 3, 5–9
- **Depends on:** A-01, A-02, A-10
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### F-02
- **Text (verbatim):** "The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence."
- **Location:** Abstract, sentence 3; Secs 2.3, 2.5
- **Type:** method
- **Tier:** 2, a performance property of the training scheme
- **Headline:** yes
- **Evidence offered in the paper:** Secs 2.3, 2.5; Figs 5, 6
- **References cited for it:** [10], [11]
- **Depends on:** A-06, A-12
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-25, P-26

### F-03
- **Text (verbatim):** "The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement"
- **Location:** Abstract, sentence 5; Secs 3.2, 3.3
- **Type:** comparison
- **Tier:** 2, agreement with a reference analysis
- **Headline:** yes
- **Evidence offered in the paper:** Figs 7–9
- **Depends on:** D-02, D-06, E-04, E-07
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-21, P-28, P-29

### F-04
- **Text (verbatim):** "paving the way for using quantum computing hardware to analyse real-world materials characterisation data"
- **Location:** Abstract, sentence 5
- **Type:** significance
- **Tier:** 2, a forward-looking significance statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** F-03
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-05
- **Text (verbatim):** "To the best of our knowledge, it represents the first direct application of physical quantum computing hardware to large-scale, real-world experimental materials characterisation data."
- **Location:** Sec. 1, p. 2
- **Type:** significance
- **Tier:** 2, a novelty claim
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-06
- **Text (verbatim):** "this study provides an essential baseline demonstrating that contemporary quantum hardware is already capable of executing quantitative parameter extraction on real experimental imaging streams."
- **Location:** Sec. 1, p. 2; echoed Sec. 4, p. 11 ("we have shown that contemporary gate-based quantum devices can execute quantitative parameter extraction on complex, multiphase physical systems")
- **Type:** significance
- **Tier:** 2, a capability statement
- **Headline:** yes
- **Evidence offered in the paper:** Figs 5–9; Table 2
- **Depends on:** C-01, F-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-14, P-24

### F-07
- **Text (verbatim):** "By scaling this hybrid execution to process over 38,000 combined simulated calibration and experimental patterns within practical timeframes, this study provides evidence towards the utility of physical quantum processors for processing large chemical imaging datasets."
- **Location:** Sec. 4, p. 11
- **Type:** significance
- **Tier:** 2, a significance statement
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-24

### F-08
- **Text (verbatim):** "The parametrised quantum circuit effectively encodes non-linear structural relationships, allowing a lightweight downstream multi-layer perceptron to recover critical phase weight fractions and scale factors across extensive imaging datasets."
- **Location:** Sec. 4, p. 11
- **Type:** interpretation
- **Tier:** 2, the paper's account of what the circuit contributes
- **Headline:** no
- **Evidence offered in the paper:** Figs 5–9
- **Depends on:** B-03, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-24

### F-09
- **Text (verbatim):** "combining classical simulator pre-training under stochastic Pauli noise injection with fast classical fine-tuning on QPU-derived features avoids the computational burden of real-time backend error mapping while maintaining stability against experimental noise."
- **Location:** Sec. 4, p. 11
- **Type:** method
- **Tier:** 2, a performance property of the training scheme
- **Headline:** no
- **Evidence offered in the paper:** asserted; Figs 5–9
- **Depends on:** F-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-26

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Quantitative analysis of experimental powder X-ray diffraction data remains challenging…" | motivation about the field, not a result of this work; no claim registered |
| Abstract 2: "We introduce a hybrid quantum neural network framework…" | F-01 |
| Abstract 3: "The model combines noise-aware classical simulator pre-training…" | F-02, A-06, A-12 |
| Abstract 4: "We demonstrate the practical utility of this approach by deploying…" | C-01, C-05 |
| Abstract 5: "The network successfully reconstructs quantitative spatial phase maps…" | F-03, F-04 |
| Conclusions 1: "This work provides a foundational proof-of-concept demonstration…" / "we have shown that contemporary gate-based quantum devices can execute quantitative parameter extraction…" | F-06 |
| Conclusions 2: "Rather than competing with classical non-linear least-squares fitting… this study highlights the feasibility of mapping complex, overlapping experimental diffraction signals into a low-dimensional quantum observable space" | F-01, B-05 |
| Conclusions 3: "By scaling this hybrid execution to process over 38,000…" | F-07, C-02 |
| Conclusions 4: "The parametrised quantum circuit effectively encodes non-linear structural relationships…" | F-08 |
| Conclusions 5: "Furthermore, combining classical simulator pre-training…" | F-09 |
| Conclusions 6: "Beyond predicting phase weight fractions and scale factors, future developments…" and "Scaling the quantum processor to larger qubit counts will also enable…" | future work, not a result; no claim registered |
| Conclusions 7: "However, theoretical developments in quantum machine learning caution…" and "Rather than assuming an eventual quantum advantage, this study establishes a practical baseline…" | F-06 (the baseline); the literature summary [25]–[31] is background |

## Reading list for Phase 4

- [10] Gentile et al. and [11] Maciejewski et al.: high priority, sole cited support for the training premise behind F-02 (A-12).
- [9] Abbas et al.: cited support for A-13 and the architecture.
- [14] Cross et al.: attached to the novelty sentence (F-05 context).
- [15] Dong et al. (PQ-Net): method basis; to be read if reachable.
- [16] via Hill and Howard [C-003]: label definition (A-07).
