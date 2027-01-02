# Phase 2: Claims registry

## Group A: Samples and inputs

### A-01
- **Text (verbatim):** "Prior X-ray diffraction experiments established the lattice parameters of PbTaSe2 as a = b = 3.45 Å and c = 9.35 Å"
- **Location:** Results, p. 2
- **Type:** citation
- **Tier:** 1, Literature value
- **Headline:** no
- **Evidence offered in the paper:** citation [17]
- **References cited for it:** [17]
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "yields a relaxed structure, which preserves this symmetry and stacking sequence, yielding a = b = 3.43 Å and c = 9.37 Å, in good agreement with experiment"
- **Location:** Results, p. 2
- **Type:** model
- **Tier:** 1, Routine relaxation
- **Headline:** no
- **Evidence offered in the paper:** DFT, Methods
- **Depends on:** A-01
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "The fitted step height h ≈ 59 nm is taken as the flake thickness."
- **Location:** SI Fig. S3
- **Type:** quantity
- **Tier:** 1, AFM step height
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-20

### A-04
- **Text (verbatim):** "This confirms that the surface normal is aligned with the crystallographic c-axis, justifying the assumption of c ∥ z in the optical modeling."
- **Location:** SI S3, p. S17
- **Type:** method
- **Tier:** 1, Routine check
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4
- **Supplementary material:** fully needed; available
- **Checklist items:** P-20

### A-05
- **Text (verbatim):** "The SiO2 thickness is fixed to the nominal 287 nm value"
- **Location:** Results, p. 3
- **Type:** method
- **Tier:** 1, Routine input
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group B: Electronic structure (calculation and citations)

### B-01
- **Text (verbatim):** "the nodal-line features remain robust in the presence of SOC due to additional crystalline symmetry protection in its non-centrosymmetric P 6̄m2 structure"
- **Location:** Results, p. 3
- **Type:** citation
- **Tier:** 1, Established result
- **Headline:** no
- **Evidence offered in the paper:** citation [15]
- **References cited for it:** [15]
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "In many nodal-line semimetals, SOC is known to gap nodal-line states, particularly in systems where these crossings are protected only by inversion (P ) and time-reversal (T ) symmetries"
- **Location:** Results, p. 3
- **Type:** citation
- **Tier:** 1, Established
- **Headline:** no
- **Evidence offered in the paper:** citation [18]
- **References cited for it:** [18]
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "the comparatively weaker contribution of orbitals with out-of-plane character suppresses optical transitions polarized along the c-axis"
- **Location:** Results, p. 3
- **Type:** interpretation
- **Tier:** 2, Mechanism for the anisotropy
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1C
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-16

### B-04
- **Text (verbatim):** "In the calculated dielectric functions, SOC therefore produces shifts and reshaping of spectral features in both Re[ε] and Im[ε], particularly at low photon energies"
- **Location:** SI S5
- **Type:** model
- **Tier:** 1, Calculation shown
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6
- **Supplementary material:** fully needed; available

### B-05
- **Text (verbatim):** "Corresponding ab initio calculations predict Type-II regions between 0.8 − 1.1 eV and 4.7 − 5.3 eV."
- **Location:** Introduction, p. 2
- **Type:** model
- **Tier:** 2, First-principles prediction
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3B, 4A, S6
- **Supplementary material:** not needed

## Group C: Ellipsometry, model and validation

### C-01
- **Text (verbatim):** "the combination of (i) multiple angles of incidence, (ii) a well-defined multilayer stack (Si/SiO2 /PbTaSe2 ), and (iii) the symmetry-imposed uniaxial tensor form yields a physically consistent extraction of εab and εc"
- **Location:** Results, p. 4
- **Type:** method
- **Tier:** 2, Every experimental hyperbolicity claim rests on εc
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2B–E, Table 1, Fig. 3A bands
- **References cited for it:** [19], [20]
- **Depends on:** A-03, A-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-8, P-10, P-18, P-19

### C-02
- **Text (verbatim):** "an isotropic dielectric description is sufficient to capture the optical response of PbTaSe2 over the measured spectral and angular ranges"
- **Location:** SI S4, p. S18
- **Type:** interpretation
- **Tier:** 1, Model adequacy
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5, Table S1
- **Supplementary material:** fully needed; available
- **Checklist items:** P-6, P-18

### C-03
- **Text (verbatim):** "The experimental dielectric functions εab and εc show good overall agreement with DFT"
- **Location:** Results, p. 4
- **Type:** comparison
- **Tier:** 2, Used as support for the extraction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2B–E
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-16

### C-04
- **Text (verbatim):** "capturing the strongly metallic in-plane response"
- **Location:** Results, p. 4
- **Type:** observation
- **Tier:** 1, Metal by transport and optics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2D, S5C
- **Supplementary material:** not needed

### C-05
- **Text (verbatim):** "the reduced Drude weight and delayed interband onset in εc indicate limited interlayer transport"
- **Location:** Results, p. 4
- **Type:** interpretation
- **Tier:** 2, Rests on extrapolated, weakly constrained εc
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2D–F, Table 1
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-11

### C-06
- **Text (verbatim):** "The experimental DL fit for Re[εab ] remains negative over the measured spectral range"
- **Location:** Results, p. 4
- **Type:** observation
- **Tier:** 1, Statement about the fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2D, Table 1
- **Depends on:** C-01
- **Supplementary material:** not needed

### C-07
- **Text (verbatim):** "This discrepancy arises because the DL model emphasizes the low-energy free-carrier response constrained by the ellipsometric window"
- **Location:** Results, p. 4
- **Type:** interpretation
- **Tier:** 1, Explanatory aside
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-08
- **Text (verbatim):** "The FTIR reflectance therefore directly constrains the Drude contribution of the isotropic model and provides an independent experimental anchor"
- **Location:** SI S4, p. S20
- **Type:** method
- **Tier:** 2, Offered as independent validation
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5C
- **Supplementary material:** fully needed; available
- **Checklist items:** P-21, P-16

### C-09
- **Text (verbatim):** "a reflection spectrum measured at normal incidence (635 nm) is in good agreement with both the experimentally extracted and DFT-predicted permittivity spectra"
- **Location:** Results, p. 4
- **Type:** comparison
- **Tier:** 2, Offered as independent validation
- **Headline:** no
- **Evidence offered in the paper:** Fig. S7
- **Supplementary material:** fully needed; available
- **Checklist items:** P-21, P-14

### C-10
- **Text (verbatim):** "Spin-orbit coupling further redistributes spectral weight without eliminating the underlying anisotropic metallic response, consistent with the behavior observed in PbTaSe2 [23]."
- **Location:** Results, p. 4
- **Type:** citation
- **Tier:** 1, Background
- **Headline:** no
- **Evidence offered in the paper:** citation [23]
- **References cited for it:** [23]
- **Supplementary material:** not needed

## Group D: Hyperbolic response

### D-01
- **Text (verbatim):** "Experimentally, Type-II hyperbolic regions are identified between ≈ 0.8 − 1.4 eV"
- **Location:** Introduction, p. 2
- **Type:** observation
- **Tier:** 2, New result in a known framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3A
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8, P-19

### D-02
- **Text (verbatim):** "and 1.9 − 2.6 eV, spanning the near-infrared and visible spectral ranges"
- **Location:** Introduction, p. 2
- **Type:** observation
- **Tier:** 2, Carries the word Visible in the title
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3A
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8, P-10

### D-03
- **Text (verbatim):** "we establish a consistent and experimentally validated picture of bulk hyperbolicity in this material"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, Summary claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3, S5, S7
- **Depends on:** C-01, C-08, C-09
- **Supplementary material:** partly needed; available
- **Checklist items:** P-11, P-17, P-21

### D-04
- **Text (verbatim):** "which arises intrinsically from its spin-orbit-coupled electronic structure and layered crystal symmetry"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, Mechanism claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 3B, S6
- **Depends on:** D-01, B-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-17

### D-05
- **Text (verbatim):** "This hyperbolicity is of plasmonic origin"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 1, Negative component from free carriers
- **Headline:** yes
- **Evidence offered in the paper:** Table 1, Fig. 2D
- **Depends on:** C-04
- **Supplementary material:** not needed

### D-06
- **Text (verbatim):** "No Type-I hyperbolic regime is observed within the experimental energy range."
- **Location:** Results, p. 5
- **Type:** observation
- **Tier:** 1, Negative statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3A
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-07
- **Text (verbatim):** "the qualitative agreement between experiment and theory supports the identification of the experimentally observed Type-II hyperbolic regime as an intrinsic property"
- **Location:** Results, p. 5
- **Type:** interpretation
- **Tier:** 2, Bridges the two methods
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** D-01, B-05
- **Supplementary material:** not needed

### D-08
- **Text (verbatim):** "Similar discrepancies between experimentally extracted and first-principles hyperbolic responses have also been reported in materials such as Bi2 Se3"
- **Location:** Results, p. 5
- **Type:** citation
- **Tier:** 1, Context
- **Headline:** no
- **Evidence offered in the paper:** citations [24]–[27]
- **References cited for it:** [24]–[27]
- **Supplementary material:** not needed

### D-09
- **Text (verbatim):** "suggests that thin PbTaSe2 layers can support hyperbolic plasmon–polaritons with subwavelength confinement in the visible–NIR regime"
- **Location:** Results, p. 6
- **Type:** interpretation
- **Tier:** 2, Application claim, hedged
- **Headline:** no
- **Evidence offered in the paper:** no mode calculation or measurement
- **Depends on:** D-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group E: Figures of merit and comparison

### E-01
- **Text (verbatim):** "is characterized by a competitive quality factor (Qmax ≈ 2.8)"
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2, Headline figure of merit
- **Headline:** yes
- **Evidence offered in the paper:** Eq. (3), Table 1, Fig. 4B,C
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-15

### E-02
- **Text (verbatim):** "and a very large anisotropy parameter (|R| ≈ 231) at 0.78 eV."
- **Location:** Abstract; Fig. 4D
- **Type:** quantity
- **Tier:** 3, Far above the other values in Fig. 4D
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4D
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-13

### E-03
- **Text (verbatim):** "first-principles calculations predict a lower value of Qmax ≈ 0.34 at ≈ 0.94 eV."
- **Location:** Results, p. 6
- **Type:** model
- **Tier:** 1, Calculation
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2D,E, 4B
- **Supplementary material:** not needed

### E-04
- **Text (verbatim):** "the experimentally extracted response of PbTaSe2 maintains competitive Qmax values at visible energies"
- **Location:** Results, p. 6
- **Type:** comparison
- **Tier:** 2, Conclusion about performance
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4B,C
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-15

### E-05
- **Text (verbatim):** "PbTaSe2 combines moderate Qmax with strong optical anisotropy, a balance that is particularly notable among electronic hyperbolic systems"
- **Location:** Results, p. 6
- **Type:** comparison
- **Tier:** 2, Significance claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4C,D
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-13

### E-06
- **Text (verbatim):** "most materials exhibit hyperbolicity either in narrow phonon-driven mid-IR bands (e.g., hBN [33]) or at higher energies where losses are significant"
- **Location:** Results, p. 5
- **Type:** comparison
- **Tier:** 2, Novelty framing
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4A
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-07
- **Text (verbatim):** "these results highlight nodal-line semimetals as a promising platform for hyperbolic nanophotonics and plasmonic light manipulation"
- **Location:** Introduction, p. 2
- **Type:** significance
- **Tier:** 1, Outlook
- **Headline:** no
- **Evidence offered in the paper:** asserted from the results
- **Depends on:** D-01
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Natural hyperbolic materials offer…" | background, no claim about this work |
| Abstract 2: "In this work, we experimentally demonstrate…" | D-01, D-02, D-04 |
| Abstract 3: "By combining first-principles calculations…" | D-03, C-08, C-09 |
| Abstract 4: "This hyperbolicity is of plasmonic origin…" | D-05, E-01, E-02 |
| Conclusion 1 (p. 6): "Overall, the coexistence of…" | D-09 |
| Conclusion 2 (p. 6): "This identifies PbTaSe2 as a promising hyperbolic material…" | D-04, E-07 |
| Introduction summary: "These findings establish…" | D-01, D-02 |
| Introduction summary: "Comparative analysis…" | E-01, E-05 |
| Introduction summary: "Together, these results highlight…" | E-07 |

## Reading list

[20], [23], [31], [17], [18], [10]; then [24]–[27], [19], [35], [39] as far as open copies allow.
