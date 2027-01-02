# Phase 2: Claims registry

## Group A: Samples, model and inference

### A-01
- **Text (verbatim):** "At this volume fraction, interactions among the silica nanoparticles were expected to be negligible, and the contribution of the structure factor to 𝐼 (𝑞) was therefore considered to be small15, 16."
- **Location:** Results, p. 3
- **Type:** method
- **Tier:** 2, new result within an established method
- **Headline:** no
- **Evidence offered in the paper:** asserted; refs 15, 16
- **References cited for it:** [15], [16]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-10

### A-02
- **Text (verbatim):** "The fact that 𝑅̄ =106.5 Å (Fig. 1b, top, left) consistent with the manufacturer-specified particle size (radius) of 110 Å."
- **Location:** Results, p. 3
- **Type:** comparison
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7

### A-03
- **Text (verbatim):** "These results support the adequacy of the selected hyperparameters, including the inverse-temperature setting"
- **Location:** Results, p. 4
- **Type:** method
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d, e
- **References cited for it:** [10], [11]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-04
- **Text (verbatim):** "Bayesian inference provides a systematic framework for estimating particle-size distributions and quantitatively comparing models with different numbers of particle populations."
- **Location:** Introduction, p. 2
- **Type:** method
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** refs 10, 11
- **References cited for it:** [10], [11]
- **Supplementary material:** not needed
- **Checklist items:** P-11

### A-05
- **Text (verbatim):** "a previous study has pointed out that these fitting procedures are heuristic in nature or tend to converge to local minima in the parameter space10, 11."
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** refs 10, 11
- **References cited for it:** [10], [11]
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "the Bayesian inference program used in this study will be made publicly available on GitHub."
- **Location:** Introduction, p. 3
- **Type:** method
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** ref. 14 placeholder
- **Supplementary material:** not needed
- **Checklist items:** P-1

## Group B: SANS under salt

### B-01
- **Text (verbatim):** "The two curves overlap in the range of 𝑞 > 10⁻² , which corresponds to the size of individual silica particles (110 Å), whereas a clear difference is observed in the low-𝑞 region (the yellow area in Fig. 2a)."
- **Location:** Results, p. 4
- **Type:** observation
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-02
- **Text (verbatim):** "Model 1, which assumes a unimodal particle-size distribution, did not adequately fit the experimental data, particularly in the low-𝑞 region, whereas Models 2 and 3, which assume bimodal distributions, generally reproduced the data well in this region."
- **Location:** Results, p. 4
- **Type:** observation
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-9

### B-03
- **Text (verbatim):** "Model 2 was selected, as it had the lowest Bayesian free energy and the highest marginal likelihood (Fig. 2b, bottom)."
- **Location:** Results, p. 4
- **Type:** model
- **Tier:** 2, new result within an established method
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **References cited for it:** [11]
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-11

### B-04
- **Text (verbatim):** "This observation suggests that the scattering intensity observed for the sample containing 100 mM NaCl in Fig. 2a can be interpreted as arising from the emergence of a second effective radius (an orange arrow depicted in Fig. 2c) due to aggregation, in addition to the dispersed silica particles at a dilute concentration."
- **Location:** Results, p. 4
- **Type:** interpretation
- **Tier:** 2, new result within an established method
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a-c
- **References cited for it:** [13]
- **Depends on:** A-01, B-03
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-3, P-4, P-9, P-10

### B-05
- **Text (verbatim):** "The first peak in the particle-size distribution was located at nearly the same radius as that of the silica particles (blue) in the absence of NaCl shown in Fig. 1a."
- **Location:** Results, p. 4
- **Type:** comparison
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-06
- **Text (verbatim):** "As indicated by the arrow in Fig. 2c, even when clusters formed by aggregation accounted for only a few percent of the sample, SANS measurements of 𝐼 (𝑞) may have sensitively detected these larger structures."
- **Location:** Results, p. 4-5
- **Type:** interpretation
- **Tier:** 2, new result within an established method
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Depends on:** B-04
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-4, P-12

### B-07
- **Text (verbatim):** "Since 𝐼 (0) is proportional to the sixth power of the particle radius, 𝐼(𝑞) is highly sensitive to the presence of even a small population of larger particles."
- **Location:** Results, p. 5
- **Type:** model
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (6)-(8)
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-08
- **Text (verbatim):** "By applying Bayesian inference, SANS data exhibiting bimodal size distributions, as reported in previous studies, could be analyzed more quantitatively and accurately12."
- **Location:** Introduction, p. 2
- **Type:** significance
- **Tier:** 2, new result within an established method
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [12]
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group C: Aggregation premise and DLS of TM-50

### C-01
- **Text (verbatim):** "Under increased ionic strength, electrostatic screening alters the interactions between particles, and the contribution of nanoparticle aggregation may become non-negligible13."
- **Location:** Introduction, p. 2-3
- **Type:** citation
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** ref. 13
- **References cited for it:** [13]
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "Unlike the 𝐼 (𝑞) profiles (Fig. 2a), DLS was found to detect the aggregation of silica nanoparticles at 100 mM NaCl primarily as an increase in the average particle size"
- **Location:** Results, p. 5
- **Type:** interpretation
- **Tier:** 2, new result within an established method
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-03
- **Text (verbatim):** "The DLS results did not clearly reveal the emergence of a distinct aggregated population in addition to the original monodisperse silica nanoparticle population, as observed in the particle-size distribution 𝑃(𝑅) (Fig. 2c)."
- **Location:** Results, p. 5
- **Type:** observation
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Supplementary material:** not needed

## Group D: SAXS mixture

### D-01
- **Text (verbatim):** "First, Bayesian fitting was performed separately for each nanoparticle type (black lines in Fig. 3a), yielding estimated radii of 79 Å and 139 Å for NP1 and NP2, respectively"
- **Location:** Results, p. 5
- **Type:** quantity
- **Tier:** 2, new result within an established method
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-2, P-9

### D-02
- **Text (verbatim):** "Compared with the NP1-only sample (Fig. 3b, blue), the addition of 10 % NP2 resulted in a pronounced change in the SAXS intensity profile in the low-𝑞 region (Fig. 3b, red)."
- **Location:** Results, p. 5
- **Type:** observation
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-03
- **Text (verbatim):** "From these results, we estimated the radii of NP1 and NP2 and their mixing ratio, as 79 Å, 121 Å and 9:1."
- **Location:** Results, p. 5
- **Type:** quantity
- **Tier:** 2, new result within an established method
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c, d
- **Depends on:** D-01
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-2, P-7

### D-05
- **Text (verbatim):** "These estimates were consistent with the known particle radii and mixing ratio of the prepared sample, confirming the validity of our Bayesian analysis."
- **Location:** Results, p. 5-6
- **Type:** comparison
- **Tier:** 2, new result within an established method
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3d
- **Depends on:** D-03
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-7, P-12

### D-04
- **Text (verbatim):** "The Bayesian analysis successfully captured the contribution of the larger-particle population, supporting the validity of the inferred size distribution."
- **Location:** Introduction, p. 3
- **Type:** interpretation
- **Tier:** 2, new result within an established method
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** D-05
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-3, P-11

## Group E: DLS of the mixture

### E-01
- **Text (verbatim):** "In the DLS measurements of the NP1–NP2 mixture (Fig. 3e, right), the larger NP2 particles dominated the correlation function 𝑔(C) (𝜏) − 1 despite the smaller NP1 particles accounting for 90% of the total particle volume."
- **Location:** Results, p. 6
- **Type:** observation
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-02
- **Text (verbatim):** "This is because DLS is strongly biased toward larger particles due to their greater scattering intensity, making it difficult to resolve the sizes and relative proportions of the two particle populations."
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e; Eq. (2)
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12

### E-03
- **Text (verbatim):** "Similarly, the hydrodynamic radius distribution (Fig. 3e, left) only indicates an increase in the average particle size of the mixture"
- **Location:** Results, p. 6
- **Type:** observation
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e
- **Supplementary material:** not needed

## Group F: Simulation

### F-01
- **Text (verbatim):** "These features are consistent with those observed in the SANS/SAXS and DLS measurements shown in Figs. 2 and 3."
- **Location:** Discussion, p. 7
- **Type:** comparison
- **Tier:** 2, new result within an established method
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-02
- **Text (verbatim):** "When particles twice as large are included in the mixture, the differences in 𝐼 (𝑞) become even more pronounced. In contrast, 𝑔(C) (𝜏) − 1 appears to be dominated by the contribution from larger particles"
- **Location:** Discussion, p. 7
- **Type:** model
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Supplementary material:** not needed

## Group G: Conclusions and significance

### G-01
- **Text (verbatim):** "they can sensitively resolve two distinct particle sizes even when a small fraction (< 10%) of larger particles is mixed with smaller particles."
- **Location:** Abstract, p. 1
- **Type:** method
- **Tier:** 2, new result within an established method
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3
- **Depends on:** B-04, D-05
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-3, P-6, P-11

### G-02
- **Text (verbatim):** "We construct multimodal particle-size distribution models within a Bayesian framework and demonstrate the importance of model selection for accurately estimating heterogeneous particle-size distributions."
- **Location:** Abstract, p. 1
- **Type:** method
- **Tier:** 2, new result within an established method
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b
- **References cited for it:** [11]
- **Depends on:** B-03
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-9, P-11

### G-03
- **Text (verbatim):** "A key advantage of Bayesian analysis of SANS and SAXS intensity profiles over conventional DLS analysis is its ability to resolve heterogeneous particle-size distributions."
- **Location:** Discussion, p. 6
- **Type:** comparison
- **Tier:** 2, new result within an established method
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2-4
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-6

### G-04
- **Text (verbatim):** "the scattering data obtained at 100 mM NaCl could not be fully reproduced by the selected fitting model."
- **Location:** Discussion, p. 7
- **Type:** observation
- **Tier:** 1, standard technique or statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5 (missing)
- **References cited for it:** [25]
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-1

### G-05
- **Text (verbatim):** "This approach should be broadly applicable to nanoparticle characterization across a wide range of applications."
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 2, new result within an established method
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** G-01, G-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Title | B-04, D-04, G-02 |
| Abstract 1-3: "Nanoparticles have attracted...", "Surface functionalization...", "In such applications..." | background; C-01 |
| Abstract 4: "In this study, we apply..." | A-04 |
| Abstract 5: "Because SAXS and SANS probe..." | G-01 |
| Abstract 6: "We construct multimodal..." | G-02 |
| Abstract 7: "This approach should be..." | G-05 |
| Discussion 1: "In this study, we demonstrated..." and the 10% statement | G-01, B-04, D-04 |
| Discussion: "A key advantage..." | G-03 |
| Discussion: "we demonstrated that distinct particle-size populations can be identified and their sizes and mixing ratios estimated..." | D-03, D-05, G-01 |
| Discussion: "These features are consistent..." | F-01 |
| Discussion: SasView comparison | G-04 |
| Discussion: program release | A-06 |

## Reading list for Phase 4

References 10, 11, 13, 15, 16 (high priority), 12; and the review's own sources on the screening and aggregation alternatives.
