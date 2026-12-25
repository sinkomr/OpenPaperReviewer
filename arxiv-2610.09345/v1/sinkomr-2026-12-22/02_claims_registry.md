# Claims registry

## Group A: Instrument and cells

### A-01
- **Text (verbatim):** "we have developed an experimental setup combining a 3He neutron spin filter (3He-NSF) and a two-dimensional (2D) detector, which enables us to analyze the polarization of neutrons scattered away from the horizontal plane"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, established hardware in a new combination
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 4, 7
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-02
- **Text (verbatim):** "The cylindrical 3He cell provided an angular acceptance of ±4.0◦, which corresponded to a circular region with a radius of 76 mm (approximately 19 channels) centered on the detector."
- **Location:** Sec. 2.1, p. 6
- **Type:** quantity
- **Tier:** 1, simple geometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-03
- **Text (verbatim):** "the spins of neutrons scattered from the sample adiabatically followed the field direction"
- **Location:** Sec. 2.1, p. 6
- **Type:** method
- **Tier:** 1, standard guide-field design
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "The relaxation times τ for Shimpachi and Kenji cells were determined to be τ = 131.1 ± 0.7 and τ = 128.4±0.3 hours, respectively."
- **Location:** Sec. 4.1, p. 14
- **Type:** quantity
- **Tier:** 1, routine cell characterisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 (Shimpachi)
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "These relaxation times were much longer than the measurement time for each 2D intensity map (5 min for nuclear reflections and 20 min for magnetic reflections), indicating that the decay of the 3He polarization during each measurement was negligible."
- **Location:** Sec. 4.1, p. 14
- **Type:** model
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** tau values
- **Depends on:** A-04
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "According to the literature, σ for the incident neutron energy of 14.7 meV is 6997 barn"
- **Location:** Sec. 4.1, p. 12
- **Type:** citation
- **Tier:** 1, standard constant
- **Headline:** no
- **Evidence offered in the paper:** cited value
- **References cited for it:** Passell & Schermer 1966
- **Supplementary material:** not needed

### A-07
- **Text (verbatim):** "the ρd values of the Kenji and Shimpachi cells were determined to be 18.5 ± 0.5 amg cm and 18.8 ± 0.4 amg cm, respectively"
- **Location:** Sec. 4.1, p. 13
- **Type:** quantity
- **Tier:** 1, routine transmission measurement
- **Headline:** no
- **Evidence offered in the paper:** Eq. 8 (data not shown)
- **Supplementary material:** not needed

### A-08
- **Text (verbatim):** "the solid angle covered by the cell was sufficiently small (up to 4◦) that the variation in d could be neglected"
- **Location:** Sec. 4.1, p. 13
- **Type:** method
- **Tier:** 1, geometric approximation
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group B: Calibration and polarization correction

### B-01
- **Text (verbatim):** "the initial 3He polarization of Shimpachi cell was determined to be PHe(0) = 0.81 ± 0.05"
- **Location:** Sec. 4.1, p. 13
- **Type:** quantity
- **Tier:** 1, routine calibration
- **Headline:** no
- **Evidence offered in the paper:** Eq. 9; Fig. 5
- **Depends on:** A-07
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "confirming that the values of the 3He polarization deduced from the measurements of the nuclear reflection and the NMR signal showed good agreement"
- **Location:** Sec. 4.1, p. 14
- **Type:** comparison
- **Tier:** 1, routine cross-check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 open circles
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

### B-03
- **Text (verbatim):** "The values of Pp deduced from the measurements of the nuclear reflection were averaged, yielding Pp = 0.86 ± 0.06."
- **Location:** Sec. 4.1, p. 14
- **Type:** quantity
- **Tier:** 2, sets the scale of every corrected asymmetry
- **Headline:** no
- **Evidence offered in the paper:** Eq. 10; individual values not shown
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10, P-12

### B-04
- **Text (verbatim):** "In the present experiment, the background signals were mainly due to imperfect shielding of the detector and the neutron flight path."
- **Location:** Sec. 3, p. 11
- **Type:** interpretation
- **Tier:** 1, ordinary background attribution
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-5

### B-05
- **Text (verbatim):** "We therefore assumed I++ = I−− and I+− = I−+, allowing the polarization analysis to be performed using only the two measured channels."
- **Location:** Sec. 3, p. 10
- **Type:** model
- **Tier:** 1, standard selection rules
- **Headline:** no
- **Evidence offered in the paper:** argument from Blume
- **Supplementary material:** not needed
- **Checklist items:** P-15

### B-06
- **Text (verbatim):** "By solving Eqs. 1 and 2 for I++ and I+−, we obtained the equations of the polarization correction for the dataset measured at ω = ωn"
- **Location:** Sec. 3, p. 11; App. A
- **Type:** model
- **Tier:** 1, linear algebra
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 3, 4, 11-13
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-13

### B-07
- **Text (verbatim):** "We established the correction procedure for the time-dependent neutron polarization and transmission using a nuclear Bragg reflection and the NMR signal, and confirmed its validity."
- **Location:** Sec. 5, p. 21
- **Type:** method
- **Tier:** 2, central instrumental result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, 6
- **Depends on:** B-03, B-06
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-12

### B-08
- **Text (verbatim):** "We also establish a data reduction procedure to convert the 2D intensity maps into three-dimensional intensity distributions in reciprocal space, correcting for the effect of imperfect 3He polarization."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, standard mapping with added correction
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 3; Figs. 3, 6, 7
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-2

### B-09
- **Text (verbatim):** "The time evolutions of Ta(t) and Pa(t) were also obtained using Eqs. 5, 6, and 7, as shown in Fig. 5."
- **Location:** Sec. 4.1, p. 14; Fig. 5
- **Type:** method
- **Tier:** 1, direct evaluation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-10

## Group C: Magnetic scattering and models

### C-01
- **Text (verbatim):** "One of the reflections (labeled q1 in Fig. 7(b)) can be indexed using the q-vector q1 = (0.059, 0.019, 0.5). The other two reflections can be indexed using q2 and q3, which are obtained by threefold rotations of q1 about the c∗ axis."
- **Location:** Sec. 4.2, p. 15
- **Type:** observation
- **Tier:** 2, new indexing
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(b),(d)
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-02
- **Text (verbatim):** "Note that the unequal distribution of the magnetic intensities would be due to the orientations of the Fourier-transformed magnetic moments with respect to the direction of the scattering vector."
- **Location:** Sec. 4.2, p. 15
- **Type:** interpretation
- **Tier:** 2, attribution with no test
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-03
- **Text (verbatim):** "We emphasize here that q1, q2, and q3 cannot lie within a single 2D plane passing through the reciprocal-space origin as shown in Fig. 7(a)."
- **Location:** Sec. 4.2, p. 15
- **Type:** model
- **Tier:** 1, geometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(a)
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "We have successfully observed polarization-dependent intensities of out-of-plane incommensurate magnetic reflections"
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, first such data from this set-up
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7(c),(e)-(g); Table 2
- **Depends on:** B-08
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11

### C-05
- **Text (verbatim):** "The asymmetry of the line profiles, defined as (I++ − I+−)/(I++ + I+−), was calculated from the integrated intensities, and the results are summarized in Table 2."
- **Location:** Sec. 4.2, p. 19; Table 2
- **Type:** quantity
- **Tier:** 2, numbers feeding the moment fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(f),(g)
- **Depends on:** B-03, B-07
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-06
- **Text (verbatim):** "If the magnetic moments have only a c-axis component, as illustrated in Fig. 8(a), the calculated asymmetry is −0.99 for both reflections."
- **Location:** Sec. 4.2, p. 19
- **Type:** model
- **Tier:** 1, standard magnetic selection rule
- **Headline:** no
- **Evidence offered in the paper:** Table 2
- **Supplementary material:** not needed

### C-07
- **Text (verbatim):** "the spin-flip scattering arises from the Fourier-transformed magnetization components in the xy plane, which contains the a and c axes"
- **Location:** Sec. 4.2, p. 19
- **Type:** model
- **Tier:** 1, lattice geometry
- **Headline:** no
- **Evidence offered in the paper:** Figs. 7(a), 8
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-08
- **Text (verbatim):** "A least-squares analysis was performed to determine θ and ϕ, yielding θ = 49.5◦ and ϕ = 108.5◦."
- **Location:** Sec. 4.2, p. 19
- **Type:** model
- **Tier:** 2, reported structural parameters
- **Headline:** no
- **Evidence offered in the paper:** Table 2; Fig. 8(b)
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-14

### C-09
- **Text (verbatim):** "These results demonstrate that the combination of a 3He-NSF and a 2D detector enables polarization analysis of magnetic reflections distributed in three-dimensional reciprocal space."
- **Location:** Sec. 4.2, p. 19
- **Type:** significance
- **Tier:** 2, instrument conclusion
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** C-04
- **Supplementary material:** not needed

### C-10
- **Text (verbatim):** "demonstrating the effectiveness of the present method for analyzing complex magnetic structures"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, generalises from the demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 4.2
- **Depends on:** C-04, C-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

## Group D: Scope and context

### D-01
- **Text (verbatim):** "Polarized neutron diffraction with ex-situ 3He neutron spin filter and two-dimensional detector for noncollinear incommensurate magnetic order"
- **Location:** Title
- **Type:** significance
- **Tier:** 2, scope claimed by the title
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 4.2
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

### D-02
- **Text (verbatim):** "This compound has a crystal structure belonging to the space group R3̄"
- **Location:** Sec. 1, p. 4
- **Type:** citation
- **Tier:** 1, literature fact
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** Maignan 2020
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "displays two magnetically ordered phases at low temperatures"
- **Location:** Sec. 1, p. 4
- **Type:** citation
- **Tier:** 1, literature fact
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** Maignan 2020
- **Supplementary material:** not needed

### D-04
- **Text (verbatim):** "Nevertheless, quantitative experimental demonstrations of polarization analysis using this type of setup remain limited."
- **Location:** Sec. 1, p. 4
- **Type:** significance
- **Tier:** 1, modest statement of context
- **Headline:** no
- **Evidence offered in the paper:** cited examples
- **References cited for it:** Thoma 2018
- **Supplementary material:** not needed

### D-05
- **Text (verbatim):** "This implementation is expected to maintain high neutron polarization and transmission throughout the experiment"
- **Location:** Sec. 5, p. 21
- **Type:** significance
- **Tier:** 1, outlook
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** Takahashi 2025
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Title | D-01 |
| Abstract 1-2: "Polarized neutron scattering has been widely used…", "A typical setup…" | background, no claim of this work |
| Abstract 3-4: "However, this setup cannot…", "For instance…" | motivation; D-04 |
| Abstract 5: "To overcome these limitations…" | A-01 |
| Abstract 6: "We also establish…" | B-08 |
| Abstract 7: "This method is applied…" | C-01, D-02 |
| Abstract 8: "We have successfully observed…" | C-04, C-10 |
| Sec. 5.1: "In this work, we demonstrated…" | A-01, C-09 |
| Sec. 5.2: "We established the correction…" | B-07 |
| Sec. 5.3: "The polarization analysis for…" | C-04 |
| Sec. 5.4-6: "Although…", "In fact…", "This implementation…" | D-05 |

## Reading list for Phase 4

Maignan 2020; Wildes 1999 and 2006; Passell & Schermer 1966; Thoma 2018; Takahashi 2025.
