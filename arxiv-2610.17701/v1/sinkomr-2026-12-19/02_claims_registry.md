# Phase 2: Claims registry

33 claims in six groups. Locations are PDF pages of arXiv v1. "Supplementary material": none was supplied (see `00_extraction.md`, section 5).

## Group A: Sample, interface superconductivity and moiré

### A-01
- **Text (verbatim):** "The heterostructure comprises a 20 unit cell FeTe layer grown first on the bottom, followed by a 1QL-Bi2Te3 layer on top."
- **Location:** Sec. "Interfacial superconductivity emerged in 1QL-Bi2Te3/FeTe", p. 3; Fig. 1A, 4A
- **Type:** method
- **Tier:** 1, a standard MBE heterostructure
- **Headline:** no
- **Evidence offered in the paper:** schematics (Fig. 1A, 4A); atomic-resolution topography of the top surface (Fig. 1D-E); Fig. S3A (islands) and Methods, not supplied. Layer thickness (1QL, 20 UC) is stated, not shown.
- **References cited for it:** none
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-2, P-5, P-9

### A-02
- **Text (verbatim):** "In this heterojunction, neither FeTe nor Bi2Te3 is superconducting on its own."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1, taken from prior work on this heterostructure
- **Headline:** no
- **Evidence offered in the paper:** refs 31-33; bare-FeTe spectrum in Fig. S3D (not supplied)
- **References cited for it:** [31], [32], [33]
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-6

### A-03
- **Text (verbatim):** "Superconductivity is confined to the Bi2Te3 covered heterostructure regions and is absent in the uncovered areas."
- **Location:** p. 4
- **Type:** observation
- **Tier:** 1, consistent with refs 31-33
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3D-F (line profile across the island edge); Fig. 3A shows the vortex and the island edge, with no vortex image outside the island
- **References cited for it:** none in the sentence
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-6, P-18

### A-04
- **Text (verbatim):** "coherent peak is located at ±1.85 meV and ±2.92 meV, and the symmetric dip feature is located at about ± 4.4 meV"
- **Location:** p. 4; Fig. 2I (red curve); Fig. 1I
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Dynes fit in Fig. S3B (not supplied); the 0 T spectrum of Fig. 2I (red) and the gap extraction of Fig. 1I
- **References cited for it:** [36], [37] for the peak-dip-hump shape
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-3, P-9, P-16

### A-05
- **Text (verbatim):** "the superconducting gap size and the amplitude of coherent peaks along the moiré direction exhibit clear modulations with same period of moiré pattern"
- **Location:** p. 4; Fig. 1H-I
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** colour plot of spectra along one 12.5 nm line (Fig. 1H), extracted gap size with sine fit and error bars (Fig. 1I); FFT of the topography (Fig. 1E)
- **References cited for it:** [41] ("consistent with previous work")
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23, P-30

### A-06
- **Text (verbatim):** "This moiré potential imprints a periodic modulation on two distinct superconducting gaps."
- **Location:** p. 3 (introduction); abstract ("induces nanoscale modulation of superconducting gaps")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1I shows only the inner gap; the outer gap and the peaks' amplitude are not quantified
- **References cited for it:** [38]-[40] for moiré modulating superconductivity
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-30

### A-07
- **Text (verbatim):** "Here we realize a stoichiometric moiré superconducting interface by growing high-quality one quintuple layer (1QL) Bi2Te3/FeTe heterostructure using molecular beam epitaxy"
- **Location:** p. 3; abstract ("stoichiometric one quintuple layer Bi2Te3/FeTe heterostructures"); p. 7
- **Type:** method
- **Tier:** 2, the word carries the paper's claimed advantage over alloyed Fe(Te,Se)
- **Headline:** yes
- **Evidence offered in the paper:** none for composition. The text elsewhere calls the FeTe "as-grown Fe1+yTe" (Fig. S6) and says growth "may produce an effect analogous to Te annealing" (p. 6). No composition, interstitial-Fe or defect count is given.
- **References cited for it:** none in the sentence ([56] elsewhere)
- **Depends on:** A-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-16, P-29

## Group B: Vortex imaging, QPI and the dispersive (Bi2Te3-derived) branch

### B-01
- **Text (verbatim):** "A well-defined vortex is observed 1QL-Bi2Te3/FeTe and exhibits a pronounced anisotropic star-shaped profile (Fig. 2A), with the spatial local density of states modulations extending over more than ~40 nm along six directions."
- **Location:** p. 4; Fig. 2A, 3A
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** zero-energy maps in a 50 nm window (Fig. 2A) and a 100 nm window (Fig. 3A)
- **References cited for it:** none in the sentence
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19

### B-02
- **Text (verbatim):** "We therefore associate the star-shaped vortex primarily with the anisotropic Fermi surface of Bi2Te3(43), consistent with the similar structure and tunnelling conditions used here."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** argued from ref 42 and 43 and from the absence of a second vortex; no measurement of the Fermi surface of this film
- **References cited for it:** [42], [43]
- **Depends on:** B-01, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-03
- **Text (verbatim):** "These results suggest a common origin for the normal-state QPI and the vortex core LDOS modulation, consistent with the picture of magnetic field pair-breaking induced quasiparticle interference."
- **Location:** p. 5; Fig. 2D-H
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** FFT maps and an energy-resolved line profile over -3 to +3 meV (Fig. 2D-G); comparison with the pristine Bi2Te3 QPI in Fig. S8 (not supplied); alternatives "discussed in the Supplementary Materials"
- **References cited for it:** [43], [46], [47]
- **Depends on:** B-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-8, P-11

### B-04
- **Text (verbatim):** "A higher energy feature evolves into an X-shaped dispersion away from the vortex center, reminiscent of vortex-core states observed in NbSe2. The multi-peak fitting shows a linear dispersion behavior away from the vortex core (10~20 nm from the center; Fig. 3F)."
- **Location:** p. 5; Fig. 3B-F
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** spectra along one 40 nm line (Fig. 3B-C) and extracted peak positions (Fig. 3F)
- **References cited for it:** none in the sentence ([49] in the next)
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-23

### B-05
- **Text (verbatim):** "The extracted parameters ( 𝑘𝐹 ~0.3 nm-1, 𝐸𝐹 ~300 meV) are consistent with previous Angle-resolved photoemission spectroscopy (ARPES) results and our QPI pattern on 1QL-Bi2Te3(48) (Fig. S10)"
- **Location:** p. 5
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** a BdG fit in Fig. S8A / S10 (not supplied); ref 48
- **References cited for it:** [48]
- **Depends on:** B-04
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-3, P-17, P-28

### B-06
- **Text (verbatim):** "suggesting that the dispersing high energy states originate from the vortex in the superconducting Bi2Te3 layer."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** B-04, B-05, the QPI of Fig. 2, the resemblance to Bi2Te3/NbSe2 [49]
- **References cited for it:** [48], [49]
- **Depends on:** B-04, B-05
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-27, P-28

## Group C: Low-energy bound states, the zero mode and the stacked core

### C-01
- **Text (verbatim):** "a pronounced zero bias conductance peak (ZBCP) with a full width at half maximum of about 0.5 meV and an amplitude approximately twice that of the conductance outside the gap region (Fig. 2I)"
- **Location:** p. 5; Fig. 2I
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** one spectrum at one core position (Fig. 2I) and waterfall plots (Fig. 3C, E)
- **References cited for it:** none in the sentence
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-18

### C-02
- **Text (verbatim):** "whereas the ZBCP remains unsplit along different directions from the core center."
- **Location:** p. 5; Fig. 3B-E
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** two line cuts (white and orange arrows in Fig. 3A) through one vortex, colour plots and waterfalls
- **References cited for it:** none in the sentence
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-20, P-24

### C-03
- **Text (verbatim):** "we extract five discrete states at −2.1 ± 0.13 meV (L-2), −0.93 ± 0.14 meV (L-1), 0.003 ± 0.11 meV (L0), 0.79 ± 0.17 meV (L1), and 1.96 ± 0.22 meV (L2) from the spectra by multi-peak fitting"
- **Location:** p. 5; Fig. 3G
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** peak positions with error bars along 15-25 nm of one line cut (Fig. 3G); the text says these "approximately follow an integer quantized sequence"
- **References cited for it:** [50], [51] for the integer quantisation
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-11, P-16, P-18, P-25

### C-04
- **Text (verbatim):** "The decay length of the ZBCP is nearly identical along different high symmetry directions (Fig. 3H-I), in sharp contrast to the pronounced anisotropic Fermi surface of Bi2Te3 and the star-shaped morphology of the Bi2Te3 derived vortex bound states."
- **Location:** p. 6; Fig. 3H-I
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** extracted ZBCP intensity profiles on two line cuts with model curves, xi_1 = 10.68 nm and 11.32 nm (E_F = 20 meV, Delta = 4.4 meV)
- **References cited for it:** none in the sentence
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-28

### C-05
- **Text (verbatim):** "These observations provide compelling spectroscopic evidence for the presence of Majorana zero modes."
- **Location:** p. 5-6; abstract; Fig. 2I, 3
- **Type:** interpretation
- **Tier:** 3, would be a rare, high-impact result
- **Headline:** yes
- **Evidence offered in the paper:** C-01 to C-03; refs 34, 35, 50, 51
- **References cited for it:** [34], [35], [50], [51]
- **Depends on:** C-01, C-02, C-03, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-15, P-24, P-25

### C-06
- **Text (verbatim):** "a natural assignment is that this branch originates from the first FeTe layer which is also superconducting."
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the different spatial symmetry and decay length of the two branches (C-04); the text says the layer origin is a "natural assignment" by analogy with iron-based superconductors
- **References cited for it:** none in the sentence ([52], [53] in the next)
- **Depends on:** C-04, B-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-27

### C-07
- **Text (verbatim):** "Magnetic vortices exhibit a stacked-core structure with two layer-derived bound-state branches"
- **Location:** abstract; p. 6 ("vertically stacked-core vortex structure"); p. 7; Fig. 4A
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the two spectral families at one in-plane position (Fig. 3); a schematic (Fig. 4A); analogy to refs 52, 53
- **References cited for it:** [52], [53]
- **Depends on:** B-06, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-27

### C-08
- **Text (verbatim):** "Notably, MZMs are observed in all measured vortices"
- **Location:** abstract
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** asserted. Core spectra are shown for one vortex (Fig. 2I, 3); the 1.5 T and 2.0 T maps (Fig. 4C-D) have no spectra.
- **References cited for it:** none
- **Depends on:** C-05
- **Supplementary material:** not stated
- **Checklist items:** P-20, P-22, P-26

## Group D: Number control and platform

### D-01
- **Text (verbatim):** "we further realize controllable configurations containing one, two and three Majorana vortices"
- **Location:** p. 3; Fig. 4B-D
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** zero-energy maps at 1.0, 1.5 and 2.0 T (68 nm windows), with no spectra
- **References cited for it:** none
- **Depends on:** C-05, C-08
- **Supplementary material:** not stated
- **Checklist items:** P-18, P-19, P-20, P-26

### D-02
- **Text (verbatim):** "enabling the vortex number to be tuned by the island size and magnetic field"
- **Location:** p. 7; abstract; p. 3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4B-D (field series on one area); no data on islands of different size; Fig. 3A shows one island
- **References cited for it:** none
- **Depends on:** A-03, D-01
- **Supplementary material:** not stated
- **Checklist items:** P-14, P-20

### D-03
- **Text (verbatim):** "These results establish stoichiometric 1QL-Bi2Te3/FeTe as a patterned superconducting interface that enables isolated and few-vortex Majorana configurations, providing a controlled platform for fuse MZMs."
- **Location:** abstract; p. 7-8
- **Type:** significance
- **Tier:** 3
- **Headline:** yes
- **Evidence offered in the paper:** the whole of Figs. 3-4; the fusion and braiding schematic (Fig. 4E) is a concept figure
- **References cited for it:** none in the sentence
- **Depends on:** A-07, C-05, C-08, D-01, D-02
- **Supplementary material:** not stated
- **Checklist items:** P-12, P-14

### D-04
- **Text (verbatim):** "This tunable MEMs satisfy the basic requirements for braiding MEM by four terminal devices (Figure S11), offer a new route to achieve topological quantum qubit(60, 61)."
- **Location:** p. 7-8
- **Type:** significance
- **Tier:** 3
- **Headline:** no
- **Evidence offered in the paper:** Fig. S11 (not supplied); no edge-mode data
- **References cited for it:** [5], [60], [61]
- **Depends on:** C-05, E-03
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-12, P-14

## Group E: Origin of the zero mode

### E-01
- **Text (verbatim):** "In the single quintuple limit, strong inter-surface quantum tunneling induces a hybridization gap, fundamentally annihilating the gapless Dirac surface states inherent to bulk Bi2Te3."
- **Location:** p. 6
- **Type:** citation
- **Tier:** 1, established
- **Headline:** no
- **Evidence offered in the paper:** asserted, no citation in the sentence
- **References cited for it:** none ([48] elsewhere)
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-02
- **Text (verbatim):** "In samples with reduced interstitial Fe (Te annealed), a Dirac cone like dispersion emerges near the Fermi level (Figure S7), indicative of a non-trivial electronic structure."
- **Location:** p. 6; Figs. S6-S7
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** ARPES in Figs. S6, S7 (not supplied), plus an uncited statement that "another group" saw Dirac-like states
- **References cited for it:** none in the sentence (ref 54 apparently intended)
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-13, P-29

### E-03
- **Text (verbatim):** "These observations support a scenario in which the FeTe layer underneath Bi2Te3 enter a topological superconducting phase, provides the microscopic origin of the observed Majorana zero modes."
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 3
- **Headline:** no
- **Evidence offered in the paper:** E-02 (Te-annealed films, not the heterostructure), E-05 (a hypothesis), no measurement of the FeTe band structure or topology under the Bi2Te3 island
- **References cited for it:** [55], [56]
- **Depends on:** E-02, E-05, C-06
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-8, P-12, P-13, P-29

### E-04
- **Text (verbatim):** "On the other hand, the top layer Bi2Te3 may provide a charge transfer effect and enhanced SOC(33, 57, 58)."
- **Location:** p. 6
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** three citations
- **References cited for it:** [33], [57], [58]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-05
- **Text (verbatim):** "During the growth of top layer Bi2Te3 on FeTe, the additional Te atoms will establish a Te-rich atmosphere, may produce an effect analogous to Te annealing, reducing the influence of excess Fe and restoring the non-trivial FeTe-derived band structure beneath the heterostructure"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted as a hypothesis ("may"); ref 55, 56 for FeTe superconductivity induced by Te
- **References cited for it:** [55], [56]
- **Depends on:** A-07
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-29

## Group F: Significance and cited background

### F-01
- **Text (verbatim):** "Our results further establish a stoichiometric heterostructure route to Majorana physics, distinct from alloyed Fe(Te,Se) systems in which chemical inhomogeneity can obscure the microscopic origin and reproducibility of vortex Majorana signatures."
- **Location:** p. 7
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** no comparison of homogeneity or of MZM statistics with Fe(Te,Se); the paper's own Fig. 1I shows a gap modulated by about 12% across the moiré cell
- **References cited for it:** none in the sentence
- **Depends on:** A-07, C-08, F-03
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### F-02
- **Text (verbatim):** "Similar star-shaped vortices have previously been reported in 1QL-Bi2Te3/Fe (Te, Se), where they were attributed to the anisotropic Fermi surface of Bi2Te3 together with vortex-vortex interactions(42)."
- **Location:** p. 4
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** ref 42
- **References cited for it:** [42]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### F-03
- **Text (verbatim):** "The archetypal Fe(Te, Se) system suffers from alloy-induced chemical inhomogeneity, leading to non-uniform spatial distributions of MZMs(24, 25)."
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** refs 24, 25
- **References cited for it:** [24], [25]
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Creation and control of Majorana zero modes (MZMs) in solid devices is the key challenge..." | background statement, no checkable claim of the paper |
| Abstract 2: "Here we report spectroscopic evidence for number controllable MZMs in stoichiometric..." | C-05, D-01, A-07, C-07 |
| Abstract 3: "Low-temperature scanning tunnelling microscopy and spectroscopy reveal a long-period moiré..." | A-01, A-05, A-06 |
| Abstract 4: "Magnetic vortices exhibit a stacked-core structure with two layer-derived..." | C-07, B-04, B-06, C-02, C-03, C-06 |
| Abstract 5: "Notably, MZMs are observed in all measured vortices, and their number can be tuned..." | C-08, D-01, D-02 |
| Abstract 6: "These results establish stoichiometric 1QL-Bi2Te3/FeTe as a patterned superconducting interface..." | D-03, F-01 |
| Intro p. 2-3, "Majorana zero modes (MZMs) are proposed as building blocks..." through "limited by the polar surface problem(26)" | F-03 (alloy inhomogeneity); remaining sentences are background citations |
| Intro p. 3, "Here we realize a stoichiometric moiré superconducting interface..." | A-07, A-01, A-06 |
| Intro p. 3, "These spectroscopic signatures are consistent with Majorana zero modes(34, 35)." | C-05 |
| Intro p. 3, "By varying the magnetic field and the lateral size of Bi2Te3 islands..." | D-01, D-02 |
| Results p. 3-4, "Superconductivity is confined...", gap values, moiré modulation | A-02, A-03, A-04, A-05 |
| Results p. 4-5, star-shaped vortex and QPI | B-01, B-02, B-03, F-02 |
| Results p. 5-6, double sets, ZBCP, levels | B-04, B-05, B-06, C-01, C-02, C-03, C-04, C-05 |
| Results p. 6, layer origin and stacking | C-06, C-07 |
| Origin section p. 6, single quintuple limit; Te-annealed FeTe; charge transfer and moiré | E-01, E-02, E-03, E-04, E-05 |
| Summary p. 7, stacked-core structure | C-07 |
| Summary p. 7, "Our results further establish a stoichiometric heterostructure route..." | F-01, A-07 |
| Summary p. 7, "In 1QL-Bi2Te3/FeTe, superconductivity and vortices with Majorana signatures are confined to the Bi2Te3 covered islands..." | A-03, D-02 |
| Outlook p. 7-8, Majorana edge modes, braiding, few-vortex configurations | D-04, D-03 |

## Reading list for Phase 4

All Phase-1 high-priority references, plus the main outside support for headline claims and sources that a Major finding leans on. Opened in this run:

- [51] Kong 2019, [50] Chen 2018 (integer quantisation, C-03, C-05)
- [49] = [14] Xu 2015 (dispersive CdGM states and 1-3 QL films, B-06, E-01)
- [56] Yan 2026 (FeTe superconductivity, A-07, E-03, E-05)
- [48] Li 2010 (ARPES values for Bi2Te3 films, B-05, E-01)
- [25] Machida 2019 (non-uniform MZM distributions, C-08, F-03)
- [57] Shao 2019 (E-04), [33] Yi 2023 (A-02, E-04)

Not opened (recorded as unverified or not read): [42], [47], [43], [34], [35], [52], [53], [36], [37], [59], [55], [58], [24].
