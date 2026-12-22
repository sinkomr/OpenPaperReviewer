# Phase 2: Claims registry

64 claims in seven groups (A 7, B 10, C 10, D 12, E 3, F 9, G 13). Quotes follow the paper's PDF text; ellipses mark trims.

## Group A: Sample, structure and composition

### A-01
- **Text (verbatim):** "The excellent agreement between the observed and calculated patterns confirms the formation of a single-phase compound."
- **Location:** Sec. III A, p. 3; Fig. 1(a)
- **Type:** interpretation
- **Tier:** 1, routine phase identification by XRD
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a) upper panel (Rietveld fit and difference curve)
- **References cited for it:** [21]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-15

### A-02
- **Text (verbatim):** "The refinement reveals that FeRuMnGe crystallizes in the LiMgPdSn-type structure with space group F 43m (No. 216) and lattice parameter ∼ 5.898(5) Å."
- **Location:** Sec. III A, p. 3
- **Type:** quantity
- **Tier:** 1, standard structural refinement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

### A-03
- **Text (verbatim):** "In the present case, the (111) superlattice reflection is absent, whereas the (200) reflection is clearly visible, as shown in the inset of Fig. 1(a)."
- **Location:** Sec. III A, p. 4; Fig. 1(a) inset
- **Type:** observation
- **Tier:** 1, direct reading of a diffraction pattern
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a) upper panel and inset
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-19

### A-04
- **Text (verbatim):** "X-ray diffraction reveals B2-type antisite disorder, where Fe–Ru and Mn–Ge intermix."
- **Location:** Abstract, p. 1; Sec. III A, p. 4; Conclusion, p. 12
- **Type:** interpretation
- **Tier:** 2, a specific site-mixing assignment from superlattice reflections
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1(a); Eqs. (1)–(3)
- **References cited for it:** [12]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-19

### A-05
- **Text (verbatim):** "for 50% B2 disorder, the (111) peak nearly disappears while the (200) reflection remains visible, closely matching the experimental PXRD pattern. This suggests that FeRuMnGe possesses a substantial degree of B2-type disorder involving Fe–Ru and Mn–Ge site intermixing."
- **Location:** Sec. III A, p. 4; Fig. 1(a) lower panel
- **Type:** comparison
- **Tier:** 2, a degree of disorder from simulation matching
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a) lower panel (VESTA simulations, 25% and 50%)
- **References cited for it:** [26], [12]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-19

### A-06
- **Text (verbatim):** "The results (as shown in Fig. 1(d)) confirm that the sample is nearly stoichiometric, with a marginal excess of Mn that lies within the permissible experimental error."
- **Location:** Sec. III A, p. 4; Fig. 1(d)
- **Type:** observation
- **Tier:** 1, routine EDX composition
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(d) EDX table
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8

### A-07
- **Text (verbatim):** "Total-energy calculations reveal that the Type-YI ordered arrangement is the ground-state configuration of FeRuMnGe. Moreover, the lattice parameter for the Type-YI configuration is 5.88 Å, which aligns remarkably well with our experimentally measured value of 5.89 Å."
- **Location:** Sec. III B.1, p. 4; SI Table S1, p. 17
- **Type:** model
- **Tier:** 1, standard DFT comparison of three ordered variants
- **Headline:** no
- **Evidence offered in the paper:** SI Table S1, Table S2
- **Supplementary material:** partly needed; available
- **Checklist items:** P-12

## Group B: Electronic structure and exchange (DFT)

### B-01
- **Text (verbatim):** "...which exhibits nearly half-metallic behavior for ordered structure, characterized by a metallic spin-up channel and a semiconducting spin-down channel."
- **Location:** Sec. III B.1, p. 4; Fig. 2(a–c)
- **Type:** model
- **Tier:** 1, DFT band structure of an ordered Heusler compound
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a–c)
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "The introduction of disorder thus destroys the half-metallic nature and drives a transition to a metallic state."
- **Location:** Sec. III B.1, p. 4; Fig. 2(d–f); Abstract ("drives the system from half-metallic to metallic"); Conclusion, p. 12
- **Type:** model
- **Tier:** 2, a disorder-driven change of electronic state from a supercell calculation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(d–f); SI Fig. S3
- **Depends on:** B-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-24

### B-03
- **Text (verbatim):** "The corresponding DOS reveals that increasing disorder leads to a gradual transition from a nearly half-metallic state to a fully metallic state."
- **Location:** Sec. III B.1, p. 4; SI Fig. S3, SI p. 18
- **Type:** model
- **Tier:** 2, trend across disorder levels
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. S3 (Fe–Ru and Fe–Mn swaps, 25% and 50%)
- **Supplementary material:** fully needed; available
- **Checklist items:** P-12, P-24

### B-04
- **Text (verbatim):** "For the ordered phase [Fig. 3(a)], the total exchange interactions exhibit competing ferromagnetic (FM) and antiferromagnetic (AFM) couplings among the first few nearest neighbors. However, the FM contributions dominate, resulting in an overall ferromagnetic behavior."
- **Location:** Sec. III B.2, p. 4; Fig. 3(a)
- **Type:** model
- **Tier:** 1, reading of computed exchange constants
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a–c)
- **References cited for it:** [25]
- **Supplementary material:** not needed
- **Checklist items:** P-25

### B-05
- **Text (verbatim):** "In the disordered phase [Fig. 3(d–f)], the overall magnitude of the exchange interactions is enhanced compared to the ordered structure."
- **Location:** Sec. III B.2, p. 5; Fig. 3
- **Type:** comparison
- **Tier:** 2, comparison between two computed structures
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a) vs 3(d)
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-24

### B-06
- **Text (verbatim):** "The total exchange [Fig. 3(d)] remains predominantly positive, indicating stronger ferromagnetic ordering."
- **Location:** Sec. III B.2, p. 5; Fig. 3(d)
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d)
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-07
- **Text (verbatim):** "The oscillatory nature of Jij with distance, together with its gradual decay, suggests the presence of longrange exchange mediated by conduction electrons, consistent with RKKY-type interactions."
- **Location:** Sec. III B.2, p. 5; Fig. 3
- **Type:** interpretation
- **Tier:** 1, a common reading of Jij(r) in metallic Heusler compounds
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **References cited for it:** [18]
- **Supplementary material:** not needed

### B-08
- **Text (verbatim):** "In contrast, the Mn–Mn interactions in the disordered structure [Fig. 3(f)] exhibit stronger competition between FM and AFM couplings. ... This enhanced competition reflects increased magnetic frustration in the disordered lattice."
- **Location:** Sec. III B.2, p. 5; Fig. 3(c,f)
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c) vs 3(f)
- **Supplementary material:** not needed
- **Checklist items:** P-24

### B-09
- **Text (verbatim):** "Theoretical calculations show that such disorder modifies exchange interactions, leading to competing ferromagnetic and antiferromagnetic couplings"
- **Location:** Abstract, p. 1; Conclusion, p. 12
- **Type:** model
- **Tier:** 2, a causal statement from DFT about disorder
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** B-04, B-05, B-08, B-10
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-24

### B-10
- **Text (verbatim):** "To investigate the effect of lattice disorder, B2 type antisite disorder of 25% and 50% was introduced, with the 50% swapping configuration is consistent with the experimental observations."
- **Location:** Sec. III B.1, p. 4; SI pp. 17–20
- **Type:** method
- **Tier:** 2, choice of computational disorder model as representative of the sample
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a) comparison; SI Figs. S2–S5
- **Depends on:** A-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-12, P-24

## Group C: dc magnetization and heat capacity

### C-01
- **Text (verbatim):** "A clear separation between the ZFC and FC curves is observed below the temperature ≃ 75 K."
- **Location:** Sec. III C, p. 5; Fig. 4(a); Conclusion, p. 12
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a) and inset
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### C-02
- **Text (verbatim):** "Similar suppression of bifurcation is observed in our case for increase in field from 0.1 T to 1 T."
- **Location:** Sec. III C, p. 6; Fig. 4(a,b)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a,b)
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "...indicating the onset of spin freezing."
- **Location:** Conclusion, p. 12 (full sentence: "DC magnetization measurements show clear irreversibility between the FC and ZFC curves below ∼ 75 K, indicating the onset of spin freezing."); Sec. III C, p. 5
- **Type:** interpretation
- **Tier:** 2, attribution of irreversibility in a ferromagnet to freezing
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a)
- **References cited for it:** [17], [28]–[33]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-23

### C-04
- **Text (verbatim):** "Additionally, the FC χ(T ) shows a convex curvature below TC , which is often considered an indicator of competing magnetic interactions [34–39]. These experimental indications can be seen as consequence of competing AFM and FM exchange, as supported by theoretical investigation."
- **Location:** Sec. III C, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a,b); Fig. 3
- **References cited for it:** [34]–[39]
- **Depends on:** B-09
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-05
- **Text (verbatim):** "The compound exhibits an enhanced magnetic response below ∼ 161 K"
- **Location:** Abstract, p. 1; Sec. III C, pp. 6–7 ("TC ≃ 161 K"); Table I
- **Type:** quantity
- **Tier:** 1, a transition temperature from dM/dT
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(a,b), inset of Fig. 4(b); Fig. 7(e)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

### C-06
- **Text (verbatim):** "The extracted value of µeff is approximately 5.45 µB /f.u., while the Weiss temperature is θP ≃ 203 K. The positive θP indicates dominant ferromagnetic interactions"
- **Location:** Sec. III C, p. 7; Fig. 4(c); Table I
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c); Eq. (5)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13, P-16

### C-07
- **Text (verbatim):** "However, a noticeable deviation from linearity appears below approximately 225 K, which is significantly higher than the TC ≃ 161 K. Such deviations from CW model are indicative of short-range spin correlations, a characteristic feature of systems with competing interactions [9, 29]."
- **Location:** Sec. III C, p. 7; Fig. 4(c)
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c)
- **References cited for it:** [9], [29]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-08
- **Text (verbatim):** "Although long-range magnetic ordering is evident from the dc magnetic data at TC ∼ 161 K, no distinct λ-type anomaly is observed in the heat capacity. This may occur when the magnetic contribution is weak and masked by the dominant lattice contribution."
- **Location:** Sec. III C, p. 7; Fig. 4(d); SI p. 18–19
- **Type:** interpretation
- **Tier:** 2, long-range order inferred from bulk magnetization only
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a,b,d); Fig. 7(e)
- **Supplementary material:** partly needed; available (SI text; the SI heat-capacity figure is missing)
- **Checklist items:** P-10, P-12

### C-09
- **Text (verbatim):** "At the characteristic freezing temperature, Tf ∼ 71 K, the Cp (T ) data likewise show no discernible anomaly, consistent with the short-range magnetic correlations associated with the glassy state."
- **Location:** Sec. III C, p. 7; Fig. 4(d)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(d)
- **References cited for it:** [41]–[43]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-8

### C-10
- **Text (verbatim):** "Virgin M –H curves further demonstrate enduring spin correlations above TC , eliminating the possibility of a simple paramagnetic state. According to Banerjee’s criterion [57], the positive slope of the Arrott plot confirms a second-order phase transition."
- **Location:** Sec. III F, p. 10; Fig. 7(d,e)
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(d,e)
- **References cited for it:** [57]
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group D: ac susceptibility and glassy dynamics

### D-01
- **Text (verbatim):** "Significantly, the peak of χ′′ consistently moves to a higher temperature as frequency increases, along with a decrease in the total response amplitude."
- **Location:** Sec. III D, p. 8; Fig. 5(b)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a,b)
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-18, P-20

### D-02
- **Text (verbatim):** "A significant peak is noted at approximately 72.5 K, as illustrated in [Fig. 5(b)], aligning with the dc-magnetization investigations."
- **Location:** Sec. III D, p. 8; Table I; Conclusion ("around ∼ 72.5 K")
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(b); Fig. 4(a)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12, P-20

### D-03
- **Text (verbatim):** "For FeRuMnGe, S is determined to be 0.006 (assessed between 97 Hz and 6771 Hz)"
- **Location:** Sec. III D, p. 8; Eq. (6); Table I
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(b,d)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13, P-20

### D-04
- **Text (verbatim):** "...situating it at the boundary between canonical spin-glass and cluster-glass phases [30, 48–50]."
- **Location:** Sec. III D, p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** S = 0.006; comparison ranges from [47]
- **References cited for it:** [30], [47]–[50]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-20

### D-05
- **Text (verbatim):** "As illustrated in Fig. 5(c), the analysis of the experimental data results in zν ′ = 2.17 ± 0.84 and τ0 ≈ 10−9 s."
- **Location:** Sec. III D, p. 8; Eq. (7)–(8); Fig. 5(c); Table I
- **Type:** quantity
- **Tier:** 2, fit parameters of a three-parameter scaling law
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(c); Tg ≈ 71.7 K (p. 8)
- **References cited for it:** [51], [52]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-16, P-18, P-21

### D-06
- **Text (verbatim):** "The derived τ0 ≃ 10−9 s thus signifies the existence of interacting spin clusters and implies considerable magnetic clustering within the system."
- **Location:** Sec. III D, p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** D-05 compared with ranges from [51]–[54]
- **References cited for it:** [51]–[54]
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-21

### D-07
- **Text (verbatim):** "Nevertheless, the fitting produces non-physical values for ln ν and Ea /kB , suggesting that the Arrhenius model is inapplicable in this instance (plot is not shown)."
- **Location:** Sec. III D, pp. 8–9; Eq. (9)
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (plot not shown)
- **References cited for it:** [30]
- **Supplementary material:** not needed
- **Checklist items:** P-2

### D-08
- **Text (verbatim):** "From the linear fit, the parameters are found to be Ea /kB = 0.49 ± 0.07 K and T0 = 75 ± 0.6 K."
- **Location:** Sec. III D, p. 9; Eqs. (10)–(11); Fig. 5(d); Table I
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(d)
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13, P-14, P-22

### D-09
- **Text (verbatim):** "In the present case, T0 is approximately ∼ 150Ea /kB , placing the system in the strong interaction regime and suggesting significant coupling among spin clusters [55]."
- **Location:** Sec. III D, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** D-08
- **References cited for it:** [55]
- **Depends on:** D-08
- **Supplementary material:** not needed
- **Checklist items:** P-22

### D-10
- **Text (verbatim):** "Further support is obtained from the Tholence criterion, (Tf −T0 )/T0 , which serves as a measure of glassiness [56]. The calculated value of ≃ 0.002 is consistent with those reported for cluster-glass systems [34, 56]."
- **Location:** Sec. III D, p. 9
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** D-08 and Tf
- **References cited for it:** [34], [56]
- **Depends on:** D-08
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13

### D-11
- **Text (verbatim):** "Based on this comprehensive analysis, FeRuMnGe can be classified as a cluster glass system."
- **Location:** Sec. III D, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** D-03 to D-10
- **Depends on:** D-04, D-06, D-09, D-10
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-23

### D-12
- **Text (verbatim):** "Analysis using the critical power law and Vogel–Fulcher model yields a relaxation time of ∼ 10−9 s, confirming the cluster-glass nature of FeRuMnGe with strong inter-cluster interactions."
- **Location:** Conclusion, p. 12
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(c,d); Table I
- **Depends on:** D-05, D-06, D-08, D-09
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-21, P-22

## Group E: Magnetic relaxation

### E-01
- **Text (verbatim):** "The sample was zero-field cooled from 300 K to the respective temperatures of 10 K and 40 K, followed by a wait time of 106 s (tw ), after which a magnetic field of 10 Oe was applied."
- **Location:** Sec. III E, p. 9; Fig. 6 caption, p. 8 (the PDF shows 10⁶ s; the text extraction loses the superscript)
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-5, P-12, P-14

### E-02
- **Text (verbatim):** "The fitting yields β = 0.20 ± 0.01 and 0.12 ± 0.01, and τr = 153 s and 1.36 s for 10 K and 40 K, respectively"
- **Location:** Sec. III E, p. 9; Fig. 6; Eq. (12)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(a,b)
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### E-03
- **Text (verbatim):** "The non-exponential nature of the relaxation, along with the strong temperature dependence of τr , further supports the presence of magnetic frustration and multiple metastable states, consistent with glassy magnetic behavior in FeRuMnGe."
- **Location:** Sec. III E, p. 9; Conclusion ("The glassy behavior is further corroborated by magnetic relaxation measurements.")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **References cited for it:** [12], [35]
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-23

## Group F: Moments and isothermal magnetization

### F-01
- **Text (verbatim):** "Mn atoms maintain robust and dominant magnetic moments across all configurations, whereas Fe undergoes a transition from weak antiparallel moments in the ordered phase to strong ferromagnetic moments upon the introduction of 50% disorder."
- **Location:** Sec. III F, p. 9; Fig. 7(a); SI Table S2, Fig. S4
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(a); SI Table S2; SI Fig. S4
- **Supplementary material:** partly needed; available
- **Checklist items:** P-12

### F-02
- **Text (verbatim):** "For FeRuMnGe, the calculated magnetic moment for the ordered structure is ∼ 2.96 µB /f.u., whereas the disordered configuration exhibits an enhanced value of ∼ 5.77 µB /f.u."
- **Location:** Sec. III F, p. 9; Fig. 7(a); SI Table S2
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(a); SI Table S2
- **Supplementary material:** partly needed; available
- **Checklist items:** P-12, P-24

### F-03
- **Text (verbatim):** "The maximum magnetization reaches ∼ 1.64 µB /f.u. at 5 T"
- **Location:** Sec. III F, p. 9; Abstract; Table I
- **Type:** quantity
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7(b)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-13, P-14

### F-04
- **Text (verbatim):** "...which is significantly higher than that reported for the Ga- and Si-based counterparts [9, 12]."
- **Location:** Sec. III F, p. 9; Table I; Sec. G item 2, p. 11; Intro, p. 2 ("exhibits a notable enhancement in the magnetic response compared to FeRuMnZ (Z = Ga, Si)")
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **References cited for it:** [9], [12]
- **Depends on:** F-03
- **Supplementary material:** not needed

### F-05
- **Text (verbatim):** "The compound exhibits a coercivity of ∼ 400 Oe, indicating soft ferromagnetic character, and this value is relatively smaller than those observed for the Siand Ga-based sister compounds."
- **Location:** Sec. III F, p. 9; Fig. 7(c); Fig. 8
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(c); Fig. 8(d–f)
- **References cited for it:** [9], [12]
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "This increase is primarily driven by the strengthening of Fe magnetism associated with Fe-d states, along with a moderate increase in the Mn moment, consistent with experimental observations."
- **Location:** Sec. III F, p. 9
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(a,b)
- **Depends on:** F-02, F-03
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-07
- **Text (verbatim):** "In contrast, the experimentally observed magnetic moment is significantly reduced, which may be attributed to the spin-glass nature of the system and the associated competing magnetic interactions."
- **Location:** Sec. III F, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence beyond F-02/F-03
- **Depends on:** F-02, F-03, D-11
- **Supplementary material:** not needed
- **Checklist items:** P-8

### F-08
- **Text (verbatim):** "Overall, the close agreement between experiment and theory demonstrates that disorder plays a crucial role in determining the magnetic response of FeRuMnGe."
- **Location:** Sec. III F, pp. 9–10
- **Type:** comparison
- **Tier:** 2
- **Headline:** no (revised in Phase 3: a body-section conclusion that the abstract and conclusion do not state)
- **Evidence offered in the paper:** Fig. 7(a,b)
- **Depends on:** F-02, F-03, F-06
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-13

### F-09
- **Text (verbatim):** "The dominant ferromagnetic characteristics evident in the isothermal magnetization data indicate that the system approaches the theoretically stabilized 50% disordered state."
- **Location:** Sec. III F, p. 10
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(b–e)
- **Depends on:** B-10, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group G: Series comparison and overall conclusions

### G-01
- **Text (verbatim):** "In the FeRuMnZ (Z = Ga, Si) series, chemical substitution modifies atomic ordering and electronic structure, resulting in distinct magnetic ground states."
- **Location:** Abstract, p. 1; Intro, pp. 1–2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** refs. [9], [12]
- **References cited for it:** [9], [12]
- **Supplementary material:** not needed

### G-02
- **Text (verbatim):** "Among the FeRuMnX (X = Si, Ga, Ge) compounds, FeRuMnSi is relatively more ordered, although it is not completely free from disorder. In comparison, FeRuMnGa exhibits a higher degree of disorder, while FeRuMnGe is most disordered among three."
- **Location:** Sec. III G item 1, p. 11
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 1(a) for FeRuMnGe
- **References cited for it:** [9], [12]
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-19

### G-03
- **Text (verbatim):** "This enhanced disorder in the Ge-based compound can be attributed to the nearly comparable atomic radii of Mn(127 pm) and Ge (122 pm) [5], which facilitates site intermixing."
- **Location:** Sec. III G item 1, p. 11
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** ref. [5]
- **References cited for it:** [5]
- **Depends on:** G-02
- **Supplementary material:** not needed

### G-04
- **Text (verbatim):** "Previous studies have also shown that substitution of Ga in place of Ge tends to increase the degree of ordering in Heusler alloys [20]."
- **Location:** Sec. III G item 1, p. 11
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** ref. [20]
- **References cited for it:** [20]
- **Supplementary material:** not needed

### G-05
- **Text (verbatim):** "For FeRuMnSi, the Fe–Fe interaction remains predominantly AFM [9], which evolves into a spin-glass state in the Gabased compound [12] and further changes to FM in FeRuMnGe. These experimental observations are consistent with our theoretical results"
- **Location:** Sec. III G item 1, pp. 11–12
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** refs. [9], [12]; Fig. 3
- **References cited for it:** [9], [12]
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-8

### G-06
- **Text (verbatim):** "FeRuMnGa exhibits the highest degree of frustration among the three compounds, which results in a significant reduction of its TC . Correspondingly, the coercivity follows the trend HCGa > HCSi > HCGe (as shown in the Figure 8), indicating stronger frustration and competing interactions in the Ga-based compound."
- **Location:** Sec. III G item 2, p. 11; Table I (f = θP/TC); Fig. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Table I; Fig. 8
- **References cited for it:** [9], [12]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### G-07
- **Text (verbatim):** "The significantly enhanced T0 in FeRuMnGe suggests much stronger intercluster interactions, whereas relatively weaker coupling among magnetic clusters is present in the Si and Ga counterparts."
- **Location:** Sec. III G item 3, p. 12; Table I
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **References cited for it:** [9], [12]
- **Depends on:** D-08
- **Supplementary material:** not needed
- **Checklist items:** P-22

### G-08
- **Text (verbatim):** "The comparatively small activation energies in FeRuMnSi and FeRuMnGe indicate relatively smaller magnetic clusters, which is consistent with their predominantly AFM and FM environments, respectively."
- **Location:** Sec. III G item 3, p. 12
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Table I
- **Depends on:** D-08
- **Supplementary material:** not needed
- **Checklist items:** P-22

### G-09
- **Text (verbatim):** "Combined experimental results and theoretical calculations reveal that disorder drives the system from an AFM-dominated state in FeRuMnSi to an FM-dominated state in FeRuMnGe"
- **Location:** Abstract, p. 1; Sec. III G, p. 12 ("substitution within the FeRuMnX family systematically drives the exchange interaction from predominantly AFM in FeRuMnSi to FM in FeRuMnGe")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Table I; Fig. 3; Fig. 8; refs. [9], [12]
- **References cited for it:** [9], [12]
- **Depends on:** G-02, G-05, B-09
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-10

### G-10
- **Text (verbatim):** "Magnetic measurements reveal competing interactions, giving rise to a cluster-glass state coexisting with long-range magnetic order."
- **Location:** Abstract, p. 1; Conclusion, p. 12
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4–7
- **References cited for it:** [33]
- **Depends on:** C-08, D-11, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-23

### G-11
- **Text (verbatim):** "The absence of a thermodynamic signature at Tf , together with ac susceptibility and relaxation measurements, supports the presence of short-range magnetic interactions and a glassy magnetic state."
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(d); Fig. 5; Fig. 6
- **Depends on:** C-09, D-11, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-23

### G-12
- **Text (verbatim):** "Overall, this work establishes a direct correlation between antisite disorder, competing exchange interactions, and glassy magnetism in quaternary Heusler alloys."
- **Location:** Abstract, p. 1; Conclusion, p. 12 ("Overall, this work establishes the crucial role of disorder in governing the exchange interactions and magnetic ground state in QHAs.")
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the whole paper
- **Depends on:** A-04, B-09, G-09, G-10
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10, P-17

### G-13
- **Text (verbatim):** "...our approach provides a direct fundamental understanding of its origin by demonstrating that antisite disorder modifies the exchange interactions, giving rise to such competing magnetic behavior in this system."
- **Location:** Introduction, p. 2
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the whole paper
- **Depends on:** B-09, G-12
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "In this combined experimental and theoretical study..." | scope statement; no claim |
| Abstract 2: "In the FeRuMnZ (Z = Ga, Si) series..." | G-01 |
| Abstract 3: "Motivated by this, we extend..." | scope statement; no claim |
| Abstract 4: "X-ray diffraction reveals B2-type antisite disorder..." | A-03, A-04, A-05 |
| Abstract 5: "Theoretical calculations show that such disorder modifies..." | B-09, B-02 |
| Abstract 6: "Magnetic measurements reveal competing interactions..." | G-10, C-08, D-11 |
| Abstract 7: "The absence of a thermodynamic signature at Tf..." | G-11, C-09, D-11, E-03 |
| Abstract 8: "The compound exhibits an enhanced magnetic response..." | C-05, F-03 |
| Abstract 9: "Overall, this work establishes a direct correlation..." | G-12 |
| Abstract 10: "Combined experimental results and theoretical calculations reveal..." | G-09 |
| Conclusion: "PXRD analysis and Rietveld refinement confirm the formation of the desired phase with B2-type antisite disorder." | A-01, A-04 |
| Conclusion: "...theoretical calculations were performed, which reveal that disorder destroys the half-metallicity..." | B-02, B-09 |
| Conclusion: "Magnetic measurements reveal competing interactions, giving rise to a cluster-glass state..." | G-10 |
| Conclusion: "DC magnetization measurements show clear irreversibility..." | C-01, C-03 |
| Conclusion: "...a frequency-dependent peak is observed around ∼ 72.5 K..." | D-01, D-02 |
| Conclusion: "Analysis using the critical power law and Vogel–Fulcher model yields..." | D-12 |
| Conclusion: "The glassy behavior is further corroborated by magnetic relaxation measurements." | E-03 |
| Conclusion: "Overall, this work establishes the crucial role of disorder..." | G-12 |
| Sec. III G conclusion: "Overall, substitution within the FeRuMnX family systematically drives..." | G-09 |

## Reading list for Phase 4

- [12] Gupta et al., PRB 107, 184408 (2023): high priority in Phase 1; main outside support for G-02, G-05, G-09 and Table I comparisons.
- [9] Panda et al., J. Alloys Compd. 1061, 187369 (2026): high priority; main outside support for G-05, G-09 and Table I.
- Also read, because Phase 3 verdicts on ac-dynamics claims lean on them: [45] Topping & Blundell, [52] Malinowski et al., [34] Bag et al., [5] Bainsla & Suresh (open full texts obtained in Phase 1).
