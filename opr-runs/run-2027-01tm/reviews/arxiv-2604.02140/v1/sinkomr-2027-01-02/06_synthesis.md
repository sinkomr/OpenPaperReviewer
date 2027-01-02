# Review of "Suppression of the tendency toward antiferromagnetic order in the Dirac semimetal SrIrO3"

| | |
|---|---|
| Paper | arXiv:2604.02140, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures Ir L3 RIXS on films of SrIr1-xSnxO3 (x = 0 to 0.2) on SrTiO3. The data show a dispersive, gapped magnetic excitation in every film, a fitted line width near the ordering wavevector that is clearly smallest in unsubstituted SrIrO3, and a roughly linear growth of that excitation's weight on cooling. These stand. The central interpretation does not: that long-range order is prevented by Dirac fermions protected by band topology. No measurement varies or probes the Dirac states, substitution changes several things at once, and a cited ARPES study finds the protected degeneracy lifted in SrIrO3 films on the same substrate. Several supporting statements also need narrowing, notably "resolution limited" and "even stronger AFM dispersion".

**In plain language.** The researchers used X-rays to watch how magnetic moments fluctuate in thin films of a metal-like oxide and in versions with some iridium replaced by tin. The pure material shows sharper magnetic fluctuations than the altered ones although it does not become magnetic. The paper proposes an exotic electronic cause, but the experiment does not test it.

## 2. What the paper establishes

- All films show dispersing magnetic excitations with a gap and weight concentrated at (1/2 1/2 1/2) (B-01, B-03, B-08). The literature supports that the parent is not ordered (A-05).
- The parent shows a strong tendency toward antiferromagnetic order in a qualitative sense: correlations at the ordering wavevector that grow on cooling, and order induced by Sn (E-01). "Strong" is not quantified.
- In the raw spectra the parent has a narrow feature near 0.1 eV where x = 0.1 is broad (C-01). Fitted widths near the ordering wavevector are 64 meV for x = 0 against 112-160 meV for x = 0.03-0.2, and widths fall steadily as x falls (C-03, C-06). The difference is large compared with the fit errors.
- On cooling, the zone-boundary spectrum barely changes while the spectrum near the zone centre sharpens (D-01, D-02). The fitted weight there rises by about a third from 253 to 31 K; a straight line fits the eight points (chi-square about 3.5 for 6 degrees of freedom on values read from Fig. 4c) (D-03). The mode does not soften, and there is no sign of a transition (D-04, D-07). Thermal population cannot explain the change (D-05).
- Cited values for the Sn phase diagram are consistent with their source (A-07, B-11), and the theory of interaction-driven order in Dirac semimetals is broadly as stated (E-05).
- Done well: fits for every spectrum are shown, raw spectra are shown beside them, and the temperature study avoids wavevectors with strong superstructure scattering.

## 3. Main problems

### 3.1 Critical

#### I-1: The Dirac-fermion and topology explanation is not tested (E-02, E-03, E-06)

The only variable is Sn content, which changes dilution, octahedral distortion, disorder and metallic conduction together (Fig. S1; Cui et al.). Nothing measured is sensitive to band topology, and ordinary explanations (interaction below the critical value of any paramagnetic metal, multiband screening, structure-driven bandwidth differences) are not excluded. Theory that Dirac semimetals order only above a finite interaction (C-015 to C-017) makes the idea possible but does not show it operates here. Liu et al. (C-003), cited by the paper for the Dirac state, report that the protected degeneracy is lifted by about 30 meV in films on SrTiO3, yet such films still do not order. The appeal to Nagaoka (E-06) rests on a result for ferromagnetism at very strong repulsion near half filling (abstract, C-008). The authors could reply that the wording is "likely" and "we propose"; the abstract and title nevertheless present the link as what the observations indicate. Resolution: move the Dirac node or Fermi level without substitution (strain, gating) and follow the excitations.

### 3.2 Major

#### I-2: The state of the Dirac electrons in these films is not shown (A-01, E-04)

The films' band structure, thickness and strain are not reported. "Dirac fermions due to its topological band structure" holds only as a light quasi-linear band in a semimetal. The explanation for the parent-substituted difference, that Sn destroys the Dirac electrons by breaking the protecting symmetry, is one asserted sentence (p.4); the substrate already removes that protection in parent films (C-003, C-010). Resolution: ARPES and superstructure diffraction on the measured films.

#### I-3: "Close to resolution limited" rests on a visual comparison (C-02)

The fit gives 64 meV against a 40 meV resolution (Figs. 2b, 3c), and the paper states that it overestimates the width, without showing a fit that does better. The data near 0.1 eV do lie above the fit (Figs. 2b, S3), so a narrower component may exist. Whether the width is already deconvolved is not stated. Resolution: a convolved fit with a narrow component. A RIXS study of SrIrO3 superlattices that the paper does not cite finds very broad paramagnons (C-002); the samples differ, but the difference deserves discussion.

#### I-4: "Even stronger AFM dispersion" than the ordered films holds only in part (B-04)

Toward the (1/2 0 1/2) boundary the parent is higher than x = 0.1 and 0.2 (0.196 eV at k = 0.05 against 0.176 and 0.161 eV, Fig. S8a). At (1/2 1/2 0), x = 0.1 is higher (0.135 against 0.123 eV, Fig. 3a). The rise from the zone centre along k is about 0.09 eV in both x = 0 and x = 0.1, so the higher energy goes with a larger gap, and no exchange constant is fitted. The paper can answer that its dispersion statement is about the (0 1 0) direction (p.3); the claim stands in that narrower form, as a higher boundary energy. Resolution: a spin-model fit to all the dispersions.

#### I-5: The growth of the average moment and its cause are not measured (D-06)

The weight of one mode at one momentum cannot give an average moment, since weight can move between momenta or into a continuum. Charge-spin entanglement is not tested. The authors could reply that the wording is "likely"; the conclusion still says order is blocked "most likely by charge dynamics" on the strength of this temperature series (p.4). Resolution: momentum- and energy-integrated weight or correlation length against temperature.

## 4. Minor and cosmetic points

- A-02: of the Hall and Raman citations, [28] reports an insulating, ferromagnetic film and [30] is about CaIrO3.
- A-03: the source gives velocities of 0.5 and 1.2 eV Å; the mass 0.27 was not found in the preprint read.
- A-04: no magnetic order is shown for the x = 0.03 and 0.06 films, which the text groups with "ordered" compounds.
- A-06: resistance ratios alone do not show "strong correlation driven" insulators.
- B-02, B-05: the energy trends depend on direction in momentum space, and the films with x = 0 to 0.06 do not follow a clean sequence in energy.
- C-04: no cited source states the "general expectation" as a rule. The heavy damping in C-009 agrees with it in that one system, and C-011 concerns an ordered pnictide. The measured sharpening does not depend on it.
- B-06, C-05: dilution and impurity scattering are plausible, not isolated.
- B-07: the earlier study's abstract quotes about 130 meV and a 50 meV gap for x = 0.2; Fig. S8a reads about 160 and 85 meV.
- B-09: weights cannot be compared between films without a stated normalisation.
- B-10: neither [45] nor [46] supports the fluctuation explanation.
- E-07: the spin-liquid outlook has no supporting calculation.
- The supplement lacks the sample and experimental details the text says it holds.
- Wording: "compoundand", "lift time aroundt", "gradual frozen"; the Fig. 4 spectra are at 280 K while panel (c) ends at 253 K.

## 6. References

Supporting their use: [31]; [49]-[51]. Supporting in part: [48] (a field theory in two dimensions with dynamical symmetry breaking at any coupling, not a finite-coupling transition) and [52] (a Dirac semimetal, then an intermediate phase, before order). Supporting in part: [7], [12], [26], [27], [29], [41]. Not supporting: [28] and [30] for itinerant Dirac electrons in SrIrO3, [45] and [46] for the weight reduction. Could not access beyond the abstract: [40]. Uncited work a reader would expect: C-002 and C-010. Refs [32]-[38], [54], [55] and others listed as background were not checked.

## 7. Methods

Fits are shown for all spectra, but resolution handling, constraints and fit quality are not stated. Intensity normalisation between films is absent. Film characterisation is limited to resistance ratios. The mechanism has no control that changes it alone. The temperature series is clear in its raw data but follows one momentum per region. No data are deposited.

## 8. What would settle the open questions

1. (Smallest set for the Critical issue) Change the Dirac node or Fermi level by strain or gating, with ARPES confirming the change, and measure the excitations.
2. ARPES, diffraction and thickness of the measured films.
3. Resolution-convolved fits with a narrow component at the ordering wavevector, or higher-resolution RIXS.
4. Stated intensity normalisation and integrated weight against temperature.
5. A spin-model fit of all five dispersions.
6. Magnetic measurement of the x = 0.03, 0.06 and 0.1 films.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: parent hosts Dirac fermions from its topology | established in part |
| A-05: parent is not ordered | established |
| B-03: similarity to Sn compounds | established |
| B-04: even stronger dispersion | established in part |
| C-01: sharp peak in parent, broad at x = 0.1 | established |
| C-02: width near resolution limit | established in part |
| C-03: longer lifetime than substituted films | established |
| D-03: weight grows linearly on cooling | established |
| E-01: strong tendency to order | established |
| E-02: Dirac fermions prevent order | not established |
| E-03: link between topology and correlation | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dirac fermions in the parent | 1 | Partially Supported | Major | Medium |
| A-02 | Hall and Raman evidence | 1 | Partially Supported | Minor | High |
| A-03 | ARPES mass and velocity | 1 | Partially Supported | Minor | Medium |
| A-04 | Which substituted films are ordered | 2 | Partially Supported | Minor | Medium |
| A-05 | Parent is not ordered | 1 | Supported |  | Medium |
| A-06 | Resistance of the five films | 1 | Partially Supported | Minor | High |
| A-07 | TN from the literature | 1 | Supported |  | High |
| B-01 | Dispersing features seen | 1 | Supported |  | High |
| B-02 | x = 0 against x = 0.1 energies | 2 | Partially Supported | Minor | High |
| B-03 | Similar dispersion and instability | 2 | Supported |  | Medium |
| B-04 | Parent dispersion is the strongest | 2 | Partially Supported | Major | Medium |
| B-05 | Energy falls with x | 1 | Partially Supported | Minor | High |
| B-06 | Dilution explains softening | 2 | Unsupported | Minor | Medium |
| B-07 | Gap and dispersion, agreement with [40] | 1 | Partially Supported | Minor | Medium |
| B-08 | Weight peaks at ordering vector | 1 | Supported |  | High |
| B-09 | Weight falls toward the parent | 2 | Cannot Evaluate | Minor | High |
| B-10 | Fluctuations reduce weight | 2 | Unsupported | Minor | High |
| B-11 | Phase diagram | 1 | Supported |  | High |
| C-01 | Sharp peak in the raw parent spectra | 2 | Supported |  | Medium |
| C-02 | Resolution-limited width | 2 | Partially Supported | Major | High |
| C-03 | Longer lifetime than ordered films | 2 | Supported |  | Medium |
| C-04 | Contrary to general expectation | 2 | Partially Supported | Minor | Medium |
| C-05 | Sn disorder broadens magnons | 2 | Partially Supported | Minor | Medium |
| C-06 | Widths fall to x = 0 | 1 | Supported |  | High |
| D-01 | Zone boundary unchanged with T | 1 | Supported |  | High |
| D-02 | Sharpening near zone centre | 2 | Supported |  | Medium |
| D-03 | Linear growth on cooling | 2 | Supported |  | Medium |
| D-04 | Mode does not soften | 2 | Supported |  | Medium |
| D-05 | Not a thermal population effect | 1 | Supported |  | High |
| D-06 | Moment growth and charge-spin entanglement | 3 | Unsupported | Major | High |
| D-07 | No sign of transition | 1 | Supported |  | High |
| E-01 | Strong tendency toward order | 2 | Supported |  | Medium |
| E-02 | Dirac fermions prevent order | 3 | Unsupported | Critical | Medium |
| E-03 | Topology-correlation connection | 3 | Unsupported | Critical | Medium |
| E-04 | Sn destroys Dirac electrons | 3 | Unsupported | Major | High |
| E-05 | Theory of Dirac semimetal to AFM | 1 | Supported |  | Medium |
| E-06 | Nagaoka mechanism | 3 | Unsupported | Major | Medium |
| E-07 | Tunable spin liquid outlook | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. F. Nie et al., Interplay of spin-orbit interactions, dimensionality, and octahedral rotations in semimetallic SrIrO3, Phys. Rev. Lett. 114, 016401 (2015) | full_text | confirmed |
| C-002 | E. Paris et al., Coexistence of insulator-like paramagnon and metallic spin-orbit exciton modes in SrIrO3, arXiv:2412.07662 | full_text | confirmed |
| C-003 | Z. T. Liu et al., Direct observation of the Dirac nodes lifting in semimetallic perovskite SrIrO3 thin films, Scientific Reports 6, 30309 (2016) | full_text | confirmed |
| C-004 | R. Chaurasia et al., Low-temperature ferromagnetism in perovskite SrIrO3 films, Phys. Rev. B 103, 064418 (2021) | full_text | confirmed |
| C-005 | K. Sen et al., Strange semimetal dynamics in SrIrO3, Nature Communications 11, 4270 (2020) | full_text | confirmed |
| C-006 | J. Fujioka et al., Strong-correlation induced high-mobility electrons in Dirac semimetal of perovskite oxide, Nature Communications 10, 362 (2019) | full_text | confirmed |
| C-007 | Q. Cui et al., Slater insulator in iridate perovskites with strong spin-orbit coupling, Phys. Rev. Lett. 117, 176603 (2016) | full_text | confirmed |
| C-008 | Y. Nagaoka, Ferromagnetism in a narrow, almost half-filled s band, Phys. Rev. 147, 392 (1966) | abstract | confirmed |
| C-009 | H. Gretarsson et al., Persistent paramagnons deep in the metallic phase of Sr2-xLaxIrO4, Phys. Rev. Lett. 117, 107001 (2016) | full_text | confirmed |
| C-010 | J. Yang et al., Epitaxial growth and antiferromagnetism of Sn-substituted perovskite iridate SrIr0.8Sn0.2O3, arXiv:1912.06735 | full_text | confirmed |
| C-011 | G. S. Tucker et al., Crossover from spin waves to diffusive spin excitations in underdoped Ba(Fe1-xCox)2As2, Phys. Rev. B 89, 180503 (2014) | full_text | confirmed |
| C-012 | S. Calder et al., Spin-orbit-driven magnetic structure and excitation in the 5d pyrochlore Cd2Os2O7, Nature Communications 7, 11651 (2016) | full_text | confirmed |
| C-013 | D. S. Ellis et al., Magnetic nature of the 500 meV peak in La2-xSrxCuO4 observed with resonant inelastic x-ray scattering at the Cu K-edge, Phys. Rev. B 81, 085124 (2010) | full_text | confirmed |
| C-014 | D. J. Gross and A. Neveu, Dynamical symmetry breaking in asymptotically free field theories, Phys. Rev. D 10, 3235 (1974) | abstract | corrected |
| C-015 | F. Parisen Toldin et al., Fermionic quantum criticality in honeycomb and pi-flux Hubbard models, Phys. Rev. B 91, 165108 (2015) | abstract | confirmed |
| C-016 | Y. Huang et al., Antiferromagnetic transitions of Dirac fermions in three dimensions, Phys. Rev. B 102, 155152 (2020) | abstract | confirmed |
| C-017 | I. F. Herbut, Interactions and phase transitions on graphene's honeycomb lattice, Phys. Rev. Lett. 97, 146401 (2006) | abstract | confirmed |
| C-018 | C.-C. Chang and R. T. Scalettar, Quantum disordered phase near the Mott transition in the staggered-flux Hubbard model on a square lattice, Phys. Rev. Lett. 109, 026404 (2012) | abstract | confirmed |
| C-019 | X. Li et al., G-type antiferromagnetic ordering with strong anisotropic exchange interactions in SrIr0.8Sn0.2O3, Phys. Rev. Research 7, L042044 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- Sample descriptions and experimental conditions are not in the supplement, so thickness, geometry, normalisation and resolution handling could not be checked.
- No raw data or fit parameters are available; values were read from plots.
- Most sources were read as preprints; [26] and [27] bear on findings and their published versions and supplements were not opened. [7], [40] and C-014 to C-018 were read as abstracts only.
- Background references were not record-checked.
