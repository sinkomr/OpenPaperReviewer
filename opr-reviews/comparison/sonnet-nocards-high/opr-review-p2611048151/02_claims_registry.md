# Phase 2: Claims registry

40 claims in 5 groups. Locations use page numbers (the paper has no section numbers). "Headline: yes" marks the claims that the title and abstract depend on. No supplementary material exists, so every claim has "Supplementary material: not needed" (none supplied, none referred to).

Checklist item numbers refer to `01_checklist_and_references.md`.

## Group A: Sample, tip and the definition of the measured quantity

### A-01
- **Text (verbatim):** "Compared with pristine Bi2212 [24, 25], Pb substitution strongly suppresses the characteristic incommensurate structural supermodulation [42], facilitating the investigation of the local Josephson response at different positions within the unit cell."
- **Location:** p. 2; Fig. 1b
- **Type:** citation
- **Tier:** 1, a statement about sample structure that a published characterisation can settle
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b topography; reference [42]
- **References cited for it:** [24], [25], [42] (intro also [39]–[41])
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-02
- **Text (verbatim):** "The superconducting character of the tips was verified by tunneling spectroscopy on the Pb films."
- **Location:** p. 2, methods paragraph
- **Type:** method
- **Tier:** 1, standard tip preparation and check
- **Headline:** no
- **Evidence offered in the paper:** asserted; no Pb-film spectrum is shown
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6, P-9

### A-03
- **Text (verbatim):** "The arrow indicates the superconducting gap edge of the Pb-functionalized tip, ∆Pb ≈ 1.4 meV."
- **Location:** Fig. 1 caption (c); text p. 2 ("a gap of 1.4 meV")
- **Type:** quantity
- **Tier:** 1, a value consistent with bulk Pb
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c, gap-edge features near ±1.5 mV
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### A-04
- **Text (verbatim):** "the junction was stabilized at the specified set point before disabling the feedback, and the zero-bias differential conductance, g0 (r), was recorded as the local Josephson response."
- **Location:** p. 2, methods paragraph
- **Type:** method
- **Tier:** 2, the definition on which every map and profile rests; the quantity is a proxy for Ic²
- **Headline:** no
- **Evidence offered in the paper:** asserted; the inset of Fig. 1c shows the zero-bias peak on a baseline
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10, P-23, P-24

### A-05
- **Text (verbatim):** "The assigned Cu and O positions in the underlying CuO2 plane are superimposed on both images to establish the correspondence between the local tunneling response and the crystallographic lattice."
- **Location:** p. 3; Fig. 2a,b
- **Type:** method
- **Tier:** 2, every statement about "O sites" and "Cu sites" depends on it
- **Headline:** no
- **Evidence offered in the paper:** the overlay in Fig. 2; no procedure is described
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-25

## Group B: Josephson origin of the zero-bias enhancement (Fig. 1)

### B-01
- **Text (verbatim):** "As the junction conductance, 1/RJ , increases, a pronounced zero-bias enhancement emerges and grows in intensity, as highlighted in the inset of Fig. 1(c)."
- **Location:** p. 2; Fig. 1c
- **Type:** observation
- **Tier:** 1, a reported spectral change
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c and inset (17 or 18 spectra, 10–150 nA at 30 mV)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14, P-16

### B-02
- **Text (verbatim):** "This feature is consistent with Josephson tunneling, arising from the transfer of Cooper pairs between the superconducting tip and sample."
- **Location:** pp. 2–3; Fig. 1c
- **Type:** interpretation
- **Tier:** 2, a standard but non-trivial identification in an established technique
- **Headline:** yes
- **Evidence offered in the paper:** the zero-bias position, growth with junction conductance, B-04 scaling; no temperature, field or I–V data
- **References cited for it:** [31], [43]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-22

### B-03
- **Text (verbatim):** "Within the Ivanchenko–Zil’berman model, the Josephson contribution to the zero-bias conductance, g0 , in the phase-diffusive regime is proportional to the square of the critical current [31, 43]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1, a published model result
- **Headline:** no
- **Evidence offered in the paper:** references [31], [43]
- **References cited for it:** [31], [43]
- **Supplementary material:** not needed
- **Checklist items:** P-26

### B-04
- **Text (verbatim):** "the measured zero-bias conductance exhibits an approximately linear dependence on the inverse square of the junction resistance; the solid line is a linear fit constrained through the origin."
- **Location:** p. 3; Fig. 1d
- **Type:** quantity
- **Tier:** 2, the main quantitative test of the Josephson origin
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d (about 16 points, one position, line through the origin; no slope, uncertainty or fit statistic)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-14, P-16, P-19, P-21

### B-05
- **Text (verbatim):** "This behavior is consistent with phase-diffusive Josephson tunneling and provides further support for the Cooper-pair tunneling origin of the zero-bias enhancement."
- **Location:** p. 3; Abstract 3; Summary p. 5
- **Type:** interpretation
- **Tier:** 2, the regime identification that links the scaling to Josephson physics
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d; the general statement that "the Josephson coupling energy can be smaller than the thermal energy" (p. 3); no E_J/kB T estimate
- **References cited for it:** [31], [43]
- **Depends on:** B-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-22, P-26

## Group C: Intra-unit-cell modulation (Figs. 2 and 3)

### C-01
- **Text (verbatim):** "Remarkably, the zero-bias conductance exhibits a pronounced intra-unit-cell modulation, with enhanced intensity near the O sites and a substantially suppressed response near the Cu sites."
- **Location:** pp. 3–4; Abstract 4; Fig. 2b,c
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b (map), Fig. 2c (profiles along A and B)
- **Depends on:** A-04, A-05, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-16, P-18, P-24, P-25

### C-02
- **Text (verbatim):** "This spatial correspondence is observed over multiple unit cells, demonstrating a systematic dependence of the local zero-bias tunneling response on the atomic positions within the CuO2 lattice."
- **Location:** p. 4; Fig. 2c
- **Type:** observation
- **Tier:** 2, a claim of systematic, reproducible behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c, four maxima along each of two paths in one field of view
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-20, P-21

### C-03
- **Text (verbatim):** "The contrast between the bond-direction and diagonal profiles reveals a strong directional dependence of the intra-unit-cell zero-bias conductance."
- **Location:** p. 4; Abstract 4 ("strong suppression ... along diagonal directions"); Fig. 2d
- **Type:** observation
- **Tier:** 2, the observation the d-wave reading relies on
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2d (paths C and D) against Fig. 2c
- **Depends on:** C-01, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18, P-21, P-23

### C-04
- **Text (verbatim):** "The conductance along these diagonal directions remains finite, which may be attributed to a residual quasiparticle tunneling background."
- **Location:** p. 4; Fig. 2d
- **Type:** interpretation
- **Tier:** 1, a hedged ancillary attribution
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-23

### C-05
- **Text (verbatim):** "As highlighted in the insets, a pronounced zero-bias conductance peak is observed at the selected O sites, whereas the corresponding feature is strongly suppressed at the Cu sites."
- **Location:** p. 4; Fig. 3a,b
- **Type:** observation
- **Tier:** 2, the spectral evidence behind the maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a,b (four spectra each)
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-20

### C-06
- **Text (verbatim):** "The conductance maxima coincide with the O sites, consistent with the spatial distribution of the Josephson response in Fig. 2(c)."
- **Location:** p. 4; Fig. 3c,d
- **Type:** observation
- **Tier:** 2, the line-scan form of C-01
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c–e (path A)
- **Depends on:** A-05, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### C-07
- **Text (verbatim):** "Although the detailed peak amplitudes vary between the two paths, the recurring site-dependent contrast demonstrates that the intra-unit-cell modulation is reproducible across multiple lattice periods."
- **Location:** p. 4; Fig. 3f,g
- **Type:** observation
- **Tier:** 2, a reproducibility claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3f,g (path B) against Fig. 3c,d (path A)
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18, P-20

### C-08
- **Text (verbatim):** "The wide-bias spectra in Fig. 3(e) exhibit pronounced superconducting coherence peaks at approximately ±20 meV of Pb-doped Bi2212."
- **Location:** p. 4; Fig. 3e
- **Type:** observation
- **Tier:** 1, a standard spectral feature of Bi2212
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13

### C-09
- **Text (verbatim):** "The well-defined coherence peaks indicate that the measurements probe a superconducting region rather than one dominated by the pseudogap."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 1, a routine reading of a spectrum
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e; no doping or Tc is given
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-10
- **Text (verbatim):** "In particular, the oxygen-centered enhancement and copper-site suppression are associated with the spatial evolution of the narrow zero-bias peak, consistent with a strongly site-dependent Josephson contribution."
- **Location:** p. 4; Fig. 3
- **Type:** interpretation
- **Tier:** 2, ties the modulation of g0 to the Josephson peak
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a–g
- **Depends on:** B-02, C-05, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-23, P-24

## Group D: Calculation and interpretation (Eq. 1, Fig. 4)

### D-01
- **Text (verbatim):** "The sample is described by a bilayer tight-binding Hamiltonian with parameters reported for Bi2212 [44]."
- **Location:** p. 4
- **Type:** method
- **Tier:** 1, a standard model input
- **Headline:** no
- **Evidence offered in the paper:** reference [44]; no parameter values, doping or chemical potential are given
- **References cited for it:** [44]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-27

### D-02
- **Text (verbatim):** "The spatial tunneling amplitudes are constructed from the Cu ... Wannier functions ... of Choubey et al. [45], with the tip coupled coherently to both layers."
- **Location:** p. 4
- **Type:** method
- **Tier:** 1, a standard model input
- **Headline:** no
- **Evidence offered in the paper:** reference [45]; the treatment of the lower layer is not described
- **References cited for it:** [45]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-27

### D-03
- **Text (verbatim):** "In the weak-tunneling limit, the local critical Josephson current Ic (r) = (2e/ℏ)|J(r)| is determined by the coherent pair-transfer amplitude [38],"
- **Location:** p. 4; Eq. (1)
- **Type:** model
- **Tier:** 1, a standard expression for the weak-tunneling limit
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1); reference [38]
- **References cited for it:** [38]
- **Supplementary material:** not needed
- **Checklist items:** P-27

### D-04
- **Text (verbatim):** "The LDOS is largest above Cu sites, where the Josephson response is strongly suppressed, while the critical current reaches its maxima near the O positions."
- **Location:** p. 4; Fig. 4a,b
- **Type:** model
- **Tier:** 2, the calculated result that the data are compared with
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a,b
- **Depends on:** D-01, D-02, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-27, P-28

### D-05
- **Text (verbatim):** "The pair-transfer amplitude therefore satisfies J(y, x) = −J(x, y), enforcing cancellation along x = y."
- **Location:** pp. 4–5
- **Type:** model
- **Tier:** 2, the symmetry argument for diagonal nodal lines
- **Headline:** no
- **Evidence offered in the paper:** the argument in the paragraph on pp. 4–5 (reflection of x and y, reversal of the d-wave sign)
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-29

### D-06
- **Text (verbatim):** "As the tip moves toward an O position, the opposite-sign contributions acquire unequal tunneling weights, lifting the cancellation and producing a finite Josephson coupling."
- **Location:** p. 5; Fig. 4b
- **Type:** model
- **Tier:** 2, the mechanism for the O-site maxima
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b and the text; no decomposition of the sum in Eq. (1) is shown
- **Depends on:** D-03, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-28, P-29

### D-07
- **Text (verbatim):** "Microscopic calculations incorporating the bilayer electronic structure and realistic Wannier-based tunneling matrix elements reproduce the observed spatial pattern through interference between pairing contributions of opposite signs."
- **Location:** Abstract 5; p. 5 ("The calculated pattern reproduces the principal spatial features of the measurements"); Summary p. 5; Fig. 4 against Figs. 2, 3
- **Type:** comparison
- **Tier:** 2, agreement between a model and an experiment within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b beside Fig. 2b; no overlay, difference map or quantitative measure
- **Depends on:** C-01, C-03, D-04, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-12, P-28, P-29

### D-08
- **Text (verbatim):** "Our results reveal how the sign-changing d-wave superconducting order parameter manifests itself in atomic-scale Josephson tunneling, providing complementary evidence for unconventional pairing symmetry in cuprates."
- **Location:** Abstract 6; Summary p. 5
- **Type:** interpretation
- **Tier:** 2, a new line of evidence for an established property
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2–4 as a whole
- **Depends on:** B-02, C-01, C-03, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-12, P-29

## Group E: Literature context and significance

### E-01
- **Text (verbatim):** "Together, these experimental findings have firmly established predominantly ... wave pairing as a defining characteristic of cuprate superconductivity."
- **Location:** p. 1; Abstract 1
- **Type:** citation
- **Tier:** 1, textbook knowledge in the field
- **Headline:** no
- **Evidence offered in the paper:** references [5]–[28]
- **References cited for it:** [5]–[28]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-02
- **Text (verbatim):** "Corner-junction measurements revealed a π phase shift between orthogonal crystallographic directions, while tricrystal experiments demonstrated spontaneous half-integer flux quantization,"
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, textbook knowledge
- **Headline:** no
- **Evidence offered in the paper:** references [6], [14], [15]
- **References cited for it:** [6], [14], [15]
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "More recently, Josephson experiments on twisted cuprates junctions have reported contrasting behavior near a 45° twist angle, ranging from strongly suppressed Josephson coupling consistent with d-wave pairing to substantial coupling suggesting additional pairing components [16–19]."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, a literature summary
- **Headline:** no
- **Evidence offered in the paper:** references [16]–[19]
- **References cited for it:** [16]–[19]
- **Supplementary material:** not needed

### E-04
- **Text (verbatim):** "The linear temperature dependence of the magnetic penetration depth at low temperatures provides evidence for nodal quasiparticle excitations [20]."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, textbook knowledge
- **Headline:** no
- **Evidence offered in the paper:** reference [20]
- **References cited for it:** [20]
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "Angle-resolved photoemission spectroscopy (ARPES) revealed a strongly anisotropic superconducting gap consistent with the ... -wave form [21–23]."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, textbook knowledge
- **Headline:** no
- **Evidence offered in the paper:** references [21]–[23]
- **References cited for it:** [21]–[23]
- **Supplementary material:** not needed

### E-06
- **Text (verbatim):** "scanning tunneling microscopy and spectroscopy (STM/STS) have revealed a characteristic V-shaped low-energy density of states and quasiparticle interference patterns, providing complementary evidence for the nodal gap structure of d-wave superconductivity in cuprates [24–28]."
- **Location:** pp. 1–2
- **Type:** citation
- **Tier:** 1, textbook knowledge
- **Headline:** no
- **Evidence offered in the paper:** references [24]–[28]
- **References cited for it:** [24]–[28]
- **Supplementary material:** not needed

### E-07
- **Text (verbatim):** "Recently, JSTM has been applied to monolayer FeSe/SrTiO3, revealing its nodeless d-wave pairing state [32]."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, a literature statement
- **Headline:** no
- **Evidence offered in the paper:** reference [32]
- **References cited for it:** [32]
- **Supplementary material:** not needed

### E-08
- **Text (verbatim):** "Experimentally, superconducting Pb tips and Bi2 Sr2 CaCu2 O8+δ (Bi2212) nanoflake tips have been used to probe local Cooper-pair tunneling in d-wave cuprates [33–35]."
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1, a literature statement
- **Headline:** no
- **Evidence offered in the paper:** references [33]–[35]
- **References cited for it:** [33]–[35]
- **Supplementary material:** not needed

### E-09
- **Text (verbatim):** "Theoretically, Šmakov et al. first proposed JSTM as a probe of the spatial structure of superconducting order parameters [30],"
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1, a priority statement about the literature
- **Headline:** no
- **Evidence offered in the paper:** reference [30]
- **References cited for it:** [30]
- **Supplementary material:** not needed

### E-10
- **Text (verbatim):** "subsequent studies by Graham and Morr [36, 37] and Choubey and Hirschfeld [38] explored its sensitivity to unconventional pairing symmetry and the microscopic Josephson response in d-wave cuprates."
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1, a literature statement
- **Headline:** no
- **Evidence offered in the paper:** references [36]–[38]
- **References cited for it:** [36], [37], [38]
- **Supplementary material:** not needed

### E-11
- **Text (verbatim):** "Despite these advances, the application of JSTM to directly investigate the microscopic signatures of d-wave pairing symmetry in cuprates remains relatively unexplored."
- **Location:** p. 2; Abstract 1 ("remains less explored")
- **Type:** significance
- **Tier:** 2, a novelty claim
- **Headline:** no
- **Evidence offered in the paper:** the literature in the introduction; the Note added (p. 5)
- **References cited for it:** [29]–[38], [46]
- **Supplementary material:** not needed

### E-12
- **Text (verbatim):** "During the final preparation of this manuscript, we became aware of an independent study reporting similar observations of intra-unit-cell Josephson tunneling in copper and iron based superconductors [46]."
- **Location:** p. 5, Note added
- **Type:** citation
- **Tier:** 1, a literature statement
- **Headline:** no
- **Evidence offered in the paper:** reference [46]
- **References cited for it:** [46]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The predominantly d-wave pairing symmetry of cuprate superconductors is well established, yet ..." | E-01, E-11 |
| Abstract 2: "Here, we investigate Bi1.2Pb0.8Sr2CaCu2O8+δ, using Josephson scanning tunneling spectroscopy ..." | A-02, A-03, A-04 |
| Abstract 3: "We observe a zero-bias conductance enhancement whose approximately quadratic dependence ..." | B-01, B-02, B-03, B-04, B-05 |
| Abstract 4: "Atomic-resolution conductance maps and site-resolved spectra reveal ..." | A-05, C-01, C-02, C-03, C-05, C-06, C-07, C-10 |
| Abstract 5: "Microscopic calculations incorporating the bilayer electronic structure ..." | D-01, D-02, D-03, D-04, D-05, D-06, D-07 |
| Abstract 6: "Our results reveal how the sign-changing d-wave ..." | D-08 |
| p. 1 intro: "Corner-junction measurements revealed ..." and the twisted-junction, penetration-depth, ARPES and STM sentences | E-02, E-03, E-04, E-05, E-06 |
| p. 1 intro: "Recently, JSTM has been applied to monolayer FeSe/SrTiO3 ..." | E-07 |
| p. 2 intro: "Experimentally, superconducting Pb tips ...", "Theoretically, Šmakov et al. ...", "Despite these advances ..." | E-08, E-09, E-10, E-11 |
| p. 2: "Compared with pristine Bi2212 ..." | A-01 |
| p. 2 methods: "Single crystals ... cleaved in situ ..." and "Superconducting Pb tips were prepared ..." | A-02 (the cleaving and cryogenic details are routine method statements and are not separate claims) |
| p. 3–4: "The wide-bias spectra in Fig. 3(e) ..." and "The well-defined coherence peaks ..." | C-08, C-09 |
| p. 4: "The conductance along these diagonal directions remains finite ..." | C-04 |
| p. 5 summary: "In summary, we have investigated ..." (all sentences) | B-02, B-04, B-05, C-01, C-03, D-07, D-08 |
| p. 5 Note added | E-12 |

## Reading list for Phase 4

High priority in Phase 1, or the main outside support for a headline claim: [38] (theoretical basis of D-03, D-04, D-05, D-06, D-07, D-08), [31] and [43] (B-03, B-05), [44] (D-01), [45] (D-02), [42] (A-01), [46] (the main outside check on C-01, C-03 and D-08), and [36] (a Phase 3 check showed its abstract concerns s-wave, relevant to E-10).
