# Phase 2: Claims registry

48 claims in six groups. Page numbers are PDF pages of arXiv:2609.30047v1; "SI p. n" is the supplementary page number.

Headline decisions. Five claims are marked headline: the five statements of result in the abstract (F-01, F-02, A-05, C-01, C-04) and the conclusion's statement on wafer position (F-03). Two statements listed among the candidate headline claims in `00_extraction.md` are not marked headline here: F-05 (the abstract presents it as an argument, "is argued to arise", and no result of the paper depends on it) and F-04 (a sentence of the conclusion whose abstract-level form is F-01).

## Group A: Device data and functional classification

### A-01
- **Text (verbatim):** "A statistically heterogeneous experimental device space comprising more than 50,000 devices ... fabricated across 50 individual"
- **Location:** Sec. V A, p. 19 (the devices are TiN/SiOx/Cu/SiOx/TiN stacks on 4-inch wafers)
- **Type:** method
- **Tier:** 1, a description of the data set
- **Headline:** no
- **Evidence offered in the paper:** stated; Fig. 4, Fig. S2
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-19

### A-02
- **Text (verbatim):** "characteristics were analyzed using self-organizing maps (SOMs), yielding 1,156 representative variability clusters that capture the intrinsic organization of the switching landscape."
- **Location:** Sec. II A, p. 6 (said of 50,000 individual I-V characteristics)
- **Type:** method
- **Tier:** 1, a standard clustering method
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a, Fig. S1, Table I
- **Supplementary material:** partly needed (Fig. S1), available
- **Checklist items:** P-9, P-16, P-25

### A-03
- **Text (verbatim):** "Hierarchical aggregation of this state space further condenses the observed variability into seven emergent switching regimes (Figure 4 b), each defined by distinct electrical response classes."
- **Location:** Sec. II A, p. 7
- **Type:** observation
- **Tier:** 2, a new classification
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, 4c; Sec. V B p. 22
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-9, P-11, P-25

### A-04
- **Text (verbatim):** "(experiment-centroid) and 17.1 % (simulation-centroid), supporting both the statistical robustness and physical interpretability of the derived regime"
- **Location:** Sec. II A, p. 7-8 (the sentence gives mean percentage deviations of 16.5 % and 17.1 % and ends "taxonomy")
- **Type:** comparison
- **Tier:** 2, agreement between a model and data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **References cited for it:** [32] (for the simulations)
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10, P-23, P-26

### A-05
- **Text (verbatim):** "Data-driven clustering reveals a continuous functional state space composed of operational switching types"
- **Location:** Abstract, p. 2
- **Type:** observation
- **Tier:** 2, a new description of device variability
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4, Fig. S1, Sec. V B p. 21
- **Depends on:** A-02, A-03
- **Supplementary material:** partly needed (Fig. S1), available
- **Checklist items:** P-11, P-25

### A-06
- **Text (verbatim):** "device variability is governed not by strictly discrete categories, but by a continuous stochastic functional landscape with manifold-like organization around a finite set of emergent switching regimes."
- **Location:** Sec. II A, p. 8
- **Type:** interpretation
- **Tier:** 2, an interpretation of the cluster map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (U-matrix)
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-25

### A-07
- **Text (verbatim):** "capacitive-like switching remains strongly segregated by pronounced topological boundaries (i.e., high mean distance in Figure 4 a), identifying it as a fundamentally distinct operational regime, with leakage behavior constituting its primary transitional interface."
- **Location:** Sec. II A, p. 8
- **Type:** interpretation
- **Tier:** 2, an interpretation of the cluster map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a, 4b, 4c
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-10, P-11

### A-08
- **Text (verbatim):** "Cu redistribution and clustering phenomena (i.e., pancake-like Cu particles with diameters of the order of 100 nm)"
- **Location:** Sec. I, p. 4 (previous studies "revealed pronounced time- and temperature-dependent" redistribution)
- **Type:** citation
- **Tier:** 1, a result imported from Ref. [31]
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [31]
- **Supplementary material:** not needed

### A-09
- **Text (verbatim):** "device-level simulations suggested that oxygen-vacancy distributions and Cu incorporation can strongly influence the emergence of distinct electrical response characteristics across these systems"
- **Location:** Sec. I, p. 4-5
- **Type:** citation
- **Tier:** 1, a result imported from Ref. [32]
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [32]
- **Supplementary material:** not needed

## Group B: Process dependence of the regime yields

### B-01
- **Text (verbatim):** "identifies the three most influential variables governing device variability: radial device position on the wafer"
- **Location:** Sec. II B, p. 8 (the sentence continues with sputtering power and deposition time)
- **Type:** observation
- **Tier:** 2, a result of the sensitivity analysis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9, Table II
- **Supplementary material:** partly needed (re-centring, SI p. 2-3), available
- **Checklist items:** P-6, P-19, P-20

### B-02
- **Text (verbatim):** "substantial device variability persists both within and across wafers at identical nominal process settings"
- **Location:** Sec. II B, p. 8
- **Type:** observation
- **Tier:** 1, directly visible in wafer maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5, Fig. S2
- **Supplementary material:** partly needed (Fig. S2), available

### B-03
- **Text (verbatim):** "within-wafer variability indicates a substantial stochastic contribution to the switching behavior."
- **Location:** Sec. II B, p. 8
- **Type:** interpretation
- **Tier:** 2, an attribution of unexplained variation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5, Fig. S2
- **Depends on:** B-02
- **Supplementary material:** partly needed (Fig. S2), available
- **Checklist items:** P-8, P-23

### B-04
- **Text (verbatim):** "Resistive device fractions decrease systematically with increasing deposition time across all conditions."
- **Location:** Sec. II B, p. 8
- **Type:** observation
- **Tier:** 1, read from a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-20

### B-05
- **Text (verbatim):** "device populations toward capacitive regimes at 125 W, but toward memristive regimes at 200 W, revealing a power induced inversion of dominant switching pathways."
- **Location:** Sec. II B, p. 8-9 (the sentence begins "increasing deposition time shifts")
- **Type:** observation
- **Tier:** 2, a new process trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-19, P-20

### B-06
- **Text (verbatim):** "process conditions do not deterministically define individual switching states, but instead govern the statistical occupation of distinct device state populations"
- **Location:** Sec. II B, p. 9
- **Type:** observation
- **Tier:** 2, the paper's central empirical statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5, Fig. S2
- **Depends on:** B-02
- **Supplementary material:** partly needed (Fig. S2), available
- **Checklist items:** P-8, P-19

### B-07
- **Text (verbatim):** "only weak sensitivity with respect to"
- **Location:** Sec. V B, p. 25 (the sentence reads that only weak sensitivity with respect to F_Ar/F_O2 "was observed within the investigated process window")
- **Type:** observation
- **Tier:** 1, read from a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9, Table II
- **Supplementary material:** not needed

### B-08
- **Text (verbatim):** "Prior studies have shown that substantially lower oxygen fractions, typically in the range of 0–1.25 % O2 near reactive transition boundaries, enable strong tuning of"
- **Location:** Sec. V B, p. 25 (the sentence ends "SiOx stoichiometry and, hence, device functionality")
- **Type:** citation
- **Tier:** 1, a result imported from Refs. [58], [59]
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [58], [59]
- **Supplementary material:** not needed
- **Checklist items:** P-28

### B-09
- **Text (verbatim):** "range suggests that even the smallest studied geometries remain above characteristic defect-correlation scales"
- **Location:** Sec. III, p. 18 (the sentence begins "The weak dependence on device area within the investigated 100–2500 µm2")
- **Type:** interpretation
- **Tier:** 2, an inference from a null dependence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9 (A_device); Ref. [31]
- **References cited for it:** [31]
- **Supplementary material:** not needed
- **Checklist items:** P-24

## Group C: Reverse-engineered defect-state landscape

### C-01
- **Text (verbatim):** "inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology"
- **Location:** Abstract, p. 2; Sec. II B p. 9; Sec. III p. 17; Sec. V B p. 25-26
- **Type:** model
- **Tier:** 2, a new descriptor obtained from a model
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c, Fig. 6a; Ref. [32]
- **References cited for it:** [32], [41], [60]
- **Depends on:** A-03, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-26

### C-02
- **Text (verbatim):** "indicating that both quantities are not independent descriptors but instead arise from a shared underlying defect state trajectory."
- **Location:** Sec. II B, p. 9 (the sentence begins "Figure 6 a) reveals a correlation between Cu density nCu and oxygen vacancy density nVO across the seven regimes")
- **Type:** interpretation
- **Tier:** 2, an inferred relation between two latent quantities
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a
- **References cited for it:** [32] (source of the values)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-22, P-26

### C-03
- **Text (verbatim):** "This relationship is well approximated by a saturated exponential dependence ... 2.53 %, the coefficients were determined to equal"
- **Location:** Sec. II B, p. 9, Eq. (1) (coefficients 0.50 nm^-3, 32.7 nm^3, 0.02 nm^-3)
- **Type:** quantity
- **Tier:** 1, a curve fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a, Eq. (1)
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### C-04
- **Text (verbatim):** "This latent descriptor is strongly coupled to both Cu redistribution and electrical response, linking otherwise hidden material properties to observable device characteristics."
- **Location:** Abstract, p. 2; Sec. III p. 17; Sec. IV p. 18
- **Type:** interpretation
- **Tier:** 2, a new physical relation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6a, Eq. (1), Fig. 4c
- **References cited for it:** [31], [32], [45]
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-26

### C-05
- **Text (verbatim):** "In both power regimes, defect densities remain comparatively low and of similar magnitude within the wafer center ... Beyond this region, oxygen vacancy densities increase nonlinearly toward the wafer edge"
- **Location:** Sec. II B, p. 10-11
- **Type:** observation
- **Tier:** 1, a description of a constructed map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17, P-18

### C-06
- **Text (verbatim):** "the radial defect increase emerges earlier (approximately 20 mm), exhibits a steeper nonlinear rise, and reaches substantially higher edge defect densities than at 200 W, where comparable amplification is shifted to larger radii (approximately 35 mm)"
- **Location:** Sec. II B, p. 11
- **Type:** comparison
- **Tier:** 2, a process trend in the constructed map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-19, P-20

### C-07
- **Text (verbatim):** "This radial defect-density trend is consistent with the observed distribution of switching types and agrees with previous studies on memristive devices, where the oxygen-vacancy density is known to strongly influence the transition between regimes"
- **Location:** Sec. II B, p. 11
- **Type:** comparison
- **Tier:** 2, a claimed agreement between a model result and data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5, Fig. 6b
- **References cited for it:** [33], [34]
- **Depends on:** C-01, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-18

### C-08
- **Text (verbatim):** "Increasing deposition time primarily acts as a secondary modulation mechanism, exerting limited influence in central wafer regions but progressively suppressing defect accumulation at the wafer’s edge, particularly under low power conditions."
- **Location:** Sec. II B, p. 11
- **Type:** interpretation
- **Tier:** 2, a causal reading of a process trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Depends on:** C-01, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-09
- **Text (verbatim):** "The observed saturated exponential coupling between this effective defect state and copper density suggests a defect-enabled but self-limiting redistribution process"
- **Location:** Sec. III, p. 17
- **Type:** interpretation
- **Tier:** 2, a proposed mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a, Eq. (1)
- **References cited for it:** [31], [45]
- **Depends on:** C-02, C-03
- **Supplementary material:** not needed

## Group D: Plasma simulation

### D-01
- **Text (verbatim):** "stoichiometry of 1.7, beyond which oxygen content decreases progressively toward the wafer edge to 1.25."
- **Location:** Sec. II C, p. 12 (the sentence begins "The central wafer region (up to 20 mm radius) exhibits approximately constant SiOx")
- **Type:** model
- **Tier:** 2, a simulated film property that the forward link rests on
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a, Fig. S4
- **Supplementary material:** partly needed (Fig. S4), available
- **Checklist items:** P-4, P-12, P-27, P-28

### D-02
- **Text (verbatim):** "remains approximately constant near the wafer center (up to 20 mm radius) and from thereon decreases linearly to zero toward the outer edge."
- **Location:** Sec. II C, p. 12 (Ar+ flux; the following sentence gives energies of 25-27 eV falling to 17 eV)
- **Type:** model
- **Tier:** 1, a description of simulation output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b, 7c
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-27

### D-03
- **Text (verbatim):** "represent more direct or relative quantities and are therefore expected to be substantially less sensitive to such cumulative uncertainty propagation."
- **Location:** Sec. II C, p. 13 (said of "the simulated Ar+ ion flux and the SiOx stoichiometry", after the deposition rate is stated to be underestimated by about one order of magnitude)
- **Type:** method
- **Tier:** 2, a statement about model validity that the forward link rests on
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-27

### D-04
- **Text (verbatim):** "flux ratio at approximately unity within the parameter space explored by the atomistic plasma-surface simulations"
- **Location:** Sec. II C, p. 13 (the Ar+-to-Si flux ratio, with the Si flux taken from measured growth rates)
- **Type:** quantity
- **Tier:** 1, a ratio of a simulated and a measured flux
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b; growth rates not shown
- **Supplementary material:** not needed
- **Checklist items:** P-16

## Group E: Atomistic simulation

### E-01
- **Text (verbatim):** "the average incorporated Ar concentration remains nearly constant at 1.23 ± 0.37"
- **Location:** Sec. II C, p. 13 (units nm^-3)
- **Type:** quantity
- **Tier:** 1, a simulation output
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no figure or table)
- **Supplementary material:** not needed
- **Checklist items:** P-3

### E-02
- **Text (verbatim):** "occupy systematically distinct density scales, approximately separated by one order of magnitude each."
- **Location:** Sec. II C, p. 13-14 (said of Si dangling bonds, non-bridging oxygen and oxygen vacancies)
- **Type:** observation
- **Tier:** 1, read from a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-17

### E-03
- **Text (verbatim):** "the comparable range of oxygen vacancy densities obtained from MD and effectively derived from the device simulation ensembles in the previous Section II B provides qualitative cross-scale consistency"
- **Location:** Sec. II C, p. 14
- **Type:** comparison
- **Tier:** 2, the paper's one direct comparison of forward and reverse results
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a against Fig. 6
- **Depends on:** C-01, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-16

### E-04
- **Text (verbatim):** "the Si-Si to Si-O bond ratio identifies a stoichiometry driven topological transition near x ≈ 1.7, separating two distinct atomistic defect formation regimes."
- **Location:** Sec. II C, p. 14
- **Type:** interpretation
- **Tier:** 2, a new structural result from simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a, 8b
- **References cited for it:** [37], [43]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-29

### E-05
- **Text (verbatim):** "remain within experimentally reported ranges for ion-assisted sputtered silica, including densities of 1.91–2.38"
- **Location:** Sec. II C, p. 15 (simulated density and residual stress "between −53.48 MPa and −456.45 MPa" against densities of 1.91-2.38 g cm^-3 and stresses of -1 to -440 MPa [38] and -90 to -300 MPa [39])
- **Type:** comparison
- **Tier:** 1, a validation against literature ranges
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8c, Fig. S7
- **References cited for it:** [38], [39]
- **Supplementary material:** partly needed (Fig. S7), available
- **Checklist items:** P-29

### E-06
- **Text (verbatim):** "consistent with experimentally observed reductions in density and increasing open volume with increasing oxygen deficiency in SiOx"
- **Location:** Sec. II C, p. 15 (said of the simulated mass density below x ≈ 1.7)
- **Type:** comparison
- **Tier:** 1, a validation against an experiment
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8c
- **References cited for it:** [40]
- **Supplementary material:** partly needed (SI p. 5), available
- **Checklist items:** P-14, P-17, P-29

### E-07
- **Text (verbatim):** "The robustness of the structural descriptors with respect to the short impact-relaxation sequence was verified by additional equilibration of selected configurations"
- **Location:** Sec. V C, p. 30; SI p. 9-10
- **Type:** method
- **Tier:** 1, a robustness test
- **Headline:** no
- **Evidence offered in the paper:** SI p. 10 (deviation percentages)
- **Supplementary material:** fully needed, available
- **Checklist items:** P-11

### E-08
- **Text (verbatim):** "at random lateral positions with an impact energy of approximately 35 eV, based on the plasma simulations introduced in the preceding section."
- **Location:** Sec. V C, p. 29; Fig. 8 caption
- **Type:** method
- **Tier:** 1, a simulation setting
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7c
- **Supplementary material:** not needed
- **Checklist items:** P-15

### E-09
- **Text (verbatim):** "These electron processes are unlikely to constitute the primary origin of the observed structural modifications"
- **Location:** Sec. II C, p. 13; SI p. 4-5, 8-9
- **Type:** interpretation
- **Tier:** 1, an upper-bound estimate
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5, Eq. (S1), Table S1
- **Supplementary material:** fully needed, available

## Group F: Cross-scale link and significance

### F-01
- **Text (verbatim):** "we establish a multiscale framework connecting plasma-defined deposition conditions to macroscopic device functionality"
- **Location:** Abstract, p. 2; Sec. IV p. 18
- **Type:** significance
- **Tier:** 2, a new framework within established methods
- **Headline:** yes
- **Evidence offered in the paper:** Sec. II as a whole; Fig. 3
- **Depends on:** C-01, C-07, D-01, D-03, E-03, F-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-12, P-13

### F-02
- **Text (verbatim):** "we show that device behavior does not emerge from deterministic process-to-performance mappings, but from a probabilistic cascade spanning defect formation, defect-state evolution, and functional-regime emergence"
- **Location:** Abstract, p. 2; Sec. III p. 16; Sec. IV p. 18
- **Type:** interpretation
- **Tier:** 2, the paper's central interpretation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5, Fig. 6, Fig. 7, Fig. 8
- **Depends on:** B-06, C-01, F-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13

### F-03
- **Text (verbatim):** "wafer position emerges as the dominant source of systematic variability through plasma-induced gradients in SiOx stoichiometry and the"
- **Location:** Sec. IV, p. 18 (the sentence ends "ion-to-deposited-particle ratio, while power and deposition time further modulate the resulting defect-state distributions"); Sec. III p. 16
- **Type:** interpretation
- **Tier:** 2, a causal attribution
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 9, Fig. 5, Fig. 7
- **Depends on:** B-01, D-01, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12

### F-04
- **Text (verbatim):** "Atomistic simulations reveal a stoichiometry-dependent transition between distinct material-response regimes, providing a physical origin for the reconstructed"
- **Location:** Sec. IV, p. 18 (the sentence ends "defect-state landscape"); Sec. II C p. 15 ("provide the atomistic basis for the previously reconstructed defect state landscapes")
- **Type:** interpretation
- **Tier:** 2, the link between forward and reverse results
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7, Fig. 8, Fig. 6b
- **Depends on:** C-05, D-01, E-03, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-16

### F-05
- **Text (verbatim):** "macroscopic switching behavior is argued to arise from ensemble integration across spatially heterogeneous subdomains, providing a physical explanation for the pronounced variability of large-area devices"
- **Location:** Abstract, p. 2; Sec. III p. 17-18
- **Type:** interpretation
- **Tier:** 2, a proposed explanation
- **Headline:** no
- **Evidence offered in the paper:** argument in Sec. III; Fig. 9 (area)
- **References cited for it:** [4], [5], [31], [32], [46]
- **Depends on:** B-09
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-24

### F-06
- **Text (verbatim):** "Large-area devices therefore naturally exhibit probabilistic multifunctionality, whereas scaling toward smaller active volumes is expected to reduce ensemble averaging and promote more deterministic functional specialization."
- **Location:** Sec. III, p. 18
- **Type:** significance
- **Tier:** 2, a prediction
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** F-05
- **Supplementary material:** not needed

### F-07
- **Text (verbatim):** "These findings shift the perspective from deterministic defect engineering toward probabilistic defect-state design and establish a physically grounded framework for understanding and controlling functional variability"
- **Location:** Abstract, p. 2; Sec. IV p. 19
- **Type:** significance
- **Tier:** 2, a statement of implications
- **Headline:** no
- **Evidence offered in the paper:** the paper as a whole
- **Depends on:** F-01, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-13

### F-08
- **Text (verbatim):** "power regulates where and how strongly the defect-state transition develops, with lower power enabling earlier and more pronounced radial defect amplification"
- **Location:** Sec. III, p. 16
- **Type:** interpretation
- **Tier:** 2, a causal reading of a process trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-19

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Resistive switching in oxide-based devices is widely governed…" | F-07 (the gap the paper says it fills; background otherwise) |
| Abstract 2: "Here, we establish a multiscale framework…" | F-01 |
| Abstract 3: "By combining large-scale statistical analysis of more than 50,000…" | A-01, B-06, F-02 |
| Abstract 4: "Data-driven clustering reveals a continuous functional state space…" | A-05, C-01 |
| Abstract 5: "This latent descriptor is strongly coupled…" | C-04 |
| Abstract 6: "Furthermore, macroscopic switching behavior is argued to arise…" | F-05 |
| Abstract 7: "These findings shift the perspective…" | F-07 |
| Conclusion: "This work establishes a multiscale framework…" | F-01 |
| Conclusion: "By combining complementary reverse- and forward-engineering approaches, we show…" | F-02 |
| Conclusion: "Central to this framework is an effective latent defect-state description…" | C-01, C-04 |
| Conclusion: "Across these scales, wafer position emerges…" | B-01, F-03, C-06, C-08, F-08 |
| Conclusion: "Atomistic simulations reveal a stoichiometry-dependent transition…" | E-04, F-04 |
| Conclusion: "At the device scale, spatial integration across heterogeneous local states…" | F-05 |
| Conclusion: "More broadly, these findings shift the perspective…" | F-07 |

## Reading list for Phase 4

- [32] Yarragolla et al., arXiv:2609.10799: high priority; source of the device model and of every value in Fig. 6a (C-01, C-02, C-04).
- [31] Lamprecht et al., Adv. Funct. Mater. (2026): high priority; sole support for B-09 and for the Cu evidence behind C-04 and A-08.
- [30] Lamprecht et al., Adv. Eng. Mater. (2025): bears on the thickness alternative (C-08, F-03).
- [33] Wu et al. and [34] Gul and Efeoglu: the outside support for C-07.
- [40] Brusa et al.: the comparison in E-06.
- [58] van Hattum et al.: the support for B-08 and the working-point question (D-01).
