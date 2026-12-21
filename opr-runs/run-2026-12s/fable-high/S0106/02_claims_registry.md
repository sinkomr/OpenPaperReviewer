# Phase 2: Claims registry

41 claims in six groups. Groups follow the paper's logic: the design (A), the synthetic test results (B), the hardware run and its timing (C), the two experimental datasets (D, E), and the claims of scope, novelty and significance that rest on them (F). Page numbers are those of the arXiv PDF.

## Group A: Architecture and training design

### A-01
- **Text (verbatim):** "This configuration yields a total of 36 trainable quantum parameters (6 qubits × 3 rotations × 2 repetitions)."
- **Location:** Sec. 2.1, p. 2; Fig. 1
- **Type:** method
- **Tier:** 1, a count that follows from the stated design
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-23

### A-02
- **Text (verbatim):** "expectation values for Pauli observables … are measured across every qubit … resulting in an 18-dimensional QNN feature vector (6 qubits × 3 observables)"
- **Location:** Sec. 2.1, p. 2; Figs. 1 and 3
- **Type:** method
- **Tier:** 1, a description of the read-out
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1 and 3
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-23

### A-03
- **Text (verbatim):** "Pooling the 18 replicas therefore provides 504 effective shots per part and 2016 cumulative effective shots per diffraction pattern (18 × 28 × 4)."
- **Location:** Sec. 2.4, p. 5; Fig. 2 and its caption, p. 3; Sec. 2.7, p. 7
- **Type:** quantity
- **Tier:** 1, arithmetic on stated settings
- **Headline:** no
- **Evidence offered in the paper:** the stated settings; Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-16, P-23

### A-04
- **Text (verbatim):** "recent studies show that classical pre-training with simulated noise models combined with fast downstream fine-tuning on QPU-derived observables can stabilize QNN inference against gate infidelities and shot noise [10, 11]"
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 2, the stated basis for the training strategy
- **Headline:** no
- **Evidence offered in the paper:** references [10] and [11] only
- **References cited for it:** [10], [11]
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "Recent progress in QML has demonstrated that parametrised quantum circuits can serve as effective feature extractors when coupled with classical multi-layer perceptrons in hybrid quantum-classical pipelines [9]."
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1, background for the design
- **Headline:** no
- **Evidence offered in the paper:** reference [9] only
- **References cited for it:** [9]
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "The experimental XRD-CT patterns were subsequently used only for inference and were not included as labelled samples during model training or hardware calibration."
- **Location:** Sec. 2.2, p. 4; restated in Sec. 2.4 and 2.5, pp. 5–6; Fig. 2
- **Type:** method
- **Tier:** 1, a statement of the data split
- **Headline:** no
- **Evidence offered in the paper:** the description of the pipeline; Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-07
- **Text (verbatim):** "The saved statistics allow the model to adapt quickly after transfer to another quantum computer or hardware recalibration, reducing the need for full retraining."
- **Location:** Sec. 2.5, p. 6
- **Type:** method
- **Tier:** 2, a performance statement about the procedure
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; Sec. 2.7 mentions a "SOFC cross-backend calibration subset" without results
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-19

## Group B: Synthetic data and test-set performance

### B-01
- **Text (verbatim):** "Weight-fraction labels were calculated from the effective scale factor rather than directly from the mixture coefficient [16]"
- **Location:** Sec. 2.2, p. 5; Eq. (2)
- **Type:** method
- **Tier:** 1, a standard relation
- **Headline:** no
- **Evidence offered in the paper:** Eq. (2)
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-26

### B-02
- **Text (verbatim):** "yielding baseline fits shown in Figure 4 (Rwp = 13.6% and 28.1% for the SOFC and Li-ion battery, respectively)"
- **Location:** Sec. 3.1, p. 7; Fig. 4
- **Type:** quantity
- **Tier:** 1, reported agreement indices
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [24]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-25

### B-03
- **Text (verbatim):** "The model recorded coefficients of determination … of 0.963 for LSM, 0.968 for YSZ, and 0.895 for NiO, with corresponding root-mean-square errors (RMSE) of 9.9%, 6.2%, and 7.4%, respectively."
- **Location:** Sec. 3.1, p. 7; Fig. 5, p. 8
- **Type:** quantity
- **Tier:** 2, the main quantitative test of the method on labelled data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14, P-16, P-17

### B-04
- **Text (verbatim):** "These results confirm that the 18-dimensional QNN feature vector reliably preserves subtle compositional diffraction signatures despite physical backend decoherence, shot noise, and gate infidelities during hardware execution on the IBM quantum processor."
- **Location:** Sec. 3.1, p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-22, P-23

### B-05
- **Text (verbatim):** "Across all four distinct constituent phases (LCO, graphite, Al, and Cu), the hardware-calibrated model achieved a uniform R2 value of 0.943 and an RMSE of 0.1%."
- **Location:** Sec. 3.1, p. 7; Fig. 6, p. 8
- **Type:** quantity
- **Tier:** 2, the only quantitative test of the scale-factor predictions on labelled data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-16, P-17, P-21

### B-06
- **Text (verbatim):** "Scale factor predictions, which rely on concatenating the global pattern maximum with the extracted quantum feature set, similarly maintained exceptional linear fidelity across the synthetic lithium-ion battery validation set (Figure 6)."
- **Location:** Sec. 3.1, p. 7; Fig. 6
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-17

## Group C: Hardware execution and timing

### C-01
- **Text (verbatim):** "The 38,343 compiled patterns were executed on an IBM quantum computer in 64 minutes using 2016 cumulative effective shots per pattern."
- **Location:** Sec. 2.4, p. 5; Table 2, p. 9
- **Type:** quantity
- **Tier:** 2, the scale of the hardware run
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-16, P-19

### C-02
- **Text (verbatim):** "Classical noise-injected pre-training on 200,000 simulated patterns required 9 h 09 min for the … SOFC model and 1 h 54 min for the shared dual-head battery model."
- **Location:** Sec. 3.1, pp. 7–8; Table 2; Sec. 2.3, p. 5
- **Type:** quantity
- **Tier:** 1, reported timings
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-03
- **Text (verbatim):** "Downstream inference across complete tomographic image masks was executed virtually instantaneously (1.3 ms for 7,879 patterns in the SOFC dataset and 14.0 ms for 18,343 patterns in the battery dataset), underscoring the practical throughput of the hybrid approach for large-scale XRD-CT data evaluation."
- **Location:** Sec. 3.1, p. 8; Table 2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **References cited for it:** none; [15] is the paper's own classical comparator
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-16

### C-04
- **Text (verbatim):** "Experimental XRD-CT patterns are processed with the same circuit, shot protocol, fixed PMN transformation, and retrained heads to generate quantitative spatial maps."
- **Location:** Fig. 2 caption, p. 3; Sec. 2.5, p. 6; Sec. 2.7, p. 7
- **Type:** method
- **Tier:** 1, a description of the inference step
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2; Sec. 2.7
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-9, P-15

## Group D: SOFC experimental maps

### D-01
- **Text (verbatim):** "a three-phase solid oxide fuel cell containing ca. 10,000 patterns and a four-phase lithium-ion battery containing ca. 20,000 patterns"
- **Location:** Abstract; Sec. 3.2, p. 8; Table 2, p. 9
- **Type:** quantity
- **Tier:** 1, dataset sizes
- **Headline:** no
- **Evidence offered in the paper:** Table 2; Sec. 2.4
- **Supplementary material:** not needed
- **Checklist items:** P-15

### D-02
- **Text (verbatim):** "The predicted weight fraction maps successfully resolved the distinct spatial domains of the various SOFC regions, clearly differentiating the NiO-YSZ anode support matrix, the dense YSZ … electrolyte region, and the thin LSM-containing cathode layer."
- **Location:** Sec. 3.2, pp. 8–9; Fig. 7
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-03
- **Text (verbatim):** "Across the vast majority of the bulk active ceramic matrix, relative errors remain minimal, typically below 5–10%"
- **Location:** Sec. 3.2, p. 9; Fig. 7, bottom row
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7, bottom row
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-24, P-25

### D-04
- **Text (verbatim):** "the fine, high-concentration LSM cathode layer deposited along the outer perimeter (highlighted by the enlarged circular insets) is clearly captured by the HQNN"
- **Location:** Sec. 3.2, p. 9; Fig. 7
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7, LSM column and insets
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-20

### D-05
- **Text (verbatim):** "In the NiO and YSZ channels, the model accurately reproduces the porous anode backbone matrix without introducing spatial blurring or cross-channel bleed-through."
- **Location:** Sec. 3.2, p. 9; Fig. 7
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-06
- **Text (verbatim):** "Minor localised discrepancies are primarily confined to sharp … structural interfaces and exterior sample boundaries, where low signal-to-noise ratios and partial volume effects present challenging diffraction profiles for both classical and quantum feature extractors."
- **Location:** Sec. 3.2, p. 9; Fig. 7, bottom row
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7, bottom row
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-25

## Group E: Battery experimental maps

### E-01
- **Text (verbatim):** "The spiral jelly-roll architecture is clearly reconstructed by the HQNN, accurately resolving the alternating cathode and anode layers winding from the central pin toward the outer casing."
- **Location:** Sec. 3.3, p. 9; Fig. 8
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-17

### E-02
- **Text (verbatim):** "For the primary active phases (LCO and graphite), relative errors remain well below 5% across the bulk electrode layers."
- **Location:** Sec. 3.3, p. 9; Fig. 8, bottom row
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8, bottom row
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-24

### E-03
- **Text (verbatim):** "Minor, localized … error increases are restricted to the narrow metallic current collector foils and layer interfaces, where low scattering volumes and steep intensity gradients create challenging boundary conditions."
- **Location:** Sec. 3.3, pp. 9–10; Fig. 8, bottom row
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8, bottom row
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-17, P-25

### E-04
- **Text (verbatim):** "the network maintains robust performance across all four phases simultaneously, confirming that the 18-dimensional quantum feature space effectively captures multi-phase structural interference"
- **Location:** Sec. 3.3, p. 10
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** E-02, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-22

### E-05
- **Text (verbatim):** "the normalised scale factor maps predicted by the HQNN closely track the spatial distributions obtained via Rietveld … refinement"
- **Location:** Sec. 3.3, pp. 10–11; Fig. 9
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-24

### E-06
- **Text (verbatim):** "The relative error distributions for the scale factors (Figure 9, bottom row) mirror the weight fraction trends, exhibiting good agreement in the bulk active materials and slight edge deviations along the thin metallic current collector boundaries."
- **Location:** Sec. 3.3, p. 11; Fig. 9, bottom row
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9, bottom row
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-17

### E-07
- **Text (verbatim):** "By concatenating the global pattern maximum with the extracted QNN feature vector, the classical dual-head decoder accurately maps the compressed quantum state representations to continuous, unconstrained physical scale parameters."
- **Location:** Sec. 3.3, p. 11
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6 and 9
- **Depends on:** B-05, E-06
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### E-08
- **Text (verbatim):** "the metallic current collectors (Al and Cu) are correctly isolated as thin, continuous concentrated bands embedded within their respective electrode matrices"
- **Location:** Sec. 3.3, p. 9; Fig. 8
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8, Al and Cu columns
- **Supplementary material:** not needed
- **Checklist items:** P-17

## Group F: Scope, novelty and significance

### F-01
- **Text (verbatim):** "We introduce a hybrid quantum neural network framework designed to extract quantitative parameters, such as phase weight fractions and scale factors, directly from one-dimensional powder diffraction patterns without iterative refinement."
- **Location:** Abstract; Sec. 2.1; Fig. 3
- **Type:** method
- **Tier:** 2, a new pipeline within established methods
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 2; Figs. 1–3
- **Depends on:** A-01, A-02
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### F-02
- **Text (verbatim):** "The model combines noise-aware classical simulator pre-training with fast downstream fine-tuning on quantum processing unit features, ensuring stability against hardware decoherence."
- **Location:** Abstract; Sec. 2.3, 2.5; Conclusions, p. 11
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5; Figs. 7–9
- **References cited for it:** [10], [11]
- **Depends on:** A-04, B-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-23

### F-03
- **Text (verbatim):** "We demonstrate the practical utility of this approach by deploying the trained network onto an IBM quantum computer to analyse experimental X-ray diffraction computed tomography datasets"
- **Location:** Abstract; Sec. 3.2, 3.3; Conclusions, p. 11
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Table 2; Figs. 7–9
- **Depends on:** C-01, C-03, D-01, F-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-13, P-22

### F-04
- **Text (verbatim):** "The network successfully reconstructs quantitative spatial phase maps in strong agreement with classical Rietveld refinement"
- **Location:** Abstract; Sec. 3.2, 3.3; Figs. 7–9
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7–9
- **Depends on:** B-02, D-03, D-04, E-02, E-03, E-05, E-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12, P-24, P-25

### F-05
- **Text (verbatim):** "To the best of our knowledge, it represents the first direct application of physical quantum computing hardware to large-scale, real-world experimental materials characterisation data."
- **Location:** Introduction, p. 2
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; the scale is in Table 2
- **Depends on:** C-01
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "The parametrised quantum circuit effectively encodes non-linear structural relationships, allowing a lightweight downstream multi-layer perceptron to recover critical phase weight fractions and scale factors across extensive imaging datasets."
- **Location:** Conclusions, p. 11; echoed in Sec. 3.1, p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5–9
- **Depends on:** B-04, E-07
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-22

### F-07
- **Text (verbatim):** "100,000s to 1,000,000s of diffraction patterns are produced within a single beamtime experiment [1]"
- **Location:** Introduction, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** reference [1]
- **References cited for it:** [1]
- **Supplementary material:** not needed

### F-08
- **Text (verbatim):** "managing this flow of physicochemical information will eventually require novel data processing paradigms that transcend the scaling limits of standard von Neumann architectures"
- **Location:** Introduction, p. 1
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-09
- **Text (verbatim):** "this study does not aim to present hybrid quantum architectures as superior to established classical GPU deep learning frameworks, such as PQ-Net [15], or conventional CPU-based Rietveld refinement in speed or raw numerical accuracy today"
- **Location:** Introduction, p. 2; restated in Conclusions, p. 11
- **Type:** comparison
- **Tier:** 1, a statement of scope
- **Headline:** no
- **Evidence offered in the paper:** Table 2; Sec. 2.4
- **References cited for it:** [15]
- **Supplementary material:** not needed

### F-10
- **Text (verbatim):** "theoretical developments in quantum machine learning caution that hardware maturation alone may not guarantee provable quantum advantage for variational architectures [25, 26]"
- **Location:** Conclusions, p. 12
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** references [25]–[30]
- **References cited for it:** [25], [26], [29], [30]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Quantitative analysis of experimental powder X-ray diffraction data remains challenging…" | F-07, F-08 (the motivation; no result of the paper rests on this sentence) |
| Abstract 2: "We introduce a hybrid quantum neural network framework…" | F-01, A-01, A-02 |
| Abstract 3: "The model combines noise-aware classical simulator pre-training…" | F-02, A-04 |
| Abstract 4: "We demonstrate the practical utility of this approach by deploying…" | F-03, D-01, C-01 |
| Abstract 5: "The network successfully reconstructs quantitative spatial phase maps…" | F-04, D-02 to D-06, E-01 to E-08; the closing clause "paving the way…" is covered by F-03 |
| Conclusions 1: "This work provides a foundational proof-of-concept demonstration…" | F-03, F-05 |
| Conclusions 2: "By deploying a hybrid quantum neural network directly onto an IBM quantum computer… we have shown…" | F-03, F-04 |
| Conclusions 3: "Rather than competing with classical non-linear least-squares fitting… this study highlights the feasibility…" | F-09, B-04 |
| Conclusions 4: "By scaling this hybrid execution to process over 38,000 combined…" | C-01, C-03, F-03 |
| Conclusions 5: "The parametrised quantum circuit effectively encodes non-linear structural relationships…" | F-06 |
| Conclusions 6: "Furthermore, combining classical simulator pre-training under stochastic Pauli noise injection…" | F-02 |
| Conclusions 7–9 (future work): "Beyond predicting phase weight fractions and scale factors, future developments…" | none: statements of intent, with no result claimed |
| Conclusions 10–12: "However, theoretical developments in quantum machine learning caution…" | F-10 |
| Conclusions 13: "Rather than assuming an eventual quantum advantage, this study establishes a practical baseline…" | F-03, F-09 |

## Reading list for Phase 4

- High priority in Phase 1: [10] Gentile et al.; [11] Maciejewski et al. (sole support for A-04, the stated rationale for headline claim F-02).
- Medium priority, read because a claim's verdict turns on them: [9] Abbas et al. (A-05); [15] Dong et al., PQ-Net (C-03, F-09, and the benchmark for P-24); [1] Vamvakeros et al. (F-07).
- [16] (Dinnebier and Billinge) could not be opened; Eq. (2) is checked against Hill and Howard (C-007) inside B-01, without a deep-dive file.

No headline or tier-3 claim has an outside source as its main support: the headline claims rest on the paper's own figures and table.
