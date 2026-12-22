# Claims registry

Claims are grouped by the evidence they stand on. Page numbers are those of the arXiv PDF. "SI" is the supporting information of the published version, since arXiv carries none.

## Group A: samples and electronic structure

### A-01
- **Text (verbatim):** "The doping levels were cross-verified with the electron probe microanalysis (EPMA) across different regions of the crystals. The results show a consistent doping level with EDX and homogeneous elemental distributions throughout the samples."
- **Location:** p. 5
- **Type:** method
- **Tier:** 1, routine composition check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e (EDX maps); the EPMA results are asserted, not shown
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-3, P-13, P-15

### A-02
- **Text (verbatim):** "These results indicate that the crystal structure of Rh17-xFexS15 is essentially retained upon Fe substitution, with no impurity phases formed."
- **Location:** p. 6; Fig. 1g; Fig. S2
- **Type:** interpretation
- **Tier:** 2, group C leans on phase purity
- **Headline:** no
- **Evidence offered in the paper:** Powder XRD of x = 0 and x = 0.67 (Fig. 1g, Fig. S2)
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-5, P-7, P-17

### A-03
- **Text (verbatim):** "Flat band regions near EF, highlighted along the R-X-M-R path, give rise to sharp van Hove singularities (vHs) at approximately +0.01 eV and -0.03 eV in the density of states"
- **Location:** p. 5; Figs. 1b, 1c
- **Type:** model
- **Tier:** 1, standard DFT output
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1b and 1c
- **Supplementary material:** not needed
- **Checklist items:** P-1

### A-04
- **Text (verbatim):** "the experimental specific coefficient is 3 times larger than the calculated value, indicating strong electron correlations in this material"
- **Location:** p. 5; p. 8
- **Type:** comparison
- **Tier:** 2, standard comparison of γ with DFT
- **Headline:** no
- **Evidence offered in the paper:** γ = 35.2 (DFT) against 113 mJ/mol K² (fit, SI)
- **Depends on:** B-01
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-1, P-11

### A-05
- **Text (verbatim):** "Our calculations reveal that the system is in a strong topological phase characterized by Z2 indices (1; 011), where v0 = 1 indicates nontrivial bulk topology."
- **Location:** p. 5; Fig. 1d; Fig. S1
- **Type:** model
- **Tier:** 3, a new topological classification for this compound
- **Headline:** no
- **Evidence offered in the paper:** Wannier-charge-centre calculation; Fig. 1d
- **References cited for it:** [29]
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-1, P-18

### A-06
- **Text (verbatim):** "characterized by an enhanced Sommerfeld coefficient γ arising from the flat topological band and many-body correlations"
- **Location:** Abstract, p. 2; also pp. 5, 12
- **Type:** interpretation
- **Tier:** 2, assigns a cause to a measured enhancement
- **Headline:** yes
- **Evidence offered in the paper:** DFT bands and DOS (Figs. 1b, 1c); γ comparison
- **Depends on:** A-03, A-04, A-05
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-1, P-6, P-18

### A-07
- **Text (verbatim):** "a non-zero Rh magnetic moment only begins to emerge when a substantial Coulomb interaction U is included (U ≥ 5 eV)"
- **Location:** p. 12; Fig. S18
- **Type:** model
- **Tier:** 1, standard DFT+U scan
- **Headline:** no
- **Evidence offered in the paper:** Fig. S18 (cited in the text as Fig. S17)
- **References cited for it:** [61], [62], [63]
- **Supplementary material:** fully needed; available (published version's SI)
- **Checklist items:** P-1, P-15

### A-08
- **Text (verbatim):** "This finding strongly supports the notion that the local magnetic moments in Rh17S15 indeed originate from strong e-e correlations."
- **Location:** p. 12
- **Type:** interpretation
- **Tier:** 2, mechanism for the local moments
- **Headline:** no
- **Evidence offered in the paper:** Fig. S18
- **References cited for it:** [61], [62], [63]
- **Depends on:** A-07
- **Supplementary material:** fully needed; available (published version's SI)
- **Checklist items:** P-1, P-6

## Group B: heat capacity and transport

### B-01
- **Text (verbatim):** "The fitting yields γ = 113 mJ mol−1 K−2 for Rh17S15, consistent with previously reported values"
- **Location:** p. 8; Fig. S4
- **Type:** quantity
- **Tier:** 1, repeats a known value
- **Headline:** no
- **Evidence offered in the paper:** Fit of Eq. 1 to C(T), 6 to 10 K (SI)
- **References cited for it:** [18], [45]
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-2, P-14

### B-02
- **Text (verbatim):** "At a doping level of x = 0.67 in Rh17-xFexS15, γ reaches 312 mJ mol-1K-2"
- **Location:** Abstract, p. 2; p. 8; Figs. 2g, 2h; Fig. S14g
- **Type:** quantity
- **Tier:** 3, would be among the largest γ of any d-electron metal
- **Headline:** yes
- **Evidence offered in the paper:** Fit of Eq. 1 to C(T) from 8 to 15 K (Fig. S14g)
- **Depends on:** C-07
- **Supplementary material:** fully needed; available (published version's SI)
- **Checklist items:** P-2, P-4, P-8, P-9, P-14, P-16

### B-03
- **Text (verbatim):** "second only to the well-documented d-electron heavy-fermion material LiV2O4"
- **Location:** Abstract, p. 2; p. 8
- **Type:** comparison
- **Tier:** 3, a ranking among all d-electron metals
- **Headline:** yes
- **Evidence offered in the paper:** Comparison with γ = 420 for LiV2O4
- **References cited for it:** [46]
- **Depends on:** B-02
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-6, P-9, P-16

### B-04
- **Text (verbatim):** "Fe doping results in a further enhancement of both the γ and electron effective masses."
- **Location:** Abstract, p. 2; pp. 4, 8; Fig. 2h
- **Type:** interpretation
- **Tier:** 2, the main doping trend
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2g and 2h
- **References cited for it:** [19], [24], [45]
- **Depends on:** B-01, B-02, B-05
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-2, P-9, P-14

### B-05
- **Text (verbatim):** "At x = 0.67, m* is enhanced to 45 m0"
- **Location:** p. 8; Fig. 2h
- **Type:** quantity
- **Tier:** 2, derived mass
- **Headline:** no
- **Evidence offered in the paper:** Single-band formula from γ and Hall density
- **References cited for it:** [19], [24], [45]
- **Depends on:** B-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-2, P-11, P-14

### B-06
- **Text (verbatim):** "revealing a clear-cut logarithmic increase in resistivity with decreasing temperature, which is consistent with a Kondo-like scattering scenario"
- **Location:** p. 7; Fig. S7c
- **Type:** observation
- **Tier:** 2, first step of the Kondo reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. S7c
- **References cited for it:** [30], [31], [32], [33]
- **Supplementary material:** fully needed; available (published version's SI)
- **Checklist items:** P-10, P-14

### B-07
- **Text (verbatim):** "However, these mechanisms are unlikely to be the dominant origin for the present upturn behavior because they are not consistent with our temperature-dependent transport data."
- **Location:** p. 7; SI text after Fig. S7
- **Type:** interpretation
- **Tier:** 2, exclusion of the main alternatives
- **Headline:** no
- **Evidence offered in the paper:** SI text; Fig. S7c
- **Depends on:** B-06
- **Supplementary material:** fully needed; available (published version's SI)
- **Checklist items:** P-6, P-10

### B-08
- **Text (verbatim):** "Furthermore, Magnetoresistance (MR) measurements provide additional support for this interpretation."
- **Location:** p. 7; Fig. 2d
- **Type:** interpretation
- **Tier:** 2, secondary support
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **References cited for it:** [36], [37]
- **Depends on:** B-07
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-6, P-15

### B-09
- **Text (verbatim):** "We therefore identify 𝑇 ∗ = 7 K as the coherence temperature for x = 0.27 sample, which is substantially lower than 𝑇 ∗ = 60 K observed in the parent compound (Fig. S4)."
- **Location:** p. 7; Figs. 2e, 2f, S3, S4
- **Type:** interpretation
- **Tier:** 3, claims a coherent Kondo lattice in a lightly doped d-metal
- **Headline:** no
- **Evidence offered in the paper:** Resistivity maximum in Fig. 2e; likeness to CeCoIn5 and CeCu6
- **References cited for it:** [43], [44]
- **Depends on:** B-06, B-07
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-6, P-10

### B-10
- **Text (verbatim):** "As x increases, λe-p decreases gradually, mirroring the suppression trend of Tc (Fig. 2c)."
- **Location:** p. 8; Fig. 2i; Eq. 3
- **Type:** quantity
- **Tier:** 1, McMillan formula
- **Headline:** no
- **Evidence offered in the paper:** Eq. 3 and Fig. 2i
- **References cited for it:** [47]
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-14

### B-11
- **Text (verbatim):** "Notably, it is found that Rh17-xFexS15 samples with x ≤ 0.67 fall well within the unconventional superconductivity regime"
- **Location:** pp. 8-9; Fig. 2j; Eq. 4
- **Type:** comparison
- **Tier:** 2, used as evidence for unconventional pairing
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2j
- **References cited for it:** [48], [49]
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-15

## Group C: magnetism

### C-01
- **Text (verbatim):** "A clear hysteresis loop is seen for Rh17S15 at 300 K, with Hc = 75 Oe"
- **Location:** p. 9; Fig. 3e; Fig. S5
- **Type:** observation
- **Tier:** 1, a measured loop
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e and Fig. S5
- **References cited for it:** [19]
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-15

### C-02
- **Text (verbatim):** "Here we report the emergence of novel ferromagnetism in the d-electron rhodium sulfide Rh17S15 superconductor"
- **Location:** Abstract, p. 2; p. 9; Figs. 3e-g
- **Type:** interpretation
- **Tier:** 3, intrinsic room-temperature ferromagnetism in a 4d superconductor would be exceptional
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3e, 3g, S5; absence of impurity phases by XRD
- **References cited for it:** [19]
- **Depends on:** A-02, C-01
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-5, P-6, P-7, P-17

### C-03
- **Text (verbatim):** "The presence of WFM is further corroborated by the magneto-optical Kerr effect (MOKE) measurements"
- **Location:** p. 9; Fig. 3g
- **Type:** interpretation
- **Tier:** 2, a second probe
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3g
- **Depends on:** C-01
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-3, P-7, P-17

### C-04
- **Text (verbatim):** "With increasing x, the room-temperature WFM gradually weakens and eventually disappears for x = 0.67, where the M-H curve becomes linear, typical of a paramagnetic response"
- **Location:** p. 9; Fig. 3f
- **Type:** observation
- **Tier:** 2, the test of intrinsic ferromagnetism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3f (curves normalised to their value at 2000 Oe)
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-4, P-8, P-12, P-15

### C-05
- **Text (verbatim):** "We further demonstrate that the ferromagnetism can be tuned via Fe substitution at the Rh sites"
- **Location:** Abstract, p. 2; pp. 4, 9; Figs. 3a-f
- **Type:** interpretation
- **Tier:** 2, control of magnetism by doping
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3a to 3f
- **Depends on:** C-02, C-04
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-6, P-8, P-12

### C-06
- **Text (verbatim):** "This observation also confirms that the WFM in Rh17S15 is intrinsic rather than arising from magnetic impurities."
- **Location:** p. 9; also p. 4
- **Type:** interpretation
- **Tier:** 3, excludes the ordinary explanation of a very weak signal
- **Headline:** no
- **Evidence offered in the paper:** The trend in C-04
- **Depends on:** C-04
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-5, P-6, P-17

### C-07
- **Text (verbatim):** "leading to a spin glass ground state"
- **Location:** Abstract, p. 2; p. 9; Figs. 3a, 3b
- **Type:** interpretation
- **Tier:** 2, standard identification of a spin glass
- **Headline:** yes
- **Evidence offered in the paper:** ZFC/FC splitting for x ≥ 0.27; ac susceptibility for x = 0.67
- **References cited for it:** [50]
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-6

### C-08
- **Text (verbatim):** "induced by the competing ferromagnetic and antiferromagnetic exchange interactions"
- **Location:** Abstract, p. 2; p. 4
- **Type:** interpretation
- **Tier:** 2, microscopic cause of freezing
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** C-07
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-09
- **Text (verbatim):** "In distinct contrast to these triangular lattice materials, Rh17S15 possesses a highly symmetric cubic structure, disfavoring any geometric frustration."
- **Location:** p. 12; also Abstract ("frustration-free")
- **Type:** interpretation
- **Tier:** 2, sets the compound apart from other d-electron heavy fermions
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-10
- **Text (verbatim):** "What is not evident from previous studies is whether the weak ferromagnetism and superconductivity observed in pristine Rh17S15 retain their robustness when the system is intentionally doped with certain (ferro)magnetic elements."
- **Location:** p. 4
- **Type:** significance
- **Tier:** 2, motivates the study
- **Headline:** no
- **Evidence offered in the paper:** asserted without a reference
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-11
- **Text (verbatim):** "the pronounced Curie-Weiss-like increase in susceptibility with decreasing temperature strongly indicates the formation of local magnetic moments in Rh17S15"
- **Location:** p. 12; Fig. S5
- **Type:** interpretation
- **Tier:** 2, premise of the Kondo picture for the parent
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5b, S5c
- **References cited for it:** [60]
- **Supplementary material:** fully needed; available (published version's SI)
- **Checklist items:** P-6, P-9

## Group D: high pressure

### D-01
- **Text (verbatim):** "For x = 0.67, no superconductivity is observed down to 0.4 K."
- **Location:** p. 6; Fig. S14b
- **Type:** observation
- **Tier:** 1, direct measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. S14b
- **Supplementary material:** fully needed; available (published version's SI)
- **Checklist items:** P-15

### D-02
- **Text (verbatim):** "upon applying pressure, superconductivity is first suppressed; under high pressures, however, we observe the reentrant superconductivity in both pristine and Fe-doped samples"
- **Location:** Abstract, p. 2; p. 10; Figs. 4b-f, 4k; Fig. S9
- **Type:** observation
- **Tier:** 2, a second dome is known for the parent and new for doped crystals
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4b, 4c, 4f, 4k; ref. 19 for the parent
- **References cited for it:** [19]
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-12, P-19

### D-03
- **Text (verbatim):** "At higher pressures, zero-resistance superconductivity is observed, with the superconducting Tc continuously rising to 4.5 K with pressure up to 130.90 GPa."
- **Location:** p. 10; Fig. 4f
- **Type:** observation
- **Tier:** 2, new superconducting state of a doped crystal
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4f
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-19

### D-04
- **Text (verbatim):** "The bulk nature of the observed superconductivity for x = 0.67 was confirmed by its upper critical field and the characteristic I-V curves at 121.92 GPa"
- **Location:** p. 10; Figs. 4g, 4h
- **Type:** interpretation
- **Tier:** 2, bulk nature of a pressure-induced state
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4g and 4h
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-19

### D-05
- **Text (verbatim):** "This value is marginally higher than the weak-coupling Pauli paramagnetic limit 1.84Tc (= 8.3 T), signifying unusual superconductivity."
- **Location:** p. 10; Fig. 4g inset
- **Type:** interpretation
- **Tier:** 2, an inference from an extrapolated field
- **Headline:** no
- **Evidence offered in the paper:** Ginzburg-Landau fit, inset of Fig. 4g
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-14, P-20

### D-06
- **Text (verbatim):** "where a structural transition as the origin of … superconducting phase can be ruled out by synchrotron XRD measurements (Fig. S17)"
- **Location:** p. 10; Fig. S17
- **Type:** interpretation
- **Tier:** 2, excludes the usual cause of a high-pressure superconducting phase
- **Headline:** no
- **Evidence offered in the paper:** Fig. S17: XRD of the parent at 24, 67 and 87 GPa
- **References cited for it:** [19]
- **Supplementary material:** fully needed; available (published version's SI)
- **Checklist items:** P-6, P-19

### D-07
- **Text (verbatim):** "Between P1 and P2, the curves switch to insulating behavior, i.e., it increases with decreasing temperature."
- **Location:** p. 10; Figs. 4d, 4e, 4k
- **Type:** observation
- **Tier:** 2, one leg of the metal-insulator-metal description
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4d and 4e
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group E: interpretation and significance

### E-01
- **Text (verbatim):** "suggest that the superconductivity in this system is likely mediated by the intrinsic spin fluctuations and may thus be unconventional"
- **Location:** Abstract, p. 2; also pp. 4, 9
- **Type:** interpretation
- **Tier:** 3, a pairing mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Presence of magnetism; Uemura plot; upper critical field; reentrance
- **References cited for it:** [1], [2], [3], [19]
- **Depends on:** B-11, C-02, C-06, D-05
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-6, P-7

### E-02
- **Text (verbatim):** "Our results not only demonstrate the unusual magnetic states and possible heavy-fermion features in these frustration-free, d-based superconductors"
- **Location:** Abstract, p. 2; also pp. 7, 11-13
- **Type:** interpretation
- **Tier:** 3, a new d-electron heavy-fermion family
- **Headline:** yes
- **Evidence offered in the paper:** γ and m* (Fig. 2h); resistivity upturn and maximum (Fig. 2e)
- **References cited for it:** [7], [8], [9], [14], [15], [46]
- **Depends on:** A-04, B-02, B-04, B-05, B-09, C-07, C-09
- **Supplementary material:** partly needed; available (published version's SI)
- **Checklist items:** P-6, P-9, P-16

### E-03
- **Text (verbatim):** "Consequently, our study could set a new paradigm for investigating the interplay between strong correlation effects, topological flat states and unconventional superconductivity."
- **Location:** p. 13
- **Type:** significance
- **Tier:** 3, claims a new paradigm
- **Headline:** no
- **Evidence offered in the paper:** asserted; rests on the rest of the paper
- **Depends on:** A-05, B-02, E-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Coverage

The paper has no separate conclusions section. The closing statements are the last paragraph of the introduction (p. 4) and the last paragraph of the discussion (p. 13).

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Superconductivity emerging from or in the vicinity of…" | background to E-01, not a claim about this work |
| Abstract 2: "Here we report the emergence of novel ferromagnetism…" | C-02, A-06 (also A-04, C-01) |
| Abstract 3: "We further demonstrate that the ferromagnetism can be tuned…" | C-05, C-07, C-08 (also C-04) |
| Abstract 4: "Fe doping results in a further enhancement…" | B-04 (also B-05) |
| Abstract 5: "At a doping level of x = 0.67…" | B-02, B-03 |
| Abstract 6: "Furthermore, upon applying pressure…" | D-02 (also D-01, D-03) |
| Abstract 7: "Our results not only demonstrate…" | E-02, E-01, C-09 |
| Introduction, last paragraph: "Notably, the weak ferromagnetism observed in…" | C-04, C-07, C-08 |
| Introduction, last paragraph: "Meanwhile, Fe doping results in…" | B-04 |
| Introduction, last paragraph: "Though ambient-pressure superconductivity is…" | D-01, D-02 |
| Introduction, last paragraph: "All these findings collectively point towards…" | E-01 |
| Discussion, last paragraph: "In this sense, this strongly correlated heavy…" | A-05, E-02 |
| Discussion, last paragraph: "Consequently, our study could set a new paradigm…" | E-03 |

## Reading list for Phase 4

References of the paper: 8, 9, 17, 19, 22, 45, 46. Outside sources that a Major, Critical or Contradicted verdict rests on: C-002 (Fe-doped Rh17S15), C-005 (Z2 indices), C-006 (AuFe), C-007 (spin glasses), C-008 (trace iron), C-009 (calculated U).
