# Phase 2: Claims registry

Sixty claims in seven groups, foundations first. Claim texts are verbatim from the arXiv v1 PDF; an ellipsis marks an omission. Page numbers are PDF pages. "SI" is the Supporting Information, which was not available (see `00_extraction.md`, section 5).

## Group A: Samples, composition and structure

### A-01
- **Text (verbatim):** "Their chemical compositions were determined by energy-dispersive X-ray spectroscopy (EDX), with the Fe doping level ranging from x = 0 to x = 0.67."
- **Location:** Results, p. 5; Fig. 1e
- **Type:** method
- **Tier:** 1, routine characterisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e (maps only); values and procedure in the Experimental Section (SI)
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-3, P-5, P-15

### A-02
- **Text (verbatim):** "The results show a consistent doping level with EDX and homogeneous elemental distributions throughout the samples."
- **Location:** Results, p. 5 (EPMA)
- **Type:** observation
- **Tier:** 1, routine characterisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e for EDX maps; EPMA results asserted, no data shown
- **Depends on:** A-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-3, P-19

### A-03
- **Text (verbatim):** "No additional diffraction peaks are detected, and all observed reflections can be indexed to the Rh17S15-type structure"
- **Location:** Results, p. 5-6; Fig. 1g
- **Type:** observation
- **Tier:** 1, routine characterisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1g; Fig. S2
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-21

### A-04
- **Text (verbatim):** "The diffraction peaks of Rh17-xFexS15 (x = 0.67) are marginally shifted to lower angles compared with Rh17S15, indicating a slight increase in the lattice parameter upon Fe doping."
- **Location:** Results, p. 6
- **Type:** observation
- **Tier:** 1, routine characterisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2 (the shift is not resolvable in Fig. 1g); no lattice parameters given
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-3

### A-05
- **Text (verbatim):** "These results indicate that the crystal structure of Rh17-xFexS15 is essentially retained upon Fe substitution, with no impurity phases formed."
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 1, routine, but later claims lean on the absence of impurities
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e, 1g
- **Depends on:** A-01, A-03
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-6, P-7, P-24

## Group B: Electronic-structure calculations

### B-01
- **Text (verbatim):** "Flat band regions near EF, highlighted along the R-X-M-R path, give rise to sharp van Hove singularities (vHs) at approximately +0.01 eV and -0.03 eV in the density of states"
- **Location:** Results, p. 5; Fig. 1b, 1c
- **Type:** model
- **Tier:** 1, standard band-structure result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b, 1c
- **Supplementary material:** partly needed (calculation settings); not available
- **Checklist items:** P-2

### B-02
- **Text (verbatim):** "The electronic specific heat coefficient is estimated to be γ = 35.2 mJ mol−1 K−2."
- **Location:** Results, p. 5
- **Type:** model
- **Tier:** 1, standard conversion from a calculated DOS
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c
- **Depends on:** B-01
- **Supplementary material:** partly needed (calculation settings); not available
- **Checklist items:** P-2, P-3, P-16

### B-03
- **Text (verbatim):** "the experimental specific coefficient is 3 times larger than the calculated value, indicating strong electron correlations in this material"
- **Location:** Results, p. 5
- **Type:** interpretation
- **Tier:** 2, a correlation strength inferred from one ratio
- **Headline:** no
- **Evidence offered in the paper:** γ = 113 (Fig. 2h) against γ = 35.2 (calculated)
- **Depends on:** B-02, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7, P-16

### B-04
- **Text (verbatim):** "Our calculations reveal that the system is in a strong topological phase characterized by Z2 indices (1; 011), where v0 = 1 indicates nontrivial bulk topology."
- **Location:** Results, p. 5; Fig. 1d
- **Type:** model
- **Tier:** 2, a new topological classification
- **Headline:** no
- **Evidence offered in the paper:** Wannier-charge-centre calculation described in the text; Fig. 1d
- **Supplementary material:** partly needed (calculation settings); not available
- **Checklist items:** P-2, P-27

### B-05
- **Text (verbatim):** "conclusively identifies Rh17S15 as an enforced semimetal wherein the Fermi-level band crossings are symmetry-protected and cannot be gapped without breaking crystalline symmetries"
- **Location:** Results, p. 5
- **Type:** model
- **Tier:** 2, a new topological classification
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b; symmetry analysis asserted, not shown
- **References cited for it:** [29]
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-2, P-27

### B-06
- **Text (verbatim):** "a non-zero Rh magnetic moment only begins to emerge when a substantial Coulomb interaction U is included (U ≥ 5 eV)"
- **Location:** Discussion, p. 12
- **Type:** model
- **Tier:** 2, a calculation result the moment argument rests on
- **Headline:** no
- **Evidence offered in the paper:** Fig. S17, S18
- **References cited for it:** [61]-[63]
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-2, P-14

### B-07
- **Text (verbatim):** "This finding strongly supports the notion that the local magnetic moments in Rh17S15 indeed originate from strong e-e correlations."
- **Location:** Discussion, p. 12
- **Type:** interpretation
- **Tier:** 2, origin of the moments inferred from a calculation
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5, S17, S18
- **Depends on:** B-06
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-7, P-14

### B-08
- **Text (verbatim):** "When correlation effects are incorporated, the electronic bands become further flattened and shifted closer to the Fermi level, leading to a drastically enhanced electronic density of states and significantly increased effective electron masses."
- **Location:** Discussion, p. 12
- **Type:** model
- **Tier:** 2, a calculation result offered as the origin of the heavy masses
- **Headline:** no
- **Evidence offered in the paper:** asserted; presumably Fig. S18
- **Depends on:** B-06
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-2

## Group C: Ambient-pressure transport and superconductivity

### C-01
- **Text (verbatim):** "The superconducting transition temperature (Tc), defined as the onset temperature of superconductivity, is progressively suppressed by Fe doping, decreasing from 5.3 K for (x = 0) to 1.85 K for (x = 0.48)."
- **Location:** Results, p. 6; Fig. 2a, 2c
- **Type:** observation
- **Tier:** 1, a routine doping dependence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a inset, 2c, 3a; Fig. S7, S10, S12
- **Depends on:** A-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-3, P-12, P-19

### C-02
- **Text (verbatim):** "For x = 0.67, no superconductivity is observed down to 0.4 K."
- **Location:** Results, p. 6
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. S14
- **Supplementary material:** fully needed; not available

### C-03
- **Text (verbatim):** "the ρyx curves at 10 K for all samples exhibit a negative slope and are quasi-linear in field, indicating dominant electron-type carriers at low temperatures"
- **Location:** Results, p. 6; Fig. 2b
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Supplementary material:** not needed
- **Checklist items:** P-18

### C-04
- **Text (verbatim):** "The electron carrier density ne can thus be estimated from ne = 1/(eRH) ... the carrier density ne initially increases with doping and then plateaus upon further Fe substitution"
- **Location:** Results, p. 6; Fig. 2c
- **Type:** quantity
- **Tier:** 2, a derived quantity that m* and T_F are built on
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b, 2c
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-16, P-18, P-23

### C-05
- **Text (verbatim):** "revealing a clear-cut logarithmic increase in resistivity with decreasing temperature, which is consistent with a Kondo-like scattering scenario"
- **Location:** Results, p. 6; Fig. 2e, Fig. S7
- **Type:** observation
- **Tier:** 2, the observation the Kondo reading starts from
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e; Fig. S7
- **References cited for it:** [30]-[33]
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-10, P-26

### C-06
- **Text (verbatim):** "this resistivity upturn is suppressed by the application of a magnetic field (Fig. S7), reflecting the splitting of the Kondo resonance induced by magnetic fields"
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S7
- **References cited for it:** [34], [35]
- **Depends on:** C-05
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-26

### C-07
- **Text (verbatim):** "these mechanisms are unlikely to be the dominant origin for the present upturn behavior because they are not consistent with our temperature-dependent transport data"
- **Location:** Results, p. 6-7
- **Type:** interpretation
- **Tier:** 2, exclusion of the ordinary alternatives
- **Headline:** no
- **Evidence offered in the paper:** Supplementary Information
- **Depends on:** C-05
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-7, P-26

### C-08
- **Text (verbatim):** "samples with x = 0.27, 0.34, and 0.67 display negative MR at low fields, which crosses over to positive MR at higher fields"
- **Location:** Results, p. 7; Fig. 2d
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **References cited for it:** [36], [37]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-17

### C-09
- **Text (verbatim):** "These results suggest that the resistivity minimum at 33 K mark the onset of Kondo scattering"
- **Location:** Results, p. 7; Fig. 2e
- **Type:** interpretation
- **Tier:** 2, mechanism assignment
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d, 2e; Fig. S7
- **References cited for it:** [38]
- **Depends on:** C-05, C-06, C-07, C-08
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-6, P-7, P-26

### C-10
- **Text (verbatim):** "We therefore identify T* = 7 K as the coherence temperature for x = 0.27 sample, which is substantially lower than T* = 60 K observed in the parent compound"
- **Location:** Results, p. 7; Fig. 2e, 3d
- **Type:** interpretation
- **Tier:** 3, Kondo-lattice coherence in a d-electron compound with dilute Fe would change the accepted picture
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e; Fig. S3, S4
- **References cited for it:** [39]-[44]
- **Depends on:** C-09
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-7, P-11, P-12

## Group D: Heat capacity and derived quantities

### D-01
- **Text (verbatim):** "A characteristic jump associated with the superconducting transition at Tc is observed for x = 0 and x = 0.1, indicative of a bulk thermodynamic transition."
- **Location:** Results, p. 7-8; Fig. 2g
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2g; Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-02
- **Text (verbatim):** "The fitting yields γ = 113 mJ mol−1 K−2 for Rh17S15, consistent with previously reported values"
- **Location:** Results, p. 8; Fig. 2g, 2h
- **Type:** quantity
- **Tier:** 1, agrees with earlier reports
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2g, 2h
- **References cited for it:** [18], [45]
- **Supplementary material:** partly needed (fit range); not available
- **Checklist items:** P-3, P-10

### D-03
- **Text (verbatim):** "At x = 0.67, m* is enhanced to 45 m0 and γ reaches a maximum value of 312 mJ mol-1 K-2, nearly three times larger than that of the parent compound."
- **Location:** Results, p. 8; abstract; Fig. 2g, 2h
- **Type:** quantity
- **Tier:** 2, the paper's central number
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2g, 2h
- **Depends on:** C-04
- **Supplementary material:** partly needed (fit range); not available
- **Checklist items:** P-3, P-4, P-9, P-10, P-14, P-16, P-22

### D-04
- **Text (verbatim):** "Fe doping results in a further enhancement of both the γ and electron effective masses."
- **Location:** Abstract; Results, p. 8; Fig. 2h
- **Type:** interpretation
- **Tier:** 2, a new result within the heavy-fermion framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2h
- **References cited for it:** [19], [24], [45]
- **Depends on:** C-04, D-03
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-4, P-7, P-12, P-22, P-23

### D-05
- **Text (verbatim):** "For Rh17S15, the calculated m* reaches 28 m0 (m0 is the free electron mass)."
- **Location:** Results, p. 8; Fig. 2h
- **Type:** quantity
- **Tier:** 2, a mass far above band values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c, 2h; formula not given
- **References cited for it:** [19], [24], [45]
- **Depends on:** C-04, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4, P-16, P-23

### D-06
- **Text (verbatim):** "This value is only preceded by LiV2O4 (γ = 420 mJ mol-1K-2) ... among all d-electron heavy fermions."
- **Location:** Results, p. 8; abstract
- **Type:** comparison
- **Tier:** 3, a ranking above all but one known d-electron system
- **Headline:** yes
- **Evidence offered in the paper:** asserted; one benchmark value quoted
- **References cited for it:** [46]; [7]-[9]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13, P-14

### D-07
- **Text (verbatim):** "For x = 0, the estimated ΘD is 472 K. As shown in Fig. 2i, ΘD remains nearly constant up to x = 0.34 and then decreases abruptly to 420 K at x = 0.67."
- **Location:** Results, p. 8; Fig. 2i
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2i; Eq. 2
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-08
- **Text (verbatim):** "As x increases, λe-p decreases gradually, mirroring the suppression trend of Tc (Fig. 2c)."
- **Location:** Results, p. 8; Fig. 2i
- **Type:** model
- **Tier:** 1, standard formula
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2i; Eq. 3
- **References cited for it:** [47]
- **Depends on:** C-01, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-09
- **Text (verbatim):** "it is found that Rh17-xFexS15 samples with x ≤ 0.67 fall well within the unconventional superconductivity regime, suggesting that the superconductivity in this system may be unconventional"
- **Location:** Results, p. 9; Fig. 2j
- **Type:** comparison
- **Tier:** 2, placement on an empirical plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2j; Eq. 4
- **References cited for it:** [48], [49]
- **Depends on:** C-01, C-04, D-03, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-15, P-16, P-23

## Group E: Magnetism

### E-01
- **Text (verbatim):** "for x ≥ 0.27, the ZFC and FC branches bifurcate at a finite temperature, and a peak emerges at Tf in the ZFC curves, which is a typical signature of a spin-glass transition"
- **Location:** Results, p. 9; Fig. 3a
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed
- **Checklist items:** P-25

### E-02
- **Text (verbatim):** "As the frequency increases, the peak shifts toward higher temperatures and its magnitude decreases. This is a hallmark feature of spin glass states"
- **Location:** Results, p. 9; Fig. 3b
- **Type:** observation
- **Tier:** 2, identification of the magnetic state
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b (x = 0.67 only)
- **References cited for it:** [50]
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-25

### E-03
- **Text (verbatim):** "the ferromagnetism can be tuned via Fe substitution at the Rh sites, leading to a spin glass ground state induced by the competing ferromagnetic and antiferromagnetic exchange interactions"
- **Location:** Abstract; Introduction, p. 4
- **Type:** interpretation
- **Tier:** 2, a new magnetic phase diagram
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a to 3f
- **Depends on:** A-01, E-01, E-02, E-08, E-09
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-7, P-13, P-25

### E-04
- **Text (verbatim):** "For x ≤ 0.48, the coercive field (Hc) remains of the order of several hundred Oe and increases slightly with x, whereas it reaches 1800 Oe for x = 0.67 (Fig. 3c)."
- **Location:** Results, p. 9; Fig. 3c
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "weak ferromagnetism (WFM) has previously been observed in the parent compound Rh17S15, persisting from low temperatures up to room temperature, likely originating from local magnetic moments of Rh ions"
- **Location:** Results, p. 9
- **Type:** citation
- **Tier:** 2, the earlier result the magnetism claims build on
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **References cited for it:** [19]
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-24

### E-06
- **Text (verbatim):** "A clear hysteresis loop is seen for Rh17S15 at 300 K, with Hc = 75 Oe"
- **Location:** Results, p. 9; Fig. 3e
- **Type:** observation
- **Tier:** 1, routine measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e; Fig. S5
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-24

### E-07
- **Text (verbatim):** "The presence of WFM is further corroborated by the magneto-optical Kerr effect (MOKE) measurements (Fig. 3g), where the Kerr rotation angle exhibits distinct hysteresis loops at 100, 200, and 300 K."
- **Location:** Results, p. 9; Fig. 3g
- **Type:** observation
- **Tier:** 2, a second technique offered for the ferromagnetism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3g
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12, P-17

### E-08
- **Text (verbatim):** "With increasing x, the room-temperature WFM gradually weakens and eventually disappears for x = 0.67, where the M-H curve becomes linear, typical of a paramagnetic response (Fig. 3f)."
- **Location:** Results, p. 9; Fig. 3f
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3f (normalised curves)
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-15

### E-09
- **Text (verbatim):** "This observation also confirms that the WFM in Rh17S15 is intrinsic rather than arising from magnetic impurities."
- **Location:** Results, p. 9
- **Type:** interpretation
- **Tier:** 3, intrinsic room-temperature ferromagnetism in a Rh sulfide superconductor would be exceptional
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3f
- **References cited for it:** [19]
- **Depends on:** A-05, E-06, E-08
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-11, P-24

### E-10
- **Text (verbatim):** "Here we report the emergence of novel ferromagnetism in the d-electron rhodium sulfide Rh17S15 superconductor"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 3, a new ferromagnetic state in a superconductor
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3e, 3f, 3g; Fig. S5
- **References cited for it:** [19]
- **Depends on:** E-06, E-07, E-09
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-11, P-12, P-13, P-24

## Group F: Transport under pressure

### F-01
- **Text (verbatim):** "Within the studied pressure range, all resistivity curves exhibit metallic behaviors, i.e., resistivity decreases with lowering temperature (Fig. S9)."
- **Location:** Results, p. 10; Fig. 4b
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b; Fig. S9
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "Superconductivity is rapidly suppressed by pressure initially, accompanied by an initial increase in overall resistance."
- **Location:** Results, p. 10; Fig. 4c
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, 4c
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-19

### F-03
- **Text (verbatim):** "Above 80 GPa, resistivity drops sharply and superconductivity reemerges, with Tc significantly higher than the ambient-pressure value."
- **Location:** Results, p. 10; Fig. 4b, 4c
- **Type:** observation
- **Tier:** 2, superconductivity at megabar pressure in a doped sample
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, 4c
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-29

### F-04
- **Text (verbatim):** "a structural transition as the origin of high-pressure superconducting phase can be ruled out by synchrotron XRD measurements (Fig. S17)"
- **Location:** Results, p. 10
- **Type:** interpretation
- **Tier:** 2, exclusion of the main ordinary alternative
- **Headline:** no
- **Evidence offered in the paper:** Fig. S17
- **References cited for it:** [19]
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-7, P-29

### F-05
- **Text (verbatim):** "Between P1 and P2, the curves switch to insulating behavior, i.e., it increases with decreasing temperature."
- **Location:** Results, p. 10; Fig. 4d, 4e, 4k
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d, 4e
- **Supplementary material:** not needed
- **Checklist items:** P-17

### F-06
- **Text (verbatim):** "superconductivity starts to develop at 85.57 GPa. At higher pressures, zero-resistance superconductivity is observed, with the superconducting Tc continuously rising to 4.5 K with pressure up to 130.90 GPa"
- **Location:** Results, p. 10; Fig. 4f, 4k
- **Type:** observation
- **Tier:** 2, pressure-induced superconductivity
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4f, 4k
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-19

### F-07
- **Text (verbatim):** "The bulk nature of the observed superconductivity for x = 0.67 was confirmed by its upper critical field and the characteristic I-V curves at 121.92 GPa"
- **Location:** Results, p. 10; Fig. 4g, 4h
- **Type:** interpretation
- **Tier:** 2, bulk superconductivity needs a volume-sensitive probe
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4g, 4h
- **Depends on:** F-06
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-29

### F-08
- **Text (verbatim):** "This value is marginally higher than the weak-coupling Pauli paramagnetic limit 1.84Tc (= 8.3 T), signifying unusual superconductivity."
- **Location:** Results, p. 10; Fig. 4g
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4g inset (GL fit)
- **Depends on:** F-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10, P-16, P-28

### F-09
- **Text (verbatim):** "two characteristic pressures P1 and P2 are clearly manifested in both parameters"
- **Location:** Results, p. 11; Fig. 4j
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4i, 4j; Fig. S16
- **Supplementary material:** not needed

### F-10
- **Text (verbatim):** "upon applying pressure, superconductivity is first suppressed; under high pressures, however, we observe the reentrant superconductivity in both pristine and Fe-doped samples"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, a second superconducting phase under pressure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b to 4k; [19] for the pristine compound
- **References cited for it:** [19]
- **Depends on:** F-02, F-03, F-04, F-06
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-13, P-19, P-29

## Group G: Interpretation, cited background and significance

### G-01
- **Text (verbatim):** "characterized by an enhanced Sommerfeld coefficient γ arising from the flat topological band and many-body correlations"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, attribution of the enhancement to a mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b, 1c, 2h; DFT+U (SI)
- **Depends on:** B-03, B-04, B-08, D-02
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-7, P-13

### G-02
- **Text (verbatim):** "Our results not only demonstrate the unusual magnetic states and possible heavy-fermion features in these frustration-free, d-based superconductors"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2 and 3
- **Depends on:** C-09, C-10, D-03, D-04, E-03, E-10
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-11, P-13

### G-03
- **Text (verbatim):** "suggest that the superconductivity in this system is likely mediated by the intrinsic spin fluctuations and may thus be unconventional"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3, a pairing mechanism beyond the electron-phonon framework
- **Headline:** yes
- **Evidence offered in the paper:** normal-state magnetism (Fig. 3), Fig. 2j, Fig. 4g
- **Depends on:** D-09, E-09, F-08, F-10
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-12, P-13

### G-04
- **Text (verbatim):** "What is not evident from previous studies is whether the weak ferromagnetism and superconductivity observed in pristine Rh17S15 retain their robustness when the system is intentionally doped with certain (ferro)magnetic elements."
- **Location:** Introduction, p. 4
- **Type:** significance
- **Tier:** 1, a statement of the gap the work fills
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### G-05
- **Text (verbatim):** "the Sommerfeld coefficient derived from heat capacity measurements reaches a magnitude of γ = 105 mJ/mol K2, significantly higher than that of weakly correlated metals and 3-5 times larger than that predicted from the band structure calculations"
- **Location:** Introduction, p. 3
- **Type:** citation
- **Tier:** 1, cited background
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [22]-[24]
- **Supplementary material:** not needed

### G-06
- **Text (verbatim):** "this material clinches the highest superconducting Tc (= 5.0 K) among all naturally occurring superconductors discovered to date"
- **Location:** Introduction, p. 3
- **Type:** citation
- **Tier:** 1, cited background
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [17]
- **Supplementary material:** not needed

### G-07
- **Text (verbatim):** "our recent pressure measurements have uncovered a second superconducting dome at high pressures"
- **Location:** Introduction, p. 3-4
- **Type:** citation
- **Tier:** 1, cited background
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [19]
- **Supplementary material:** not needed

### G-08
- **Text (verbatim):** "paving a pathway to realizing topological-Kondo semimetals in d-electron-based materials"
- **Location:** Discussion, p. 13
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** B-04, B-05, C-10
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Superconductivity emerging from or in the vicinity of magnetic states..." | background premise, not a result of the paper; its use as an inference is judged under G-03 |
| Abstract 2: "Here we report the emergence of novel ferromagnetism..." | E-10, E-06, E-07, E-09, G-01, B-03 |
| Abstract 3: "We further demonstrate that the ferromagnetism can be tuned via Fe substitution..." | E-03, E-01, E-02, E-08 |
| Abstract 4: "Fe doping results in a further enhancement..." | D-04, D-05, C-04 |
| Abstract 5: "At a doping level of x = 0.67..." | D-03, D-06 |
| Abstract 6: "Furthermore, upon applying pressure..." | F-10, F-02, F-03, F-04, F-06 |
| Abstract 7: "Our results not only demonstrate..." | G-02, G-03, D-09, F-08 |
| Title: "Emergent magnetism, heavy electrons and pressure-induced reentrant superconductivity..." | E-10, D-04, D-05, F-10 |
| Introduction, last paragraph: "Notably, the weak ferromagnetism observed in the pristine Rh17S15 is replaced by spin glass states..." | E-03, E-08 |
| Introduction, last paragraph: "Though ambient-pressure superconductivity is progressively suppressed with Fe doping, we observed robust reentrant superconductivity..." | C-01, F-10 |
| Results, magnetism, last sentence: "Overall, these results demonstrate that Fe doping suppresses superconductivity and induces a low-T spin-glass state..." | C-01, E-01, E-02, E-08 |
| Discussion: "This finding strongly supports the notion that the local magnetic moments..." | B-06, B-07, B-08 |
| Discussion, last paragraph: "...paving a pathway to realizing topological-Kondo semimetals..." | G-08, B-04, B-05 |

The paper has no separate Conclusions section; the last paragraphs of the Introduction and of the Discussion carry its stated conclusions.

## Reading list for Phase 4

- [19] Xu et al., PRB 111, L161113 (2025): high priority; sole outside support for the parent compound's weak ferromagnetism and reentrant superconductivity (E-05, E-10, F-10, G-07).
- [22] Naren et al., SUST 24, 105015 (2011): high priority; γ, band comparison, multiband character (G-05, B-03, C-04).
- [46] Kondo et al., PRL 78, 3729 (1997): high priority; the benchmark number for D-06.
- [8] Okamoto et al., JPSJ 79, 093712 (2010): comparison value for the ranking in D-06.
- [17] Kim et al., Commun. Mater. 5, 17 (2024): G-06.
- [45] Nie et al., PRB 111, 174505 (2025): D-02, C-04.
- Sources brought in by this review that a Major severity or a Contradicted verdict may rest on: Naren, Thamizhavel and Ramakrishnan, arXiv:1011.4746 (C-09, D-03, G-04); Fu, Kane and Mele, PRL 98, 106803 (2007) (B-04).
