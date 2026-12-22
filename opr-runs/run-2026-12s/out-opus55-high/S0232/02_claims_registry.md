# Phase 2: Claims registry

Thirty-four claims in seven groups, foundations first. Headline claims: C-01, C-02, C-07, D-01, F-02, G-01. Claim texts are quoted from the PDF text as `pdftotext` extracts it (subscripts flattened, e.g. "Co8 Zn8 Mn4").

## Group A: Sample, measurement and reconstruction set-up

### A-01
- **Text (verbatim):** "Measurements were collected at a constant temperature of 310 K within the thermal equilibrium triangular lattice skyrmion phase of a disordered Co8 Zn8 Mn4 bulk sample."
- **Location:** Results, p. 3
- **Type:** method
- **Tier:** 1, standard operating point taken from prior characterization
- **Headline:** no
- **Evidence offered in the paper:** asserted; Supp. p. 13 refers to susceptibility in [55] and in-situ intensity vs temperature (not shown)
- **References cited for it:** [55]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-16

### A-02
- **Text (verbatim):** "Tomographic multi-projection small angle neutron scattering (SANS) measurements were performed on GP-SANS at the High Flux Isotope Reactor at Oak Ridge National Laboratory [52, 53] for a wavelength of 8 Å."
- **Location:** Results, p. 3
- **Type:** method
- **Tier:** 1, instrument settings
- **Headline:** no
- **Evidence offered in the paper:** asserted; Supp. p. 11 gives a central wavelength of 10 Å
- **References cited for it:** [52], [53]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-5, P-16

### A-03
- **Text (verbatim):** "Rotation and tilt tomography angles spanned ±10◦ and ±5◦ in one degree increments, respectively."
- **Location:** Supplementary, p. 11
- **Type:** method
- **Tier:** 1, acquisition parameter
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** fully needed, available
- **Checklist items:** P-9, P-23

### A-04
- **Text (verbatim):** "From this, dx was calculated according to dx = 2π/(dqN ), yielding 14.8 nm. … Together, this yielded a reconstruction volume of 1.9 µm x 1.9 µm x 7.6 µm."
- **Location:** Supplementary, p. 13
- **Type:** quantity
- **Tier:** 1, arithmetic from stated inputs
- **Headline:** no
- **Evidence offered in the paper:** stated inputs N = 128, dq = 3.3 µm⁻¹, N′ = 512
- **References cited for it:** [21]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-17

### A-05
- **Text (verbatim):** "The selected values of h were chosen such that the average magnetization, ⟨mz ⟩, computed from the reconstruction matched those estimated from DC susceptibility measurements in [4]."
- **Location:** Supplementary, p. 13
- **Type:** method
- **Tier:** 1, input matching procedure
- **Headline:** no
- **Evidence offered in the paper:** asserted; only the range 0 to −0.66 is given
- **References cited for it:** [55] (Supp. [4])
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3, P-9

## Group B: The reconstruction method as an observation of the sample

### B-01
- **Text (verbatim):** "True uninhibited three-dimensional access to bulk skyrmion systems was only recently achieved via a small angle neutron scattering tomography technique presented in [21, 51]."
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 2, the paper's evidential basis rests on what the method delivers
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [21], [51]
- **Supplementary material:** not needed
- **Checklist items:** P-23, P-24, P-25

### B-02
- **Text (verbatim):** "This procedure preserved the magnetic field orientation across tomographic rotations, thus ensuring a static internal magnetic configuration throughout the measurement sequence."
- **Location:** Supplementary, p. 11
- **Type:** method
- **Tier:** 1, standard co-rotation geometry
- **Headline:** no
- **Evidence offered in the paper:** asserted; Supp. Fig. 1 schematic
- **Supplementary material:** fully needed, available
- **Checklist items:** P-6

## Group C: Skyrmioniums and composite Q = 0 objects in the reconstructions

### C-01
- **Text (verbatim):** "Here, we report the first experimental visualization of three-dimensional topological Q = 0 skyrmion structures using neutron scattering tomography techniques across the equilibrium phase of a Co8 Zn8 Mn4 sample."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 3, first observation of a new class of 3D textures in a bulk sample
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3; Supp. Fig. 2
- **References cited for it:** [21], [51]
- **Depends on:** B-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-11, P-12, P-13, P-23, P-24, P-25, P-26

### C-02
- **Text (verbatim):** "Disordered skyrmion states reveal metastable skyrmioniums and composite topological objects novel to bulk systems."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 3, new objects in bulk, with a stated metastability
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2–4; Supp. Fig. 2
- **Depends on:** C-01, C-03, F-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-12, P-20, P-24

### C-03
- **Text (verbatim):** "skyrmioniums manifest in three dimensions as double-core cylindrical mz = −0.5 contours (Fig. 2a), where inner and outer contours represent opposite topological charge skyrmions separated by a distance equal to the characteristic skyrmion diameter for the system—approximately 140 nm"
- **Location:** Results, p. 3; Fig. 2a
- **Type:** observation
- **Tier:** 2, description of a reconstructed object
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a, 2c
- **References cited for it:** [40]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### C-04
- **Text (verbatim):** "The topological charge is calculated from slice b) as 0.006."
- **Location:** Fig. 2 caption, p. 3
- **Type:** quantity
- **Tier:** 2, value of Q for the reconstructed object
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b; no method or uncertainty
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-27

### C-05
- **Text (verbatim):** "Symmetric double-peak structures characterize the transition between opposite in-plane spin rotations when traversing the boundary between inner and outer skyrmions with opposite topological charge."
- **Location:** Fig. 2 caption, p. 3; text p. 3–4
- **Type:** observation
- **Tier:** 2, energy profile of the reconstructed object
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-18

### C-06
- **Text (verbatim):** "Free energy slices along the horizontal diameter of the skyrmionium, depicted in (Fig. 2c), show the entire width of the skyrmionium to be roughly two times that of a typical skyrmion for the system."
- **Location:** Results, p. 3
- **Type:** quantity
- **Tier:** 1, size read from plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-17

### C-07
- **Text (verbatim):** "The skyrmion-skyrmionium transition is revealed to occur via the merging of 4 separate skyrmions; two sets of skyrmions first merge to form a pair of elongated skyrmions, which subsequently merge into the concentric circular shape assumed by a skyrmionium."
- **Location:** Results, p. 4; Fig. 3
- **Type:** observation
- **Tier:** 2, new 3D pathway within an established defect framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a–g
- **Depends on:** B-01, C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-11, P-23, P-24, P-28

### C-08
- **Text (verbatim):** "Black boxes highlight anti-vortex locations that develop polarity at merging and separation points, transforming into meron bundles with opposite vorticity, so-called bimerons [57]. These bimeron locations correspond to coupled MP-AMP locations in a)."
- **Location:** Results, p. 4; Fig. 3
- **Type:** observation
- **Tier:** 2, co-location of defects in a reconstruction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a–g
- **References cited for it:** [57]
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-28

### C-09
- **Text (verbatim):** "Composite topological states comprised of bound merons with opposite Q are observed in the disordered 0.025 T reconstructions (Supplementary Fig. 2)."
- **Location:** Supplementary, p. 14
- **Type:** observation
- **Tier:** 2, new composite object
- **Headline:** no
- **Evidence offered in the paper:** Supp. Fig. 2
- **Depends on:** C-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3, P-27

## Group D: Vortex–antivortex structures and their topological charge

### D-04
- **Text (verbatim):** "Values of Q can vary arbitrarily and continuously above and below zero, spanning smoothly varying vortex-like spin configurations"
- **Location:** Introduction, p. 1–2
- **Type:** model
- **Tier:** 1, framework statement about Eq. (1)
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [9]–[15]
- **Supplementary material:** not needed
- **Checklist items:** P-27

### D-01
- **Text (verbatim):** "Universal to these reconstructions is the presence of vortex-antivortex structures within the skyrmion phase envelope, irrespective of field or disorder (see Supplementary Fig. 3 for additional field-dependent reconstructions)."
- **Location:** Results, p. 5; Fig. 5; Supp. Fig. 3
- **Type:** observation
- **Tier:** 2, structure found in all states
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5; Supp. Fig. 3
- **Depends on:** B-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-20

### D-02
- **Text (verbatim):** "More notably, ordered states with higher topological charge saturation (Fig. 5b)—those which more closely resemble ideal triangular skyrmion lattice arrangements— tend to manifest vortex-antivortex structures with vanishing topological charge."
- **Location:** Results, p. 5; Table I; Supp. Table I
- **Type:** comparison
- **Tier:** 2, trend between order and vortex charge
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5; Table I; Supp. Fig. 3; Supp. Table I
- **Depends on:** D-01, D-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-7, P-20, P-21, P-22, P-27

### D-03
- **Text (verbatim):** "As a result, we note an inverse relationship between the total topological charge of the skyrmion state and the topological charge of the vortex structures within the state."
- **Location:** Supplementary, p. 15
- **Type:** comparison
- **Tier:** 2, quantitative relationship
- **Headline:** no
- **Evidence offered in the paper:** asserted; total Q not reported
- **Depends on:** D-02
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3, P-20, P-21

## Group E: Monte Carlo simulations

### E-03
- **Text (verbatim):** "Here, a randomly varying exchange field was incorporated to mimic the site disorder present in the sample, in addition to other skyrmion stabilizing interactions such as bulk-type DMI, cubic anisotropy, and Zeeman terms."
- **Location:** Results, p. 4–5
- **Type:** method
- **Tier:** 1, model definition
- **Headline:** no
- **Evidence offered in the paper:** Supp. Fig. 1 parameter box
- **Supplementary material:** fully needed, available
- **Checklist items:** P-29

### E-01
- **Text (verbatim):** "Monte Carlo simulations of the disordered skyrmion state revealed skyrmionium structures with similar transitions occurring through vortices with fractional topological charges (Fig. 4)."
- **Location:** Results, p. 4; Fig. 4
- **Type:** model
- **Tier:** 2, simulation result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4; Supp. Fig. 1
- **Depends on:** E-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-29

### E-02
- **Text (verbatim):** "Field-induced perturbations, through in-plane ordering processes, were shown to eliminate the structures, suggesting the existence of the skyrmion bundles to be metastable in nature, consistent with experimental observations."
- **Location:** Results, p. 5
- **Type:** model
- **Tier:** 2, simulation result underpinning metastability
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-29

## Group F: Interpretation and mechanism

### F-01
- **Text (verbatim):** "Transitions between Q = 1 skyrmions and Q = 0 skyrmion bundles are observed to occur via the transformation of preexisting antivortex structures into bimerons bounded in height through coupled MP/AMP pairs at merging/separation points."
- **Location:** Discussion, p. 5
- **Type:** interpretation
- **Tier:** 2, mechanism within the emergent-monopole framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3; Supp. Fig. 2
- **References cited for it:** [57]
- **Depends on:** C-07, C-08
- **Supplementary material:** partly needed, available
- **Checklist items:** P-28

### F-02
- **Text (verbatim):** "Vortex-antivortex lattices mediate changes in topology, with unprecedented transition pathways via a coupling of merons and monopoles."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3, new mechanism for topological change
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 5; Table I; Supp. Fig. 3
- **References cited for it:** [57], [58]
- **Depends on:** D-01, D-02, F-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-12, P-14

### F-04
- **Text (verbatim):** "These observations suggest the presence of vortices within skyrmion lattice is not simply benign, but rather actively influences the topological dynamics of skyrmion systems, exchanging their topology with skyrmions to facilitate field-induced transitions through merons and monopoles."
- **Location:** Results, p. 4–5
- **Type:** interpretation
- **Tier:** 3, dynamical role inferred from static data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5; Table I
- **Depends on:** D-02, D-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-12

### F-05
- **Text (verbatim):** "Ultimately, the vortex cores provide regions of elevated exchange energy and strong magnetization curvature/spin distortion which effectively lower the nucleation energy barriers of singular three-dimensional defects, such as Bloch points, monopoles, and merons."
- **Location:** Results, p. 5
- **Type:** interpretation
- **Tier:** 2, energetic mechanism
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** F-04
- **Supplementary material:** not needed
- **Checklist items:** P-8

### F-03
- **Text (verbatim):** "the unique observation of exotic Q = 0 skyrmion bundles within the disordered 0.025 T skyrmion state highlights the metastable nature of these objects, wherein annihilation occurs upon perturbations in field direction and magnitude."
- **Location:** Discussion, p. 6
- **Type:** interpretation
- **Tier:** 2, metastability inferred from presence/absence
- **Headline:** no
- **Evidence offered in the paper:** comparison of disordered and ordered 0.025 T reconstructions; Fig. 4 simulations
- **References cited for it:** [66]
- **Depends on:** C-02, E-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-20, P-24

### F-06
- **Text (verbatim):** "We suggest the pervasive nature of vortices within the skyrmion phase and notable presence of Q = 0 skyrmion structures, such as skyrmioniums, may be rooted in a combination of nucleation processes and internal disorder within the system."
- **Location:** Discussion, p. 6
- **Type:** interpretation
- **Tier:** 2, hypothesis on origin
- **Headline:** no
- **Evidence offered in the paper:** asserted; [56], [68] cited for disorder
- **References cited for it:** [56], [68]
- **Depends on:** D-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### F-07
- **Text (verbatim):** "it is possible that our observed composite vortex and skyrmion structures provide evidence of skyrmion nucleation processes through intermediate states of horizontal tubes within our sample."
- **Location:** Discussion, p. 6
- **Type:** interpretation
- **Tier:** 2, hypothesis on mechanism
- **Headline:** no
- **Evidence offered in the paper:** comparison with simulations [30, 43, 69]
- **References cited for it:** [30], [43], [69], [70]
- **Depends on:** C-01, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group G: Novelty and significance

### G-01
- **Text (verbatim):** "The experimental reconstructions presented here serve as the first three-dimensional visualizations of exotic Q = 0 bound skyrmion structures"
- **Location:** Discussion, p. 5; Abstract
- **Type:** significance
- **Tier:** 3, priority claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3
- **References cited for it:** [5], [21]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### G-02
- **Text (verbatim):** "structures which have not yet been observed in three dimensions, nor simulated for bulk systems."
- **Location:** Results, p. 3
- **Type:** significance
- **Tier:** 2, novelty claim covering simulations
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-04
- **Text (verbatim):** "Finally, disorder has been shown to act as a tunable control parameter which stabilizes diverse topological structures and drives meron and monopole dynamics in three dimensions."
- **Location:** Discussion, p. 7
- **Type:** interpretation
- **Tier:** 2, conclusion about disorder as control parameter
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5; Table I; Supp. Fig. 3
- **Depends on:** D-02, F-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-14

### G-03
- **Text (verbatim):** "The present realization of bulk Q = 0 quasiparticles and meron-mediated dynamics paves the way for higher-dimensional spintronic frameworks through multi-bit encoding architectures, unidirectional transport schemes, and monopole-mediated controls."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, outlook
- **Headline:** no
- **Evidence offered in the paper:** asserted; Discussion p. 6–7
- **References cited for it:** [45]
- **Depends on:** C-01, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Magnetic skyrmions represent vortex-like spin configurations…" | background statement about the field; no claim of this paper (not registered) |
| Abstract 2: "Although they are often treated as two-dimensional objects…" | background; the device-functionality part is covered with G-03 |
| Abstract 3: "Unfortunately, a lack of bulk probes has failed…" | B-01, G-01 |
| Abstract 4: "Here, we report the first experimental visualization…" | C-01, G-01, A-01, B-01 |
| Abstract 5: "Disordered skyrmion states reveal metastable skyrmioniums…" | C-02, C-03, C-09, F-03, E-02 |
| Abstract 6: "Vortex-antivortex lattices mediate changes in topology…" | F-02, D-01, D-02, F-01, C-07, C-08 |
| Abstract 7: "The present realization of bulk Q = 0 quasiparticles…" | G-03 |
| Introduction p. 2: "Meron and skyrmion bundles are observed throughout the reconstructions…" | C-02, C-09, G-01 |
| Introduction p. 2: "Interwoven vortex-antivortex lattices are found to be embedded…" | D-01, F-02 |
| Discussion p. 5: "The experimental reconstructions presented here serve as the first…" | G-01, F-01 |
| Discussion p. 6: "Application of the ordering sequence likely disrupts the states…" | F-03 |
| Discussion p. 6: "…composite vortex and skyrmion structures provide evidence of … horizontal tubes" | F-07 |
| Discussion p. 6: "These merons may also mediate the transition from disordered skyrmion to ordered skyrmion states…" | F-04, D-02 |
| Discussion p. 6–7: "The realization of three-dimensional Q = 0 skyrmion bundles … opens the door…" | G-03 |
| Discussion p. 7: "Finally, disorder has been shown to act as a tunable control parameter…" | G-04 |
| Supplementary p. 15: "…we note an inverse relationship…" and "vortices play a critical role in mediating topological transformations" | D-03, F-04 |

## Reading list for Phase 4

- [21] Henderson et al., Nat. Phys. 19, 1617 (2023): method basis (B-01, C-01, C-07). High priority.
- [51] Heacock et al., IUCrJ 7, 893 (2020): method basis (B-01). High priority.
- [55] Henderson et al., Materials 14, 4689 (2021): operating point and inputs (A-01, A-05). High priority.
- [43] Leonov, Magnetism 3, 297 (2023): bears on G-02. High priority.
- [65] Rybakov & Kiselev (2019) and [66] Zheng et al. (2022): bulk-DMI skyrmionium theory and skyrmionium instability (G-02, F-03).
- [67] Zhang et al. (2024): cited for disorder-generated skyrmioniums with bulk DMI (F-06).
- [57] Yu et al. (2024): bimerons and vortex–antivortex transitions (C-08, F-01, F-02).
- [5] Zheng et al. (2023): prior 3D Q = 0 objects (G-01).
