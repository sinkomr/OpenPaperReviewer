# Claims registry

## Group A: Material, samples and imported properties

### A-01
- **Text (verbatim):** "This kagome system exhibits a superconducting transition temperature of Tc = 5.5 K and non-trivial Berry phases revealed by de Haas-van Alphen (dHvA) quantum oscillations [28,29]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1: bibliographic attribution
- **Headline:** no
- **Evidence offered in the paper:** refs. [28,29]
- **References cited for it:** [28], [29]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-02
- **Text (verbatim):** "transport measurements have revealed signatures of distinct surface and bulk superconducting channels, with the surface superconductivity exhibiting a substantially enhanced Bc2 [29]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1: imported result
- **Headline:** no
- **Evidence offered in the paper:** ref. [29]
- **References cited for it:** [29]
- **Depends on:** A-01
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "Figure 1(b) shows a typical STM topographic image of an atomically flat SrSn3 surface, resolving the Sn kagome lattice with an in-plane lattice constant of 6.9"
- **Location:** p. 3, Fig. 1(b)
- **Type:** quantity
- **Tier:** 1: routine imaging
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4

### A-04
- **Text (verbatim):** "No charge-density modulation is observed down to 0.4 K, distinguishing SrSn3 from the extensively studied AV3Sb5 kagome superconductors"
- **Location:** p. 3
- **Type:** observation
- **Tier:** 1: null observation on the imaged areas
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b), Fig. S2
- **References cited for it:** [25], [26], [29]
- **Supplementary material:** partly needed, available

### A-05
- **Text (verbatim):** "In the ultrathin limit, a pronounced moirésuperstructure is discernible [Fig. S2 [32]], indicating a sharp and well-defined interface"
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 1: standard inference
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2
- **References cited for it:** [32]
- **Supplementary material:** fully needed, available

### A-06
- **Text (verbatim):** "A simple geometric model assuming a relative lattice rotation of 13.9o between the SrSn3 and Si(111) lattices yields a moiré period of ~ 7.21 nm"
- **Location:** Fig. S2 caption
- **Type:** model
- **Tier:** 1: geometric construction
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2 caption
- **Depends on:** A-05
- **Supplementary material:** fully needed, available
- **Checklist items:** P-13

## Group B: Zero-field spectra at large R_N

### B-01
- **Text (verbatim):** "Spectra measured on both the Sr and Sn sites are well described by an isotropic s-wave Dynes function"
- **Location:** p. 4, Fig. 1(c)
- **Type:** observation
- **Tier:** 1: standard fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(c)
- **References cited for it:** [35]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-02
- **Text (verbatim):** "Fitting the temperature dependence of the superconducting energy gap, Δs(T), to the BCS gap function yields a zero-temperature gap"
- **Location:** p. 4, Fig. 1(d-e)
- **Type:** quantity
- **Tier:** 1: routine extraction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(d,e)
- **References cited for it:** [36]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-2

### B-03
- **Text (verbatim):** "The corresponding reduced gap ratio, 2s(0)/kBTc ~ 3.8 (kB is the Boltzmann constant), is close to the weak-coupling BCS value."
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 1: arithmetic
- **Headline:** no
- **Evidence offered in the paper:** B-02
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-13

### B-04
- **Text (verbatim):** "these results indicate that the superconducting gap observed is predominantly associated with the surface superconducting channel, which we denote as s."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2: assignment of a gap to a depth-resolved condensate
- **Headline:** no
- **Evidence offered in the paper:** Tc and gap size compared with literature
- **References cited for it:** [28], [29]
- **Depends on:** B-02, A-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10

## Group C: R_N and thickness dependence

### C-01
- **Text (verbatim):** "As RN is progressively reduced, however, the spectral lineshape changes dramatically, developing a much larger fully opened superconducting gap."
- **Location:** p. 4, Fig. 2(a)
- **Type:** observation
- **Tier:** 2: reproducible setpoint dependence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a,b), Fig. S4
- **Supplementary material:** partly needed, available
- **Checklist items:** P-19

### C-02
- **Text (verbatim):** "a superconducting gap of 1.4  0.1 meV obtained from an isotropic s-wave Dynes fit to the top spectrum in Fig. 2(a). This value appears to be larger than Δs and is comparable to the bulk superconducting gap"
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 2: supplies the link to the bulk
- **Headline:** no
- **Evidence offered in the paper:** text; fit not shown
- **References cited for it:** [33], [34]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7

### C-03
- **Text (verbatim):** "We therefore attribute it to the bulk superconducting state and term it as Δb."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 3: claims tunneling into the bulk condensate is selected by tip height
- **Headline:** yes
- **Evidence offered in the paper:** R_N dependence, gap size, later thickness and field data
- **References cited for it:** [33], [34]
- **Depends on:** C-01, C-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-9, P-19, P-20, P-21

### C-04
- **Text (verbatim):** "This behavior provides direct evidence for the coexistence of two distinct superconducting channels, Δs and Δb, whose relative spectral weights can be continuously tuned by RN."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 3: central claim of channel separation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(b,c)
- **Depends on:** C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-9, P-21

### C-05
- **Text (verbatim):** "together with the excellent spatial homogeneity of the characteristic dI/dV spectra over the entire RN range [Fig. S3 [32]], indicates that the observed spectral evolution is intrinsic to SrSn3."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2: excludes artefact origin
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3, Fig. S1
- **References cited for it:** [32]
- **Depends on:** C-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-5, P-19, P-20

### C-06
- **Text (verbatim):** "Remarkably, the two-gap behavior is universally observed across all films investigated [Fig. S4 [32]]"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2: replication across samples
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4, Fig. 2(d)
- **References cited for it:** [32]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-12, P-16

### C-07
- **Text (verbatim):** "remains nearly unchanged over the entire thickness range, consistent with its surface origin."
- **Location:** p. 5, Fig. 2(d)
- **Type:** observation
- **Tier:** 2: thickness series
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(d)
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-16

### C-08
- **Text (verbatim):** "demonstrating a pronounced thickness dependence of the bulk superconducting state."
- **Location:** p. 5, Fig. 2(d)
- **Type:** observation
- **Tier:** 2: thickness series
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(d), Fig. S4
- **Depends on:** C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2, P-16

### C-09
- **Text (verbatim):** "decreases by approximately 31% as the film thickness is reduced from ~ 78 nm to ~ 5 nm"
- **Location:** p. 5
- **Type:** quantity
- **Tier:** 1: arithmetic on plotted data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(d)
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13

### C-10
- **Text (verbatim):** "Furthermore, Rc decreases significantly with decreasing film thickness."
- **Location:** p. 5, Fig. 2(d)
- **Type:** observation
- **Tier:** 2: thickness series
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(d), Fig. S4
- **Depends on:** C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-12, P-14

### C-11
- **Text (verbatim):** "This behavior is consistent with the progressively reduced spectral weight of the bulk superconducting channel in thinner"
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2: mechanism
- **Headline:** no
- **Evidence offered in the paper:** argument only
- **Depends on:** C-10
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group D: Magnetic-field response

### D-01
- **Text (verbatim):** "Bright regions with enhanced ZBC correspond to individual vortex cores, whose density increases systematically with increasing B."
- **Location:** p. 6, Fig. 3(a)
- **Type:** observation
- **Tier:** 1: routine vortex imaging
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed

### D-02
- **Text (verbatim):** "Extrapolating the linear field dependence of the extracted ZBC to the normal-state value yields a surface critical field of Bc2,s ≈ 0.82"
- **Location:** p. 6, Fig. 3(b)
- **Type:** quantity
- **Tier:** 2: derived from spectra
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b); ZBC(B) not plotted
- **Supplementary material:** partly needed, not shown
- **Checklist items:** P-2, P-8, P-13

### D-03
- **Text (verbatim):** "the larger gap Δb is rapidly suppressed and disappears at a substantially lower magnetic field of Bc2,b ≈ 0.25 T"
- **Location:** p. 6, Fig. 3(c)
- **Type:** quantity
- **Tier:** 2: derived from spectra
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c), Figs. S5, S6
- **Depends on:** C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-2, P-8

### D-04
- **Text (verbatim):** "The surface superconductivity is characterized by a thickness-independent superconducting gap and an enhanced upper critical field, whereas the bulk superconducting channel exhibits a larger superconducting gap that decreases with reducing film thickness and a much lower upper critical field."
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2: compares two field scales and two thickness trends
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3, S5, S6
- **Depends on:** C-03, C-07, C-08, D-02, D-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-11

### D-05
- **Text (verbatim):** "The distinct upper critical fields and magnetic-field evolutions of Δs and Δb are reproducibly observed over a broad range of RN [Figs. S5 and S6 [32]] and for all film thicknesses studied."
- **Location:** p. 6
- **Type:** observation
- **Tier:** 2: replication claim
- **Headline:** no
- **Evidence offered in the paper:** Figs. S5, S6; thickness part asserted
- **References cited for it:** [32]
- **Depends on:** D-02, D-03
- **Supplementary material:** fully needed, partly available
- **Checklist items:** P-16

### D-06
- **Text (verbatim):** "This provides an independent verification of the distinct surface and bulk origins"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 3: claims depth assignment is verified
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b,c)
- **Depends on:** D-02, D-03, C-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10

### D-07
- **Text (verbatim):** "Above this field, only the surface superconducting gap remains visible and exhibits a magnetic-field evolution nearly identical to that observed in the large-RN limit [Fig. 3(b)]."
- **Location:** p. 6, Fig. 3(b,c)
- **Type:** observation
- **Tier:** 2: compares field behaviour at two junction resistances
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b,c)
- **Depends on:** D-03, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-19

## Group E: Vortex-core states

### E-01
- **Text (verbatim):** "In thicker films, a pronounced ZBCP is clearly resolved, whereas its spectral weight is progressively suppressed as the film thickness decreases."
- **Location:** p. 6, Fig. 4(a)
- **Type:** observation
- **Tier:** 2: thickness series of core spectra
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a)
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-22

### E-02
- **Text (verbatim):** "the vortex-core spectra acquired in the small-RN regime (bottom panel of Fig. 4(a)) are characterized by a pronounced suppression of the DOS around"
- **Location:** p. 6, Figs. 4(a,d), S7
- **Type:** observation
- **Tier:** 2: setpoint dependence of core spectra
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4(a,d), S7
- **References cited for it:** [37], [38], [39]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-22

### E-03
- **Text (verbatim):** "Within magnetic vortex cores, robust non-split zero-bias conductance peaks are observed exclusively in the surface superconducting channel, while pronounced zero-bias suppression is consistently associated with the bulk superconducting channel."
- **Location:** Abstract; p. 8
- **Type:** interpretation
- **Tier:** 3: assigns core electronic structure to a condensate
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4, Fig. S7
- **Depends on:** C-03, E-01, E-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-9, P-20, P-22

### E-04
- **Text (verbatim):** "the ZBCPs exhibit no discernible splitting upon moving away from the vortex-core"
- **Location:** pp. 6-7, Fig. 4(b,c)
- **Type:** observation
- **Tier:** 2: spatial spectroscopy
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b,c)
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-22

### E-05
- **Text (verbatim):** "Both the peak position and linewidth remain essentially unchanged with increasing distance r from the vortex-core center, revealing the remarkable"
- **Location:** p. 7, Fig. S8
- **Type:** quantity
- **Tier:** 2: fit-based
- **Headline:** no
- **Evidence offered in the paper:** Fig. S8
- **References cited for it:** [32]
- **Depends on:** E-04
- **Supplementary material:** fully needed, available
- **Checklist items:** P-7, P-14, P-18, P-22

### E-06
- **Text (verbatim):** "the systematic suppression of the Δs-associated ZBCP with"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2: hedged mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a)
- **Depends on:** E-01
- **Supplementary material:** not needed

### E-07
- **Text (verbatim):** "However, conventional CdGM bound states are generally expected to exhibit a clear spatial splitting upon moving away"
- **Location:** p. 7
- **Type:** citation
- **Tier:** 1: textbook statement used as argument
- **Headline:** no
- **Evidence offered in the paper:** refs. [43-45]
- **References cited for it:** [43], [44], [45]
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-22

### E-08
- **Text (verbatim):** "the nearly unchanged superconducting gap magnitudes and characteristic spectral line shapes in both the large-RN and"
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2: rules out an alternative
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group F: Conclusions and significance

### F-01
- **Text (verbatim):** "These findings demonstrate that the vortex-core electronic structure depends sensitively on the underlying superconducting channel"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 3: headline conclusion
- **Headline:** yes
- **Evidence offered in the paper:** all results
- **Depends on:** C-03, C-04, E-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-9, P-11

### F-02
- **Text (verbatim):** "These findings suggest that a non-split ZBCP alone does not constitute sufficient evidence for Majorana"
- **Location:** p. 8
- **Type:** significance
- **Tier:** 1: agrees with established caution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [41], [42]
- **Depends on:** E-03
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "our work establishes channel-selective tunneling"
- **Location:** p. 8
- **Type:** significance
- **Tier:** 2: claim of generality
- **Headline:** no
- **Evidence offered in the paper:** one material
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Surface and bulk superconductivity may possess..." (motivation) | F-01 |
| Abstract 2: "Here we reveal, in epitaxial films..." | C-03, C-04, F-01 |
| Abstract 3: "The surface superconductivity is characterized..." | C-07, C-08, D-04 |
| Abstract 4: "Within magnetic vortex cores..." | E-03, E-04 |
| Abstract 5: "These findings demonstrate..." | F-01 |
| Summary 1: "In summary, we have achieved direct spectroscopic disentanglement..." | C-04, F-01 |
| Summary 2: "This establishes a compelling correspondence..." | D-04, F-01 |
| Summary 3: "Robust non-split ZBCPs are found..." | E-03 |
| Summary 4: "These findings suggest that a non-split ZBCP alone..." | F-02 |
| Summary 5: "More broadly, our work establishes..." | F-03 |

## Reading list

Refs. [28], [29], [33], [34] (high); [24], [27], [31], [41], [42] (medium, lean on headline or alternative claims); arXiv:2607.25510 (brought in by the review); Agraït et al. (benchmark for P-19).
