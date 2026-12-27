# Phase 2: Claims registry

59 claims in six groups. Page numbers are PDF page numbers. Headline claims are marked "Headline: yes". A-04 (seven regimes) was set to non-headline in Phase 3: the abstract names "operational switching types" and a "continuous functional state space" (A-06), not the number of regimes. "SI" is the Supplementary Information bound into the PDF (pp. 38–48).

## Group A: Functional state space from I–V clustering

### A-01
- **Text (verbatim):** "A statistically heterogeneous experimental device space comprising more than 50,000 devices designed as TiN/SiOx/Cu/SiOx/TiN stack and fabricated across 50 individual 4-inch wafers was investigated in this work."
- **Location:** Section V A, p. 19
- **Type:** observation
- **Tier:** 1, a statement of the size and origin of the dataset
- **Headline:** no
- **Evidence offered in the paper:** asserted; the dataset is not shown or deposited. Details are deferred to Ref. [31]
- **References cited for it:** [31]
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-16, P-20

### A-02
- **Text (verbatim):** "50,000 individual I–V characteristics were analyzed using self-organizing maps (SOMs), yielding 1,156 representative variability clusters that capture the intrinsic organization of the switching landscape."
- **Location:** Section II A, p. 6; Table I, p. 22
- **Type:** method
- **Tier:** 2, a data-driven partition on which every later result rests
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a; Table I; the Methods text on pp. 21–22
- **References cited for it:** [52], [53]
- **Depends on:** A-01
- **Supplementary material:** partly needed (enlarged U-matrix, Fig. S1, supplied)
- **Checklist items:** P-9, P-11, P-24, P-25

### A-03
- **Text (verbatim):** "The resulting U-matrix (inter-neuron distance map; Figure 4 a) reveals a highly structured functional state space, in which contiguous low distance regions (bright) correspond to related switching responses, while pronounced high distance boundaries (dark) separate functionally distinct behavioral domains."
- **Location:** Section II A, p. 7; Fig. 4a
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (and enlarged Fig. S1)
- **References cited for it:** none
- **Depends on:** A-02
- **Supplementary material:** partly needed (Fig. S1, supplied)
- **Checklist items:** P-18, P-25

### A-04
- **Text (verbatim):** "Hierarchical aggregation of this state space further condenses the observed variability into seven emergent switching regimes (Figure 4 b), each defined by distinct electrical response classes."
- **Location:** Section II A, p. 7; Fig. 4b, 4c; Methods p. 22
- **Type:** observation
- **Tier:** 2, the seven regimes are the unit of all later analysis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, 4c. The Methods say the aggregation "exploited the topology-preserving ordering of the SOM representation and was guided by feature engineering"
- **References cited for it:** none
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-22, P-24

### A-05
- **Text (verbatim):** "mean percentage deviations of 16.5 % (experiment-centroid) and 17.1 % (simulation-centroid), supporting both the statistical robustness and physical interpretability of the derived regime taxonomy."
- **Location:** Section II A, p. 7; Fig. 4c
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c; no definition of the deviation, no baseline
- **References cited for it:** none
- **Depends on:** A-04, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23, P-24

### A-06
- **Text (verbatim):** "device variability is governed not by strictly discrete categories, but by a continuous stochastic functional landscape with manifold-like organization around a finite set of emergent switching regimes."
- **Location:** Section II A, p. 8 (also Abstract: "a continuous functional state space composed of operational switching types")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the smooth U-matrix and "transition zones" with "mixed electrical characteristics" in Fig. 4a, b
- **References cited for it:** none
- **Depends on:** A-02, A-03, A-04
- **Supplementary material:** partly needed (Fig. S1, supplied)
- **Checklist items:** P-8, P-11, P-24, P-25

### A-07
- **Text (verbatim):** "capacitive-like switching remains strongly segregated by pronounced topological boundaries (i.e., high mean distance in Figure 4 a)"
- **Location:** Section II A, p. 8; Fig. 4a, 4b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (U-matrix)
- **References cited for it:** none
- **Depends on:** A-02
- **Supplementary material:** partly needed (Fig. S1, supplied)
- **Checklist items:** P-18, P-25

### A-08
- **Text (verbatim):** "identifying it as a fundamentally distinct operational regime, with leakage behavior constituting its primary transitional interface."
- **Location:** Section II A, p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a, b, c. The label "capacitive" rests on curve shape alone; no capacitance or frequency-dependent measurement is shown
- **References cited for it:** none
- **Depends on:** A-07
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### A-09
- **Text (verbatim):** "Multiple clustering approaches were considered but failed to produce physically interpretable and functionally coherent cluster representations."
- **Location:** Section V B, p. 21
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; no results of the other methods are shown
- **References cited for it:** [47]–[51]
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-22, P-24

### A-10
- **Text (verbatim):** "Lower training iterations (e.g., 5 × 10⁴) produced equivalent clustering results, indicating convergence of the trained representation."
- **Location:** Section V B, p. 22
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; Table I gives t = 10⁵ at the upper edge of the searched range
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-22

### A-11
- **Text (verbatim):** "This normalization ensured that clustering was primarily governed by functional curve shape rather than absolute current magnitude."
- **Location:** Section V B, p. 21
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the description of the three preprocessing steps; Fig. 4c shows the normalized curves
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10, P-26

## Group B: Process dependence of the regime yields

### B-01
- **Text (verbatim):** "which identifies the three most influential variables governing device variability: radial device position on the wafer rwafer, sputtering power PSiOx and deposition time tSiOx."
- **Location:** Section II B, p. 8; Fig. 9, p. 24
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9; Table II; Methods pp. 23–25
- **References cited for it:** [54], [55]
- **Depends on:** A-04, B-09
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-21, P-27, P-28

### B-02
- **Text (verbatim):** "substantial device variability persists both within and across wafers at identical nominal process settings"
- **Location:** Section II B, p. 8; Fig. 5; Fig. S2
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 (mixed yields at fixed P, t, r) and Fig. S2 (six wafer maps)
- **References cited for it:** none
- **Depends on:** A-04
- **Supplementary material:** partly needed (Fig. S2, supplied)
- **Checklist items:** P-17, P-20, P-27

### B-03
- **Text (verbatim):** "The pronounced within-wafer variability indicates a substantial stochastic contribution to the switching behavior."
- **Location:** Section II B, p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5, Fig. S2
- **References cited for it:** none
- **Depends on:** B-02
- **Supplementary material:** partly needed (Fig. S2, supplied)
- **Checklist items:** P-8, P-28

### B-04
- **Text (verbatim):** "Resistive device fractions decrease systematically with increasing deposition time across all conditions."
- **Location:** Section II B, p. 8; Fig. 5
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **References cited for it:** none
- **Depends on:** B-09
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### B-05
- **Text (verbatim):** "increasing deposition time shifts device populations toward capacitive regimes at 125 W, but toward memristive regimes at 200 W, revealing a power induced inversion of dominant switching pathways."
- **Location:** Section II B, pp. 8–9; Fig. 5
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **References cited for it:** none
- **Depends on:** B-09
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18, P-27

### B-06
- **Text (verbatim):** "process conditions do not deterministically define individual switching states, but instead govern the statistical occupation of distinct device state populations"
- **Location:** Section II B, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5; Fig. 9
- **References cited for it:** none
- **Depends on:** B-02, B-03, B-09
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-28

### B-07
- **Text (verbatim):** "wafer position emerges as the dominant source of systematic variability"
- **Location:** Section IV, p. 18; Section II B, p. 8, Fig. 9
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 9 (r_wafer ≈ 15 % maximum yield change against ≈ 6 % for t_SiOx and ≈ 5.5 % for P_SiOx)
- **References cited for it:** none
- **Depends on:** B-01, B-09, B-11
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-20, P-21, P-28

### B-08
- **Text (verbatim):** "only weak sensitivity with respect to FAr/FO2 was observed within the investigated process window."
- **Location:** Section V B, p. 25; Fig. 9; Table II
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9; the bandwidth 5.11 in Table II
- **References cited for it:** none
- **Depends on:** B-09
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-21

### B-09
- **Text (verbatim):** "To compensate for the resulting sampling bias and obtain statistically comparable cluster occupancies, a kernel-density-estimation (KDE)-based homogenization approach was applied."
- **Location:** Section V B, p. 23; Table II
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the definition Y(x) = P(x)/P_total(x) and hyperparameter search, Table II; no uncertainty or effective sample size
- **References cited for it:** [50], [54], [55]
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-20, P-27

### B-10
- **Text (verbatim):** "The weak dependence on device area within the investigated 100–2500 µm2 range"
- **Location:** Section III, p. 18; Fig. 9
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9 (A_device ≈ 1 %); not discussed in Section II
- **References cited for it:** none
- **Depends on:** B-09
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-21

### B-11
- **Text (verbatim):** "the symmetry center was determined by minimizing their azimuthal variance, consistent with the expected radial symmetry of the processing chamber."
- **Location:** SI S1.2, pp. 38–39; Fig. S2
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the description; Fig. S2 shows the resulting centres for six wafers
- **References cited for it:** none
- **Supplementary material:** fully needed, supplied
- **Checklist items:** P-7, P-9, P-11

## Group C: Inverse modelling and the latent defect state

### C-01
- **Text (verbatim):** "The emergent switching regimes identified in Section II A suggest that the observed device variability is governed by an underlying low dimensional latent defect state structure."
- **Location:** Section II B, p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; the argument is that the regimes exist
- **References cited for it:** none
- **Depends on:** A-04, A-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-30

### C-02
- **Text (verbatim):** "each switching regime is assigned a corresponding effective internal defect-state representation retrieved from device-level simulations by reconstructing corresponding I−V characteristics."
- **Location:** Section II B, p. 9; Methods p. 25
- **Type:** model
- **Tier:** 3, an inverse inference of an internal material state with no independent measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c (black curves); Methods "Device-level simulations"; details deferred to Ref. [32]
- **References cited for it:** [32], [60]
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-29, P-30

### C-03
- **Text (verbatim):** "Figure 6 a) reveals a correlation between Cu density nCu and oxygen vacancy density nVO across the seven regimes, indicating that both quantities are not independent descriptors but instead arise from a shared underlying defect state trajectory."
- **Location:** Section II B, p. 9; Fig. 6a
- **Type:** interpretation
- **Tier:** 3
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a, seven points
- **References cited for it:** none
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-20, P-29

### C-04
- **Text (verbatim):** "With a relative error of 2.53 %, the coefficients were determined to equal nmax Cu = 0.50 nm−3, k = 32.7 nm3 and nmin VO = 0.02 nm−3."
- **Location:** Section II B, p. 9; Eq. (1); Fig. 6a
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1) and the curve in Fig. 6a
- **References cited for it:** none
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17

### C-05
- **Text (verbatim):** "inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology."
- **Location:** Abstract, p. 2; Section III, p. 17
- **Type:** interpretation
- **Tier:** 3, would be a new general descriptor linking structure to function; needs independent measurement
- **Headline:** yes
- **Evidence offered in the paper:** the saturating Cu–V_O relation (Fig. 6a); the plasma and MD results (Figs. 7, 8); the statement that the coordinate "compresses the combined influence of intrinsic defects, structural disorder, and network compliance"
- **References cited for it:** [41]
- **Depends on:** C-02, C-03, D-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-29, P-30

### C-06
- **Text (verbatim):** "This latent descriptor is strongly coupled to … electrical response, linking otherwise hidden material properties to observable device characteristics."
- **Location:** Abstract, p. 2; Fig. 6a
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c and Fig. 6a: each regime is paired with an n_VO value from the simulation
- **References cited for it:** none
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-29

### C-07
- **Text (verbatim):** "This latent descriptor is strongly coupled to both Cu redistribution …"
- **Location:** Abstract, p. 2; Section II B, p. 9
- **Type:** interpretation
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** Eq. (1) and Fig. 6a (n_Cu is a simulation parameter, not a measurement)
- **References cited for it:** [31], [32]
- **Depends on:** C-03, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-30

### C-08
- **Text (verbatim):** "The reconstructed ensemble averaged oxygen vacancy landscapes reveal wafer position as the dominant determinant of defect state evolution across all investigated process conditions."
- **Location:** Section II B, p. 10; Fig. 6b
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b, which is the yield-weighted combination of the Fig. 5 yields and the seven values in Fig. 6a
- **References cited for it:** none
- **Depends on:** B-07, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-30

### C-09
- **Text (verbatim):** "At lower power, that is 125 W, the radial defect increase emerges earlier (approximately 20 mm), exhibits a steeper nonlinear rise, and reaches substantially higher edge defect densities than at 200 W"
- **Location:** Section II B, p. 11; Fig. 6b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **References cited for it:** none
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-19

### C-10
- **Text (verbatim):** "Increasing deposition time primarily acts as a secondary modulation mechanism, exerting limited influence in central wafer regions but progressively suppressing defect accumulation at the wafer's edge, particularly under low power conditions."
- **Location:** Section II B, p. 11; Fig. 6b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **References cited for it:** none
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-19

### C-11
- **Text (verbatim):** "This radial defect-density trend is consistent with the observed distribution of switching types and agrees with previous studies on memristive devices, where the oxygen-vacancy density is known to strongly influence the transition between regimes [33, 34]."
- **Location:** Section II B, p. 11
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5, Fig. 6b; references [33], [34]
- **References cited for it:** [33], [34]
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-30

## Group D: Plasma and atomistic simulations

### D-01
- **Text (verbatim):** "The central wafer region (up to 20 mm radius) exhibits approximately constant SiOx stoichiometry of 1.7, beyond which oxygen content decreases progressively toward the wafer edge to 1.25."
- **Location:** Section II C, p. 12; Fig. 7a
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a; Methods pp. 26–27. Simulated at one condition (5 % O₂, 0.5 Pa, V_rf = 250 V)
- **References cited for it:** [14], [61]–[83]
- **Supplementary material:** partly needed (target poisoning, Fig. S4, supplied)
- **Checklist items:** P-3, P-5, P-31, P-33

### D-02
- **Text (verbatim):** "the plasma simulations were found to underestimate the absolute SiOx deposition by approximately one order of magnitude with respect to experimental deposition rates."
- **Location:** Section II C, p. 13
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the statement; neither the simulated nor the experimental rate is given
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-31

### D-03
- **Text (verbatim):** "the simulated Ar+ ion flux and the SiOx stoichiometry represent more direct or relative quantities and are therefore expected to be substantially less sensitive to such cumulative uncertainty propagation."
- **Location:** Section II C, p. 13
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** none
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-31

### D-04
- **Text (verbatim):** "placing the experimentally relevant Ar+-to-Si flux ratio at approximately unity within the parameter space explored by the atomistic plasma-surface simulations"
- **Location:** Section II C, p. 13
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; Γ_Si is "derived from experimentally measured growth rates" that are not given
- **References cited for it:** none
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-33

### D-05
- **Text (verbatim):** "the Ar+ ion flux, which remains approximately constant near the wafer center (up to 20 mm radius) and from thereon decreases linearly to zero toward the outer edge."
- **Location:** Section II C, p. 12; Fig. 7b
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### D-06
- **Text (verbatim):** "Ar ions were inserted at random lateral positions with an impact energy of approximately 35 eV, based on the plasma simulations introduced in the preceding section."
- **Location:** Methods, p. 29; Fig. 8 caption, p. 14
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the statement; Fig. 7c gives 17–28 eV
- **References cited for it:** none
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-33

### D-07
- **Text (verbatim):** "silicon dangling bonds (DBs), non-bridging oxygen defects (NBOs), and oxygen vacancies VO occupy systematically distinct density scales, approximately separated by one order of magnitude each."
- **Location:** Section II C, pp. 13–14; Fig. 8a
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a (log colour scale, 0.1–10 nm⁻³)
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-18

### D-08
- **Text (verbatim):** "the comparable range of oxygen vacancy densities obtained from MD and effectively derived from the device simulation ensembles in the previous Section II B provides qualitative cross-scale consistency, despite the fundamentally different physical descriptions of the two approaches."
- **Location:** Section II C, p. 14; Fig. 6, Fig. 8a
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6 and 8a (no joint plot)
- **References cited for it:** none
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17, P-30

### D-09
- **Text (verbatim):** "the Si-Si to Si-O bond ratio identifies a stoichiometry driven topological transition near x ≈ 1.7, separating two distinct atomistic defect formation regimes."
- **Location:** Section II C, p. 14; Fig. 8b
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8b; Methods pp. 28–30 (smoothing, bond cutoffs); SI p. 46–47 robustness test
- **References cited for it:** [37], [43]
- **Supplementary material:** partly needed (robustness test, supplied)
- **Checklist items:** P-3, P-11, P-18, P-32

### D-10
- **Text (verbatim):** "the simulated mass density (Figure 8 c) and residual stress (between −53.48 MPa and −456.45 MPa; Supplementary Information) remain within experimentally reported ranges for ion-assisted sputtered silica"
- **Location:** Section II C, p. 15; Fig. 8c; Fig. S7
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8c, Fig. S7; the quoted literature ranges
- **References cited for it:** [38], [39]
- **Supplementary material:** partly needed (Fig. S7, supplied)
- **Checklist items:** P-3, P-17

### D-11
- **Text (verbatim):** "the average incorporated Ar concentration remains nearly constant at 1.23 ± 0.37 nm−3, indicating that the observed structural transitions are governed primarily by the network specific response to ion bombardment rather than differences in Ar uptake itself."
- **Location:** Section II C, p. 13
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the quoted value only; no figure
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8

### D-12
- **Text (verbatim):** "The resulting structural properties remained largely unaffected, whereas larger deviations were observed for stress-related quantities"
- **Location:** Methods, p. 30; SI pp. 46–47
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI percentages: 3.22 % (Si DB), 1.80 % (NBO), 19.18 % (V_O), 0.01 % (Si–O), 1.92 % (Si–Si), 0.09 % (density), up to 166.56 % (stress)
- **References cited for it:** none
- **Supplementary material:** fully needed, supplied
- **Checklist items:** P-3, P-17, P-32

### D-13
- **Text (verbatim):** "These electron processes are unlikely to constitute the primary origin of the observed structural modifications, although they may contribute to short-lived local relaxation processes."
- **Location:** Section II C, p. 13; SI pp. 43, 46
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. S5, Table S1 (an upper-bound thermal calculation for one 25 eV electron)
- **References cited for it:** none
- **Supplementary material:** fully needed, supplied
- **Checklist items:** P-8, P-31

## Group E: Cross-scale integration and mechanism

### E-01
- **Text (verbatim):** "wafer-scale plasma non-uniformity defines the dominant axis of device variability by spatially modulating local a-SiOx stoichiometry and the ion-to-deposited-particle ratio across the substrate."
- **Location:** Section III, p. 16; Section IV, p. 18
- **Type:** interpretation
- **Tier:** 3, a causal chain from simulated plasma gradients to device variability, with no measured composition or flux
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5–7; the qualitative coincidence between the onset radius of the simulated x(r) (~20 mm) and the reconstructed ⟨n_VO⟩(r)
- **References cited for it:** [12], [14], [24], [42]
- **Depends on:** B-07, C-08, D-01, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12, P-13, P-31, P-33

### E-02
- **Text (verbatim):** "power regulates where and how strongly the defect-state transition develops, with lower power enabling earlier and more pronounced radial defect amplification, whereas higher power shifts its onset outward and suppresses its severity."
- **Location:** Section III, p. 16
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b (reconstruction); the forward simulations are run at one condition only
- **References cited for it:** none
- **Depends on:** C-09, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-31, P-33

### E-03
- **Text (verbatim):** "These growth-induced atomistic regimes subsequently define the effective defect-state landscape governing copper redistribution within the SiOx matrix."
- **Location:** Section III, pp. 16–17
- **Type:** interpretation
- **Tier:** 3
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1)/Fig. 6a; references [31], [45]; the text says "the underlying atomistic transport mechanisms remain to be resolved"
- **References cited for it:** [31], [45]
- **Depends on:** C-07, D-09
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13

### E-04
- **Text (verbatim):** "The observed saturated exponential coupling between this effective defect state and copper density suggests a defect-enabled but self-limiting redistribution process"
- **Location:** Section III, p. 17
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a, Eq. (1)
- **References cited for it:** [45]
- **Depends on:** C-03, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### E-05
- **Text (verbatim):** "the lateral dimensions of the investigated devices exceed plausible defect-correlation lengths by several orders of magnitude"
- **Location:** Section III, p. 17
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; no correlation length is measured or cited
- **References cited for it:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13

### E-06
- **Text (verbatim):** "macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains, providing a physical explanation for the pronounced variability of large-area devices."
- **Location:** Abstract, p. 2; Section III, p. 17
- **Type:** interpretation
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** the argument in Section III; weak area dependence (Fig. 9); no spatially resolved measurement
- **References cited for it:** [4], [5], [32], [46]
- **Depends on:** E-05, B-10
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12, P-13

### E-07
- **Text (verbatim):** "suggests that even the smallest studied geometries remain above characteristic defect-correlation scales [31]."
- **Location:** Section III, p. 18
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9 (A_device); Ref. [31]
- **References cited for it:** [31]
- **Depends on:** B-10, E-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### E-08
- **Text (verbatim):** "functional control in sputtered SiOx/Cu/SiOx-based systems is best achieved not by targeting individual defect species, but by tuning the distribution of accessible defect-topology configurations across scales."
- **Location:** Section III, p. 18
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the preceding sections; no test of control
- **References cited for it:** none
- **Depends on:** E-01, E-02, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

## Group F: Framework and significance

### F-01
- **Text (verbatim):** "we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality in sputtered SiOx/Cu/SiOx-based systems."
- **Location:** Abstract, p. 2; Section IV, p. 18
- **Type:** significance
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** the whole of Section II
- **References cited for it:** none
- **Depends on:** A-04, B-07, C-05, D-01, D-09, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12, P-13, P-14, P-33

### F-02
- **Text (verbatim):** "device behavior does not emerge from deterministic process-to-performance mappings, but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence."
- **Location:** Abstract, p. 2; Section III, p. 16; Section IV, p. 18
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5; the reconstruction in Fig. 6; the simulations in Figs. 7–8
- **References cited for it:** none
- **Depends on:** B-03, B-06, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12, P-14

### F-03
- **Text (verbatim):** "Atomistic simulations reveal a stoichiometry-dependent transition between distinct material-response regimes, providing a physical origin for the reconstructed defect-state landscape."
- **Location:** Section IV, p. 18
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8; Fig. 6b; Fig. 7a
- **References cited for it:** none
- **Depends on:** D-01, D-06, D-08, D-09, C-08
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14, P-31, P-32, P-33

### F-04
- **Text (verbatim):** "These findings shift the perspective from deterministic defect engineering toward probabilistic defect-state design and establish a physically grounded framework for understanding and controlling functional variability"
- **Location:** Abstract, p. 2; Section IV, p. 19
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the findings above; no demonstration of control
- **References cited for it:** none
- **Depends on:** F-01, F-02, E-08
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### F-05
- **Text (verbatim):** "the causal multiscale pathway linking plasma-defined growth conditions to atomistic defect formation and ultimately macroscopic device functionality remains largely unresolved [12, 23, 24]."
- **Location:** Section I, pp. 3–4
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** the cited references; Ref. [24] reports a correlation of sputter-plasma parameters with I–V characteristics of Nb/Al/Al₂O₃/NbOx/Au devices
- **References cited for it:** [12], [23], [24]
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Resistive switching in oxide-based devices is widely governed…" | F-05 |
| Abstract 2: "Here, we establish a multiscale framework…" | F-01 |
| Abstract 3: "By combining large-scale statistical analysis of more than 50,000…" | A-01, A-02, F-02 |
| Abstract 4: "Data-driven clustering reveals a continuous functional state space…" | A-04, A-06 |
| Abstract 4 (second clause): "while inverse modeling identifies the reconstructed oxygen-vacancy density…" | C-02, C-05 |
| Abstract 5: "This latent descriptor is strongly coupled to both Cu redistribution…" | C-03, C-04, C-06, C-07 |
| Abstract 6: "Furthermore, macroscopic switching behavior is argued…" | E-05, E-06 |
| Abstract 7: "These findings shift the perspective…" | F-04, E-08 |
| Conclusion 1.1: "This work establishes a multiscale framework…" | F-01 |
| Conclusion 1.2: "By combining complementary reverse- and forward-engineering approaches, we show…" | F-02, B-06 |
| Conclusion 1.3: "Central to this framework is an effective latent defect-state description…" | C-05, C-07, E-03 |
| Conclusion 2.1: "Across these scales, wafer position emerges as the dominant source…" | B-07, C-08, E-01 |
| Conclusion 2.2: "while power and deposition time further modulate…" | C-09, C-10, E-02 |
| Conclusion 2.3: "Atomistic simulations reveal a stoichiometry-dependent transition…" | F-03, D-09 |
| Conclusion 2.4: "At the device scale, spatial integration across heterogeneous local states…" | E-06, A-06 |
| Conclusion 3.1: "More broadly, these findings shift the perspective…" | F-04 |
| Conclusion 3.2: "This provides a unified basis for understanding how process-induced variability propagates…" | F-01, F-02 |
| Conclusion 3.3: "and establishes a route toward more controlled functional-state engineering…" | E-08, F-04 |

## Reading list for Phase 4

- [31] Lamprecht et al., Adv. Funct. Mater. 36, e77024 (2026): high priority; source of device characterization, the Cu "pancake" morphology and the area-scaling statement (C-07, E-03, E-05, E-06, E-07). Only the abstract can be reached.
- [32] Yarragolla et al., arXiv:2609.10799: high priority; basis of the device model and the per-regime parameter sets (C-02, C-03, C-04, C-05, C-07). Full text on arXiv.
- Medium, as far as reachable: [24] Zahari et al. 2019 (F-05); [33] and [34] (C-11).
