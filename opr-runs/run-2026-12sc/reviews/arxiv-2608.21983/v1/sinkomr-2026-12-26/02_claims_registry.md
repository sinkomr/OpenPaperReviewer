# Phase 2: Claims registry

## Group A: Methods and model

### A-01
- **Text (verbatim):** "a deterministic, non-parametric computer-vision framework (2d-cv) that achieves two-dimensional spectral localization by exploiting the temporal persistence of coherent population suppression"
- **Location:** Abstract, p. 1; Sec. III B
- **Type:** method
- **Tier:** 1, standard image processing
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 8-14; Figs. 7, 8
- **References cited for it:** [18], [19]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### A-02
- **Text (verbatim):** "are mapped identically to zero, establishing scale invariance against device-level gain shifts and baseline contrast variations"
- **Location:** Sec. III B 2, p. 4
- **Type:** method
- **Tier:** 1, elementary property of the algorithm
- **Headline:** no
- **Evidence offered in the paper:** Eq. 9
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-03
- **Text (verbatim):** "a per-column threshold would force an identical fraction of active pixels across every frequency slice, artificially generating false-positive detections in flat, defect-free baseline regions"
- **Location:** Sec. III B 3, p. 4
- **Type:** method
- **Tier:** 1, follows from the definition of a percentile
- **Headline:** no
- **Evidence offered in the paper:** asserted, follows from Eq. 10
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "the fraction of the measurement timeline during which a given frequency channel exhibits statistically significant population suppression"
- **Location:** Sec. III B 3, p. 4 (rho(f), used with rho_th = 0.14 in Sec. III B 4)
- **Type:** method
- **Tier:** 2, the counts rest on it
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 10-12; Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-16, P-20

### A-05
- **Text (verbatim):** "A statistical significance boundary is defined as: Γbg 1 (fi ) = baselinei + 1.5 σi"
- **Location:** Sec. III A, p. 3, Eq. 6
- **Type:** method
- **Tier:** 2, the 1D counts and span loss rest on it
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 5-7; Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-16, P-20

### A-06
- **Text (verbatim):** "all algorithmic hyperparameters and detection thresholds were fixed prior to multi-qubit processing and held strictly constant across all 52 transmon devices"
- **Location:** Appendix D, p. 11
- **Type:** method
- **Tier:** 1, statement of procedure
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Supplementary material:** not needed
- **Checklist items:** P-19

### A-07
- **Text (verbatim):** "the weak-coupling limit of the open-system dynamics gives ITLS = π2 v⊥ 2 , proving that ITLS scales strictly with the square of the transverse coupling strength"
- **Location:** Sec. III D, p. 5; Eqs. A9-A15
- **Type:** model
- **Tier:** 1, textbook result
- **Headline:** no
- **Evidence offered in the paper:** Appendix A
- **References cited for it:** [14], [26]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-08
- **Text (verbatim):** "is fundamentally invariant to variations in intrinsic defect decoherence or dephasing linewidths"
- **Location:** Sec. III D, p. 5
- **Type:** model
- **Tier:** 2, used to argue that the change is in the coupling
- **Headline:** no
- **Evidence offered in the paper:** Appendix A
- **References cited for it:** [26]
- **Depends on:** A-07
- **Supplementary material:** not needed
- **Checklist items:** P-24

### A-09
- **Text (verbatim):** "eliminating the convergence failures and parameter biases inherent in uncoupled 1D single-exponential fitting"
- **Location:** Sec. VI, p. 8
- **Type:** comparison
- **Tier:** 2, methodological advance claimed in the conclusions
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-25

### A-10
- **Text (verbatim):** "The open-source implementation of both pipelines, matching algorithms, and synthetic map generators is available in Ref. [32]"
- **Location:** Sec. III C, p. 5
- **Type:** method
- **Tier:** 1, availability statement
- **Headline:** no
- **Evidence offered in the paper:** Ref. [32]
- **References cited for it:** [32]
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-2

### A-11
- **Text (verbatim):** "Existing characterization routines typically reduce these rich two-dimensional measurement maps into isolated one-dimensional decay-rate slices Γ1 (ωq ), discarding the spatial coherence and temporal persistence"
- **Location:** Sec. I, pp. 1-2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [11], [12], [14]
- **Supplementary material:** not needed

## Group B: Cross-method validation and sensitivity

### B-01
- **Text (verbatim):** "both pipelines converge on a consistent global characterization of the defect landscape"
- **Location:** Abstract, p. 1
- **Type:** comparison
- **Tier:** 2, cross-method agreement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2-4, 11
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-11

### B-02
- **Text (verbatim):** "For consensus defects (n = 597 matched pairs within δf = 25 MHz), both independent pipelines exhibit near-unity correlation (r = 0.88)"
- **Location:** Sec. V, p. 8; Fig. 2
- **Type:** quantity
- **Tier:** 2, the number quoted for agreement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-21

### B-03
- **Text (verbatim):** "cross-validating 2d-cv against standard 1d-drf establishes both rigorous quantitative consistency and physical complementarity across distinct loss regimes"
- **Location:** Sec. V, p. 8; also Sec. VI and Sec. I
- **Type:** interpretation
- **Tier:** 2, the paper's validation of its new method
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-9, P-11

### B-04
- **Text (verbatim):** "demonstrating the enhanced sensitivity of 2D computer vision to coherent, low-dissipation defect structures"
- **Location:** Sec. VI, p. 8; also Abstract, Sec. V, Appendix E
- **Type:** comparison
- **Tier:** 2, central advantage claimed for the new method
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 9
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9, P-25

### B-05
- **Text (verbatim):** "As a consequence, 2d-cv successfully captures weakly dissipative fluctuators and coherent avoided crossings whose lifetimes remain close to the background baseline (T1TLS /T1bg ≈ 0.85–0.95), yielding higher median peak lifetimes (78 µs untrimmed, 83 µs trimmed)"
- **Location:** Appendix E, pp. 11-12
- **Type:** observation
- **Tier:** 1, descriptive statistic
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group C: Defect counts

### C-01
- **Text (verbatim):** "For 1d-drf, the mean defect count shifts from 38.7 ± 17.7 (Untrimmed) to 37.9 ± 11.3 (trimmed). Similarly, 2d-cv yields a mean count of 40.8 ± 17.2 (untrimmed) versus 40.1 ± 16.2 (trimmed)"
- **Location:** Sec. IV B, p. 6; Fig. 3
- **Type:** quantity
- **Tier:** 1, descriptive statistics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-17

### C-02
- **Text (verbatim):** "the total detectable TLS defect density remains statistically unchanged"
- **Location:** Abstract, p. 1; Secs. IV B, VI
- **Type:** interpretation
- **Tier:** 2, treatment effect
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-17, P-18, P-27, P-28

### C-03
- **Text (verbatim):** "This demonstrates that non-ergodic, device-to-device spatial heterogeneity dominates the total defect count variance"
- **Location:** Sec. IV B, p. 6
- **Type:** interpretation
- **Tier:** 2, a statement about the origin of variance
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-04
- **Text (verbatim):** "corroborates the established understanding that the macroscopic density of tunneling states is an inherent feature of amorphous disorder [4–6, 12, 21]"
- **Location:** Sec. V, p. 8
- **Type:** comparison
- **Tier:** 1, background comparison
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [4], [5], [6], [12], [21]
- **Depends on:** C-02
- **Supplementary material:** not needed

### C-05
- **Text (verbatim):** "large-scale lateral studies across multi-qubit processors show that the global defect density remains strictly conserved [12]"
- **Location:** Sec. I, p. 2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [12]
- **Supplementary material:** not needed

## Group D: Loss strength

### D-01
- **Text (verbatim):** "reduces the ensemble-averaged span loss L by more than a factor of two, dropping from 6.9 kHz in untreated devices to 3.1 kHz in treated devices"
- **Location:** Sec. IV C, p. 7; Fig. 5
- **Type:** quantity
- **Tier:** 2, the headline number
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5; Eq. 19
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-21

### D-02
- **Text (verbatim):** "the frequency-integrated TLS-induced relaxation loss over the measured tuning span decreases by approximately a factor of two"
- **Location:** Abstract, p. 1; Secs. IV C, VI
- **Type:** interpretation
- **Tier:** 3, would change practice in post-fabrication processing
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10, P-17, P-18, P-28

### D-03
- **Text (verbatim):** "Excluding this single outlier yields a baseline mean of ≈ 4.5 kHz, maintaining a statistically significant loss reduction of over 30%"
- **Location:** Footnote 1, p. 7
- **Type:** quantity
- **Tier:** 2, the paper's robustness check of the headline
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-18, P-19

### D-04
- **Text (verbatim):** "both methods independently reveal a count–loss decoupling under moderate annealing"
- **Location:** Abstract, p. 1; Sec. I
- **Type:** comparison
- **Tier:** 2, cross-method support for the headline
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5, 11
- **Depends on:** B-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-05
- **Text (verbatim):** "the high-energy tail of the distribution (ITLS > 1011 Hz2 ) undergoes systematic depletion, shifting the defect ensemble toward lower coupling regimes"
- **Location:** Sec. IV C, p. 6; Figs. 4, 11
- **Type:** observation
- **Tier:** 2, the basis for 'selective suppression'
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4, 11
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6, P-17, P-20

## Group E: Mechanism and confounds

### E-01
- **Text (verbatim):** "demonstrating selective suppression of the most strongly dissipative defect channels"
- **Location:** Abstract, p. 1; Secs. IV C, VI
- **Type:** interpretation
- **Tier:** 3, a mechanism for a new treatment effect
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5, 11
- **Depends on:** D-02, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10, P-28

### E-02
- **Text (verbatim):** "preferentially suppresses the coupling strength (v⊥ ) of the most strongly dissipative defects rather than physically eliminating the microscopic defect states from the dielectric tunnel barrier"
- **Location:** Sec. IV C, p. 7
- **Type:** interpretation
- **Tier:** 3, a microscopic mechanism
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3-5
- **Depends on:** C-02, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-03
- **Text (verbatim):** "this suppression represents an intrinsic physical attenuation of the microscopic interaction matrix element v⊥ rather than a superficial artifact of defect linewidth broadening or thermal scrambling"
- **Location:** Sec. V, p. 8
- **Type:** interpretation
- **Tier:** 3, a microscopic mechanism
- **Headline:** no
- **Evidence offered in the paper:** Appendix A
- **Depends on:** A-07, A-08, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-24

### E-04
- **Text (verbatim):** "strongly dissipative defect channels—which typically reside in regions of high local strain or elevated electric field concentration—exhibit a lower activation barrier for bias-induced structural reconfiguration"
- **Location:** Sec. V, p. 8
- **Type:** interpretation
- **Tier:** 3, a new microscopic statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 only
- **Depends on:** E-01
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "these sub-3% dimensional offsets arise purely from the non-uniform allocation of test devices across design targets rather than from the annealing process itself"
- **Location:** Appendix F, pp. 12-13
- **Type:** interpretation
- **Tier:** 1, ABAA is not expected to change lithography
- **Headline:** no
- **Evidence offered in the paper:** SEM dimensions; design areas
- **References cited for it:** [22]
- **Supplementary material:** not needed

### E-06
- **Text (verbatim):** "defect loss distributions remain stationary across design categories, exhibiting no systematic correlation with SQUID area (r = −0.01 for 1d-drf, r = −0.06 for 2d-cv)"
- **Location:** Appendix F, p. 13; Fig. 10
- **Type:** observation
- **Tier:** 1, descriptive
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10
- **Supplementary material:** not needed
- **Checklist items:** P-3

### E-07
- **Text (verbatim):** "The systematic depletion of high-dissipation defects (ITLS > 1011 Hz2 , negative differential ratio) is consistently reproduced within isolated junction geometries"
- **Location:** Fig. 11 caption, p. 13; also Secs. IV C, V, Appendix F
- **Type:** observation
- **Tier:** 2, the paper's exclusion of the main confound
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 11
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### E-08
- **Text (verbatim):** "By ruling out fabricated junction geometry as a confound, we prove that this loss reduction is driven by annealing-induced weakening of the most strongly coupled defect channels"
- **Location:** Sec. I, p. 2
- **Type:** interpretation
- **Tier:** 3, a causal and microscopic claim worded as proof
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, 10, 11
- **Depends on:** D-02, E-07
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8, P-28

### E-09
- **Text (verbatim):** "does not degrade the intrinsic transmon coherence"
- **Location:** Appendix E, p. 11; Fig. 9
- **Type:** observation
- **Tier:** 1, consistent with prior reports
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **References cited for it:** [22]
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group F: Significance

### F-01
- **Text (verbatim):** "provides the first large-scale statistical evidence of post-fabrication defect engineering"
- **Location:** Sec. VI, p. 8
- **Type:** significance
- **Tier:** 2, priority claim
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [22], [23]
- **Depends on:** D-02
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "These results establish an automated, non-parametric analysis framework for high-throughput hardware diagnostics and provide a statistical baseline for post-fabrication defect engineering"
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 2, the closing claim
- **Headline:** yes
- **Evidence offered in the paper:** whole paper
- **Depends on:** B-03, C-02, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Microscopic two-level system..." (background) | A-11 |
| Abstract 2: "Here, we present and benchmark..." | A-01, F-02 |
| Abstract 3: "One-dimensional decay-rate fitting..." | A-01, A-05 |
| Abstract 4: "We deploy both methods..." (sample description) | C-01, D-01 |
| Abstract 5: "We show that both pipelines converge..." | B-01, B-04 |
| Abstract 6: "Crucially, both methods independently..." | D-04, C-02, D-02, E-01 |
| Abstract 7: "These results establish..." | F-02 |
| Conclusions 1: "We have established and experimentally benchmarked..." | A-01, F-02 |
| Conclusions 2: "By operating natively..." | A-09 |
| Conclusions 3: "Deploying 2d-cv alongside..." | B-02, B-03, B-04 |
| Conclusions 4: "Applying this dual-pipeline architecture..." | F-01, C-02, D-02, E-01 |
| Conclusions 5: "These results establish non-parametric computer vision..." | F-02 |
| Discussion: "Furthermore, our area-stratified robustness checks..." | E-07 |
| Intro: "By ruling out fabricated junction geometry..." | E-08 |

## Reading list

[12], [22], [23], [29], [26] (theory basis), [14] (cited method), [21] (record mismatch).
