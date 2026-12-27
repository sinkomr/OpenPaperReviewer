# Phase 2: Claims registry

Page numbers are those of the arXiv PDF. "SI" means the supporting information, which was not supplied (see `00_extraction.md`, section 5).

## Group A: Structure, phase purity and homogeneity

### A-01
- **Text (verbatim):** "All diffraction patterns confirm the formation of phase-pure materials."
- **Location:** Results, p.3; Fig. 2a; SI Fig. S1
- **Type:** observation
- **Tier:** 1, routine claim for a lab-XRD characterization
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (five patterns); single B-site patterns only in SI Fig. S1
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-3, P-16

### A-02
- **Text (verbatim):** "Rietveld refinement of the RT-XRD reveals that all compositions crystallize in the cubic spinel structure with space group Fd3m."
- **Location:** Results, p.3; Fig. 2
- **Type:** observation
- **Tier:** 1, standard structural result
- **Headline:** no
- **Evidence offered in the paper:** lattice constants in Fig. 2b; no refinement plots or agreement factors for the XRD data
- **Depends on:** A-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-3, P-9

### A-03
- **Text (verbatim):** "A monotonic increase in the lattice constant is observed with increasing average B-site ionic radius, consistent with Vegard's law."
- **Location:** Results, p.3; Fig. 2b
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (six points)
- **Depends on:** A-02
- **Checklist items:** P-3, P-16, P-18

### A-04
- **Text (verbatim):** "the XPS mappings confirm a high degree of chemical homogeneity, with no detectable evidence of phase separation or elemental segregation at the microscale."
- **Location:** Results, p.3; Fig. 2c (50 µm spot); SI Fig. S2 (EDS)
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c for one sample; EDS maps for all compositions are in the SI
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-3, P-13

### A-05
- **Text (verbatim):** "indicating that the extremely high configurational disorder does not disrupt the long-range crystallographic order."
- **Location:** Results, p.4; Fig. 3a,b
- **Type:** interpretation
- **Tier:** 1, a spinel lattice with a multicomponent cation sublattice is the expected high-entropy outcome
- **Headline:** no
- **Evidence offered in the paper:** HAADF-STEM, FFT and simulated images for one sample
- **Depends on:** A-01
- **Checklist items:** P-13

### A-06
- **Text (verbatim):** "Atomic-scale elemental mapping of the same sample is shown in Figure 3(c). It highlights an excellent chemical homogeneity in the nanoscale in a highly disordered sample."
- **Location:** Results, p.4; Fig. 3c
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c EDS maps (11 elements, scale bars 1 nm)
- **Checklist items:** P-18

### A-07
- **Text (verbatim):** "modifications in the B-site environment lead to a systematic hardening of the Eg mode, resulting in its shift to higher wavenumbers."
- **Location:** Results, p.4–5; Fig. 4b
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b (four points) against average B-site radius
- **Checklist items:** P-3, P-16, P-18

### A-08
- **Text (verbatim):** "A comprehensive combination of XRD, SEM, STEM, XAS, XPS magnetization measurements, XMCD, and neutron powder diffraction unequivocally demonstrates the formation of chemically homogeneous single-phase high-entropy spinels that sustain long-range ferrimagnetic order despite extreme cationic disorder."
- **Location:** Conclusions, p.9
- **Type:** interpretation
- **Tier:** 2, a strong conclusion drawn from many techniques
- **Headline:** no
- **Evidence offered in the paper:** all the above
- **Depends on:** A-01, A-02, A-04, A-05, A-06, B-01, D-05
- **Checklist items:** P-13, P-14

## Group B: Magnetization and the TC systematics

### B-01
- **Text (verbatim):** "all mixed-cation compositions retain robust long-range magnetic ordering with well-defined ferrimagnetic transitions."
- **Location:** Results, p.5; Fig. 5a
- **Type:** observation
- **Tier:** 2, long-range ferrimagnetic order in a heavily mixed oxide needs more than one curve per sample
- **Headline:** no
- **Evidence offered in the paper:** FC susceptibility curves (Fig. 5a); NPD for one composition only (Fig. 7)
- **Supplementary material:** partly needed (magnetization data are said to be in the SI); not available
- **Checklist items:** P-5, P-8, P-13, P-25

### B-02
- **Text (verbatim):** "the experimentally measured TC values closely match those estimated from the arithmetic mean of the TC values of the corresponding single-B-site parent compounds"
- **Location:** Results, p.5–6; Fig. 5c
- **Type:** comparison
- **Tier:** 2, a new quantitative relation within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5c (five compositions); end-member TCs from [10–12]
- **References cited for it:** [10], [11], [12]
- **Depends on:** B-01, B-05
- **Checklist items:** P-3, P-4, P-17, P-21, P-23, P-24, P-26

### B-03
- **Text (verbatim):** "we uncover a strikingly linear dependence of the magnetic transition temperature (TC) on the TCs of the corresponding single B-site high-entropy systems."
- **Location:** Abstract; Fig. 5c caption
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5c
- **Depends on:** B-02, B-05
- **Checklist items:** P-21, P-22, P-23

### B-04
- **Text (verbatim):** "Remarkably, this trend persists even in highly complex (Ni0.2Mg0.2Co0.2Cu0.2Zn0.2)(Cr0.2Mn0.2Fe0.2Ga0.2X0.2)2O4, X = Al and Ti."
- **Location:** Abstract; p.9 (Conclusions); Fig. 5c
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5a, 5c for X = Al and X = Ti; no Ti end-member value is given
- **Depends on:** B-02
- **Checklist items:** P-22, P-23

### B-05
- **Text (verbatim):** "Magnetic transition temperatures for single B-site compositions are taken from ref [10, 11]"
- **Location:** Fig. 5 caption, p.6; also Fig. 1 caption ("[10–12]"), p.2
- **Type:** citation
- **Tier:** 1, input values taken from earlier work
- **Headline:** no
- **Evidence offered in the paper:** table beside Fig. 5c (Cr 35, Mn 88, Fe 650, Ga 0, Al 0 K); Fig. 1b
- **References cited for it:** [10], [11], [12]
- **Checklist items:** P-1, P-22

### B-06
- **Text (verbatim):** "the evolution of J mirrors that of TC, exhibiting a nearly arithmetic compositional dependence consistent with: J = Σ x_i J_i."
- **Location:** Results, p.5–6; Fig. 5b and caption
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b only; no values of µeff or J are given
- **Checklist items:** P-2, P-3, P-17, P-18

## Group C: XAS and XMCD

### C-01
- **Text (verbatim):** "Ni2+ and Cr3+ are found to occupy the octahedral site, while Fe3+ spectra resemble the site occupancy for both octahedral and tetrahedral sites, and Co XAS spectra mainly match Co2+ in tetrahedral geometry."
- **Location:** Results, p.7; Fig. 6
- **Type:** observation
- **Tier:** 1, standard comparison with reference spectra
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 compared with "earlier published multiplet calculations [5]"; no overlay shown
- **References cited for it:** [5]
- **Checklist items:** P-30

### C-02
- **Text (verbatim):** "the experimental spectrum was best reproduced using a weighted combination of approximately 45% Mn3+ (octahedral) and 55% Mn2+ (tetrahedral)."
- **Location:** Results, p.7; SI S5
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI S5 (not shown); CTM4XAS cited to [35], valences to [35–37]
- **References cited for it:** [35], [36], [37]
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-3, P-30

### C-03
- **Text (verbatim):** "The sign change of the XMCD signal confirms the ferrimagnetic ordering in the sample, a positive XMCD signal for the octahedral geometry, and a negative signal for the tetrahedral geometry, clearly seen for Ni and Co, respectively."
- **Location:** Results, p.7; Fig. 6
- **Type:** interpretation
- **Tier:** 1, site-resolved opposite polarization is the textbook XMCD signature of ferrimagnetism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 (XMCD at 100 K and 300 K, ±2 T)
- **Depends on:** C-01
- **Checklist items:** P-13, P-29

### C-04
- **Text (verbatim):** "The XMCD signal reverses sign, from positive to negative and vice versa, confirming that Fe and Mn occupy both octahedral and tetrahedral sites."
- **Location:** Results, p.7; Fig. 6
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 Fe and Mn XMCD
- **Depends on:** C-01
- **Checklist items:** P-30

### C-05
- **Text (verbatim):** "In the Table I, the magnetic moment values obtained from the sum-rule analysis for the different elements of the sample are displayed."
- **Location:** Results, p.7; Table I ("The error for each magnetic moment is ±10%."); Eqs. (2), (3)
- **Type:** quantity
- **Tier:** 2, quantitative sum-rule moments need valence-consistent hole counts and saturation
- **Headline:** no
- **Evidence offered in the paper:** Table I and the sum rules
- **References cited for it:** [39]
- **Checklist items:** P-3, P-9, P-11, P-15, P-17, P-29

## Group D: Neutron powder diffraction

### D-01
- **Text (verbatim):** "The refinement of the RT and 3 K NPD patterns (Figure 7 (a)) confirm a single-phase cubic spinel structure with space group Fd-3m and a lattice parameter of a = 8.3950 (1)."
- **Location:** Results, p.8; Fig. 7a; Table II
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a (3 K only), Table II (3 K only)
- **Checklist items:** P-3, P-5, P-16

### D-02
- **Text (verbatim):** "Refinement of the oxygen sublattice indicates full occupancy, confirming a stoichiometric oxide without detectable oxygen vacancies."
- **Location:** Results, p.8; Table II ("Occupancy 1, Fully occupied")
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table II oxygen row (no uncertainty on occupancy)
- **Depends on:** D-01
- **Checklist items:** P-3, P-27

### D-03
- **Text (verbatim):** "The large contrast in neutron scattering lengths among the constituent elements (e.g., Ni: 1.03 fm, Fe: 0.945 fm, Mn: -0.373 fm, Co: 0.249 fm, O: -0.5803 fm) enables sensitivity to site-specific occupancies despite the high compositional complexity"
- **Location:** Results, p.8, cited to [9]
- **Type:** method
- **Tier:** 1, standard values from tables
- **Headline:** no
- **Evidence offered in the paper:** values quoted in the text
- **References cited for it:** [9]
- **Checklist items:** P-15, P-27

### D-04
- **Text (verbatim):** "The refined cation distribution is consistent with the XAS and XMCD studies."
- **Location:** Results, p.8–9; Table II
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Table II against p.7; the refinement used the XAS and XMCD results as constraints ("To constrain the refinement, X-ray absorption spectroscopy (XAS) and X-ray magnetic circular dichroism (XMCD) results were incorporated")
- **Depends on:** C-01, C-02, C-04, D-03
- **Checklist items:** P-8, P-16, P-17, P-27

### D-05
- **Text (verbatim):** "the 3 K NPD data reveal clear long-range magnetic ordering (Fig. 7 (b))."
- **Location:** Results, p.8; Fig. 7b; abstract
- **Type:** observation
- **Tier:** 2, long-range ferrimagnetic order in a multicomponent oxide
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7a,b; Table II (Rmag 3.80, M(Td) 0.78(4) µB, M(Oct) 1.91(5) µB)
- **Depends on:** D-01
- **Checklist items:** P-3, P-5, P-13

### D-06
- **Text (verbatim):** "The absence of the (200) magnetic Bragg reflection at 2θ = 20.35° rules out non-collinear spin arrangements such as Yafet–Kittel-type canting, while the pronounced (400) reflection at 2θ = 41.21° supports a collinear ferrimagnetic configuration"
- **Location:** Results, p.8–9; Fig. 7b; cited to [40]
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b window to 33° only (the (200) region is visible, the (400) region is not); Fig. 7a
- **References cited for it:** [40]
- **Depends on:** D-05
- **Checklist items:** P-8, P-28

### D-07
- **Text (verbatim):** "The refined magnetic moments at the tetrahedral (MTd) and octahedral (MOct) sites (Table 1) are close to the value obtained from the XMCD data."
- **Location:** Results, p.9; Table I, Table II
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Tables I and II
- **Depends on:** C-05, D-05
- **Checklist items:** P-16, P-17, P-28

### D-08
- **Text (verbatim):** "these results provide direct microscopic validation of an effective exchange interaction governing the system."
- **Location:** Results, p.9
- **Type:** interpretation
- **Tier:** 3, a microscopic exchange claim inferred from site-averaged ordered moments
- **Headline:** no
- **Evidence offered in the paper:** NPD magnetic structure; no exchange constant is measured or computed
- **Depends on:** D-05, E-01
- **Checklist items:** P-8, P-12

## Group E: Interpretation and mechanism

### E-01
- **Text (verbatim):** "This averaging mechanism naturally explains the observed linear scaling of both TC and J, even in the maximally disordered composition"
- **Location:** Results, p.6; p.9–10 (Conclusions: "effective-medium scaling law")
- **Type:** interpretation
- **Tier:** 3, a mechanism claimed to explain a new scaling law
- **Headline:** no
- **Evidence offered in the paper:** the relation TC ∝ Jex J(J+1) and the statement that Jex is "an effective medium parameter"; no calculation or fit
- **References cited for it:** [16]
- **Depends on:** B-02, B-06, E-04
- **Checklist items:** P-6, P-8, P-12, P-26

### E-02
- **Text (verbatim):** "robust ferrimagnetic order can arise from, rather than be hindered by, extreme configurational disorder."
- **Location:** Abstract; p.9 (Results end); Conclusions ("disorder itself becomes the organizing principle")
- **Type:** interpretation
- **Tier:** 3, a causal claim that disorder produces order, against the field's expectation
- **Headline:** yes
- **Evidence offered in the paper:** all of Groups B and D; no low-disorder comparison
- **Depends on:** B-01, D-05, E-01
- **Checklist items:** P-6, P-8, P-12

### E-03
- **Text (verbatim):** "the A–B exchange network remains magnetically percolative, thereby sustaining coherent long-range ferrimagnetic order."
- **Location:** Results, p.6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; no percolation analysis
- **Depends on:** D-05
- **Checklist items:** P-8, P-12

### E-04
- **Text (verbatim):** "For the high-entropy spinel oxides, we have already observed that magnetism and the order parameter follow the mean-field model [16]."
- **Location:** Results, p.6
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [16] (same group)
- **References cited for it:** [16]
- **Checklist items:** P-12

### E-05
- **Text (verbatim):** "recent studies indicate that high-entropy alloys, despite their extreme chemical disorder, exhibit magnetic behavior that is well described within a mean-field framework [16, 41]."
- **Location:** Results, p.9
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [16] and [41] only
- **References cited for it:** [16], [41]
- **Checklist items:** P-12

### E-06
- **Text (verbatim):** "Despite the material's extremely high degree of disorder, absence of a dominant magnetic ion or a straightforward superexchange pathway"
- **Location:** Abstract; p.9 (Conclusions: "no dominant magnetic ion, unique exchange pathway, or chemically ordered magnetic sublattice exists")
- **Type:** interpretation
- **Tier:** 1, a description of the composition
- **Headline:** no
- **Evidence offered in the paper:** Table II occupancies; the TC table of Fig. 5c
- **Depends on:** B-05
- **Checklist items:** P-14, P-17

## Group F: Significance and context

### F-01
- **Text (verbatim):** "This establishes a pathway for predictively tuning magnetic transition temperatures in high-entropy oxides beyond conventional ordered systems."
- **Location:** Abstract; Conclusions ("a framework for the predictive design of functional magnetic oxides beyond conventional dilute or ordered systems")
- **Type:** significance
- **Tier:** 3, a general design principle from one family of five compositions
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5c
- **Depends on:** B-02, B-04, E-01
- **Checklist items:** P-6, P-12, P-14, P-26

### F-02
- **Text (verbatim):** "These results reveal a remarkable emergent predictability in ferrimagnetic (colinear magnetic structure) high-entropy spinel oxides"
- **Location:** Results, p.6; abstract ("emergent predictability")
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5c
- **Depends on:** B-02, B-04
- **Checklist items:** P-12, P-14, P-21

### F-03
- **Text (verbatim):** "entropy transforms chemical complexity from a destabilizing perturbation into a thermodynamic driving force that generates emergent magnetic behavior inaccessible in conventional ordered materials."
- **Location:** Conclusions, p.9
- **Type:** significance
- **Tier:** 3
- **Headline:** no
- **Evidence offered in the paper:** asserted; no comparison with conventional ordered materials
- **Depends on:** E-02
- **Checklist items:** P-6, P-12, P-14

### F-04
- **Text (verbatim):** "Studies on conventionally doped systems have shown that disorder can disrupt long-range magnetic order, often leading to glassy magnetic states, compositional inhomogeneities, or the emergence of Griffiths-like phases"
- **Location:** Introduction, p.1, cited to [2, 3]
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [2], [3]
- **References cited for it:** [2], [3]

### F-05
- **Text (verbatim):** "High-entropy stabilization chemistry is redefining materials design by transforming configurational disorder ... into a thermodynamic advantage that promotes phase stability and enables emergent functionalities."
- **Location:** Abstract, first sentence
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted in the abstract; background references [4–8] in the Introduction

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "High-entropy stabilization chemistry is redefining…" | F-05 |
| Abstract 2: "In this work, we investigate the evolution…" | description of the design; no separate claim (see B-02, A-02) |
| Abstract 3: "Upon introducing multicomponent B-site configurations, we uncover…" | B-03, B-02, B-05 |
| Abstract 4: "Remarkably, this trend persists…" | B-04 |
| Abstract 5: "Despite the material's extremely high degree of disorder, absence of a dominant magnetic ion…" | E-06, B-01, C-03, D-05, D-06 |
| Abstract 6: "These results reveal an emergent predictability…" | F-02, E-02 |
| Abstract 7: "This establishes a pathway for predictively tuning…" | F-01 |
| Intro 1: "In conventional solid-state chemistry, structural order…" | F-04 |
| Intro (design) "In this study, we propose a design framework…" | B-02, F-01 |
| Results (XRD): "All diffraction patterns confirm…" and following | A-01, A-02, A-03 |
| Results (EDS, XPS, STEM): "The EDS mappings confirm…" to "highly disordered sample" | A-04, A-05, A-06 |
| Results (Raman): "The Raman spectra exhibit four prominent bands…" | A-07 |
| Results (magnetization): "Temperature-dependent magnetization measurements…" | B-01, B-05, B-06 |
| Results (TC averaging): "Specifically, the experimentally measured TC…" | B-02, B-04 |
| Results (J and mean field): "To understand this behavior, we evaluated…" | B-06, E-01, E-03, E-04 |
| Results (XAS, XMCD): "To further probe the local electronic structure…" | C-01 to C-05 |
| Results (NPD): "To understand the nature of the long-range magnetic ordering…" | D-01 to D-08 |
| Results end: "Also, recent studies indicate…" | E-05, D-07 |
| Results end: "Together, these observations establish…" | D-08, E-01, E-02 |
| Conclusions 1: "In conclusion, the high-entropy stabilization route emerges…" | F-03 |
| Conclusions 2: "A comprehensive combination of XRD, SEM…" | A-08 |
| Conclusions 3: "By creating multicomponent B-site configurations, we demonstrate…" | B-02, B-03, B-06 |
| Conclusions 4: "Interestingly, this trend persists…" | B-04, E-06 |
| Conclusions 5: "The bulk magnetic ordering temperature follows a simple effective-medium scaling law…" | E-01 |
| Conclusions 6: "Also, detailed low-temperature XMCD and neutron diffraction…" | D-05, D-06, C-03 |
| Conclusions 7: "These observations provide microscopic evidence…" | D-08, E-03, E-02 |
| Conclusions 8: "The discovery of a predictable scaling relationship…" | B-06, F-02 |
| Conclusions 9: "More broadly, this work establishes a compositional route…" | F-01 |

## Reading list for Phase 4

[10], [11], [12], [16] (high priority in Phase 1, sources of the end-member TCs and of the mean-field basis); [41] and [14] (outside support for E-05 and for the baseline in B-02, brought in by this review); the neutron-scattering-length sources behind D-03 (C-005, C-006). [10] and [12] cannot be opened in full here and will be recorded at the level reached.
