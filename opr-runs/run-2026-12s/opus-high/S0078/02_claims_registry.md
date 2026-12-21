# Phase 2: Claims registry

47 claims in five groups. Page numbers are PDF pages; SI pages are given as "SI p. n" (PDF p. 37 + n).

## Group A: Clustering and the functional state space

### A-01
- **Text (verbatim):** "50,000 individual I –V characteristics were analyzed using self-organizing maps (SOMs), yielding 1,156 representative variability clusters"
- **Location:** Sec. II A, p. 6
- **Type:** method
- **Tier:** 1, standard unsupervised clustering
- **Headline:** no
- **Evidence offered in the paper:** Sec. V B, Table I, Fig. 4a
- **Supplementary material:** partly needed (Fig. S1), available
- **Checklist items:** P-9, P-16

### A-02
- **Text (verbatim):** "The resulting U-matrix (inter-neuron distance map; Figure 4 a) reveals a highly structured functional state space, in which contiguous low distance regions (bright) correspond to related switching responses, while pronounced high distance boundaries (dark) separate functionally distinct behavioral domains."
- **Location:** Sec. II A, p. 7, Fig. 4a
- **Type:** observation
- **Tier:** 1, a description of a standard SOM output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a, Fig. S1
- **Supplementary material:** partly needed, available
- **Checklist items:** P-18

### A-03
- **Text (verbatim):** "Hierarchical aggregation of this state space further condenses the observed variability into seven emergent switching regimes (Figure 4 b), each defined by distinct electrical response classes."
- **Location:** Sec. II A, p. 7; Sec. V B, p. 22
- **Type:** method
- **Tier:** 2, the regime taxonomy is new and every later step uses it
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, 4c; p. 22 ("guided by feature engineering")
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-24

### A-04
- **Text (verbatim):** "with mean percentage deviations of 16.5 % (experiment-centroid) and 17.1 % (simulation-centroid), supporting both the statistical robustness and physical interpretability of the derived regime taxonomy."
- **Location:** Sec. II A, pp. 7–8, Fig. 4c
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c; the metric is not defined
- **References cited for it:** [32]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17

### A-05
- **Text (verbatim):** "indicating that device variability is governed not by strictly discrete categories, but by a continuous stochastic functional landscape with manifold-like organization around a finite set of emergent switching regimes."
- **Location:** Sec. II A, p. 8; abstract S4 ("Data-driven clustering reveals a continuous functional state space composed of operational switching types"); Sec. III p. 17
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a (transition zones with mixed characteristics)
- **Depends on:** A-02, A-03
- **Supplementary material:** partly needed (Fig. S1), available
- **Checklist items:** P-11, P-24, P-12

### A-06
- **Text (verbatim):** "capacitive-like switching remains strongly segregated by pronounced topological boundaries (i.e., high mean distance in Figure 4 a), identifying it as a fundamentally distinct operational regime, with leakage behavior constituting its primary transitional interface."
- **Location:** Sec. II A, p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a, 4b
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

### A-07
- **Text (verbatim):** "The final model converged to nneurons = 1156, consistent with the commonly used heuristic nneurons ≈ 5 ndata for SOM-based representations."
- **Location:** Sec. V B, p. 22, Table I
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Supplementary material:** not needed
- **Checklist items:** P-17

## Group B: Process-to-yield mapping

### B-01
- **Text (verbatim):** "The high dimensional process parameter space is reduced via a sensitivity analysis (cf. Section V B), which identifies the three most influential variables governing device variability: radial device position on the wafer rwafer , sputtering power PSiOx and deposition time tSiOx ."
- **Location:** Sec. II B, p. 8; Fig. 9, p. 24
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9, Table II
- **Depends on:** B-08
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-20, P-21, P-25

### B-02
- **Text (verbatim):** "As shown in Figure 5, cluster yield distributions reveal a pronounced dependence on wafer position and deposition conditions."
- **Location:** Sec. II B, p. 8, Fig. 5
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** B-08
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-20, P-21

### B-03
- **Text (verbatim):** "Notably, substantial device variability persists both within and across wafers at identical nominal process settings, as further illustrated by representative spatial cluster distributions in the Supporting Information."
- **Location:** Sec. II B, p. 8; Fig. S2
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2
- **Supplementary material:** fully needed, available
- **Checklist items:** P-10, P-22

### B-04
- **Text (verbatim):** "The pronounced within-wafer variability indicates a substantial stochastic contribution to the switching behavior."
- **Location:** Sec. II B, p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2
- **Depends on:** B-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-13

### B-05
- **Text (verbatim):** "Resistive device fractions decrease systematically with increasing deposition time across all conditions."
- **Location:** Sec. II B, p. 8, Fig. 5
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** B-08
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18, P-21

### B-06
- **Text (verbatim):** "increasing deposition time shifts device populations toward capacitive regimes at 125 W, but toward memristive regimes at 200 W, revealing a power induced inversion of dominant switching pathways."
- **Location:** Sec. II B, pp. 8–9, Fig. 5
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** B-08
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18, P-21

### B-07
- **Text (verbatim):** "Together, these observations indicate that process conditions do not deterministically define individual switching states, but instead govern the statistical occupation of distinct device state populations"
- **Location:** Sec. II B, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5, S2
- **Depends on:** B-02, B-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-13

### B-08
- **Text (verbatim):** "The relative ratio between cluster-specific (P : R8 → R7 ) and total (Ptotal : R8 → R) sampling densities defines the corresponding device yield Ydevice (x) = P (x)/Ptotal (x), independent of direct sampling density variations. Remaining indirect sampling effects are therefore limited primarily to local resolution accuracy."
- **Location:** Sec. V B, p. 23
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-20, P-21, P-25

### B-09
- **Text (verbatim):** "Consistent with the optimized KDE bandwidths, only weak sensitivity with respect to FAr /FO2 was observed within the investigated process window."
- **Location:** Sec. V B, p. 25, Fig. 9
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9, Table II
- **Depends on:** B-08
- **Supplementary material:** not needed
- **Checklist items:** P-16

## Group C: Inverse modelling and the latent descriptor

### C-01
- **Text (verbatim):** "each switching regime is assigned a corresponding effective internal defect-state representation retrieved from device-level simulations by reconstructing corresponding I−V characteristics."
- **Location:** Sec. II B, p. 9; Sec. V B pp. 25–26
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c (black curves); details deferred to [32]
- **References cited for it:** [32], [60]
- **Depends on:** A-03
- **Supplementary material:** not needed (external reference)
- **Checklist items:** P-7, P-26

### C-02
- **Text (verbatim):** "Figure 6 a) reveals a correlation between Cu density nCu and oxygen vacancy density nVO across the seven regimes"
- **Location:** Sec. II B, p. 9, Fig. 6a
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a
- **References cited for it:** [32]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-26

### C-03
- **Text (verbatim):** "indicating that both quantities are not independent descriptors but instead arise from a shared underlying defect state trajectory."
- **Location:** Sec. II B, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a, Eq. (1)
- **References cited for it:** [32]
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-26

### C-04
- **Text (verbatim):** "With a relative error of 2.53 %, the coefficients were determined to equal nmax Cu = 0.50 nm−3 , k = 32.7 nm3 and nmin VO = 0.02 nm−3 ."
- **Location:** Sec. II B, p. 9, Eq. (1)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1), Fig. 6a
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17

### C-05
- **Text (verbatim):** "inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology."
- **Location:** Abstract S4; Sec. III p. 17
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6a, Eq. (1), Sec. II C (MD)
- **References cited for it:** [32], [41]
- **Depends on:** C-01, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-26

### C-06
- **Text (verbatim):** "This latent descriptor is strongly coupled to both Cu redistribution and electrical response"
- **Location:** Abstract S5 (Cu part); Sec. III p. 17 ("The observed saturated exponential coupling between this effective defect state and copper density suggests a defect-enabled but self-limiting redistribution process")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6a, Eq. (1)
- **References cited for it:** [31], [45]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-13, P-26
- Note: this abstract sentence bundles two assertions. C-06 is judged on the Cu-redistribution part; C-07 on the electrical-response part.

### C-07
- **Text (verbatim):** "linking otherwise hidden material properties to observable device characteristics."
- **Location:** Abstract S5 (electrical-response part, continuing "This latent descriptor is strongly coupled to both Cu redistribution and electrical response")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4c, 6
- **References cited for it:** [32]
- **Depends on:** C-01, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-26

### C-08
- **Text (verbatim):** "By weighting the regime-specific defect states (densities) with the experimentally observed cluster yield distributions, an ensemble averaged defect state expectation value is obtained for each process condition."
- **Location:** Sec. II B, pp. 9–10, Fig. 6b
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Depends on:** C-01, B-08
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-17

### C-09
- **Text (verbatim):** "In both power regimes, defect densities remain comparatively low and of similar magnitude within the wafer center (approximately rwafer ≲ 20–25 mm), indicating a robust low defect process window largely independent of deposition conditions."
- **Location:** Sec. II B, pp. 10–11, Fig. 6b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-18

### C-10
- **Text (verbatim):** "This radial defect-density trend is consistent with the observed distribution of switching types"
- **Location:** Sec. II B, p. 11
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5, 6b
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-11
- **Text (verbatim):** "At lower power, that is 125 W, the radial defect increase emerges earlier (approximately 20 mm), exhibits a steeper nonlinear rise, and reaches substantially higher edge defect densities than at 200 W, where comparable amplification is shifted to larger radii (approximately 35 mm)"
- **Location:** Sec. II B, p. 11, Fig. 6b; restated Sec. III p. 16 and Sec. IV p. 18
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18, P-21

## Group D: Forward modelling (plasma and MD)

### D-01
- **Text (verbatim):** "The central wafer region (up to 20 mm radius) exhibits approximately constant SiOx stoichiometry of 1.7, beyond which oxygen content decreases progressively toward the wafer edge to 1.25."
- **Location:** Sec. II C, pp. 11–12, Fig. 7a
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-27

### D-02
- **Text (verbatim):** "Figure 7 b) depicts the Ar+ ion flux, which remains approximately constant near the wafer center (up to 20 mm radius) and from thereon decreases linearly to zero toward the outer edge."
- **Location:** Sec. II C, p. 12, Fig. 7b, 7c
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-03
- **Text (verbatim):** "In contrast, the simulated Ar+ ion flux and the SiOx stoichiometry represent more direct or relative quantities and are therefore expected to be substantially less sensitive to such cumulative uncertainty propagation."
- **Location:** Sec. II C, p. 13
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-27

### D-04
- **Text (verbatim):** "These electron processes are unlikely to constitute the primary origin of the observed structural modifications, although they may contribute to short-lived local relaxation processes."
- **Location:** Sec. II C, p. 13; SI pp. 4–6, Fig. S5
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5, SI S2.1
- **Supplementary material:** fully needed, available
- **Checklist items:** P-8

### D-05
- **Text (verbatim):** "Figure 8 a) reveals that silicon dangling bonds (DBs), non-bridging oxygen defects (NBOs), and oxygen vacancies VO occupy systematically distinct density scales, approximately separated by one order of magnitude each."
- **Location:** Sec. II C, pp. 13–14, Fig. 8a
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### D-06
- **Text (verbatim):** "the comparable range of oxygen vacancy densities obtained from MD and effectively derived from the device simulation ensembles in the previous Section II B provides qualitative cross-scale consistency"
- **Location:** Sec. II C, p. 14
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6, 8a
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-13

### D-07
- **Text (verbatim):** "As shown in Figure 8 b), the Si-Si to Si-O bond ratio identifies a stoichiometry driven topological transition near x ≈ 1.7, separating two distinct atomistic defect formation regimes."
- **Location:** Sec. II C, p. 14, Fig. 8b
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8b
- **References cited for it:** [37]
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-28

### D-08
- **Text (verbatim):** "For SiO2 -like compositions, the simulated mass density (Figure 8 c) and residual stress (between −53.48 MPa and −456.45 MPa; Supplementary Information) remain within experimentally reported ranges for ion-assisted sputtered silica"
- **Location:** Sec. II C, p. 15; Fig. 8c, Fig. S7, SI p. 10
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8c, Fig. S7
- **References cited for it:** [38], [39]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-15

### D-09
- **Text (verbatim):** "These distinct formation mechanisms provide the atomistic basis for the previously reconstructed defect state landscapes and their process-dependent functional variability."
- **Location:** Sec. II C, p. 15; Sec. IV p. 18 ("providing a physical origin for the reconstructed defect-state landscape")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 6b, 7, 8
- **Depends on:** C-08, D-01, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-13, P-27, P-28

### D-10
- **Text (verbatim):** "Ar ions were inserted at random lateral positions with an impact energy of approximately 35 eV, based on the plasma simulations introduced in the preceding section."
- **Location:** Sec. V C, pp. 28–29; Fig. 8 caption
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7c
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-28

## Group E: Synthesis, interpretation and significance

### E-01
- **Text (verbatim):** "Here, we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality in sputtered SiOx /Cu/SiOx -based systems."
- **Location:** Abstract S2; Sec. IV p. 18
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Secs. II A–C
- **Depends on:** C-05, D-09
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### E-02
- **Text (verbatim):** "we show that device behavior does not emerge from deterministic process-to-performance mappings, but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence."
- **Location:** Abstract S3; Sec. III p. 16; Sec. IV p. 18
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, 6, 7, 8, S2
- **Depends on:** B-04, B-07, D-09
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-12, P-13

### E-03
- **Text (verbatim):** "Across these scales, wafer position emerges as the dominant source of systematic variability"
- **Location:** Sec. IV, p. 18; Sec. III p. 16; Sec. II B p. 10
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, 9
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-21

### E-04
- **Text (verbatim):** "through plasma-induced gradients in SiOx stoichiometry and the ion-to-deposited-particle ratio"
- **Location:** Sec. IV, p. 18 (continuing E-03); Sec. III p. 16
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7, Fig. 8
- **References cited for it:** [12], [14], [24], [42]
- **Depends on:** D-01, D-03, D-09
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13, P-27

### E-05
- **Text (verbatim):** "Furthermore, macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains, providing a physical explanation for the pronounced variability of large-area devices."
- **Location:** Abstract S6; Sec. III p. 17
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** asserted; Sec. III argument
- **References cited for it:** [31], [32], [46]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13

### E-06
- **Text (verbatim):** "Given that the lateral dimensions of the investigated devices exceed plausible defect-correlation lengths by several orders of magnitude"
- **Location:** Sec. III, p. 17
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-07
- **Text (verbatim):** "The weak dependence on device area within the investigated 100–2500 µm2 range suggests that even the smallest studied geometries remain above characteristic defect-correlation scales [31]."
- **Location:** Sec. III, p. 18
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9 (A_device sensitivity)
- **References cited for it:** [31]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-08
- **Text (verbatim):** "whereas scaling toward smaller active volumes is expected to reduce ensemble averaging and promote more deterministic functional specialization."
- **Location:** Sec. III, p. 18
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-09
- **Text (verbatim):** "These findings shift the perspective from deterministic defect engineering toward probabilistic defect-state design and establish a physically grounded framework for understanding and controlling functional variability"
- **Location:** Abstract S7; Sec. IV p. 19
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** whole paper
- **Depends on:** E-01, E-02, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### E-10
- **Text (verbatim):** "Previous studies on Cu-embedded SiOx memristive device demonstrated promising analog switching characteristics and revealed pronounced time- and temperature-dependent Cu redistribution and clustering phenomena (i.e., pancake-like Cu particles with diameters of the order of 100 nm)"
- **Location:** Sec. I, p. 4
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [31]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract S1: "Resistive switching in oxide-based devices is widely governed…" | background; motivates E-01 |
| Abstract S2: "Here, we establish a multiscale framework…" | E-01 |
| Abstract S3: "By combining large-scale statistical analysis…" | A-01, E-02, B-07 |
| Abstract S4: "Data-driven clustering reveals a continuous functional state space…" | A-03, A-05, C-01, C-05 |
| Abstract S5: "This latent descriptor is strongly coupled…" | C-06, C-07 |
| Abstract S6: "Furthermore, macroscopic switching behavior is argued…" | E-05, E-06, E-07 |
| Abstract S7: "These findings shift the perspective…" | E-09 |
| Conclusion p. 18: "This work establishes a multiscale framework…" | E-01 |
| Conclusion p. 18: "By combining complementary reverse- and forward-engineering approaches, we show…" | E-02 |
| Conclusion p. 18: "Central to this framework is an effective latent defect-state description…" | C-05, C-06 |
| Conclusion p. 18: "Across these scales, wafer position emerges as the dominant source…" | E-03, E-04, B-01, C-11 |
| Conclusion p. 18: "Atomistic simulations reveal a stoichiometry-dependent transition…" | D-07, D-09 |
| Conclusion pp. 18–19: "At the device scale, spatial integration across heterogeneous local states…" | E-05 |
| Conclusion p. 19: "More broadly, these findings shift the perspective…" | E-09 |
| Conclusion p. 19: "This provides a unified basis…" | E-09 |
| Discussion p. 18: "From an engineering perspective… best achieved not by targeting individual defect species…" | E-09 |
| Discussion p. 18: "More broadly, deposition strategies, such as atomic layer deposition…" | not registered: a suggestion, not a result |

## Reading list for Phase 4

- [32] Yarragolla et al., arXiv:2609.10799: main outside support for C-01 to C-07 (source of the per-regime parameter sets).
- [31] Lamprecht et al., Adv. Funct. Mater. 36, e77024 (2026): sole support for E-07 and E-10, cited for C-06.
- [30] Lamprecht et al., Adv. Eng. Mater. 27, 2401824 (2025): bears on the alternative explanations for E-04.
- Mráz & Schneider, J. Appl. Phys. 100, 023503 (2006): brought in by this review as an alternative for E-04.
