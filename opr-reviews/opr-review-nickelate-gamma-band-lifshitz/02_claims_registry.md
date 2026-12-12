# Phase 2: Claims registry

Quotation note: text extraction drops the Greek letters α, β, γ and some symbols; they are restored below as printed in the PDF (checked against the rendered pages). Superscript reference numbers are kept as printed.

## Group A: Samples and characterization

### A-01
- **Text (verbatim):** "High-resolution X-ray diffraction (HRXRD) measurements in Fig. 1b show well-defined 00l reflections characteristic of the n = 2 RP phase, with no additional reflections associated with other RP phases."
- **Location:** p. 3; Fig. 1b
- **Type:** observation
- **Tier:** 1, routine phase identification of a known phase
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b θ–2θ scans; Fig. 1f STEM (SLAO only); Fig. S1 RHEED
- **Supplementary material:** partly needed (S1), not available
- **Checklist items:** P-26, P-27

### A-02
- **Text (verbatim):** "Reciprocal-space maps (RSMs) collected around selected asymmetric reflections in Fig. 1d show that the in-plane reciprocal-space coordinates of the films coincide with those of their respective substrates, demonstrating that the 3-UC films remain fully strained."
- **Location:** p. 3; Fig. 1d
- **Type:** observation
- **Tier:** 1, standard RSM test for coherent strain
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d
- **Supplementary material:** not needed
- **Checklist items:** P-24

### A-03
- **Text (verbatim):** "The corresponding nominal in-plane misfit strains relative to bulk La3Ni2O7 are +1.9%, +0.9%, −1.2%, and −2.0% for STO, LSAT, LAO, and SLAO, respectively6,11."
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 1, arithmetic from tabulated lattice constants
- **Headline:** no
- **Evidence offered in the paper:** refs. 6, 11
- **References cited for it:** [6], [11]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-24

### A-04
- **Text (verbatim):** "A superconducting transition with an onset temperature of approximately 30 K is observed only in the SLAO-grown film, whereas no superconducting transition is detected under the other strain conditions."
- **Location:** p. 4; Fig. 1e
- **Type:** observation
- **Tier:** 1, compressively strained SLAO films are known to superconduct
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1e and inset
- **Supplementary material:** not needed
- **Checklist items:** P-28, P-11

### A-05
- **Text (verbatim):** "Atomic-resolution high-angle annular dark-field scanning transmission electron microscopy (HAADF-STEM) of the SLAO-grown film in Fig. 1f further resolves the repeated bilayer stacking of NiO2 layers separated by rock-salt layers, confirming the bilayer–bilayer (2222) structure within the imaged region."
- **Location:** p. 4; Fig. 1f
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f
- **Supplementary material:** not needed
- **Checklist items:** P-29, P-25

### A-06
- **Text (verbatim):** "Together, these structural and transport measurements establish a well-characterized strain series in which the epitaxial strain is systematically varied while the films retain the targeted bilayer RP structure, providing a controlled platform for investigating the evolution of their low-energy electronic structure."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, a controlled single-variable series is what the strain attribution needs
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1; annealing protocol (Methods)
- **Depends on:** A-01, A-02, A-04, A-05
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-23, P-24, P-32

## Group B: Three-dimensional electronic structure of the STO film

### B-01
- **Text (verbatim):** "the γ-band intensity exhibits a pronounced periodic modulation along kz, with strong suppression and enhancement at different photon energies. The observed modulation period of approximately 1.645 Å⁻¹"
- **Location:** p. 4; Fig. 2a
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### B-02
- **Text (verbatim):** "corresponds to an effective real-space length scale of about 3.82 Å, comparable to the intra-bilayer Ni–Ni spacing."
- **Location:** p. 4
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** arithmetic from B-01
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-03
- **Text (verbatim):** "This modulation is a matrix-element effect associated with the bilayer bonding state, arising from interference between photoemission amplitudes from the two NiO2 layers 30,34,35."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 1, known bilayer-interference effect
- **Headline:** no
- **Evidence offered in the paper:** B-01, B-02; refs. 30, 34, 35
- **References cited for it:** [30], [34], [35]
- **Depends on:** B-01, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-04
- **Text (verbatim):** "The β band remains visible over most of the photon-energy range, with weak kz dependence indicating its quasi-two-dimensional character."
- **Location:** p. 4; Fig. 2a
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-05
- **Text (verbatim):** "The pronounced difference in the γ-band Fermi-crossing momenta at these two photon energies demonstrates the intrinsic kz dependence of the γ band, beyond the photon-energy-dependent matrix-element modulation."
- **Location:** p. 5; Figs. 2g, 2h
- **Type:** interpretation
- **Tier:** 2, kz dispersion of γ is reported elsewhere, but this step underpins the paper's kz reading
- **Headline:** no (changed in Phase 7: the abstract's premise that γ disperses along kz is established independently by ref. [16]; see 07_verification.md)
- **Evidence offered in the paper:** Figs. 2a, 2g, 2h
- **References cited for it:** (ref. 16 cited earlier for kz dispersion)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17, P-5

### B-06
- **Text (verbatim):** "Importantly, the γ band crosses EF at both kz sections, indicating that the γ Fermi surface extends across the measured kz range in the tensile-strained STO-grown film."
- **Location:** p. 5; Figs. 2g, 2h
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2c, 2d, 2g, 2h
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### B-07
- **Text (verbatim):** "An additional nearly vertical spectral-weight feature, labeled γ′, is observed near M̄ at a photon energy of 153 eV and may arise from electronic correlations29-31."
- **Location:** p. 5; Fig. 2h
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2h; refs. 29–31
- **References cited for it:** [29], [30], [31]
- **Supplementary material:** not needed

### B-08
- **Text (verbatim):** "A previous photoemission study has further established appreciable kz dispersion of the γ band, highlighting its three-dimensional character16."
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** ref. 16
- **References cited for it:** [16]
- **Supplementary material:** not needed

## Group C: Strain tuning of the electronic structure

### C-01
- **Text (verbatim):** "As strain evolves from tensile to compressive, the β pocket systematically expands, as shown by the fitted MDCs near EF in Fig. 3e."
- **Location:** p. 6; Figs. 3a, 3b, 3e
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3e (MDC fits, δk)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12, P-11

### C-02
- **Text (verbatim):** "This trend is consistent with the β-band dispersions calculated using density functional theory (DFT) (Figs. S3 and S4), demonstrating a systematic evolution of the β-pocket size with epitaxial strain."
- **Location:** p. 6
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. S3, S4
- **Depends on:** C-01
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-31

### C-03
- **Text (verbatim):** "The β-pocket sizes of the STO- and SLAO-grown films show finite photon-energy dependence (Fig. S5), indicating that the β band is not strictly two-dimensional."
- **Location:** p. 6
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-16

### C-04
- **Text (verbatim):** "Clear γ-band Fermi crossings are resolved for the STO-, LSAT-, and LAO-grown films at a photon energy of 153 eV, as shown by the ARPES spectra and the corresponding MDCs near EF (Figs. 2h and 3d)."
- **Location:** p. 6; Figs. 2h, 3d
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2h, 3d
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-17

### C-05
- **Text (verbatim):** "In contrast, no distinct γ-band Fermi-crossing peaks are resolved for the strongly compressively strained SLAO-grown film at this photon energy (Fig. 3d)."
- **Location:** p. 6; Figs. 3d, 3g
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d (background-subtracted cut), Fig. 3g
- **Supplementary material:** partly needed (S6), not available
- **Checklist items:** P-13, P-17

### C-06
- **Text (verbatim):** "The γ-band top in the SLAO-grown film is estimated to lie approximately 50 meV below EF from the background-subtracted energy distribution curve (EDC) (details in Fig. S6), comparable to the values reported previously30,31."
- **Location:** p. 6
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6
- **References cited for it:** [30], [31]
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-3, P-13, P-14

### C-07
- **Text (verbatim):** "the fitted γ-band dispersion slope in Fig. 3f decreases systematically with increasing compressive strain, indicating that the γ-band dispersion becomes progressively flatter as it shifts to lower energy (details in Fig. S7)."
- **Location:** p. 6; Fig. 3f
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3f; Fig. S7
- **Supplementary material:** partly needed (S7), not available
- **Checklist items:** P-18, P-3

### C-08
- **Text (verbatim):** "These observations indicate that compressive strain progressively shifts the γ-band energy downward, consistent with the trend obtained from DFT calculations (Fig. S3)."
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** C-04 to C-07; Fig. S3
- **Depends on:** C-04, C-05, C-06, C-07
- **Supplementary material:** partly needed (S3), not available
- **Checklist items:** P-16, P-11, P-31

### C-09
- **Text (verbatim):** "At this photon energy, the β and γ bands are clearly separated in momentum, and the MDC near EF in Fig. 3g reveals a distinct γ-band Fermi crossing."
- **Location:** p. 7; Figs. 3g, 3h
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3g, 3h
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14, P-17

### C-10
- **Text (verbatim):** "Thus, in the strongly compressively strained SLAO-grown film, the γ band crosses EF at some kz values but remains below EF at others."
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 3, would resolve the γ-crossing dispute by a kz-selective Fermi surface
- **Headline:** yes
- **Evidence offered in the paper:** C-05, C-09; Fig. 3g
- **Depends on:** B-05, C-05, C-09
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-16, P-17, P-5

### C-11
- **Text (verbatim):** "In contrast, the γ band crosses EF at all the measured kz sections in the STO-, LSAT-, and LAO-grown films."
- **Location:** p. 7
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2g, 2h, 3d
- **Depends on:** B-06, C-04
- **Supplementary material:** partly needed (S2 for LAO), not available
- **Checklist items:** P-16

### C-12
- **Text (verbatim):** "With its pronounced three-dimensional dispersion, the γ band crosses the Fermi energy only over part of the measured kz range in the strongly compressively strained, superconducting SrLaAlO4-grown film, but throughout the measured kz range under the other strain conditions, revealing a strain-driven three-dimensional Lifshitz transition."
- **Location:** Abstract; p. 7 ("indicates evolution toward a three-dimensional Lifshitz transition"); Discussion p. 8; Fig. 4e
- **Type:** interpretation
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3, 4e
- **Depends on:** B-05, B-06, C-10, C-11
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-6, P-16, P-30, P-11

### C-13
- **Text (verbatim):** "Similar γ-band intensity modulation is also observed in the compressively strained LAO-grown film (Fig. S2), indicating that this matrix-element effect is intrinsic to the bilayer electronic structure rather than specific to strain."
- **Location:** p. 5
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-16, P-17

## Group D: Oxygen tuning and transport

### D-01
- **Text (verbatim):** "In contrast to the superconducting SLAO-grown film, the oxygen-deficient film shows no superconducting transition and exhibits a metal-to-insulator crossover upon cooling, consistent with previous reports32,36."
- **Location:** p. 7; Fig. 4a
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **References cited for it:** [32], [36]
- **Supplementary material:** not needed
- **Checklist items:** P-20

### D-02
- **Text (verbatim):** "Figure 4a presents the normalized temperature-dependent resistance of an oxygen-deficient SLAO-grown LPNO film."
- **Location:** p. 7; Methods p. 10 (annealing at 5×10⁻⁶ mbar, 150 W)
- **Type:** method
- **Tier:** 2, the identification of the film as oxygen-deficient carries the oxygen-tuning headline
- **Headline:** no
- **Evidence offered in the paper:** annealing conditions (Methods); Fig. 4a
- **Supplementary material:** not needed
- **Checklist items:** P-23, P-24

### D-03
- **Text (verbatim):** "At a photon energy of 103 eV, the β-band Fermi wave vector varies only slightly between the two films."
- **Location:** p. 7; Fig. 4c
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-04
- **Text (verbatim):** "In contrast, at a photon energy of 153 eV, clear γ-band Fermi-crossing peaks are observed in the oxygen-deficient film, whereas the γ-band top lies below EF in the superconducting film."
- **Location:** pp. 7–8; Figs. 4b, 4c
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4b, 4c
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-16, P-17

### D-05
- **Text (verbatim):** "Oxygen deficiency similarly shifts the γ band upward, tuning it across the same Lifshitz boundary."
- **Location:** Abstract; p. 8; Discussion p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4b, 4c
- **Depends on:** D-02, D-04, C-12
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-16, P-23, P-11

### D-06
- **Text (verbatim):** "The superconducting SLAO-grown film exhibits a negative Hall coefficient, whereas both the oxygen-deficient SLAO-grown film and LAO-, LSAT-, and STO-grown films show a positive Hall coefficient."
- **Location:** p. 8; Fig. 4d; Fig. S8
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4d; Fig. S8
- **Supplementary material:** partly needed (S8), not available
- **Checklist items:** P-19, P-20, P-11

### D-07
- **Text (verbatim):** "Under both strain and oxygen tuning, γ-band changes are accompanied by pronounced differences in the Hall response, suggesting a connection to multiband transport."
- **Location:** Abstract; p. 8; Discussion p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4d with Figs. 3, 4c
- **Depends on:** D-06, C-08, D-04
- **Supplementary material:** partly needed (S8), not available
- **Checklist items:** P-19, P-5

### D-08
- **Text (verbatim):** "This evolution is accompanied by a sign change in the Hall coefficient, indicating a concomitant reconstruction of multiband transport."
- **Location:** p. 3 (Introduction)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d
- **Depends on:** D-06
- **Supplementary material:** partly needed (S8), not available
- **Checklist items:** P-8, P-19

## Group E: Synthesis, mechanism and significance

### E-01
- **Text (verbatim):** "Together, these results support epitaxial strain and oxygen deficiency as distinct means of tuning three-dimensional γ-band Fermi-surface topology."
- **Location:** Abstract; Discussion p. 8 ("two distinct material parameters can tune the γ band across the same three-dimensional Lifshitz boundary")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4
- **Depends on:** C-12, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-02
- **Text (verbatim):** "Together, these findings establish epitaxial strain and oxygen content as distinct parameters for tuning the multiband electronic structure of bilayer nickelates."
- **Location:** p. 3 (end of Introduction)
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 4
- **Depends on:** C-01, C-08, D-04, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11

### E-03
- **Text (verbatim):** "More broadly, this strain-oxygen-kz framework helps reconcile disparate γ-band observations and guides further exploration of their connection to superconductivity."
- **Location:** Abstract; title; Discussion p. 8; Introduction p. 3
- **Type:** significance
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4e; comparison with refs. 13–15, 29–31 in the Introduction
- **References cited for it:** [13], [14], [15], [29], [30], [31]
- **Depends on:** C-12, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-35, P-6

### E-04
- **Text (verbatim):** "Oxygen vacancies, particularly at inner-apical sites, may modify the local Ni–O coordination and interlayer hopping, providing a possible mechanism for changes in the γ-band electronic structure38-40."
- **Location:** p. 8
- **Type:** interpretation
- **Tier:** 1, offered as a possibility
- **Headline:** no
- **Evidence offered in the paper:** refs. 38–40
- **References cited for it:** [38], [39], [40]
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "Recent theoretical work has suggested that the γ pocket can introduce competing pair-forming and pair-breaking scattering channels, with enhanced pairing when the 𝑑𝑧2-derived band lies close to EF near the Lifshitz regime21."
- **Location:** p. 9
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** ref. 21
- **References cited for it:** [21]
- **Supplementary material:** not needed

### E-06
- **Text (verbatim):** "Conversely, tensile strain and a more extended γ Fermi surface may enhance nesting-related scattering channels between β and γ, which have been proposed to suppress superconducting pairing41."
- **Location:** p. 9
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** ref. 41
- **References cited for it:** [41]
- **Supplementary material:** not needed

### E-07
- **Text (verbatim):** "Our observations therefore suggest that the energy position and three-dimensional topology of the γ band may be relevant to the superconducting state"
- **Location:** p. 9
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** A-04 with Figs. 3, 4
- **Depends on:** C-12, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-08
- **Text (verbatim):** "In bulk samples at ambient pressure, the flat γ-band top has been reported below EF13,14, whereas thin-film measurements have variously observed a γ band crossing EF15,29 or a flat-band top located 50–75 meV below EF30,31."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** refs. 13–15, 29–31
- **References cited for it:** [13], [14], [15], [29], [30], [31]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Despite extensive studies of bilayer nickelates, a unified picture…" | E-08 (motivation) |
| Abstract 2: "Here, we use photon-energy-dependent angle-resolved…" | A-01–A-03 (samples; method statement) |
| Abstract 3: "From tensile to compressive strain, the dx²−y²-derived β Fermi surface systematically expands…" | C-01, C-07, C-08 |
| Abstract 4: "With its pronounced three-dimensional dispersion, the γ band crosses…" | B-05, B-06, C-09, C-10, C-11, C-12, A-04 |
| Abstract 5: "Oxygen deficiency similarly shifts the γ band upward…" | D-02, D-04, D-05 |
| Abstract 6: "Under both strain and oxygen tuning, γ-band changes are accompanied…" | D-06, D-07 |
| Abstract 7: "Together, these results support epitaxial strain and oxygen deficiency…" | E-01 |
| Abstract 8: "More broadly, this strain-oxygen-kz framework helps reconcile…" | E-03 |
| Introduction end: "Together, these findings establish epitaxial strain and oxygen content…" | E-02 |
| Introduction: "This evolution is accompanied by a sign change in the Hall coefficient…" | D-08 |
| Discussion 1: "Figure 4e summarizes the unified evolution…"; "Thus, two distinct material parameters…"; "this framework can reconcile…" | C-12, D-05, E-01, E-03 |
| Discussion 2: "Epitaxial strain modifies… the kz-dispersive γ band shifts downward…"; "Oxygen tuning provides a distinct route…"; "Oxygen vacancies… may modify…"; "The Hall coefficient changes sign concurrently…" | C-08, C-12, D-05, E-04, D-07 |
| Discussion 3: "The superconducting SLAO-grown film therefore resides in a particularly interesting Fermiological regime…"; theory; "Our observations therefore suggest…" | C-12, E-05, E-06, E-07 |
| Title: "Reconciling γ-band Fermi-surface topologies… evidence for a three-dimensional Lifshitz transition" | E-03, C-12 |

## Reading list for Phase 4

- [16] Li Y. et al., PRX 16, 031016 (2026): main outside support for γ kz dispersion (B-05, B-08) and its kz periodicity.
- [30] Wang B. Y. et al., PRX 16, 031008 (2026): benchmark for the γ position and photon-energy dependence in compressively strained films (C-06, E-03, E-08); carries a correction record.
- [31] Sun W. et al., Nat. Phys. 22, 1409 (2026): γ top below EF (C-06, E-08).
- [15] Li P. et al., Natl. Sci. Rev. 12, nwaf205 (2025): γ crossing EF (E-08, E-03).
- [32] Miao Y. et al., arXiv:2502.18068: oxygen-content dependence of the electronic structure (D-01, D-05).
- [40] Sui X. et al., PRB 109, 205156 (2024), with [38], [39]: added because the oxygen-tuning mechanism (E-04) and the direction of the γ shift (D-05) turn on it.
- [21] Ryee S. et al. and [41] Le C. et al.: theory statements (E-05, E-06); abstract-level reading planned.
