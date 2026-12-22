# 02 Claims registry

## Group A: Data set and clustering

### A-01
- **Text (verbatim):** "By combining large-scale statistical analysis of more than 50,000 experimentally characterized devices with physics-based plasma and atomistic simulations"
- **Location:** Abstract; Sec. V A, p. 19
- **Type:** method
- **Tier:** 1, a statement of data-set size
- **Headline:** yes
- **Evidence offered in the paper:** Sec. V A and V B
- **References cited for it:** [31]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

### A-02
- **Text (verbatim):** "The final model converged to … consistent with the commonly used heuristic"
- **Location:** Sec. V B, p. 22, Table I
- **Type:** method
- **Tier:** 1, standard sizing of a map
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-03
- **Text (verbatim):** "produced equivalent clustering results, indicating convergence of the trained representation"
- **Location:** Sec. V B, p. 22
- **Type:** method
- **Tier:** 1, a convergence check
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-15

### A-04
- **Text (verbatim):** "Data-driven clustering reveals a continuous functional state space composed of operational switching types"
- **Location:** Abstract; Secs. II A and III
- **Type:** interpretation
- **Tier:** 2, a new classification
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a, 4b
- **References cited for it:** [4], [5]
- **Depends on:** A-01
- **Supplementary material:** partly needed, available (Fig. S1)
- **Checklist items:** P-14, P-15

### A-05
- **Text (verbatim):** "supporting both the statistical robustness and physical interpretability of the derived regime taxonomy"
- **Location:** Sec. II A, pp. 7–8, Fig. 4c
- **Type:** interpretation
- **Tier:** 2, it validates the seven classes
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c; 16.5 % and 17.1 % mean deviations
- **References cited for it:** [32]
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-17

### A-06
- **Text (verbatim):** "capacitive-like switching remains strongly segregated by pronounced topological boundaries"
- **Location:** Sec. II A, p. 8, Fig. 4a
- **Type:** observation
- **Tier:** 1, read from the map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a, 4b
- **Supplementary material:** partly needed, available (Fig. S1)
- **Checklist items:** P-5

## Group B: Yields and process dependence

### B-01
- **Text (verbatim):** "substantial device variability persists both within and across wafers at identical nominal process settings"
- **Location:** Sec. II B, p. 8
- **Type:** observation
- **Tier:** 1, common in resistive switching
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5 and S2
- **Depends on:** A-04
- **Supplementary material:** fully needed, available (Fig. S2)
- **Checklist items:** P-5, P-12

### B-02
- **Text (verbatim):** "device behavior does not emerge from deterministic process-to-performance mappings"
- **Location:** Abstract; Secs. II B, III, IV
- **Type:** interpretation
- **Tier:** 2, a causal statement about the origin of the spread
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5 and S2
- **Depends on:** B-01
- **Supplementary material:** partly needed, available (Fig. S2)
- **Checklist items:** P-8, P-12, P-16

### B-03
- **Text (verbatim):** "Resistive device fractions decrease systematically with increasing deposition time across all conditions."
- **Location:** Sec. II B, p. 8, Fig. 5
- **Type:** observation
- **Tier:** 1, read from the plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-13

### B-04
- **Text (verbatim):** "toward memristive regimes at 200 W, revealing a power induced inversion of dominant switching pathways"
- **Location:** Sec. II B, pp. 8–9, Fig. 5
- **Type:** observation
- **Tier:** 2, a stated interaction effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-13

### B-05
- **Text (verbatim):** "wafer position emerges as the dominant source of systematic variability"
- **Location:** Sec. IV, p. 18; Fig. 9
- **Type:** observation
- **Tier:** 2, a main empirical result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, 9, S2
- **Supplementary material:** partly needed, available (Fig. S2)
- **Checklist items:** P-11, P-13, P-16

### B-06
- **Text (verbatim):** "Prior studies have shown that substantially lower oxygen fractions … enable strong tuning of"
- **Location:** Sec. V B, p. 25
- **Type:** citation
- **Tier:** 1, known behaviour of reactive sputtering
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [58], [59]
- **Supplementary material:** not needed

### B-07
- **Text (verbatim):** "which identifies the three most influential variables governing device variability"
- **Location:** Sec. II B, p. 8; Fig. 9
- **Type:** method
- **Tier:** 2, it fixes what the paper analyses
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9, Table II
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11

## Group C: Reverse chain: the latent defect state

### C-01
- **Text (verbatim):** "indicating that both quantities are not independent descriptors but instead arise from a shared underlying defect state trajectory"
- **Location:** Sec. II B, p. 9, Fig. 6a
- **Type:** interpretation
- **Tier:** 2, basis of the reduction to one coordinate
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a
- **References cited for it:** [32]
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-17

### C-02
- **Text (verbatim):** "With a relative error of … the coefficients were determined to equal"
- **Location:** Sec. II B, p. 9, Eq. (1)
- **Type:** quantity
- **Tier:** 1, a curve fit
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1), Fig. 6a
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-03
- **Text (verbatim):** "ensemble averaged defect state expectation value is obtained for each process condition"
- **Location:** Sec. II B, p. 10, Fig. 6b
- **Type:** method
- **Tier:** 2, it produces the central map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b, from Figs. 5 and 6a
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-11

### C-04
- **Text (verbatim):** "This radial defect-density trend is consistent with the observed distribution of switching types and agrees with previous studies on memristive devices"
- **Location:** Sec. II B, p. 11
- **Type:** comparison
- **Tier:** 2, offered as support for the reconstruction
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5 and 6b
- **References cited for it:** [33], [34]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9

### C-05
- **Text (verbatim):** "the radial defect increase emerges earlier (approximately 20 mm), exhibits a steeper nonlinear rise, and reaches substantially higher edge defect densities than at 200 W"
- **Location:** Sec. II B, p. 11, Fig. 6b
- **Type:** observation
- **Tier:** 1, description of the map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-06
- **Text (verbatim):** "inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology"
- **Location:** Abstract; Secs. II B, III
- **Type:** interpretation
- **Tier:** 3, the central new concept
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4c, 6a
- **References cited for it:** [32], [41]
- **Depends on:** A-05, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-17

### C-07
- **Text (verbatim):** "This latent descriptor is strongly coupled to both Cu redistribution"
- **Location:** Abstract; Sec. III, p. 17
- **Type:** interpretation
- **Tier:** 3, a materials result with no material measured
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6a; Fig. S3
- **References cited for it:** [31], [32], [45]
- **Depends on:** C-01
- **Supplementary material:** partly needed, available (Fig. S3)
- **Checklist items:** P-7, P-9, P-17

### C-08
- **Text (verbatim):** "and electrical response, linking otherwise hidden material properties to observable device characteristics"
- **Location:** Abstract; Secs. II B, III
- **Type:** interpretation
- **Tier:** 2, a model-based link
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4c, 6a
- **References cited for it:** [32], [33], [34]
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-17

### C-09
- **Text (verbatim):** "suggests a defect-enabled but self-limiting redistribution process, in which increasing defect accessibility promotes copper incorporation"
- **Location:** Sec. III, p. 17
- **Type:** interpretation
- **Tier:** 2, a proposed mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a
- **References cited for it:** [45], [31]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### C-10
- **Text (verbatim):** "consistent with the strong dependence of copper transport and clustering on the local structure and trapping environment"
- **Location:** Sec. III, p. 17
- **Type:** citation
- **Tier:** 1, use of a published calculation
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [45]
- **Supplementary material:** not needed

## Group D: Forward chain: plasma simulation

### D-01
- **Text (verbatim):** "beyond which oxygen content decreases progressively toward the wafer edge to 1.25"
- **Location:** Sec. II C, p. 12, Fig. 7a
- **Type:** model
- **Tier:** 2, a simulation output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-19

### D-02
- **Text (verbatim):** "represent more direct or relative quantities and are therefore expected to be substantially less sensitive to such cumulative uncertainty propagation"
- **Location:** Sec. II C, p. 13
- **Type:** model
- **Tier:** 2, it protects the forward chain from a known tenfold error
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** D-01, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-19

### D-03
- **Text (verbatim):** "the plasma simulations were found to underestimate the absolute … deposition by approximately one order of magnitude"
- **Location:** Sec. II C, p. 13
- **Type:** comparison
- **Tier:** 1, a disclosed discrepancy
- **Headline:** no
- **Evidence offered in the paper:** stated in text
- **Supplementary material:** not needed
- **Checklist items:** P-19

### D-04
- **Text (verbatim):** "through plasma-induced gradients in … stoichiometry and the ion-to-deposited-particle ratio"
- **Location:** Sec. IV, p. 18; Sec. III, p. 16
- **Type:** interpretation
- **Tier:** 2, a causal attribution
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7
- **References cited for it:** [12], [14], [24], [42]
- **Depends on:** B-05, D-01, D-02
- **Supplementary material:** partly needed, available (Fig. S4)
- **Checklist items:** P-8, P-19

### D-05
- **Text (verbatim):** "These electron processes are unlikely to constitute the primary origin of the observed structural modifications"
- **Location:** Sec. II C, p. 13; SI p. S5
- **Type:** model
- **Tier:** 1, a bounding estimate
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **References cited for it:** [35], [36]
- **Supplementary material:** fully needed, available (Fig. S5, Table S1)

### D-06
- **Text (verbatim):** "power regulates where and how strongly the defect-state transition develops, with lower power enabling earlier and more pronounced radial defect amplification"
- **Location:** Sec. III, p. 16
- **Type:** interpretation
- **Tier:** 2, a process attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b; no simulation at a second power
- **Depends on:** C-05, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-19

## Group E: Forward chain: molecular dynamics

### E-01
- **Text (verbatim):** "stoichiometry driven topological transition near x ≈ 1.7, separating two distinct atomistic defect formation regimes"
- **Location:** Sec. II C, p. 14, Fig. 8b
- **Type:** model
- **Tier:** 2, the main MD result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8b
- **References cited for it:** [37]
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-20

### E-02
- **Text (verbatim):** "mass density becomes increasingly governed by composition itself, consistent with experimentally observed reductions in density and increasing open volume with increasing oxygen deficiency"
- **Location:** Sec. II C, p. 15, Fig. 8c
- **Type:** comparison
- **Tier:** 2, the only experimental check below x = 1.7
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8c
- **References cited for it:** [40]
- **Supplementary material:** partly needed, available (Table S1, p. S5)
- **Checklist items:** P-3, P-5, P-20

### E-03
- **Text (verbatim):** "remain within experimentally reported ranges for ion-assisted sputtered silica"
- **Location:** Sec. II C, p. 15, Figs. 8c and S7
- **Type:** comparison
- **Tier:** 1, a plausibility check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8c; stress range in text
- **References cited for it:** [38], [39]
- **Supplementary material:** partly needed, available (Fig. S7)
- **Checklist items:** P-4, P-20

### E-04
- **Text (verbatim):** "occupy systematically distinct density scales, approximately separated by one order of magnitude each"
- **Location:** Sec. II C, pp. 13–14, Fig. 8a
- **Type:** model
- **Tier:** 1, read from the map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-05
- **Text (verbatim):** "the comparable range of oxygen vacancy densities obtained from MD and effectively derived from the device simulation ensembles in the previous Section II B provides qualitative cross-scale consistency"
- **Location:** Sec. II C, p. 14
- **Type:** comparison
- **Tier:** 2, the only point where the two chains meet
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6b and 8a
- **Depends on:** C-03, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9

### E-06
- **Text (verbatim):** "providing a physical origin for the reconstructed defect-state landscape"
- **Location:** Sec. IV, p. 18; Sec. II C, p. 15
- **Type:** interpretation
- **Tier:** 3, it closes the multiscale link
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 6b, 7, 8
- **Depends on:** C-03, D-01, E-01, E-05
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9, P-10

### E-07
- **Text (verbatim):** "The resulting structural properties remained largely unaffected, whereas larger deviations were observed for stress-related quantities"
- **Location:** Sec. V C, p. 30; SI pp. S9–S10
- **Type:** method
- **Tier:** 1, a convergence check
- **Headline:** no
- **Evidence offered in the paper:** deviations listed in the SI
- **Supplementary material:** fully needed, available (SI pp. S9–S10)
- **Checklist items:** P-20

### E-08
- **Text (verbatim):** "close to previously reported composition-driven transitions in the electronic and network characteristics of amorphous"
- **Location:** Sec. III, p. 16
- **Type:** citation
- **Tier:** 1, comparison with one photoemission study
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [43]
- **Depends on:** E-01
- **Supplementary material:** not needed

## Group F: Integration and significance

### F-01
- **Text (verbatim):** "we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality"
- **Location:** Abstract; Sec. IV
- **Type:** significance
- **Tier:** 3, a claim of a new cross-scale link
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3 to 8 together
- **Depends on:** C-06, D-04, E-06
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7, P-9, P-10

### F-02
- **Text (verbatim):** "but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence"
- **Location:** Abstract; Secs. III, IV
- **Type:** interpretation
- **Tier:** 3, a mechanism across three scales
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5 to 8 together
- **Depends on:** B-02, C-06, E-06
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10

### F-03
- **Text (verbatim):** "macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains"
- **Location:** Abstract; Sec. III, p. 17
- **Type:** interpretation
- **Tier:** 2, a proposed picture
- **Headline:** yes
- **Evidence offered in the paper:** argument in text
- **References cited for it:** [31], [32], [46]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### F-04
- **Text (verbatim):** "providing a physical explanation for the pronounced variability of large-area devices"
- **Location:** Abstract; Sec. III, pp. 17–18
- **Type:** interpretation
- **Tier:** 3, it explains the main observation
- **Headline:** yes
- **Evidence offered in the paper:** argument in text
- **Depends on:** B-01, F-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### F-05
- **Text (verbatim):** "scaling toward smaller active volumes is expected to reduce ensemble averaging and promote more deterministic functional specialization"
- **Location:** Sec. III, p. 18
- **Type:** interpretation
- **Tier:** 2, a testable design prediction
- **Headline:** no
- **Evidence offered in the paper:** argument in text
- **Depends on:** F-03
- **Supplementary material:** not needed
- **Checklist items:** P-9

### F-06
- **Text (verbatim):** "suggests that even the smallest studied geometries remain above characteristic defect-correlation scales"
- **Location:** Sec. III, p. 18; Fig. 9
- **Type:** interpretation
- **Tier:** 1, an inference from weak area dependence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **References cited for it:** [31]
- **Supplementary material:** not needed
- **Checklist items:** P-5

### F-07
- **Text (verbatim):** "establish a physically grounded framework for understanding and controlling functional variability"
- **Location:** Abstract; Secs. III, IV
- **Type:** significance
- **Tier:** 2, a claim of use
- **Headline:** yes
- **Evidence offered in the paper:** none beyond the preceding results
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Resistive switching in oxide-based devices is widely governed…" | background; not a claim of this paper |
| Abstract 2: "Here, we establish a multiscale framework…" | F-01 |
| Abstract 3: "By combining large-scale statistical analysis…" | A-01, B-02, F-02 |
| Abstract 4: "Data-driven clustering reveals…" | A-04, C-06 |
| Abstract 5: "This latent descriptor is strongly coupled…" | C-07, C-08 |
| Abstract 6: "Furthermore, macroscopic switching behavior is argued…" | F-03, F-04 |
| Abstract 7: "These findings shift the perspective…" | F-07 |
| Conclusion 1–3: "This work establishes…", "By combining…", "Central to this framework…" | F-01, B-02, F-02, C-06, C-07, C-08 |
| Conclusion 4: "Across these scales, wafer position emerges…" | B-05, D-04, D-06 |
| Conclusion 5: "Atomistic simulations reveal…" | E-01, E-06 |
| Conclusion 6: "At the device scale, spatial integration…" | F-03, F-04 |
| Conclusion 7–8: "More broadly…", "This provides a unified basis…" | F-07 |
| Discussion: Cu redistribution, area dependence, smaller volumes | C-09, C-10, F-05, F-06 |

## Reading list for Phase 4

High priority from Phase 1: [30], [31], [32], [40]. Added because a claim verdict leans on them: [33] with [34] (C-04), [43] (E-01, E-08), [45] (C-09, C-10).
