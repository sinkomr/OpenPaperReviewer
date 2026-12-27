# Phase 2: Claims registry

Page numbers are PDF pages of arXiv v1. Supplementary items (Figs. S1-S18) were not available (see `00_extraction.md`, section 5).

## Group A: Samples and structure

### A-01
- **Text (verbatim):** "Their chemical compositions were determined by energy-dispersive X-ray spectroscopy (EDX), with the Fe doping level ranging from x = 0 to x = 0.67."
- **Location:** Results, p. 5; Fig. 1e
- **Type:** quantity
- **Tier:** 1, routine characterization
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e (EDX maps); EPMA cross-check stated but in SI
- **Supplementary material:** partly needed (EPMA); not available
- **Checklist items:** P-3, P-19

### A-02
- **Text (verbatim):** "the crystal structure of Rh17-xFexS15 is essentially retained upon Fe substitution, with no impurity phases formed"
- **Location:** Results, p. 6; Fig. 1g
- **Type:** observation
- **Tier:** 1, routine; but the claim matters for the ferromagnetism argument
- **Headline:** no
- **Evidence offered in the paper:** powder XRD for x = 0 and x = 0.67 only (Fig. 1g, Fig. S2)
- **Supplementary material:** partly needed (Fig. S2); not available
- **Checklist items:** P-12, P-28

### A-03
- **Text (verbatim):** "The results show a consistent doping level with EDX and homogeneous elemental distributions throughout the samples."
- **Location:** Results, p. 5; Fig. 1e
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** EDX maps with a 20 µm scale bar (Fig. 1e); EPMA in SI
- **Supplementary material:** partly needed (EPMA); not available
- **Checklist items:** P-12, P-28

### A-04
- **Text (verbatim):** "The diffraction peaks of Rh17-xFexS15 (x = 0.67) are marginally shifted to lower angles compared with Rh17S15, indicating a slight increase in the lattice parameter upon Fe doping."
- **Location:** Results, p. 6; Fig. 1g, Fig. S2
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1g (patterns over 20-80 degrees; no lattice parameters given)
- **Supplementary material:** partly needed (Fig. S2); not available
- **Checklist items:** P-3, P-17

### A-05
- **Text (verbatim):** "as Rh occupies four distinct crystallographic sites, the specific Rh site substituted by Fe cannot be unambiguously determined in this study"
- **Location:** Results, p. 5
- **Type:** method
- **Tier:** 1, a stated limitation
- **Headline:** no
- **Evidence offered in the paper:** statement of fact about the measurements
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Group B: Electronic structure (DFT)

### B-01
- **Text (verbatim):** "conclusively identifies Rh17S15 as an enforced semimetal wherein the Fermi-level band crossings are symmetry-protected and cannot be gapped without breaking crystalline symmetries"
- **Location:** Results, p. 5; Fig. 1b-d
- **Type:** model
- **Tier:** 2, a calculation within an established framework
- **Headline:** no
- **Evidence offered in the paper:** DFT band structure, surface-state map and a symmetry-indicator and Wannier-charge-centre analysis described in prose; no calculation details in the main text
- **References cited for it:** [29]
- **Supplementary material:** partly needed (calculation settings); not available
- **Checklist items:** P-2, P-13

### B-02
- **Text (verbatim):** "The electronic specific heat coefficient is estimated to be γ = 35.2 mJ mol−1 K−2. As will be shown later, the experimental specific coefficient is 3 times larger than the calculated value, indicating strong electron correlations in this material."
- **Location:** Results, p. 5; Fig. 1c; p. 8
- **Type:** comparison
- **Tier:** 1, routine comparison of experiment with band theory
- **Headline:** no
- **Evidence offered in the paper:** DFT DOS at E_F (Fig. 1c) and the fitted γ = 113 mJ mol-1 K-2 (Fig. 2h)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-03
- **Text (verbatim):** "characterized by an enhanced Sommerfeld coefficient γ arising from the flat topological band and many-body correlations"
- **Location:** Abstract; Results p. 4-5; Fig. 1b,c
- **Type:** interpretation
- **Tier:** 3, would assign the origin of the mass enhancement to band topology
- **Headline:** yes
- **Evidence offered in the paper:** flat-band segments and van Hove peaks in the calculated bands and DOS (Fig. 1b,c); the 3-fold ratio of measured to calculated γ
- **Depends on:** B-01, B-02, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-13

## Group C: Transport and Kondo interpretation

### C-01
- **Text (verbatim):** "The superconducting transition temperature (Tc), defined as the onset temperature of superconductivity, is progressively suppressed by Fe doping, decreasing from 5.3 K for (x = 0) to 1.85 K for (x = 0.48)."
- **Location:** Results, p. 6; Fig. 2a,c; Fig. 3a
- **Type:** observation
- **Tier:** 1, routine (pair breaking by substitution)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,c; magnetization for x = 0, 0.10 (Fig. 3a); low-T resistance for x ≥ 0.27 in SI
- **Supplementary material:** partly needed (Figs. S7, S10, S12); not available
- **Checklist items:** P-3, P-21

### C-02
- **Text (verbatim):** "For x = 0.67, no superconductivity is observed down to 0.4 K."
- **Location:** Results, p. 6; Fig. S14
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. S14 only; Fig. 2a shows the x = 0.67 curve to 2 K
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-3

### C-03
- **Text (verbatim):** "With increasing Fe content (x), superconductivity is gradually suppressed, whereas the carrier density ne initially increases with doping and then plateaus upon further Fe substitution."
- **Location:** Results, p. 6; Fig. 2b,c
- **Type:** quantity
- **Tier:** 2, a derived quantity that later claims rely on
- **Headline:** no
- **Evidence offered in the paper:** linear fits to ρyx at 10 K, n_e = 1/(e R_H)
- **References cited for it:** none for the one-band analysis
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-25, P-26

### C-04
- **Text (verbatim):** "revealing a clear-cut logarithmic increase in resistivity with decreasing temperature, which is consistent with a Kondo-like scattering scenario"
- **Location:** Results, p. 6-7; Fig. 2e; Fig. S7
- **Type:** observation
- **Tier:** 2, an interpretation needing the alternatives excluded
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e (x = 0.27, 0-60 K); Fig. S7 (semi-log plot, field dependence); an SI discussion of electron-electron interaction and weak localization
- **References cited for it:** [30]-[33]
- **Supplementary material:** partly needed (Fig. S7, SI discussion); not available
- **Checklist items:** P-10, P-29

### C-05
- **Text (verbatim):** "samples with x = 0.27, 0.34, and 0.67 display negative MR at low fields, which crosses over to positive MR at higher fields."
- **Location:** Results, p. 7; Fig. 2d
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Supplementary material:** not needed
- **Checklist items:** P-17

### C-06
- **Text (verbatim):** "the Kondo screening becomes coherent, manifested by a renormalized Kondo resonance, and the ground state exhibits a large quasiparticle effective mass"
- **Location:** Results, p. 7; Fig. 2e,f
- **Type:** interpretation
- **Tier:** 3, would establish Kondo-lattice coherence and heavy-electron formation in a d-electron compound
- **Headline:** yes
- **Evidence offered in the paper:** a maximum in ρ(T) at T* = 7 K for x = 0.27 (Fig. 2e) interpreted by analogy with CeCoIn5 and CeCu6; schematic in Fig. 2f; γ and m* values
- **References cited for it:** [39]-[44]
- **Depends on:** C-04, C-05, D-02
- **Supplementary material:** partly needed (Fig. S3); not available
- **Checklist items:** P-7, P-11, P-12, P-30

## Group D: Specific heat and derived quantities

### D-01
- **Text (verbatim):** "The fitting yields γ = 113 mJ mol−1 K−2 for Rh17S15, consistent with previously reported values"
- **Location:** Results, p. 8; Fig. 2g,h
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2g,h
- **References cited for it:** [18], [45]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### D-02
- **Text (verbatim):** "γ reaches a maximum value of 312 mJ mol-1 K-2, nearly three times larger than that of the parent compound."
- **Location:** Results, p. 8; Fig. 2g,h; abstract
- **Type:** quantity
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2g (C vs T with a three-term fit) and Fig. 2h; fit ranges in SI
- **Depends on:** D-01
- **Supplementary material:** partly needed (fit ranges); not available
- **Checklist items:** P-3, P-9, P-10, P-23

### D-03
- **Text (verbatim):** "At x = 0.67, m* is enhanced to 45 m0"
- **Location:** Results, p. 8; Fig. 2h
- **Type:** quantity
- **Tier:** 2, derived quantity
- **Headline:** yes
- **Evidence offered in the paper:** m* "estimated" from n_e and γ ([19, 24, 45]); formula not given
- **References cited for it:** [19], [24], [45]
- **Depends on:** C-03, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-25, P-26

### D-04
- **Text (verbatim):** "γ reaches 312 mJ mol-1K-2, second only to the well-documented d-electron heavy-fermion material LiV2O4."
- **Location:** Abstract; Results p. 8
- **Type:** comparison
- **Tier:** 3, a ranking among all d-electron heavy fermions
- **Headline:** yes
- **Evidence offered in the paper:** γ = 312 mJ mol-1 K-2 against γ = 420 mJ mol-1 K-2 for LiV2O4 [46]; no table of other d-electron compounds
- **References cited for it:** [46], [7]-[9]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-24

### D-05
- **Text (verbatim):** "This value is remarkably large among d-electron based materials and comparable to that of f-electron heavy-fermion materials"
- **Location:** Results, p. 8
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** γ = 200 mJ mol-1 K-2 at x = 0.27, no comparison table
- **References cited for it:** [7]-[9], [42]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-24

### D-06
- **Text (verbatim):** "With increasing Fe content, this jump vanishes within the measured temperature range (down to 2 K)."
- **Location:** Results, p. 7-8; Fig. 2g
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2g
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-07
- **Text (verbatim):** "As x increases, λe-p decreases gradually, mirroring the suppression trend of Tc (Fig. 2c)."
- **Location:** Results, p. 8; Fig. 2i
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Eq. 3 with μ* = 0.13, Θ_D from β, onset Tc
- **References cited for it:** [47]
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-35

### D-08
- **Text (verbatim):** "Notably, it is found that Rh17-xFexS15 samples with x ≤ 0.67 fall well within the unconventional superconductivity regime, suggesting that the superconductivity in this system may be unconventional."
- **Location:** Results, p. 8; Fig. 2j
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2j, using T_F from n_e and m*
- **References cited for it:** [48], [49]
- **Depends on:** C-03, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7, P-16

## Group E: Magnetism

### E-01
- **Text (verbatim):** "Notably, for x ≥ 0.27, the ZFC and FC branches bifurcate at a finite temperature, and a peak emerges at Tf in the ZFC curves, which is a typical signature of a spin-glass transition."
- **Location:** Results, p. 9; Fig. 3a
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a insets (Tf = 2.7, 2.9, 3.2, 7.0 K); ac χ only for x = 0.67 (Fig. 3b)
- **References cited for it:** [50]
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-27

### E-02
- **Text (verbatim):** "leading to a spin glass ground state induced by the competing ferromagnetic and antiferromagnetic exchange interactions"
- **Location:** Abstract; Results p. 9; Fig. 3a-d
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** ZFC/FC (Fig. 3a), ac χ (Fig. 3b, x = 0.67), hysteresis at 2 K (Fig. 3c); no data on the signs of exchange in the doped samples
- **Depends on:** E-01, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-27

### E-03
- **Text (verbatim):** "A clear hysteresis loop is seen for Rh17S15 at 300 K, with Hc = 75 Oe (Fig. 3e and Fig. S5)."
- **Location:** Results, p. 9; Fig. 3e,g
- **Type:** observation
- **Tier:** 2, a new observation within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** M-H loop at 300 K (Fig. 3e, M of order 10^-4 emu/g) and MOKE loops at 100, 200, 300 K (Fig. 3g)
- **References cited for it:** [19]
- **Supplementary material:** partly needed (Fig. S5); not available
- **Checklist items:** P-9, P-28

### E-04
- **Text (verbatim):** "With increasing x, the room-temperature WFM gradually weakens and eventually disappears for x = 0.67, where the M-H curve becomes linear, typical of a paramagnetic response (Fig. 3f)."
- **Location:** Results, p. 9; Fig. 3f
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** normalised M/M(2000 Oe) loops at 300 K (Fig. 3f); absolute data in SI
- **Depends on:** E-03
- **Supplementary material:** partly needed (Figs. S8-S15); not available
- **Checklist items:** P-8, P-9, P-28

### E-05
- **Text (verbatim):** "This observation also confirms that the WFM in Rh17S15 is intrinsic rather than arising from magnetic impurities."
- **Location:** Results, p. 9
- **Type:** interpretation
- **Tier:** 3, would establish a new ferromagnetic state in a superconducting mineral
- **Headline:** yes
- **Evidence offered in the paper:** the E-04 observation; earlier arguments in [19]
- **References cited for it:** [19]
- **Depends on:** E-03, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-11, P-12, P-28

### E-06
- **Text (verbatim):** "the pronounced Curie-Weiss-like increase in susceptibility with decreasing temperature strongly indicates the formation of local magnetic moments in Rh17S15"
- **Location:** Discussion, p. 12; Fig. S5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5 (not available); the fit values are in [19]
- **References cited for it:** [19]
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-7, P-34

### E-07
- **Text (verbatim):** "This finding strongly supports the notion that the local magnetic moments in Rh17S15 indeed originate from strong e-e correlations."
- **Location:** Discussion, p. 12; Figs. S17-S18
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** DFT+U results that give a moment of about 0.1 µB only for U of about 5-6 eV ("Fig. S5 and S18")
- **References cited for it:** [61]-[63]
- **Depends on:** E-06
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-2, P-34

## Group F: High pressure

### F-01
- **Text (verbatim):** "under high pressures, however, we observe the reentrant superconductivity in both pristine and Fe-doped samples"
- **Location:** Abstract; Results p. 10-11; Fig. 4
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** x = 0.27 (Fig. 4b,c) and x = 0.67 (Fig. 4d-f); pristine shown only in [19]
- **References cited for it:** [19]
- **Depends on:** F-02, F-05
- **Supplementary material:** partly needed (Fig. S9); not available
- **Checklist items:** P-5, P-31

### F-02
- **Text (verbatim):** "Above 80 GPa, resistivity drops sharply and superconductivity reemerges, with Tc significantly higher than the ambient-pressure value."
- **Location:** Results, p. 10; Fig. 4b,c
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b,c for x = 0.27
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-31

### F-03
- **Text (verbatim):** "a structural transition as the origin of high-pressure superconducting phase can be ruled out by synchrotron XRD measurements (Fig. S17)"
- **Location:** Results, p. 10
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S17 only
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-33

### F-04
- **Text (verbatim):** "Between P1 and P2, the curves switch to insulating behavior, i.e., it increases with decreasing temperature."
- **Location:** Results, p. 10; Fig. 4d,e,k
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d,e; Hall and MR anomalies at P1, P2 (Fig. 4i,j)
- **Supplementary material:** not needed
- **Checklist items:** P-17

### F-05
- **Text (verbatim):** "At higher pressures, zero-resistance superconductivity is observed, with the superconducting Tc continuously rising to 4.5 K with pressure up to 130.90 GPa."
- **Location:** Results, p. 10; Fig. 4f,k
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4f (R/R(300 K) vs T), onset Tc
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-31

### F-06
- **Text (verbatim):** "The bulk nature of the observed superconductivity for x = 0.67 was confirmed by its upper critical field and the characteristic I-V curves at 121.92 GPa"
- **Location:** Results, p. 10; Fig. 4g,h
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Hc2(T) from onset Tc (Fig. 4g inset); I-V curves (Fig. 4h)
- **Depends on:** F-05
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12, P-32

### F-07
- **Text (verbatim):** "This value is marginally higher than the weak-coupling Pauli paramagnetic limit 1.84Tc (= 8.3 T), signifying unusual superconductivity."
- **Location:** Results, p. 10; Fig. 4g inset
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** GL fit of onset-Tc points to μ0Hc2(0) = 9.9 T
- **Depends on:** F-05
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-20, P-21

## Group G: Interpretation and significance

### G-01
- **Text (verbatim):** "suggest that the superconductivity in this system is likely mediated by the intrinsic spin fluctuations and may thus be unconventional"
- **Location:** Abstract; Introduction p. 3; Discussion
- **Type:** interpretation
- **Tier:** 3, would assign an unconventional pairing mechanism
- **Headline:** yes
- **Evidence offered in the paper:** the coexistence of magnetic states, enhanced γ and the Uemura plot; no spin-fluctuation, gap-symmetry or pairing measurement
- **References cited for it:** none specific to the claim
- **Depends on:** E-02, D-08, F-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-12, P-13

### G-02
- **Text (verbatim):** "Rh17S15 possesses a highly symmetric cubic structure, disfavoring any geometric frustration."
- **Location:** Discussion, p. 12; abstract ("frustration-free, d-based superconductors")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the structure type alone
- **Supplementary material:** not needed
- **Checklist items:** P-13

### G-03
- **Text (verbatim):** "Here we report the emergence of novel ferromagnetism in the d-electron rhodium sulfide Rh17S15 superconductor"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** E-03; the weak ferromagnetism is attributed to earlier work ([19]) in the Introduction and Results
- **References cited for it:** [19]
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-13

### G-04
- **Text (verbatim):** "paving a pathway to realizing topological-Kondo semimetals in d-electron-based materials"
- **Location:** Discussion, p. 13
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** DFT topology (B-01), Kondo interpretation (C-06); no experimental topological measurement
- **Depends on:** B-01, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Superconductivity emerging from or in the vicinity of magnetic states…" (framing statement) | G-01 |
| Abstract 2: "Here we report the emergence of novel ferromagnetism…" | G-03, E-03, E-05, B-03, B-02 |
| Abstract 3: "We further demonstrate that the ferromagnetism can be tuned via Fe substitution…" | E-01, E-02, E-04 |
| Abstract 4: "Fe doping results in a further enhancement of both the γ and electron effective masses." | D-02, D-03 |
| Abstract 5: "At a doping level of x = 0.67 in Rh17-xFexS15, γ reaches 312…" | D-04 |
| Abstract 6: "Furthermore, upon applying pressure, superconductivity is first suppressed…" | F-01, F-02, F-05 |
| Abstract 7: "Our results not only demonstrate the unusual magnetic states and possible heavy-fermion features…" | C-06, G-02, G-01 |
| Results, structure and electronic structure (pp. 4-6) | A-01 to A-05, B-01, B-02 |
| Results, transport (pp. 6-7) | C-01 to C-06 |
| Results, heat capacity and derived quantities (pp. 7-8) | D-01 to D-08 |
| Results, magnetism (p. 9) | E-01 to E-05 |
| Results, pressure (pp. 10-11) | F-01 to F-07 |
| Discussion: local moments from U (p. 12) | E-06, E-07 |
| Discussion: frustration, orbital-selective Mott transition, topology (pp. 12-13) | G-02, G-04 (the orbital-selective Mott paragraph is explicitly left open by the authors and carries no claim) |

## Reading list for Phase 4

[19] (main outside support for E-05, E-06, G-03, F-01), [46] (D-04), [17] (natural mineral and disorder), [62] (E-07), [9] and [45] (comparators for D-01, D-04), [18], and the uncited Naren et al. work [C-002] that bears on C-04, D-02 and E-01.
