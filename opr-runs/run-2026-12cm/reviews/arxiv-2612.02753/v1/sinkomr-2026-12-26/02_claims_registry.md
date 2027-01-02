# Phase 2: claims registry

## Group A: pipeline and experimental methods

### A-01
- **Text (verbatim):** "The corresponding projected displacement field is therefore obtained from the phase of the complex sample density as: ug (r) ≡ g · u(r) = φ (r)/2π"
- **Location:** p.4-5, Eqs. 1-3
- **Type:** method
- **Tier:** 1, standard relation
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 1-3
- **References cited for it:** [41]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-02
- **Text (verbatim):** "Both approaches produce very similar displacement and strain fields, although slightly higher strain maxima are obtained from the OVITO analysis (see Fig. 3b)."
- **Location:** p.5, Fig. 3
- **Type:** comparison
- **Tier:** 1, numerical cross-check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a-d
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-03
- **Text (verbatim):** "This difference is consistent with the smaller spatial averaging length used in the atomistic analysis."
- **Location:** p.5
- **Type:** interpretation
- **Tier:** 1, routine explanation
- **Headline:** no
- **Evidence offered in the paper:** voxel 12.76 Å versus radius 10 Å
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-6

### A-04
- **Text (verbatim):** "Consequently, when the displacement field is strongly heterogeneous within the spatial sampling interval, the resulting projected strain represents a spatially averaged projected strain along the scattering-vector direction rather than the local atomistic strain."
- **Location:** p.5
- **Type:** method
- **Tier:** 1, follows from sampling
- **Headline:** no
- **Evidence offered in the paper:** Sec. on 3D fields; Fig. 6
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-05
- **Text (verbatim):** "Note that the ratios used for the twinned Au and Pt NCs differ from the theoretical surface energies of Pt31–33 , implying that the nanocrystals did not reach their thermodynamic equilibrium shape."
- **Location:** p.2
- **Type:** interpretation
- **Tier:** 1, inference from shape
- **Headline:** no
- **Evidence offered in the paper:** asserted; ratios not given
- **References cited for it:** [31], [32], [33]
- **Supplementary material:** partly needed
- **Checklist items:** P-6

### A-06
- **Text (verbatim):** "Finally, Au nanocrystals were also prepared by dewetting a 20-nm thin Pt film on an ‘epi-ready’ c-plane oriented sapphire substrate."
- **Location:** p.15, Methods
- **Type:** method
- **Tier:** 1, sample preparation
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-07
- **Text (verbatim):** "We measured the 111 Pt Bragg reflection in three-dimensions by rotating the particle around the Bragg angle (20◦ ) through 3◦ , in steps of 0.012◦ ."
- **Location:** p.15, Methods
- **Type:** method
- **Tier:** 1, acquisition setting
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group B: size and voxel effects

### B-01
- **Text (verbatim):** "Regarding the size effects, apart from the larger contribution of the surface layers in the smaller crystal, the bulk retrieved displacement field appears to be relatively independent of the NC size."
- **Location:** p.7, Fig. 4d,e
- **Type:** model
- **Tier:** 1, expected from elasticity
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d,e
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-02
- **Text (verbatim):** "for a free standing particle, the 3D displacement field only depends on the NC shape, i.e. the distribution of the surface area between its different families of facets."
- **Location:** p.7, Supplementary Fig. 1
- **Type:** model
- **Tier:** 2, general statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d,e; Supplementary Fig. 1
- **Depends on:** B-01
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-11

### B-03
- **Text (verbatim):** "The strain being the derivative of the displacement, the bulk strain scales with the size of the NC."
- **Location:** p.7
- **Type:** model
- **Tier:** 1, calculus
- **Headline:** no
- **Evidence offered in the paper:** argument from Fig. 4
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-04
- **Text (verbatim):** "The strain extrema for the 160 nm NC are five times lower than in the 32 nm NC, this number corresponds to both the ratio between their size and voxel size."
- **Location:** p.7, Fig. 5b,d
- **Type:** quantity
- **Tier:** 1, ratio of two plots
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b,d
- **Depends on:** B-03
- **Supplementary material:** partly needed
- **Checklist items:** P-6

### B-05
- **Text (verbatim):** "This is also true to some extent for the surface strain as shown in Figures 5b-d, where the ratio between the voxel size and the NC size is kept constant and similar to the experimental one"
- **Location:** p.7, Fig. 5
- **Type:** method
- **Tier:** 1, simple ratio
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 caption; Supplementary Table 1
- **Supplementary material:** partly needed
- **Checklist items:** P-6

### B-06
- **Text (verbatim):** "However, the large strain on the topmost surface layers (typically on the order of few 10−2 ) is mostly independent of the NC size, implying that this is likely affected by the choice of the voxel size."
- **Location:** p.7
- **Type:** model
- **Tier:** 1, expected local effect
- **Headline:** no
- **Evidence offered in the paper:** Supplementary Figs. 7, 8
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-4

### B-07
- **Text (verbatim):** "For example, the average ε111 on the (1̄ 1̄ 1̄) facets drops from -3.5 × 10−3 for a 0.254 nm voxel size to -0.9 × 10−3 for a 0.761 nm voxel size."
- **Location:** p.9, Fig. 6e
- **Type:** quantity
- **Tier:** 1, read from plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a-e
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-08
- **Text (verbatim):** "As the strain variations are smoother and more gradual away from the free surfaces, the bulk strain is significantly less sensitive to the voxel size."
- **Location:** p.9, Supplementary Fig. 11
- **Type:** model
- **Tier:** 1, expected from averaging
- **Headline:** no
- **Evidence offered in the paper:** Supplementary Fig. 11
- **Depends on:** A-04
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-4

### B-09
- **Text (verbatim):** "As shown in Fig. 5 and Supplementary Figure 2, the magnitude of the interfacial strain that yields the best agreement with the experimental data roughly scales with the size of the NC."
- **Location:** p.7, Fig. 5
- **Type:** model
- **Tier:** 2, used to extrapolate
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b-d; Supplementary Fig. 2
- **Depends on:** B-03
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-5, P-11

## Group C: experiment versus simulation

### C-01
- **Text (verbatim):** "These features are quantitatively reproduced through simulations of nanocrystals, typically a few tens of nanometres in size, using interatomic potentials"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, quantitative agreement needs a metric
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, 7-10
- **Depends on:** A-01, B-09
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-2, P-5, P-9

### C-02
- **Text (verbatim):** "As seen in Figs. 5b-d, the experimental trends are very well reproduced in simulation, using the potential from Foiles et al.38 , independently of the size of the simulated NC."
- **Location:** p.7, Fig. 5
- **Type:** comparison
- **Tier:** 2, central comparison
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5a-d
- **References cited for it:** [38]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-9

### C-03
- **Text (verbatim):** "The agreement with the experimental data is slightly better for the larger simulated NC, for example, the compressive strain on the (1̄ 1̄ 1) facet is captured for the 160 nm NC but not in the 32 nm NC"
- **Location:** p.7, Fig. 5b,d
- **Type:** comparison
- **Tier:** 2, facet-level agreement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a,b,d
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-04
- **Text (verbatim):** "This is probably due to the fact that both {0 0 1} and {1 1 3} facets tend to go into tension during relaxation. This surface strain state is well captured in the simulation."
- **Location:** p.13, Fig. 10
- **Type:** comparison
- **Tier:** 2, facet-family statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10a-d
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6

### C-05
- **Text (verbatim):** "As shown in Fig. 8b, not only the surface strain but also the bulk strain field can be reasonably well reproduced when using the appropriate potential and boundary conditions."
- **Location:** p.10, Fig. 8
- **Type:** comparison
- **Tier:** 2, volume comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a,b
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### C-06
- **Text (verbatim):** "Based on the simulated data, it appears that a compressive in-plane tensile strain (resulting in a tensile ε111 out-of-plane strain due to Poisson’s effect) with a magnitude of -0.26% (see Fig. 8b) allows to obtain the best agreement"
- **Location:** p.10, Fig. 8
- **Type:** model
- **Tier:** 2, fitted boundary condition
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8b-f; Supplementary Fig. 2b (p.7)
- **Depends on:** C-05
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-3, P-4

### C-07
- **Text (verbatim):** "Based on Supplementary Figure 2a, we can therefore estimate that at 450◦ C the experimental NC experiences a compressive strain of the order of -0.025 % with respect to its average heterogeneous strain."
- **Location:** p.7
- **Type:** quantity
- **Tier:** 2, quantitative inference
- **Headline:** no
- **Evidence offered in the paper:** Supplementary Fig. 2a; Fig. 5
- **Depends on:** B-09, C-02
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-2, P-5

### C-08
- **Text (verbatim):** "A 0.9%, 0.5% and 0.3% was applied for a 25 nm, 50 nm and 75 nm NC respectively. When extrapolating to the experimental size of 360 nm, this gives an in-plane tensile strain of 0.06%."
- **Location:** p.12, Fig. 9
- **Type:** quantity
- **Tier:** 2, quantitative inference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9f
- **Depends on:** C-18
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6

### C-09
- **Text (verbatim):** "The interatomic potential has a large influence on the 3D strain distribution."
- **Location:** p.9, Fig. 7b,c
- **Type:** model
- **Tier:** 1, known sensitivity
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b,c
- **References cited for it:** [38], [39]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-10
- **Text (verbatim):** "In contrast, the simulated strain field with the Foiles86 potential is much more consistent with the experimental one (see Fig. 7b.)"
- **Location:** p.9, Fig. 7
- **Type:** comparison
- **Tier:** 2, choice of model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a-c
- **References cited for it:** [38], [39]
- **Depends on:** C-09
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-10

### C-11
- **Text (verbatim):** "Since the Foiles86 potential was fitted to the elastic constants of Pt and validated against surface properties, it may provide a more realistic description of the stress–strain response and surface relaxation in the nanoparticle."
- **Location:** p.9
- **Type:** interpretation
- **Tier:** 2, causal explanation
- **Headline:** no
- **Evidence offered in the paper:** literature description
- **References cited for it:** [38], [39]
- **Depends on:** C-10
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-12
- **Text (verbatim):** "a recent study of individual Pd nanocrystals by Atlan et al. showed that the conventional EAM Foiles86 potential developed for fcc metals was unable to reproduce the experimentally measured surface strain of Pd nanoparticles44 . In that work, a machine-learning Atomic Cluster Expansion (ACE) potential"
- **Location:** p.9
- **Type:** citation
- **Tier:** 1, cited result
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [44], [45]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-13
- **Text (verbatim):** "From the simulated strain distributions, it is obvious that an in-plane tensile strain imposed on its bottom (1̄ 1̄ 1̄) interfacial plane (see Fig. 7d) or a free standing NC (see Fig. 7e) do not correspond to the experimental conditions."
- **Location:** p.10, Fig. 7
- **Type:** comparison
- **Tier:** 2, sign of substrate strain
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a,d,e
- **Depends on:** C-10
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-14
- **Text (verbatim):** "Moreover, the boundary conditions influence not only the surface strain but also the strain field in the whole NC."
- **Location:** p.10, Figs. 7, 8
- **Type:** model
- **Tier:** 1, expected elasticity
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8c-f
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-15
- **Text (verbatim):** "We have seen that the displacement and strain fields are weakly affected by size effects, hence, the main difference in the strain distribution can be ascribed to the different faceting"
- **Location:** p.13
- **Type:** interpretation
- **Tier:** 2, causal attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10; Fig. 4; Supplementary Fig. 1
- **Depends on:** B-02
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-3, P-7

### C-16
- **Text (verbatim):** "Reproducing the experimental faceting/morphology gives a better agreement with the experimental data for both NC650 (see Fig. 10c) and NC300 (see Fig. 10d)."
- **Location:** p.13, Fig. 10
- **Type:** comparison
- **Tier:** 2, comparative claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10c,d
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### C-17
- **Text (verbatim):** "we show that the 3D strain distribution is governed by the relaxation of free surfaces toward the equilibrium crystal shape, together with interfacial strain arising from thermal mismatch during sample preparation."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, 7, 8
- **Depends on:** C-06, C-07
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-3

### C-18
- **Text (verbatim):** "Similarly to the NC300 and NC650 particles, the best agreement with the experimental data is obtained when the NC is constrained by an underlying substrate (Fig. 9f)."
- **Location:** p.12, Fig. 9
- **Type:** comparison
- **Tier:** 2, model selection by eye
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9a-f
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Group D: reciprocal space

### D-01
- **Text (verbatim):** "In contrast, the intensity scattered by the strain-free unrelaxed crystal (Fig. 9b) is perfectly centrosymmetric and fails to capture the experimental intensity distribution."
- **Location:** p.11, Fig. 9
- **Type:** comparison
- **Tier:** 1, textbook result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9a,b
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-02
- **Text (verbatim):** "The signature of the strain induced by the twin boundary is far from obvious, except from slight variations of intensities; the calculated diffraction patterns is almost indistinguishable from its Wulff counterpart."
- **Location:** p.11, Fig. 9c,d
- **Type:** model
- **Tier:** 1, coherent twin
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9c,d
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-03
- **Text (verbatim):** "These large distortions are not visible in the experimental CXDP confirming that the (1̄ 1 1) plane is indeed a twin boundary."
- **Location:** p.12, Fig. 9a,e
- **Type:** interpretation
- **Tier:** 2, identification
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9a,e
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group E: scope, discussion and outlook

### E-01
- **Text (verbatim):** "Bragg coherent X-ray diffraction imaging reveals detailed defect structures and heterogeneous surface relaxation."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 1, routine BCDI capability
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5a, 7a, 8a, 9a, 10a,b
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-6, P-7

### E-02
- **Text (verbatim):** "We assess how material choice, interatomic potential, particle size, voxel resolution and boundary conditions shape the resulting strain maps."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, scope statement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4-8, 10
- **Depends on:** C-09, C-14, B-07
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-5

### E-03
- **Text (verbatim):** "in highly strained systems, the strain imposed by the substrate often becomes the dominant factor. This explains why different fcc materials can exhibit relatively similar strain distributions in highly strained NCs."
- **Location:** p.13, Discussion
- **Type:** interpretation
- **Tier:** 2, cross-material statement
- **Headline:** no
- **Evidence offered in the paper:** none in main text
- **Depends on:** C-14
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-7

### E-04
- **Text (verbatim):** "Experimentally, the choice of the isosurface for the retrieved Bragg electron density is critical when plotting surface strain and comparing with simulations."
- **Location:** p.13
- **Type:** method
- **Tier:** 1, known sensitivity
- **Headline:** no
- **Evidence offered in the paper:** Supplementary Fig. 13
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-4

### E-05
- **Text (verbatim):** "By subtracting the thermal strain at different temperatures, it becomes possible to isolate catalytic strain effects, such as those induced by atomic or molecular adsorption, absorption, desorption, and related processes."
- **Location:** p.13-14
- **Type:** significance
- **Tier:** 2, proposed capability
- **Headline:** no
- **Evidence offered in the paper:** none
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-5

### E-06
- **Text (verbatim):** "When the simulated projected strain is consistent with the experimental measurement, the remaining components of the simulated field can provide a simulation-based prediction of the full three-dimensional displacement field and strain tensor."
- **Location:** Conclusion; p.14
- **Type:** significance
- **Tier:** 2, inference beyond data
- **Headline:** yes
- **Evidence offered in the paper:** cited example [49]
- **References cited for it:** [49]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### E-07
- **Text (verbatim):** "Kim et al. used FEA and RMD to demonstrate methane adsorption at Pt edges, causing significant displacement fields16 ."
- **Location:** p.14
- **Type:** citation
- **Tier:** 1, cited result
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-08
- **Text (verbatim):** "FLARE has already demonstrated success in modeling heterogeneous hydrogen-platinum catalysis, achieving training speeds twice as fast as ReaxFF54 ."
- **Location:** p.14
- **Type:** citation
- **Tier:** 1, cited result
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [54]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-09
- **Text (verbatim):** "MS-calculated strain distributions in Pt NCs have aligned well with our BCDI data51, 52 ."
- **Location:** p.14
- **Type:** citation
- **Tier:** 1, own earlier results
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [51], [52]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-10
- **Text (verbatim):** "it appears clearly that the {1̄ 1̄ 3}-type facets experience tensile strain along [111], while the {1̄ 1 1}-type facets are in compression along [111]."
- **Location:** p.7, Fig. 5a
- **Type:** observation
- **Tier:** 1, measured map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### E-11
- **Text (verbatim):** "We have presented a combined experimental and numerical approach that enables direct comparison between experimental and simulated 3D displacement and strain fields."
- **Location:** Conclusion
- **Type:** significance
- **Tier:** 1, method description
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1-10
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-12
- **Text (verbatim):** "We further highlight the potential of emerging machine-learning interatomic potentials to bridge the gap between current atomistic models and realistic large-scale simulations."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1, outlook
- **Headline:** no
- **Evidence offered in the paper:** literature only
- **References cited for it:** [54], [55]
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Understanding three-dimensional..." | motivation, no checkable claim of this work |
| Abstract 2: "Here, we compare..." | E-11 |
| Abstract 3: "Bragg coherent X-ray diffraction imaging reveals..." | E-01 |
| Abstract 4: "These features are quantitatively reproduced..." | C-01 |
| Abstract 5: "We assess how material choice..." | E-02 |
| Abstract 6: "For supported metal nanocrystals..." | C-17 |
| Abstract 7: "We further highlight..." | E-12 |
| Conclusion 1: "We have presented..." | E-11 |
| Conclusion 2: "The simulation pipeline relies..." | C-17, A-04 |
| Conclusion 3: "We also evidenced that quantitative information..." | C-01, B-09, C-07 |
| Conclusion 4: "Such information is extremely valuable..." | outlook, E-06 |
| Conclusion 5: "Moreover, the experimentally accessible..." | E-06 |
| Conclusion 6: "When the simulated projected strain..." | E-06 |
| Conclusion 7-8: "This ability..."; "It also opens new avenues..." | outlook, not testable, no claim |

## Reading list

Refs. 51, 38, 39, 44, 43, 16, 54, 55, 33, and the benchmark Carnis et al. 2019 (outside source).
