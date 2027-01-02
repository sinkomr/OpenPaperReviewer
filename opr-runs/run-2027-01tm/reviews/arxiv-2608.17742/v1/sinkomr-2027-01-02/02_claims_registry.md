# Phase 2: Claims registry

## Group A: Growth and characterisation

### A-01
- **Text (verbatim):** "Epitaxial Fe3 Sn films were grown in a custom MBE system on c-plane sapphire substrates coated with a 5 nm thick Pt(111) buffer layer"
- **Location:** Sec. II A, p. 3
- **Type:** method
- **Tier:** 1, established recipe
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b),(c)
- **References cited for it:** [27], [33]
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-13

### A-02
- **Text (verbatim):** "the solid solution of Fe3 Sn exists as a metastable line compound over a narrow temperature range (≈ 100 K) within the Fe-Sn equilibrium phase diagram [28]"
- **Location:** Sec. II A, p. 2–3
- **Type:** citation
- **Tier:** 1, literature statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [28]
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-03
- **Text (verbatim):** "the Fe-to-Sn beam flux ratio (JFe /JSn ) was varied between 0.5 and 1.2, while the substrate heater power was varied between 3.0 and 4.7 W"
- **Location:** Sec. II A, p. 3
- **Type:** method
- **Tier:** 1, experimental conditions
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2(a), 3(b), 3(c)
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-04
- **Text (verbatim):** "The epitaxial Fe3 Sn(0002) film peak is situated adjacent to the Al2 O3 (0006) substrate peak, from which the full-width at half-maximum (FWHM) is extracted via a least-square fit"
- **Location:** Fig. 2(b) caption, p. 5
- **Type:** observation
- **Tier:** 1, routine diffraction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b)
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-05
- **Text (verbatim):** "Setting σEDS = 0.5 accounts for the intrinsic instrumental uncertainty of EDS measurements"
- **Location:** Sec. II C, p. 4
- **Type:** method
- **Tier:** 1, instrument uncertainty
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3

## Group B: Feature extraction and scoring

### B-01
- **Text (verbatim):** "we developed a suite of automated algorithms to extract physically meaningful, scalar metrics from the XRD and RHEED datasets suitable for small-data machine learning tasks"
- **Location:** Sec. II A, p. 3
- **Type:** method
- **Tier:** 1, processing pipeline
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c)–(e); code repository
- **References cited for it:** [22], [34], [35]
- **Supplementary material:** fully needed (code repository), not opened
- **Checklist items:** P-1, P-5

### B-02
- **Text (verbatim):** "This line-width is inversely proportional to the out-of-plane crystalline domain size and serves as a direct metric for structural coherence."
- **Location:** Sec. II A, p. 3
- **Type:** interpretation
- **Tier:** 1, textbook relation with conditions
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-03
- **Text (verbatim):** "smooth, two-dimensional (2D) layer-by-layer growth yields continuous streaks (low variance), whereas three-dimensional (3D) islanding produces localized transmission diffraction spots (high variance)"
- **Location:** Sec. II B, p. 3
- **Type:** method
- **Tier:** 1, standard RHEED interpretation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c),(e)
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-04
- **Text (verbatim):** "we developed a Holistic Additive Scoring framework. This maps the multi-modal characterization data onto a continuous 0–100 scale, defined by a weighted sum of the structural and chemical sub-scores"
- **Location:** Sec. II C, p. 4
- **Type:** method
- **Tier:** 2, defines the modelled quantity
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (1)–(3)
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-7

### B-05
- **Text (verbatim):** "We deliberately utilize the substrate heater power rather than the measured substrate temperature to eliminate calibration uncertainties inherent to infrared pyrometry."
- **Location:** Sec. II B, p. 3
- **Type:** method
- **Tier:** 1, design choice
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group C: Surrogate model

### C-01
- **Text (verbatim):** "Based on the lowest LOOCV mean absolute error, we selected an RF model[38] surrogate model for the AL loop."
- **Location:** Sec. II D, p. 4
- **Type:** method
- **Tier:** 2, model selection
- **Headline:** no
- **Evidence offered in the paper:** Sec. III A
- **References cited for it:** [38]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-10

### C-02
- **Text (verbatim):** "Evaluated via LOOCV on the sparse 17-iteration dataset, GPR and RF yielded seemingly comparable Mean Absolute Errors MAE ≈ 9.92 and 10.16, respectively."
- **Location:** Sec. III A, p. 5–6
- **Type:** quantity
- **Tier:** 2, central validation number
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3(b), 4(a)
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9

### C-03
- **Text (verbatim):** "GPR’s marginally lower error is a mathematical artifact of kernel collapse"
- **Location:** Sec. III A, p. 6
- **Type:** interpretation
- **Tier:** 1, visible in figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b)
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-04
- **Text (verbatim):** "the continuous radial basis function kernel of the GPR smoothed over these abrupt boundaries, flattening its predictions toward the global dataset mean."
- **Location:** Sec. III A, p. 6
- **Type:** interpretation
- **Tier:** 2, causal attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b)
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### C-05
- **Text (verbatim):** "the RF ensemble accurately mapped the underlying thermodynamic topology [blue line in Fig. 3(b)]."
- **Location:** Sec. III A, p. 6
- **Type:** interpretation
- **Tier:** 2, predictive skill of the surrogate
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3(b), 4(a)
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-9

### C-06
- **Text (verbatim):** "The data tightly clusters along the ideal 1:1 diagonal, with a global MAE of 10.16 on a 100-point scale."
- **Location:** Sec. III D, p. 6
- **Type:** observation
- **Tier:** 1, readable from figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4

### C-07
- **Text (verbatim):** "This precision is sufficient to reliably distinguish between optimal, moderate, and parasitic growth regimes under extreme data scarcity."
- **Location:** Sec. III D, p. 6
- **Type:** interpretation
- **Tier:** 2, usefulness of the model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a)
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-08
- **Text (verbatim):** "we combine a random forest surrogate model capable of capturing highly non-linear phase transitions and thermodynamics constraints of the growth process with an expected improvement function to predict optimum growth parameters."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, headline method capability
- **Headline:** yes
- **Evidence offered in the paper:** Secs. II D, III A
- **References cited for it:** [26], [29]
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-6

## Group D: Acquisition landscape and importances

### D-01
- **Text (verbatim):** "the landscape reveals a ”Plateau of Success”–a well-defined, robust thermodynamic window centered around a filament power of approx 3.6 W and a Fe:Sn atomic flux ratio of approx. 0.8"
- **Location:** Sec. III B, p. 6
- **Type:** interpretation
- **Tier:** 2, optimum window
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(c)
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6, P-12

### D-02
- **Text (verbatim):** "within this specific optimal window, the crystalline quality of Fe3 Sn thin films is robust to minor fluctuations in deposition parameters"
- **Location:** Sec. III B, p. 6
- **Type:** interpretation
- **Tier:** 2, process robustness
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-03
- **Text (verbatim):** "human involvement, based on the analysis of crystallographic and stoichiometric film data, successfully guided the growth conditions toward the Plateau of Success using 17 growth iterations only."
- **Location:** Sec. III B, p. 6
- **Type:** observation
- **Tier:** 1, history of the campaign
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-04
- **Text (verbatim):** "our active learning loop will autonomously guide subsequent experiments onto this plateau"
- **Location:** Sec. III B, p. 6
- **Type:** observation
- **Tier:** 2, outcome of the loop
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3(b), 4(a)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-05
- **Text (verbatim):** "Substrate filament power (Importance ≈ 0.41) and the initial substrate RHEED quality (0.37) dominate over the Fe/Sn flux ratio, which exerts a comparatively minor influence (0.22)."
- **Location:** Sec. III C, p. 6
- **Type:** interpretation
- **Tier:** 2, headline physical insight
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(d)
- **References cited for it:** [39]
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-11

### D-06
- **Text (verbatim):** "temperatures that are too high cause volatile Sn desorption and parasitic phase formation as well as alloying with the Pt buffer layer [33]."
- **Location:** Sec. III C, p. 6
- **Type:** citation
- **Tier:** 2, mechanism offered for the ranking
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [33]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-07
- **Text (verbatim):** "no amount of post-deposition parameter tuning can compensate for a poor starting surface."
- **Location:** Sec. III C, p. 6
- **Type:** interpretation
- **Tier:** 2, general causal statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d)
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-08
- **Text (verbatim):** "the crystalline and stoichiometric properties of the Fe3 Sn film are robust against minor stoichiometric fluctuations in the atomic beam fluxes"
- **Location:** Sec. III C, p. 6
- **Type:** interpretation
- **Tier:** 2, departs from line-compound behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d)
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8

### D-09
- **Text (verbatim):** "Figure 3(d) quantifies the relative influence of the three input parameters on the holistic film quality using Gini impurity reduction [39]."
- **Location:** Sec. III C, p. 6
- **Type:** method
- **Tier:** 1, method description
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d)
- **References cited for it:** [39]
- **Supplementary material:** not needed
- **Checklist items:** P-11

## Group E: Active-learning performance

### E-01
- **Text (verbatim):** "Within only four active learning iterations, the absolute predictive error is halved to ≈ 10%."
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2, headline performance number
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(b)
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-9, P-12

### E-02
- **Text (verbatim):** "this reflects the Expected Improvement (EI) acquisition function correctly managing the exploration-exploitation tradeoff. The algorithm deliberately probed a high-uncertainty region of the thermodynamic phase space to map uncharted growth boundaries."
- **Location:** Sec. III D, p. 7
- **Type:** interpretation
- **Tier:** 2, explains the error curve
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b)
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-03
- **Text (verbatim):** "This rapid error reduction—halved within only four iterations—proves that the RF surrogate model successfully prevents premature convergence to local optima"
- **Location:** Sec. III D, p. 7
- **Type:** interpretation
- **Tier:** 2, inference from Fig. 4(b)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b)
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-04
- **Text (verbatim):** "our active learning loop rapidly navigates a complex optimization landscape to identify an optimum growth window bounded by sharp transitions."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, headline outcome
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3(b),(c)
- **Depends on:** C-05, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8, P-12

## Group F: Framing, comparison and significance

### F-01
- **Text (verbatim):** "Here, we demonstrate an active learning protocol based on Sequential Model-Based Optimization (SMBO) designed specifically for the closed-loop MBE of such compounds."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, headline contribution
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1(b), Sec. III D
- **References cited for it:** [26]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12

### F-02
- **Text (verbatim):** "Existing approaches for ML-assisted thin film growth predominantly rely on continuous Bayesian optimization (BO) models that assume smooth parameter landscapes. Consequently, they struggle to capture the abrupt crystallographic phase boundaries"
- **Location:** Abstract
- **Type:** citation
- **Tier:** 2, motivation
- **Headline:** no
- **Evidence offered in the paper:** Sec. I
- **References cited for it:** [25]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### F-03
- **Text (verbatim):** "Existing proof-of-principle demonstrations based on BO have been restricted to structurally simple, single-element thin films (e.g., Ag or TiN)[18, 24] with typically low-dimensional optimization landscapes."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 2, novelty framing
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [18], [24]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-04
- **Text (verbatim):** "when standard GPR-based Bayesian optimization has been applied outside an active learning framework to more complex functional materials, such as perovskite oxides (e.g., SrRuO3 and SrTiO3 ), convergence typically demanded 24 to 44 experimental iterations [17, 19, 20]."
- **Location:** Sec. IV, p. 8
- **Type:** comparison
- **Tier:** 2, basis of benchmark claim
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [17], [19], [20]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### F-05
- **Text (verbatim):** "The performance of this RF-driven active learning framework sets a new benchmark for data-efficient optimization of complex materials within closed-loop synthesis."
- **Location:** Sec. IV, p. 8
- **Type:** significance
- **Tier:** 3, claims to exceed state of the art
- **Headline:** yes
- **Evidence offered in the paper:** Sec. III D
- **References cited for it:** [17]–[20]
- **Depends on:** E-01, C-05, F-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-6, P-12

### F-06
- **Text (verbatim):** "This data-efficient framework paves the way for the autonomous discovery and thin-film synthesis of functional quantum materials."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1, outlook
- **Headline:** no
- **Evidence offered in the paper:** none
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-07
- **Text (verbatim):** "all data and custom Python algorithms developed for this workflow have been open-sourced."
- **Location:** Data and code availability, p. 8–9
- **Type:** method
- **Tier:** 1, availability
- **Headline:** no
- **Evidence offered in the paper:** repository link
- **Supplementary material:** fully needed (code repository), not opened
- **Checklist items:** P-1

### F-08
- **Text (verbatim):** "Using a small initial training set of fewer than twenty growth iterations"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, dataset size
- **Headline:** yes
- **Evidence offered in the paper:** Sec. II A
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The integration of machine learning…" | F-06 (outlook framing) |
| Abstract 2: "For precise thin-film deposition…" | F-06 (background motivation) |
| Abstract 3–4: "Existing approaches…" | F-02 |
| Abstract 5: "Here, we demonstrate…" | F-01 |
| Abstract 6: "To overcome the limitations…" | C-08 |
| Abstract 7: "We apply this combined SMBO…" | A-01, A-02, F-01 |
| Abstract 8: "Using a small initial training set…" | F-08, E-04 |
| Abstract 9: "Within only four…" | E-01 |
| Abstract 10: "This data-efficient framework…" | F-06 |
| Sec. IV: "The performance of this RF-driven…" | F-05 |
| Sec. IV: "While existing proof-of-principle…" | F-03, F-04 |
| Sec. IV: "This rapid convergence validates…" | E-03, F-05 |
| Sec. IV: "In conclusion, we have demonstrated…" | F-01, F-05 |
| Sec. IV: "By replacing the continuous surrogate…" | C-08, E-04 |
| Sec. IV: "Guided by an Expected Improvement…" | D-01, E-01 |
| Sec. IV: "Furthermore, the random forest…" | D-05 |
| Sec. IV: "Looking forward…" and after | outlook, no claim (F-06) |
| Data and code availability | F-07 |

## Reading list

References 17, 18, 19, 20, 24, 28, 33, and 27, 39 for method support.
