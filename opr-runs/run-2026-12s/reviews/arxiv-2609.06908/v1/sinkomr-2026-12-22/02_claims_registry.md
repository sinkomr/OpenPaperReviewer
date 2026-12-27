# Phase 2: Claims registry

## Group A: Method, training and validation

### A-01
- **Text (verbatim):** "This architecture allows the reference library to expand without retraining existing models."
- **Location:** Introduction, p. 3
- **Type:** method
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** design; Fig. 1
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "because the phase-specific models are independent, GALAXI can expand to large reference libraries without retraining existing models"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, routine method or value
- **Headline:** yes
- **Evidence offered in the paper:** design
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-03
- **Text (verbatim):** "a shared classifier must learn features that distinguish many classes simultaneously, which can limit specialization and lead to suboptimal representations for individual classes"
- **Location:** Introduction, p. 3
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [14], [15]
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-04
- **Text (verbatim):** "This demonstrates that mask-modulated attention helps the CNN focus on informative diffraction peaks rather than treating the entire angular range equally"
- **Location:** Note S3.5
- **Type:** method
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Note S3.5, Table S1.3
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3

### A-05
- **Text (verbatim):** "Each phase-specific model is relatively lightweight, containing approximately 0.46 million trainable parameters and occupying 1.83 MB of disk space."
- **Location:** Public models, p. 17
- **Type:** quantity
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7

### A-06
- **Text (verbatim):** "The uniform peak-shift range (±0.30°) sits at a clear F1 peak (micro-F1 = 0.770), degrading on either side"
- **Location:** Note S3.2
- **Type:** observation
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Table S1.1
- **Supplementary material:** partly needed, available
- **Checklist items:** P-4

### A-07
- **Text (verbatim):** "Under- or over-tuning any of these stages sharply degraded validation performance even when simulated-pattern accuracy remained high"
- **Location:** Note S3.3
- **Type:** observation
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Table S1.2
- **Supplementary material:** partly needed, available
- **Checklist items:** P-5, P-7

## Group B: Test set and pristine benchmark

### B-01
- **Text (verbatim):** "we use a held-out set of 130 experimental patterns spanning 15 phases"
- **Location:** Test Cases, p. 5
- **Type:** method
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a; Methods 8
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8

### B-02
- **Text (verbatim):** "the CNN screening stage achieves a micro-F1 score of 0.304 on the pristine test set, with high recall (0.975) but low precision (0.180)"
- **Location:** Pristine samples, p. 7
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6a, S11
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7

### B-03
- **Text (verbatim):** "On a curated set of experimental patterns, GALAXI identifies the correct phases with a micro-F1 score of 0.935"
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 6a, S2, S11
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2, P-7, P-9

### B-04
- **Text (verbatim):** "GALAXI pipeline achieving micro-F1 scores of 0.963, 0.941, 0.941, and 0.875 for patterns containing one, two, three, and four phases"
- **Location:** Pristine samples, p. 7
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2, P-8

### B-05
- **Text (verbatim):** "reaching 67.2% top-k accuracy at k ≈ 10, compared with 39.3% for XCA, the strongest baseline, and 24.6–32.8% for the remaining methods"
- **Location:** Pristine samples, p. 7
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **References cited for it:** [9]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-06
- **Text (verbatim):** "achieving 82.0% top-15 accuracy compared with 32.8–47.5% for the other methods"
- **Location:** Introduction, p. 3
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-07
- **Text (verbatim):** "outperforming classical search-match and prior deep-learning models"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **References cited for it:** [7], [9], [10], [17]
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11

### B-08
- **Text (verbatim):** "For GALAXI, these top-15 scores are slightly below its native threshold-based performance"
- **Location:** Pristine samples, p. 9
- **Type:** comparison
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3b, S2
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7

### B-09
- **Text (verbatim):** "Their diagnostic peaks were heavily obscured by other phases"
- **Location:** Pristine samples, p. 9
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. S8
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9

### B-10
- **Text (verbatim):** "the CNN identifies Fe3O4 with high confidence (probability 0.999), but DARA removes it because its reflections overlap with those of Fe2O3"
- **Location:** Pristine samples, p. 9
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9

### B-11
- **Text (verbatim):** "DARA retains both because including LiTiO2 gives a better profile fit than just Li2TiO3 alone"
- **Location:** Pristine samples, p. 9
- **Type:** observation
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. S10
- **References cited for it:** [3]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9

### B-12
- **Text (verbatim):** "This behavior is a consequence of the modification used here to keep the combinatorial search tractable."
- **Location:** Discussion, p. 18
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group C: Robustness to artifacts

### C-01
- **Text (verbatim):** "The method remains robust to common experimental artifacts, including low impurity phase fractions, small crystallite size, peak shifts, sample displacement"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 2d
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### C-02
- **Text (verbatim):** "The method remains robust to common experimental artifacts, including … texture"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. S5
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-8

### C-03
- **Text (verbatim):** "TiO2 (anatase) and Fe3O4 remain confidently detected by GALAXI across the entire 20-to-1 wt% range, while Mn3O4 is the only phase whose probability degrades"
- **Location:** Impurities, p. 10
- **Type:** observation
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-04
- **Text (verbatim):** "Raw CNN probability for the correct phase remains above 0.999 through a 0.3° shift for all three phases tested"
- **Location:** Impurities, p. 10
- **Type:** observation
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-05
- **Text (verbatim):** "the raw CNN probability for both phases remains > 0.99 up to a displacement of 0.75 mm"
- **Location:** Impurities, p. 11
- **Type:** observation
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-06
- **Text (verbatim):** "On a small set of single-phase samples that were subjected to ball milling … GALAXI achieves a micro-F1 score of 0.889"
- **Location:** Impurities, p. 11
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** text; Fig. 2d
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-07
- **Text (verbatim):** "These results show that GALAXI can become unreliable when strong preferred orientation produces intensity distributions that differ substantially from the randomly oriented powder patterns"
- **Location:** Impurities, p. 11
- **Type:** observation
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **Supplementary material:** partly needed, available

## Group D: In-situ reactions

### D-01
- **Text (verbatim):** "performs well when applied to time-resolved in-situ XRD data from solid-state reactions"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, S6, S7
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9, P-10

### D-02
- **Text (verbatim):** "evaluates combinations of these phases against the full diffraction pattern to determine the final phase assignments and quantitative weight fractions"
- **Location:** Workflow, p. 4
- **Type:** method
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5, S6, S7
- **References cited for it:** [16]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10

### D-03
- **Text (verbatim):** "Our models indicate that Bi2O3 and Fe2O3 persist up to ~475 °C, after which a Bi-rich intermediate phase forms."
- **Location:** In-situ, p. 12
- **Type:** observation
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-04
- **Text (verbatim):** "These results are in good agreement with the reaction pathway independently reported in the literature for BiFeO3"
- **Location:** In-situ, p. 12
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **References cited for it:** [22]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-05
- **Text (verbatim):** "with a weight fraction rising from 11.8% at 625 °C to 47.8% by 800 °C"
- **Location:** In-situ, p. 12
- **Type:** quantity
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-06
- **Text (verbatim):** "This is a transient artifact of severe peak overlap between Fe2O3 and the emerging Bi25FeO39 phase at that temperature"
- **Location:** In-situ, p. 12
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-07
- **Text (verbatim):** "The general pathways in both reactions are correctly resolved"
- **Location:** In-situ, p. 12
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Figs. S6, S7
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9, P-10

### D-08
- **Text (verbatim):** "small amounts of the CaTiO3/Ca4Ti3O10 intermediates formed during the latter reaction, consistent with pathways reported in the literature"
- **Location:** In-situ, p. 12
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. S7
- **References cited for it:** [24]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9

## Group E: Scaling, library and availability

### E-01
- **Text (verbatim):** "decreasing only slightly from 0.947 at 21 phases to 0.935 at 365 phases"
- **Location:** Scaling, p. 14
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-02
- **Text (verbatim):** "the total computational cost increases only modestly, from 5.1 to 24.5 s per pattern. In contrast … from 15.4 to 862.4 s per pattern"
- **Location:** Scaling, p. 14
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "CNNs + DARA maintain high precision (0.941–0.966) and recall (0.928–0.929)"
- **Location:** Scaling, p. 14
- **Type:** quantity
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. S11
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7

### E-04
- **Text (verbatim):** "Having established that GALAXI can scale to large reference catalogs without retraining existing models"
- **Location:** Public models, p. 16
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **References cited for it:** [18]
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-05
- **Text (verbatim):** "This modular architecture enables us to train classifiers for 64,594 structures from the Crystallography Open Database"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, routine method or value
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7, S13-S16
- **References cited for it:** [18]
- **Supplementary material:** partly needed, available

### E-06
- **Text (verbatim):** "deploy them through a public web interface at https://galaxi-xrd.com"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, routine method or value
- **Headline:** yes
- **Evidence offered in the paper:** URL
- **Supplementary material:** not needed
- **Checklist items:** P-1

### E-07
- **Text (verbatim):** "All code used in this manuscript is available at https://github.com/Szymanski-Group/galaxi. This repository also includes the experimental XRD patterns used for testing."
- **Location:** Code and Data Availability, p. 19
- **Type:** method
- **Tier:** 1, routine method or value
- **Headline:** no
- **Evidence offered in the paper:** URL
- **Supplementary material:** not needed
- **Checklist items:** P-1

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "X-ray diffraction (XRD) is the primary tool…" | A-03 (background to the motivation) |
| Abstract 2: "While deep-learning methods have been proposed…" | A-03 |
| Abstract 3: "Here we introduce GALAXI…" | A-01, A-02 |
| Abstract 4: "These pre-trained classifiers first narrow…" | B-02, D-02 |
| Abstract 5: "On a curated set of experimental patterns…" | B-03, B-07 |
| Abstract 6: "The method remains robust…" | C-01, C-02, D-01 |
| Abstract 7: "Moreover, because the phase-specific models…" | A-02 |
| Abstract 8: "This modular architecture enables us…" | E-05, E-06 |
| Discussion 1: "Taken together, the results…" | C-01, D-01 |
| Discussion limitations: mixtures, texture, peak positions | B-09, B-10, B-12, C-02, C-04, C-05 |
| Discussion last: "Despite these limitations…" | A-02, E-04, E-06 |

## Reading list

References 7, 16, 22, 24 (high priority, or support of an in-situ comparison), then 9, 10, 23, 6, 14, 15.
