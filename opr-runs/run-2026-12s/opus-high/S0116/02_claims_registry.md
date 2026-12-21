# Phase 2: Claims registry

Seven groups, 61 claims (A 4, B 11, C 3, D 13, E 5, F 11, G 14). Quotes are from the arXiv v1 PDF; the text extraction runs some words together at line breaks, and quotes give the words as printed on the page.

## Group A: Samples, preparation and imported background

### A-01
- **Text (verbatim):** "The immersion into the aqueous HCl solution was carried out for 46 and 93 hours for the FM (Mn0.93 Sb2.07 Te4 ) and the AFM (Mn0.77 Sb2.25 Te4 ) samples respectively."
- **Location:** Sec. II Methods, p. 2
- **Type:** method
- **Tier:** 1, a statement of procedure
- **Headline:** no
- **Evidence offered in the paper:** asserted; compositions given without method or uncertainty
- **References cited for it:** [18], [26]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-7, P-16

### A-02
- **Text (verbatim):** "Tamanna et al. [18] showed that hydrogen intake and release is a reversible, non-destructive process capable of tuning both the magnetic and topological properties of FM MST."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, a published result
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [18]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "H+ incorporation decreases the majority p-type carrier density and switches the long-range magnetic order from FM to AFM, while subsequent release through mild annealing tilts the Weyl nodes lying on the kx − ky plane."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, a published result
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [18]
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "In MBT, the concentration of MnBi and BiMn antisites generally remains below 5% and 20%, respectively, while in MST, MnSb and SbMn antisites can reach 15% and 40% [10, 11]."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, published values
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [10], [11]
- **Supplementary material:** not needed

## Group B: Static valence band (ARPES and resonant photoemission)

### B-01
- **Text (verbatim):** "The valence band crosses the Fermi level EF , indicating strong p-type behavior"
- **Location:** Sec. III, p. 2, Fig. 1c
- **Type:** observation
- **Tier:** 1, consistent with known p-type MST
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c, d
- **Supplementary material:** not needed
- **Checklist items:** P-18

### B-02
- **Text (verbatim):** "The bands indicated with arrows in Fig. 1d are visible only with s-polarization, whereas the V-shaped band is observed with both s- and p. This behavior originates from photoemission matrix-element effects, suggesting that both in-plane and out-of-plane orbitals contribute"
- **Location:** Sec. III, p. 2, Fig. 1c, d
- **Type:** interpretation
- **Tier:** 1, standard use of polarization selection
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c, d
- **Supplementary material:** not needed
- **Checklist items:** P-24

### B-03
- **Text (verbatim):** "At first glance, no striking differences are visible between the two samples. In both cases the Mn 3d flat band is clearly visible at 3.2 eV binding energy"
- **Location:** Sec. III, p. 2, Fig. 1e, f
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e, f
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18

### B-04
- **Text (verbatim):** "With the intake of H+ , we observe a transfer of spectral weight from EB =8.5 eV towards the bands next to the Fermi level and at the proximity of the Mn 3d band which appears to be slightly broader."
- **Location:** Sec. III, p. 2, Fig. 1g
- **Type:** observation
- **Tier:** 2, a new effect within standard ARPES
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1g (k-integrated EDCs of one as-grown and one hydrogenated FM sample and their difference)
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10, P-11, P-12, P-20, P-24

### B-05
- **Text (verbatim):** "The total sum of the areas below the integrated profiles equals zero (A1 + A2 + A3 = 0), indicating the conservation of the total spectral weight in the specific region of the Brillouin zone."
- **Location:** Sec. III, p. 2, Fig. 1g
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1g difference curve
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-12, P-17

### B-06
- **Text (verbatim):** "This suggests that hydrogenation modifies locally the charge density around specific lattice sites, altering the hybridization between the Mn 3d and the Te/Sb p orbitals."
- **Location:** Sec. III, p. 2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no (the abstract sentence it underlies is G-07, which carries the headline flag)
- **Evidence offered in the paper:** Fig. 1g
- **Depends on:** B-04, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### B-07
- **Text (verbatim):** "These measurements reflect the partial DOS, projected on the Mn 3d orbitals, revealing two main components, namely at 0.5 eV and 3.2 eV below EF , and a broad feature in the range between -6 eV and -9 eV of binding energies."
- **Location:** Sec. III, p. 3, Fig. 2
- **Type:** observation
- **Tier:** 1, standard resonant photoemission
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a, b (as-grown FM only)
- **Supplementary material:** not needed
- **Checklist items:** P-18

### B-08
- **Text (verbatim):** "Coming back to Fig. 1c, it is now clear that the bands affected by hydrogen are the ones related to the Mn 3d states."
- **Location:** Sec. III, p. 3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** comparison of Fig. 1g with Fig. 2
- **Depends on:** B-04, B-07
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-16, P-18

### B-09
- **Text (verbatim):** "Interestingly, the localized states forming the flat band at -3.2 eV binding energy are not affected by hydrogen. This points to hydrogen primarily modifying the delocalized states that participate in the hybridization with Te or Sb orbitals"
- **Location:** Sec. III, p. 3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1g
- **Depends on:** B-04, B-08
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-10
- **Text (verbatim):** "For both FM and AFM samples it is evident that hydrogenation results in the increase of spectral weight in the low energy band structure below EF , particularly at the V1 and V2 regions as shown in Figs. 4(a) and (b)."
- **Location:** Sec. III, p. 4, Fig. 4a, b
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a, b
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-12, P-20, P-24

### B-11
- **Text (verbatim):** "From DOS calculations it is known that the valence band maximum is dominated by the partially hybridized Te 5p with the Mn 3d states, while the lowest part of the conduction band is a mixture of Mn 3d and Sb 5p states [9, 30, 31]."
- **Location:** Sec. III, p. 4
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [9], [30], [31]
- **Supplementary material:** not needed

## Group C: Chemical potential and the absent band shift

### C-01
- **Text (verbatim):** "upon H+ intake, the valance band remains intact with respect to the Fermi level EF , with no evident shift in the band positions."
- **Location:** Sec. III, p. 2, Fig. 1e–g
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e–g, Fig. 4a, b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### C-02
- **Text (verbatim):** "It is therefore expected that this effective electron doping would shift the chemical potential away from the valence band [32], manifesting as a rigid shift of the bands toward lower binding energies."
- **Location:** Sec. III, p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [18], [32]
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "In contrast, H+ is distributed into the bulk and thus, no macroscopic field is built up at the surface, keeping the chemical potential pinned, consistent with the absence of any observable shift of the bands in our data."
- **Location:** Sec. III, p. 2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** argument; references [33], [34] for the alkali case
- **References cited for it:** [33], [34]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

## Group D: trARPES, band gap and carrier dynamics

### D-01
- **Text (verbatim):** "electrons are promoted into two distinct energy regions: one right above the EF (E1 ) where the valence band crossing was previously observed and another at higher energy, corresponding to the bulk conduction band (E2 )."
- **Location:** Sec. III, p. 4, Fig. 3a, e
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a, b, e, f
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-02
- **Text (verbatim):** "the excited electron population rapidly thermalises within ≈ 150 fs via electron-electron intraband scattering, reaching the minimum of the conduction band (CBM) at 0.55 eV and 0.5 eV binding energy in the FM and the AFM sample, respectively."
- **Location:** Sec. III, p. 4, Fig. 3
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a, e
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-03
- **Text (verbatim):** "From there, phonon-assisted recombination follows on a time scale of ≈ 2.4 ps, similar for the two cases, as shown in Figs. 3c and g."
- **Location:** Sec. III, p. 4, Fig. 3c, g
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c, g fits
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### D-04
- **Text (verbatim):** "The faster relaxation from the E1 state (in black) compared to E2 is consistent with its proximity to the valence states, facilitating the recombination with the photoexcited holes close to EF ."
- **Location:** Sec. III, p. 4, Fig. 3
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c, d, g, h
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-05
- **Text (verbatim):** "The size of the band gap, defined here as the energy separation between E1 and E2 , is 0.554 eV for the FM and 0.487 eV for the AFM samples, respectively."
- **Location:** Sec. III, p. 4, Fig. 3a, e
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a, e labels "Eg = 0.55 eV", "Eg = 0.49 eV"
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-10

### D-06
- **Text (verbatim):** "These values are consistent with the work of Xi et al. [35] where a 7.2 eV probe was used, although here the gap in FM MST is slightly smaller."
- **Location:** Sec. III, p. 4
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [35]
- **Depends on:** D-05
- **Supplementary material:** not needed

### D-07
- **Text (verbatim):** "The 100 meV difference in the gap size of the FM and the AFM samples"
- **Location:** Sec. III, p. 4
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** values in D-05
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### D-08
- **Text (verbatim):** "The 100 meV difference in the gap size of the FM and the AFM samples reflects the difference in Mn content and, consequently, the concentration of antisite defects [10]."
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** two samples; citation
- **References cited for it:** [10]
- **Depends on:** D-05, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-20

### D-09
- **Text (verbatim):** "Regarding the effect of H+ intake, the recombination dynamics remain unchanged in the FM sample, while they become slower by 1 ps in the AFM sample (Figs. 3d and h)."
- **Location:** Sec. III, p. 4, Fig. 3
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c, d, g, h fitted decay times
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-7, P-17, P-21, P-25

### D-10
- **Text (verbatim):** "For surface excited electrons, defects are primarily elastic scattering centers and hence they contribute to increasing the scattering rate (faster decay time). Considering that hydrogen heals intrinsic defects in MST, it is expected to decrease their total concentration and therefore intensify the presence of hot electrons at the conduction band minimum."
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** argument
- **Depends on:** D-09, G-09
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-11
- **Text (verbatim):** "Assuming also that the HCl dosing time is sufficient to reach saturation, the effect in AFM should be substantially larger than in FM, as it is indeed observed."
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 decay times
- **Depends on:** D-09, D-10, A-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### D-12
- **Text (verbatim):** "Regarding the gap size, a reduce by ≈ 30 meV is observed upon hydrogenation in both cases, though this effect remains subtle."
- **Location:** Sec. III, p. 4, Fig. 3
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 labels (0.55 → 0.53 eV; 0.49 → 0.46 eV)
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-25

### D-13
- **Text (verbatim):** "While the band gap and picosecond carrier dynamics show only minor changes upon hydrogenation"
- **Location:** Abstract, p. 1
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** D-05, D-09, D-12
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-21, P-25

## Group E: Conduction-band response and its dependence on stoichiometry

### E-01
- **Text (verbatim):** "In the FM sample, hydrogenation leads to the decrease of spectral weight at E2 by half relative to the as-grown sample."
- **Location:** Sec. III, p. 4, Fig. 4c
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c; also Fig. 3c, d
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10, P-19, P-20, P-25

### E-02
- **Text (verbatim):** "At a striking contrast, in the AFM case the effect is reversed and more pronounced, showing three times higher gain upon hydrogenation."
- **Location:** Sec. III, p. 4, Fig. 4d
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4d; also Fig. 3g, h
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10, P-20, P-25

### E-03
- **Text (verbatim):** "the conduction band exhibits a striking stoichiometry-dependent response."
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c, d
- **Depends on:** E-01, E-02, E-05
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8, P-13, P-20

### E-04
- **Text (verbatim):** "Such effects in the unoccupied states indicate a change in the number of states around the conduction band minimum, similar to what is observed in the valence band."
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c, d
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-25

### E-05
- **Text (verbatim):** "Since both measurements where performed in the paramagnetic phase, where no spin-split bands are expected, the only distinction between the two as-grown samples is their stoichiometry, and consequently the concentration of their intrinsic defects."
- **Location:** Sec. III, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** argument
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

## Group F: Core levels (XPS)

### F-01
- **Text (verbatim):** "XPS measurements on the as-grown FM and hydrogenated MST samples (Fig. 5) provide direct evidence that hydrogen modifies the chemical and electronic environment around specific lattice sites, supporting our interpretation."
- **Location:** Sec. III, p. 5, Fig. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** F-02, F-05, F-09
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-13, P-26, P-27

### F-02
- **Text (verbatim):** "Upon hydrogenation, the main components shift to lower binding energy"
- **Location:** Sec. III, p. 5, Fig. 5a
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-23, P-26

### F-03
- **Text (verbatim):** "Upon hydrogenation, the main components shift to lower binding energy, indicating increased electron density around the Mn sites."
- **Location:** Sec. III, p. 5, Fig. 5a
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Depends on:** F-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### F-04
- **Text (verbatim):** "The satellites (2/2′ ) become more pronounced without undergoing any shift, pointing to a modification of the metal (Mn) to ligand (Te) hybridization."
- **Location:** Sec. III, p. 5, Fig. 5a
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-23, P-27

### F-05
- **Text (verbatim):** "Upon hydrogen intake, these components shift relative to one another, leading to an apparent narrowing of the overall Te 3d feature."
- **Location:** Sec. III, p. 5, Fig. 5b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-27

### F-06
- **Text (verbatim):** "This indicates that hydrogen modifies the local chemical environment of the two Te sites in a site-dependent manner, consistent with a change in the Mn-Te bonding environment."
- **Location:** Sec. III, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Depends on:** F-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-27

### F-07
- **Text (verbatim):** "This behavior is consistent with the high electronegativity of Te favoring H+ coordination close to the Te sites [18, 26]."
- **Location:** Sec. III, p. 5
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [18], [26]
- **Depends on:** F-05
- **Supplementary material:** not needed

### F-08
- **Text (verbatim):** "Although the higher binding energy component resembles the spectral signature of oxidized Sb, this assignment is unlikely, since UHV cleavage conditions prevented any exposure to air. This component is therefore tentatively attributed to SbMn antisites."
- **Location:** Sec. III, p. 5, Fig. 5c
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c; argument
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### F-09
- **Text (verbatim):** "Upon hydrogenation, its intensity decreases without an appreciable energy shift, suggesting that hydrogen modifies or passivates the local environment associated with these antisites."
- **Location:** Sec. III, pp. 5–6, Fig. 5c
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c
- **Depends on:** F-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### F-10
- **Text (verbatim):** "the comparison with the 3d peaks detected in a more bulk sensitive mode confirms that the double features in the core levels of Figs. 5b and c are related to bulk effects on Te and Sb atoms."
- **Location:** Sec. III, p. 6, Fig. 5d
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5d versus 5b, c
- **Supplementary material:** not needed
- **Checklist items:** P-28

### F-11
- **Text (verbatim):** "(a) Te 4d and Sb 4d core levels measured with 95 eV photon energy, (b) Mn 2p, (c) Te 3d and (d) Sb 3d core levels measured with 850 eV photons."
- **Location:** Fig. 5 caption, p. 6
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 panel labels
- **Supplementary material:** not needed
- **Checklist items:** P-18

## Group G: Mechanism, interpretation and significance

### G-01
- **Text (verbatim):** "For this state to be thermodynamically stable, H+ should not exist interstitially as a free uncompensated proton but rather create bonds with the atoms of the host lattice. Bond formation is possible only at negatively-charged sites, i.e. at acceptor-like defects."
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** argument
- **Supplementary material:** not needed
- **Checklist items:** P-8

### G-02
- **Text (verbatim):** "In MST such defects are primarily Mn or Sb vacancies (VMn and VSb ) and MnSb antisite defects [9]."
- **Location:** Sec. III, p. 4
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [9]
- **Supplementary material:** not needed

### G-03
- **Text (verbatim):** "One type of defects, proposed in the work of Tamanna et al. [18], is dangling Mn-Te bonds, associated with the under-coordinated and negatively charged MnSb antisites [9] (Mn at an Sb site), located close to the van der Waals gap."
- **Location:** Sec. III, p. 5
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [18], [9]
- **Supplementary material:** not needed

### G-04
- **Text (verbatim):** "Up to now there has been strong evidence that H+ modifies the Sb-Te-Mn hybridization chain, suggesting that it preferably stabilizes near the highly electronegative Te sites which participate in the octahedral coordination of both Sb and Mn."
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1g, 4
- **Depends on:** B-06, B-08, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-13

### G-05
- **Text (verbatim):** "As discussed above, static ARPES measurements demonstrate that during the diffusion process, H+ interacts with negatively charged defects, resulting in the the addition of states in the low-energy valence band, irrespectively of the magnetic ground state of the sample."
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1g, 4a, b
- **Depends on:** B-04, B-10, G-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### G-06
- **Text (verbatim):** "However, this mechanism alone, is insufficient to explain the opposite trends between the two samples."
- **Location:** Sec. III, p. 5
- **Type:** interpretation
- **Tier:** 1, a statement of a limitation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c, d
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed

### G-07
- **Text (verbatim):** "we reveal that hydrogen binds near specific lattice sites, locally redistributing charge density and reshaping the valence band spectral weight."
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1g, 2, 4a, b, 5
- **Depends on:** B-04, B-06, B-10, F-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14, P-29

### G-08
- **Text (verbatim):** "These findings indicate that hydrogen interacts strongly with the intrinsic defects in the lattice, acting as a selective dopant in MnSb2 Te4 ."
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** whole paper
- **Depends on:** G-01, G-05, E-03, F-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-13, P-14, P-29

### G-09
- **Text (verbatim):** "To conclude, we showed that hydrogen interacts with the acceptor-like defects in MST, compensating for their excess negative charge."
- **Location:** Sec. IV Conclusions, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** whole paper
- **Depends on:** G-01, G-05, F-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14, P-29

### G-10
- **Text (verbatim):** "our results reveal that hydrogen preferably binds to defects related to Mn and Te lattice sites, therefore affecting the local Sb-Te-Mn hybridization network, as evidenced by the changes in the valence and conduction bands and the core-level spectra."
- **Location:** Sec. IV Conclusions, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1g, 4, 5
- **Depends on:** B-06, E-04, F-06, F-07, G-04
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14, P-29

### G-11
- **Text (verbatim):** "Remarkably, H+ affects differently the FM and AFM samples, with opposing trends in the spectral weight change of the conduction band."
- **Location:** Sec. IV Conclusions, p. 6
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c, d
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-20, P-25

### G-12
- **Text (verbatim):** "Although hydrogenation is widely practiced in semiconductor applications [19–21] and, more recently, on a variety of other systems [22–25], its effect on the band structure of a magnetic quantum material has never been directly observed. Here, we provide the first spectroscopic study of H+ intake in FM and AFM MST"
- **Location:** Sec. I, p. 1
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [19], [20], [21], [22], [23], [24], [25]
- **Supplementary material:** not needed

### G-13
- **Text (verbatim):** "Our work provides a spectroscopic basis for using hydrogen as a tool for the control of the electronic and magnetic properties in layered 2D materials."
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** whole paper
- **Depends on:** G-08
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-14
- **Text (verbatim):** "Taken together, these results establish how hydrogen reshapes the electronic structure through its interaction with the intrinsic defects in MST and point to hydrogen as a reversible tool for engineering the properties of quantum materials."
- **Location:** Sec. I, p. 2
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** whole paper; reversibility from [18]
- **Depends on:** G-08
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We investigate the effects of ionic hydrogen…" | statement of scope; A-01 |
| Abstract 2: "Using angle-resolved photoemission… we reveal that hydrogen binds…" | G-07, B-04, B-06, B-10 |
| Abstract 3: "While the band gap and picosecond carrier dynamics…" | D-13, E-03, E-01, E-02 |
| Abstract 4: "These findings indicate that hydrogen interacts strongly…" | G-08 |
| Abstract 5: "Our work provides a spectroscopic basis…" | G-13 |
| Conclusion 1: "To conclude, we showed that hydrogen interacts with the acceptor-like defects…" | G-09 |
| Conclusion 2: "In particular, our results reveal that hydrogen preferably binds…" | G-10 |
| Conclusion 3: "Remarkably, H+ affects differently the FM and AFM samples…" | G-11 |
| Conclusion 4: "Behind the observed behavior lies a nontrivial interaction mechanism…" | G-06 |
| Conclusion 5: "Overall, our work highlights the novelty and rich phenomenology…" | G-12, G-13 |

## Reading list for Phase 4

- [18] Tamanna et al., Nat. Commun. 15, 9830 (2024): high priority; main outside support for A-02, A-03, C-02, F-07, G-03.
- [26] Deng et al., Nat. Commun. 13, 2308 (2022): high priority; protocol and F-07.
- [9] Xiong et al., Materials 16, 5496 (2023): high priority; theoretical basis for G-02, G-03, B-11.
- [32] Zhao et al., Nat. Commun. 7, 10957 (2016): main outside support for C-02, and relevant to C-03.
- [10] Liu et al., Phys. Rev. X 11, 021033 (2021) and [35] Xi et al., J. Phys. Chem. Lett. 13, 10897 (2022): main outside support for A-04, D-06 and D-08; full text not reachable from this environment (publisher pages refused), so these deep-dives record "Could not access".

