# Phase 2: claims registry

## Group A: platform and g-tensors

### A-01
- **Text (verbatim):** "Replacing the conventional Si substrate with Ge, reduces the lattice mismatch between the strained quantum well and the substrate by a factor of four, resulting in nearly an order-of-magnitude lower threading-dislocation density"
- **Location:** Main, p. 2
- **Type:** citation
- **Tier:** 1, published material property
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [24]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-02
- **Text (verbatim):** "The qubits, 200 nm apart and embedded in a quantum dot crossbar array, have matching g-tensors"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, new measurement in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1d,e, 2; Supp. Fig. 2, Sec. 3
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-14, P-18

### A-03
- **Text (verbatim):** "the dominant out-of-plane principal component gz′ differs by only 0.3% and the in-plane component gx′ by 1.0%, both within the fit uncertainty, while the smallest component gy′ differs by 7%"
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 1, arithmetic on Fig. 2h
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2h
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-14

### A-04
- **Text (verbatim):** "retain well-aligned quantization axes for any considered magnetic-field orientation"
- **Location:** Abstract; p. 4-5; Fig. 3b
- **Type:** model
- **Tier:** 2, derived from fitted tensors
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3b, Eq. (7)
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-14

### A-05
- **Text (verbatim):** "preserves Pauli spin blockade for all in-plane field orientations"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 1, functional readout observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d, Supp. Fig. 2a (in-plane azimuth scans read out by PSB)
- **Depends on:** A-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-15

### A-06
- **Text (verbatim):** "all previously reported qubit pairs in heterostructures grown on Si wafers for which γmax ranges from 30◦ to 130◦ , with a median of 85◦ over 13 pairs"
- **Location:** p. 5; Supp. Table 1
- **Type:** comparison
- **Tier:** 2, comparison with literature
- **Headline:** no
- **Evidence offered in the paper:** Supp. Table 1
- **References cited for it:** [8], [18], [19], [21], [22]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-14, P-12

### A-07
- **Text (verbatim):** "the residual, orientation-tunable difference supplies the frequency separation needed, so that uniform quantization axes and distinguishable frequencies are realized simultaneously in the qubit pair"
- **Location:** p. 5; Fig. 3c
- **Type:** interpretation
- **Tier:** 1, follows from measured frequencies
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1d,e, 3c
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Group B: spin-electric susceptibility

### B-01
- **Text (verbatim):** "These rings enclose regions of high charge sensitivity, or hotspots, where the qubit resonance is highly sensitive to electric-field fluctuations."
- **Location:** p. 6; Fig. 4b,c
- **Type:** observation
- **Tier:** 2, description of new maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b,c
- **Supplementary material:** not needed (G' matrices available)
- **Checklist items:** P-15, P-19

### B-02
- **Text (verbatim):** "those observed here are notably narrow, remaining tightly concentrated around the in-plane (θB = 90◦ ), within a ±10◦ range"
- **Location:** p. 6
- **Type:** observation
- **Tier:** 1, read from maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b,c
- **Supplementary material:** not needed
- **Checklist items:** P-15

### B-03
- **Text (verbatim):** "This observed topology is remarkably consistent with theoretical simulations of spin-orbit qubits in the presence of dominant homogeneous strain"
- **Location:** p. 6; Conclusions
- **Type:** comparison
- **Tier:** 2, comparison with a model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4; Supp. Table 3
- **References cited for it:** [12]
- **Depends on:** B-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-11

### B-04
- **Text (verbatim):** "We obtain 0.5–5.5 % across all eight gate-qubit combinations, suggesting that they both experience an homogeneous strain over the 200 nm distance that separates them."
- **Location:** Supp. Sec. 4.2.1
- **Type:** interpretation
- **Tier:** 2, inference about strain
- **Headline:** no
- **Evidence offered in the paper:** Supp. Table 3
- **References cited for it:** [9], [12]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-7, P-14

## Group C: sweet spots and noise attribution

### C-01
- **Text (verbatim):** "By mapping the longitudinal spin-electric susceptibility, we identify common decoherence sweet spots"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, new measurement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5; Supp. Sec. 5
- **Depends on:** A-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-19

### C-02
- **Text (verbatim):** "demonstrate that coherence enhancement requires the concurrent suppression of charge and hyperfine noise"
- **Location:** Abstract; p. 8
- **Type:** interpretation
- **Tier:** 2, noise attribution
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5c-f; Supp. Fig. 3
- **Depends on:** C-01, C-05
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-7, P-20

### C-03
- **Text (verbatim):** "We attribute the lower coherence of Q1 to the minimum of its spin-electric susceptibility ξ (at θB = 90.25◦ ) being slightly offset from its hyperfine protection plane"
- **Location:** p. 8
- **Type:** interpretation
- **Tier:** 2, explanation of a qubit difference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-04
- **Text (verbatim):** "T2∗ remains limited to ≈ 3 µs, while T2H ranges from 3.5 to 5 µs"
- **Location:** p. 8; Fig. 5e
- **Type:** quantity
- **Tier:** 1, direct measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5e
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15

### C-05
- **Text (verbatim):** "indicating that charge noise is the limiting mechanism"
- **Location:** p. 8 (region III); restated in Conclusions ("electrical noise remains the limiting mechanism even under hyperfine-protected conditions")
- **Type:** interpretation
- **Tier:** 2, noise attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5e, xi curves; Supp. Sec. 5
- **Depends on:** C-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-14, P-20

### C-06
- **Text (verbatim):** "T2∗ stays limited to ≈ 2 to 3 µs, consistent with hyperfine-induced dephasing"
- **Location:** p. 8 (region IV)
- **Type:** interpretation
- **Tier:** 2, noise attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5f; Supp. Fig. 3
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-20

## Group D: low-field coherence

### D-01
- **Text (verbatim):** "T2∗ remains between 12 and 18 µs, with no clear field dependence"
- **Location:** p. 8; Fig. 6a
- **Type:** observation
- **Tier:** 1, direct measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-02
- **Text (verbatim):** "The weak field dependence of T2∗ is consistent with quasi-static Overhauser-field fluctuations from the 73 Ge nuclear bath"
- **Location:** p. 8
- **Type:** interpretation
- **Tier:** 2, noise attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a
- **References cited for it:** [27], [28]
- **Depends on:** D-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7, P-13, P-20

### D-03
- **Text (verbatim):** "Under these conditions and in the low-field regime, we measure an extended Hahn-echo coherence time of 396(5) µs"
- **Location:** Abstract; Fig. 6b,d
- **Type:** quantity
- **Tier:** 2, large value for the platform
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6b,d,f
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8, P-9, P-21

### D-04
- **Text (verbatim):** "a 1/f charge-noise spectrum is consistent with T2H increasing approximately as 1/|B|"
- **Location:** p. 8-9
- **Type:** interpretation
- **Tier:** 2, noise scaling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **References cited for it:** [34], [10], [8]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-20

### D-05
- **Text (verbatim):** "as previously observed in Si nanowires [10] and planar Ge hole qubits"
- **Location:** p. 9
- **Type:** citation
- **Tier:** 1, literature statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [10], [8]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-06
- **Text (verbatim):** "Notably, this extended coherence does not come at the expense of driving speed, with Rabi frequencies remaining in the sub-MHz range"
- **Location:** p. 9
- **Type:** interpretation
- **Tier:** 2, trade-off claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6c,d
- **References cited for it:** [35], [36]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-07
- **Text (verbatim):** "corresponding to a quality factor of 364"
- **Location:** Abstract; p. 9
- **Type:** quantity
- **Tier:** 2, figure of merit
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6d
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### D-10
- **Text (verbatim):** "At B = 30 mT, we obtain a Ramsey quality factor Q∗ = 2fRabi T2∗ ≈ 40 (Fig. 6c) and a Hahn-echo quality factor QH = 2fRabi T2H = 364 (Fig. 6d)."
- **Location:** p. 9
- **Type:** quantity
- **Tier:** 1, arithmetic on stated values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6c,d
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### D-08
- **Text (verbatim):** "They place Q2 among the most coherent hole spin qubits reported in planar Ge"
- **Location:** p. 9
- **Type:** comparison
- **Tier:** 2, benchmark claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6; citations
- **References cited for it:** [8], [26], [36]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-09
- **Text (verbatim):** "Ramsey fringes (Fig. 6e) drift between repetitions on a timescale of several minutes … In contrast, the Hahn-echo decay envelope (Fig. 6f) remains stable throughout the acquisition."
- **Location:** p. 9
- **Type:** observation
- **Tier:** 1, visible in raw data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6e,f
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Group E: conclusions and outlook

### E-01
- **Text (verbatim):** "This is in line with the value previously projected using a nuclear-spin free model of the same material platform [25]"
- **Location:** Conclusions
- **Type:** comparison
- **Tier:** 2, comparison with projection
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [25]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-02
- **Text (verbatim):** "magnetic-field alignment already unlocks much of the coherence expected from isotopic purification, while combining both approaches promises further gains since charge noise becomes the remaining limit"
- **Location:** Conclusions
- **Type:** interpretation
- **Tier:** 2, noise-budget inference
- **Headline:** no
- **Evidence offered in the paper:** agreement with [25]
- **References cited for it:** [25]
- **Depends on:** E-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-20

### E-03
- **Text (verbatim):** "This uniformity is consistent with the reduced strain fluctuations and electrostatic disorder of Ge/SiGe heterostructures grown on Ge wafers"
- **Location:** Conclusions
- **Type:** interpretation
- **Tier:** 2, material attribution
- **Headline:** no
- **Evidence offered in the paper:** one pair; citations
- **References cited for it:** [24], [25]
- **Depends on:** A-02, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-16

### E-04
- **Text (verbatim):** "These demonstrations provide a basis for extending noise-protected operation from a minimal two-site array to larger spin-qubit devices."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, outlook
- **Headline:** yes
- **Evidence offered in the paper:** the two-qubit results
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-16

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The strong spin-orbit interaction…" | background, no claim of this work |
| Abstract 2: "Decoherence sweet spots can…" | background |
| Abstract 3: "Extending this protection…" | background |
| Abstract 4: "Here we study the anisotropic…" | A-01 (platform) |
| Abstract 5: "The qubits, 200 nm apart…" | A-02, A-04 |
| Abstract 6: "By mapping the longitudinal…" | C-01, C-02 |
| Abstract 7: "Under these conditions…" | D-03, D-07 |
| Abstract 8: "These demonstrations provide…" | E-04 |
| Conclusions: "neighbouring hole spin qubits… share optimal operating conditions" | C-01 |
| Conclusions: "This uniformity is consistent…" | E-03 |
| Conclusions: "Despite the strong g-tensor anisotropy…" | A-04, A-07 |
| Conclusions: "The spin-electric susceptibilities…" | B-03, C-01 |
| Conclusions: "We show that both qubits reach…" | C-02 |
| Conclusions: "Crucially, coherence enhancement…" | C-04, C-05 |
| Conclusions: "Under enhancement conditions…" | D-03 |
| Conclusions: "This is in line…" | E-01 |
| Conclusions: "The agreement indicates…" | E-02 |
| Conclusions: "These results highlight… More broadly… Extending this study…" | outlook; E-03, E-04 |

Reading list for Phase 4: [8], [10], [12], [24], [25], [18]; [26], [36] for D-08.
