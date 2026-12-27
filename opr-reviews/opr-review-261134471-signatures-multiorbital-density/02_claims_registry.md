# Phase 2: Claims registry

53 claims in seven groups (F-11 split into F-11 and F-12 during Phase 3). Quotes are from arXiv:2611.34471v1; mathematical symbols are flattened from the PDF text layer (Mz2 = M_{z^2}, Mx2 = M_{x^2}).

## Group A: Model and method

### A-01
- **Text (verbatim):** "As a first approximation, we therefore retain the hopping parameters of the Amam model and incorporate the leading effect of the reduced symmetry through a staggered on-site potential acting on the two inequivalent in-plane Ni sites."
- **Location:** Sec. II, p. 2, Eq. (2)
- **Type:** method
- **Tier:** 1, a standard minimal-model simplification
- **Headline:** no
- **Evidence offered in the paper:** "The structural differences between the Amam and Am2m phases are relatively small" (asserted); refs to structural studies
- **References cited for it:** [31]–[38]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-02
- **Text (verbatim):** "DFT calculations based on experimentally-fitted crystal structures have shown that the “crystal-field” splitting parameter is the leading effect at low pressures [38]. Therefore, ∆xz is hereby used to tune pressure."
- **Location:** Sec. II, p. 2
- **Type:** method
- **Tier:** 2, pressure is represented by a single phenomenological parameter whose mapping to GPa is imported
- **Headline:** no
- **Evidence offered in the paper:** citation only; the Δxz–GPa mapping is not restated
- **References cited for it:** [38]
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-14, P-16

### A-03
- **Text (verbatim):** "We have checked that the orthorhombic structure induces a single-QY = (0, π) order."
- **Location:** Sec. II, p. 3
- **Type:** model
- **Tier:** 2, selection of the ordered state among competitors
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no free-energy comparison shown)
- **References cited for it:** [38]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-04
- **Text (verbatim):** "the B1g and B2g labels used here follow the polarization conventions of the experimental crystallographic coordinate system. They should not be directly identified with the corresponding form factors in an unfolded one-Ni Brillouin zone"
- **Location:** Sec. III, p. 5; App. C, Fig. 5
- **Type:** method
- **Tier:** 2, every comparison of channels with experiment depends on it
- **Headline:** no
- **Evidence offered in the paper:** App. C definitions; Fig. 5 sketch
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-9

### A-05
- **Text (verbatim):** "this is a reasonable choice of decomposition, because the in-plane orthorhombic lattice parameters in low-pressure bilayer nickelates differ by only 2% [42, 43]."
- **Location:** Sec. III, p. 5
- **Type:** citation
- **Tier:** 1, a lattice-parameter fact
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [42], [43]
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "the full mean-field response function, with all infinite series of response-function diagrams, given the mean-field solution, is composed dressed bubble and ladder diagrams, where the propagator is the full, self-consistent mean-field one."
- **Location:** App. D, p. 14, after Eq. (D23)
- **Type:** method
- **Tier:** 2, a statement about which diagrams the calculation contains
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (D13)–(D37)
- **References cited for it:** [49], [59]
- **Supplementary material:** not needed
- **Checklist items:** P-19

### A-07
- **Text (verbatim):** "Specific tuning of U and JH becomes unimportant and only qualitatively changes the phase diagram when U is large enough to produce a magnetic insulator."
- **Location:** App. B, p. 11
- **Type:** model
- **Tier:** 2, a robustness statement about parameters
- **Headline:** no
- **Evidence offered in the paper:** asserted; refers to [38]
- **References cited for it:** [38]
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group B: Charge order and spin-modulated stripe ground state

### B-01
- **Text (verbatim):** "Below TSDW, double stripe spin-large spin-low magnetic order with ordering vector QY = (0, π) develops on top of the pre-existing charge-disproportionated state."
- **Location:** Sec. II, p. 3; Fig. 1; Sec. IV ("generates a modulation of the local magnetic moments")
- **Type:** model
- **Tier:** 2, a new ordered solution of an established model class
- **Headline:** yes (H9)
- **Evidence offered in the paper:** Fig. 1(a,c,d), Fig. 4(a)
- **Depends on:** A-01, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-13

### B-02
- **Text (verbatim):** "Increasing pressure reduces the magnitude of the spin-density modulation at a given reduced temperature, indicating a progressive weakening of the inequivalence between the local magnetic moments."
- **Location:** Sec. II, p. 3; Fig. 1(a)
- **Type:** model
- **Tier:** 1, a reading of a computed curve
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a)
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-03
- **Text (verbatim):** "As shown in Fig. 1(b), the difference in the local electron densities remains finite above TSDW, reflecting the charge order already present in the high-temperature Am2m phase."
- **Location:** Sec. II, p. 3; Fig. 1(b)
- **Type:** model
- **Tier:** 1, follows from the imposed ΔCO
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b), Fig. 4(b)
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "Upon entering the SDW state, the charge disproportionation is further enhanced, with the strongest effect occurring at ambient pressure. This enhancement becomes progressively weaker with increasing pressure."
- **Location:** Sec. II, p. 3; Fig. 1(b)
- **Type:** model
- **Tier:** 2, a spin–charge feedback result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b)
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-05
- **Text (verbatim):** "The additional enhancement below TSDW demonstrates a self-consistent feedback between the spin and charge sectors."
- **Location:** Sec. II, p. 3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b)
- **Depends on:** B-04
- **Supplementary material:** not needed

### B-06
- **Text (verbatim):** "Within the present solution, the charge-rich sites (blue circles) support larger local spin polarizations, whereas the charge-poor sites (red circles) exhibit reduced moments."
- **Location:** Sec. II, p. 3; Fig. 1(d)
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(c,d) schematics
- **Supplementary material:** not needed

### B-07
- **Text (verbatim):** "this scenario is consistent with experimental indications of inequivalent local magnetic environments. In particular, µSR measurements reveal distinct internal-field components ... [39, 40]. Complementary 139La nuclear quadrupole resonance measurements provide further evidence for an inhomogeneous magnetic state compatible with spin-modulated stripe order [35]."
- **Location:** Sec. II, p. 3
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [35], [39], [40]
- **Depends on:** B-01
- **Supplementary material:** not needed

### B-08
- **Text (verbatim):** "The experimentally observed evolution of the local magnetic fields therefore favors a description in which the Am2m charge disproportionation precedes the SDW transition and acts as a symmetry-breaking background for the subsequent spin-modulated stripe order."
- **Location:** Sec. II, p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** comparison of ΔCO ≠ 0 and ΔCO = 0 solutions (App. B, Fig. 4); [39, 40]
- **References cited for it:** [38], [39], [40]
- **Depends on:** B-01, B-07, B-09
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-09
- **Text (verbatim):** "Without the preceding charge order (∆CO/U = 0), for the set of parameters used in the simulation, there is no unbalance between spin densities inside the SDW phase."
- **Location:** App. B, p. 11; Fig. 4
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a)
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group C: Band reconstruction and gap scales

### C-01
- **Text (verbatim):** "The resulting intraband α–α hybridization opens a gap characterized by the dx2−y2 orbital-dependent magnetic order parameter, |Mx2|."
- **Location:** Sec. II, p. 4; Fig. 2(a)
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a)
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "the predominantly d3z2−r2 character of the γ band selects the corresponding orbital component of the folded tβ band, giving rise to a characteristic gap scale associated with |Mz2|."
- **Location:** Sec. II, p. 4; Fig. 2(a)
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a)
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "The SDW coupling between these strongly hybridized states produces a characteristic gap scale of approximately sqrt(Mz2^2 + Mx2^2), reflecting the combined contributions of the two orbital-dependent magnetic order parameters."
- **Location:** Sec. II, p. 4; Fig. 2(b)
- **Type:** model
- **Tier:** 2, underpins H2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b) (arrows); no analytic derivation
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-21

### C-04
- **Text (verbatim):** "The predominantly dx2−y2 character of the low-energy Fermi surface, together with the appearance of the folded tβ feature, is consistent with available ARPES observations [38, 41]."
- **Location:** Sec. II, p. 4
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [38], [41]
- **Supplementary material:** not needed

### C-05
- **Text (verbatim):** "These regions are strongly weighted by the B2g Raman vertex [Fig. 2(c)]. ... The B1g vertex [Fig. 2(d)] preferentially weights these regions of the Brillouin zone."
- **Location:** Sec. III, p. 6; Fig. 2(c,d)
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c,d), Fig. 6
- **Depends on:** A-04
- **Supplementary material:** not needed

## Group D: Computed Raman spectra

### D-01
- **Text (verbatim):** "increasing the charge-order potential ∆CO/U enhances the Raman intensity in both symmetry channels and produces a redistribution of spectral weight towards higher energies."
- **Location:** Sec. III, p. 5; Fig. 3(a,e); Sec. IV ("substantially enhances the Raman response")
- **Type:** model
- **Tier:** 2
- **Headline:** yes (H10)
- **Evidence offered in the paper:** Fig. 3(a,e)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11

### D-02
- **Text (verbatim):** "The enhancement is particularly pronounced in the B1g channel, where a broad high-energy feature develops and eventually dominates the response."
- **Location:** Sec. III, p. 5; Fig. 3(e)
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(e)
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-03
- **Text (verbatim):** "In the B2g response, increasing pressure suppresses the overall intensity and shifts the dominant peak towards lower energies."
- **Location:** Sec. III, p. 5; Fig. 3(b)
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b)
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-04
- **Text (verbatim):** "the dominant higher-energy B1g feature remains comparatively stable in frequency, although its intensity decreases and its spectral profile becomes broader with increasing pressure."
- **Location:** Sec. III, p. 5; Fig. 3(f)
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(f)
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-05
- **Text (verbatim):** "the characteristic SDW-related peaks progressively weaken upon approaching TSDW ... Above the transition, the pronounced SDW-related structures disappear, while a residual electronic continuum remains in the B2g channel."
- **Location:** Sec. III, pp. 5–6; Fig. 3(c,g)
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c,g)
- **Supplementary material:** not needed

### D-06
- **Text (verbatim):** "Throughout the parameter range investigated, the dominant B2g peak occurs at a lower frequency than the principal B1g feature."
- **Location:** Sec. III, p. 6; Fig. 3
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a–g), Fig. 3(d)
- **Depends on:** A-04
- **Supplementary material:** not needed

### D-07
- **Text (verbatim):** "The B1g ratio approaches a plateau near ωpeak/TSDW ≃ 4 ... Similarly, the normalized B2g peak frequency approaches ωpeak/TSDW ≃ 2.5 at higher pressures."
- **Location:** Sec. III, p. 7; Fig. 3(d)
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-5

### D-08
- **Text (verbatim):** "The resulting reduction of ωB2g/ωB1g highlights the increasing separation between the two characteristic Raman energy scales."
- **Location:** Sec. III, p. 7; Fig. 3(d)
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d)
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-09
- **Text (verbatim):** "Pressure suppresses the A1g response and especially the composite multiorbital peak at higher energies."
- **Location:** App. E, p. 15; Fig. 7(a)
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(a)
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-10
- **Text (verbatim):** "Another prominent feature is the substantially stronger Raman response in the B1g channel. Within the present calculation, its enhanced intensity is predominantly associated with the broad higher-energy feature that develops below TSDW."
- **Location:** Sec. III, pp. 6–7; Fig. 3
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 (B2g y-axis to about 0.1 eV^-1, B1g to about 0.2–0.27 eV^-1)
- **Depends on:** A-04
- **Supplementary material:** not needed

## Group E: Energy scales of the Raman peaks

### E-01
- **Text (verbatim):** "the B2g response exhibits a peak at the energy scale (Mz2+Mx2)/2, associated with SDW gap openings in weakly hybridized bands."
- **Location:** Abstract; Sec. III, p. 6; Sec. IV
- **Type:** model
- **Tier:** 2, a new result in an established framework
- **Headline:** yes (H1)
- **Evidence offered in the paper:** Fig. 3(a–c) vertical lines; Fig. 2(a,c)
- **Depends on:** A-04, C-01, C-02, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-14, P-15, P-21

### E-02
- **Text (verbatim):** "the dominant peak in the B1g channel emerges at the multiorbital energy scale (Mz2^2 + Mx2^2)^1/2, reflecting the strongly hybridized character of the relevant electronic states."
- **Location:** Abstract; Sec. III, p. 6; Sec. IV
- **Type:** model
- **Tier:** 2
- **Headline:** yes (H2)
- **Evidence offered in the paper:** Fig. 3(e–g) vertical lines; Fig. 2(b,d)
- **Depends on:** A-04, C-03, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-14, P-15, P-21

### E-03
- **Text (verbatim):** "Remarkably, these independently determined combinations of the orbital-dependent SDW order parameters track the characteristic spectral features in the corresponding symmetry channels."
- **Location:** Sec. III, p. 6; Fig. 3
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 vertical lines vs peaks
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-04
- **Text (verbatim):** "Raman peak positions in the SDW state cannot generally be identified with a single SDW gap"
- **Location:** Abstract; Sec. I p. 2 ("cannot, in general, be directly identified with individual SDW gaps")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes (H5)
- **Evidence offered in the paper:** E-01, E-02 (model counter-example)
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "The dominant B2g response is associated with transitions between relatively dispersive bands separated by predominantly intraorbital SDW gaps, giving rise to a comparatively sharp spectral feature. In contrast, the higher-energy B1g response receives substantial contributions from transitions involving a flatter band"
- **Location:** Sec. III, p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2, Fig. 3 line shapes; no k-resolved decomposition of the Raman weight shown
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed

### E-06
- **Text (verbatim):** "This indicates that the difference between the two channels is not simply an overall enhancement of the Raman coupling, but is closely connected to the additional electronic transitions involving strongly hybridized multiorbital states."
- **Location:** Sec. III, p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(e–g) shoulder vs peak intensities
- **Depends on:** D-10
- **Supplementary material:** not needed

## Group F: Comparison with experiment and interpretation

### F-01
- **Text (verbatim):** "In particular, the B1g response exhibits a stronger intensity and a dominant peak at higher energy than the corresponding B2g feature [26, 27]."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [26], [27]
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "Moreover, pressure-dependent measurements reveal a pronounced suppression of the B2g response, while the B1g signal remains comparatively robust [28]."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [28]
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "These distinct energy scales provide a unified interpretation of several Raman signatures observed in La3Ni2O7"
- **Location:** Abstract; Sec. III, p. 7 ("Our results provide a unified electronic interpretation of several characteristic features reported in Raman experiments on bilayer nickelates [26–28]")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes (H3)
- **Evidence offered in the paper:** Sec. III comparison list (intensity, peak hierarchy, line shapes, pressure)
- **References cited for it:** [26], [27], [28]
- **Depends on:** E-01, E-02, F-04, F-05, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-17

### F-04
- **Text (verbatim):** "The calculated pressure and temperature evolution reproduces several key experimental trends, including the stronger B1g response, the higher energy of its dominant peak"
- **Location:** Sec. IV, p. 8
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes (H6, first part)
- **Evidence offered in the paper:** Fig. 3; comparison with [26, 27]
- **References cited for it:** [26], [27]
- **Depends on:** A-04, D-06, D-10, F-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### F-05
- **Text (verbatim):** "...and the contrasting pressure dependence of the two symmetry channels."
- **Location:** Sec. IV, p. 8 (same sentence as F-04)
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes (H6, second part)
- **Evidence offered in the paper:** Fig. 3(b,d,f); comparison with [28]
- **References cited for it:** [28]
- **Depends on:** D-03, D-04, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-17

### F-06
- **Text (verbatim):** "In particular, the B2g peak softens relative to the SDW transition temperature under pressure, whereas the dominant B1g feature remains comparatively robust."
- **Location:** Sec. IV, p. 8
- **Type:** model
- **Tier:** 2
- **Headline:** yes (H7)
- **Evidence offered in the paper:** Fig. 3(d)
- **Depends on:** D-07, D-08
- **Supplementary material:** not needed
- **Checklist items:** P-11

### F-07
- **Text (verbatim):** "The approximate magnitude of the B1g ratio is consistent with recent experimental observations [29]."
- **Location:** Sec. III, p. 7
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** citation; no experimental number quoted
- **References cited for it:** [29]
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-2

### F-08
- **Text (verbatim):** "Assuming that the experimentally observed peak energies can be identified with the corresponding characteristic scales, and using the hierarchy Mz2 > Mx2 obtained in our calculations, the experimental data of Ref. [26] suggest ... an estimated ratio Mx2/Mz2 ∼ 0.15."
- **Location:** Sec. III, p. 7
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes (H4, the worked example of "disentangling the orbital contributions")
- **Evidence offered in the paper:** asserted; experimental peak energies and inversion not shown
- **References cited for it:** [26]
- **Depends on:** E-01, E-02, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-10

### F-09
- **Text (verbatim):** "the inferred predominance of the d3z2−r2 orbital is compatible with the importance of magnetic exchange processes emphasized in local-moment descriptions of neutron scattering [45–47], RIXS [48], and Raman spectroscopy [27]."
- **Location:** Sec. III, p. 7
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [27], [45], [46], [47], [48]
- **Depends on:** F-08
- **Supplementary material:** not needed

### F-10
- **Text (verbatim):** "our calculations establish that the principal symmetry-dependent spectral features can arise naturally from electronic particle–hole excitations in the reconstructed SDW state."
- **Location:** Sec. IV, p. 8; Sec. III p. 7 ("Our results demonstrate that the characteristic symmetry dependence of the Raman spectra can arise from electronic particle–hole excitations")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes (H8)
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** E-01, E-02, D-06, D-10, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-17

### F-11
- **Text (verbatim):** "it establishes that the principal separation of Raman energy scales ... do not require distinct magnetic collective excitations."
- **Location:** Sec. III, p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** F-10, E-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-4

### F-12
- **Text (verbatim):** "it establishes that the principal separation of Raman energy scales and their contrasting pressure dependence do not require distinct magnetic collective excitations." (the part on the contrasting pressure dependence)
- **Location:** Sec. III, p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b,d,f)
- **Depends on:** F-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-11

## Group G: Significance

### G-01
- **Text (verbatim):** "Here, we demonstrate that the multiorbital electronic structure of low-pressure bilayer nickelates naturally generates distinct orbital-selective Raman signatures in different symmetry channels."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2–3
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed

### G-02
- **Text (verbatim):** "offer a means of disentangling the orbital contributions to the SDW order parameters."
- **Location:** Abstract; Sec. IV ("offering a route to disentangling...")
- **Type:** significance
- **Tier:** 2
- **Headline:** yes (H4)
- **Evidence offered in the paper:** F-08
- **Depends on:** E-01, E-02, F-08
- **Supplementary material:** not needed

### G-03
- **Text (verbatim):** "establish symmetry-resolved electronic Raman scattering as a sensitive probe of multiorbital density-wave order."
- **Location:** Abstract; Sec. III p. 7; Sec. IV
- **Type:** significance
- **Tier:** 2
- **Headline:** yes (H11)
- **Evidence offered in the paper:** Figs. 2–3
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed

### G-04
- **Text (verbatim):** "Our results highlight that in contrast to the superconducting state, Raman peak positions in the SDW state cannot generally be identified with a single SDW gap"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2
- **Headline:** no (its substance is E-04; this entry covers the contrast with the superconducting state)
- **Evidence offered in the paper:** asserted; contrast with SC state not computed
- **Depends on:** E-04
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Recent Raman scattering experiments on bilayer nickelates have revealed..." | F-01 (background; the controversy is context) |
| Abstract 2: "Here, we demonstrate that the multiorbital electronic structure..." | G-01 |
| Abstract 3: "Using a two-orbital bilayer model ... show that the B2g response exhibits a peak..." | A-01, B-01, E-01 |
| Abstract 4: "In contrast, the dominant peak in the B1g channel emerges..." | E-02 |
| Abstract 5: "These distinct energy scales provide a unified interpretation ... and offer a means..." | F-03, G-02, F-08 |
| Abstract 6: "Our results highlight that in contrast to the superconducting state..." | E-04, G-04, G-03 |
| Conclusions 1: "Our self-consistent calculations demonstrate that the onset of stripe magnetic order..." | B-01, C-01, C-02, C-03 |
| Conclusions 2: "The interplay between charge disproportionation, orbital hybridization, and magnetic order provides a microscopic framework..." | B-01, B-08 (framework statement; not separately testable) |
| Conclusions 3: "Our central finding is that the reconstructed multiorbital electronic structure naturally produces distinct characteristic energy scales..." | E-01, E-02, E-05 |
| Conclusions 4: "We further demonstrate that the pre-existing charge disproportionation substantially enhances the Raman response..." | D-01, D-02 |
| Conclusions 5: "The calculated pressure and temperature evolution reproduces several key experimental trends..." | F-04, F-05, D-05 |
| Conclusions 6: "In particular, the B2g peak softens relative to the SDW transition temperature..." | F-06 |
| Conclusions 7: "These results highlight that the characteristic electronic excitation energies and the magnetic ordering temperature need not evolve in parallel" | F-06, D-08 |
| Conclusions 8: "While collective magnetic excitations ... our calculations establish that the principal symmetry-dependent spectral features can arise naturally..." | F-10, F-11, F-12 |
| Conclusions 9: "In addition, we find that polarization-resolved Raman spectroscopy provides a sensitive probe..." | G-03, G-02 |

## Reading list for Phase 4

High priority from Phase 1, and main outside support for headline claims: [26] He et al. (F-01, F-03, F-04, F-08; channel convention A-04); [28] Zhou et al. (F-02, F-05); [27] Gim et al. (F-01, F-11 alternative); [29] Zhang et al. (F-07); [38] Braz et al. (A-02, A-03, A-07, C-04; model basis).

## Note to the user after Phase 2 (recorded here because the run is automated)

52 claims (53 after the Phase 3 split of F-11) in groups A (model/method, 7), B (ground state, 9), C (band reconstruction, 5), D (computed spectra, 10), E (energy scales, 6), F (comparison with experiment, 11, later 12), G (significance, 4); 14 headline entries. Cards: all seven core cards, CL-EXOTIC-GROUND-STATES, T-FIRST-PRINCIPLES-EVIDENCE, plus four ad hoc items on electronic Raman theory. Reading list: [26], [27], [28], [29], [38]. No supplementary material is referred to; the code is said to be openly available but no link is given.
