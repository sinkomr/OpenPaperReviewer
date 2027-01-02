# Review of "Flat band surface state superconductivity in thick rhombohedral graphene"

| | |
|---|---|
| Paper | arXiv:2511.17423v1 |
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

The paper reports capacitance, transport and local magnetometry on rhombohedral graphene about 13 layers thick. Its core observations stand: surface-localized carriers seen in the contrast between the two gate capacitances, spin- and valley-polarized states, several superconducting pockets that track single gates, strong Pauli-limit violation in the three pockets tested in field, and a superconducting domain that continues to zero displacement field. Two headline statements go further than the data. Pauli violation is stated for all the superconductors, but SC4 has no in-plane-field data. The description of the zero-field state as two independent surface superconductors coupled by tunneling is offered on "energetic considerations" for which no numbers are given and no coupling measurement exists. In the Discussion, an anomalous Hall signal without hysteresis at 6-8 K is turned into a near-order-of-magnitude rise in a critical temperature that was not measured.

**In plain language.** Very thin stacks of carbon sheets were cooled and tuned with two voltages. Electrons gathered on the top and bottom faces, became magnetic in places, and superconducted in narrow ranges. Those observations are convincing. Some of the broader conclusions drawn from them still need a measurement or a calculation.

## 2. What the paper establishes

- Surface-localized states are detected by gate-resolved capacitance, with regions and symmetry as expected (A-01), single-gate tracking (A-05) and local negative compressibility (A-06).
- A valley-polarized, quarter-metal-like state with hysteretic anomalous Hall effect (B-01), and broad spin-polarized regions whose boundaries move with both field directions and whose onset is at finite doping (B-02, B-05, B-07).
- Several superconducting pockets with temperature onset, critical current and millitesla critical fields (C-01), tracking single surfaces (C-02, D-01), on the unpolarized side of spin transitions (C-09, C-10), with low T_c (C-05, E-07).
- SC1 exceeds the Pauli field at least about fivefold (C-06) and its domain grows with in-plane field (C-03, C-04).
- Superconductivity continues to D = 0, merging into one domain tuned by total density with a simultaneous magnetization step (D-02, D-04, D-05); the sources opened show no earlier report of this (D-03).
- The Pauli violation is consistent with spin-triplet pairing, as worded (E-01). The general comparison with thinner multilayers (E-03) and the surface states of the infinite-layer limit (F-01) are sound, as is the citation on finite residual resistance (C-11).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Pauli violation is stated for all superconductors but not tested for SC4 (C-08)

SC1 (Fig. 3d), SC2 and SC3 (Fig. S6d,e) survive in-plane fields of about 5 to 12 times 1.86 T_c. Fig. S7, the only characterization of SC4, has no in-plane-field data. The abstract's "these superconductors" should be limited to SC1-SC3, or SC4 measured against B∥. One pocket in trilayer graphene is Pauli limited [C-006], so SC4 cannot be assumed to behave like the others.

#### I-2: The two-superconductor, tunnel-coupled picture at D = 0 is not quantified (D-06)

The abstract says energetic considerations suggest it. Page 8 argues that interactions are stronger within a surface than between surfaces and that the two bands are nearly degenerate. No inter-surface splitting or coupling energy is compared with the gap, and no inter-surface measurement is made. The band structure of Fig. 1a (p. 3), nearly degenerate at D = 0, suggests weak mixing but cannot resolve a splitting on the scale of the gap. A single condensate in hybridized surface states would give the same transport. The evidence supports surface-weighted carriers on both faces and makes the coupled picture a reasonable hypothesis. A calculated splitting at the pairing momentum, or surface-contacted critical-current data (which the paper proposes), would decide it.

## 4. Minor and cosmetic points

- E-06: An 8 K Hall non-linearity is presented as a critical temperature. Fig. 2c shows hysteresis at 20 mK and S-shaped, non-hysteretic curves at 6 and 8 K, each at a different (n, D) point. The cited 1-3 K for bilayer and trilayer graphene are the temperatures at which the hysteretic step vanishes, and that work also reports isospin fluctuations far above them [C-002]. The Discussion's "near-order-of-magnitude enhancement in the critical temperature" therefore compares unlike quantities; calling it an anomalous Hall onset, as the sentence before does, keeps the outlook on optical probes.
- C-07: The Fig. 3 caption gives B_p ≈ 140 mT and "at least a factor of 7". With the paper's B_p = 1.86 T_c and T_c = 100 mK, B_p = 186 mT and the factor is 5.4, as the body text says.
- A-02: C_sym = 2c in the dual-surface region defines c (p. 9), so "nearly all" states on the surfaces is not measured by it.
- A-03: c0/c ≈ 13.3 moves to 11.5 or 15.7 for a ±0.01 change in C_sym/c, and ε⊥ ≈ 16.6 cannot be checked without the hBN thickness. A-04: its attribution to remote bands is not calculated.
- B-03: 5×10^12 μB/cm² gives 515 nT for one magnetization, but Fig. 2e plots a difference of two polarities, which would halve the estimate.
- B-04: "precisely" relies partly on overlaying two devices at different temperatures.
- B-06: "tantamount" is stronger than approximate agreement with a model at one interaction strength. B-08, B-09: the 8 K signal is a non-linear Hall response; a Curie temperature and its mechanism are not determined.
- D-07: Ideal bulk rhombohedral graphite is a semimetal at large N [C-004, C-005]; the bulk is gapped only at finite thickness.
- E-02: the μ* argument is a heuristic. E-04: "insulating symmetry breaking phases" lack temperature dependence. E-05: Δn ≈ 1.2×10^13 cm^-2 assumes four equal flavours. E-08: the isotope-effect analogy rests on an undetermined magnetic temperature.
- F-02, F-03: reference 3 studied films up to about 50 layers, with gate maps to 16.5 nm and transport down to a few kelvin; the millikelvin correlated phase diagram was not mapped there [C-003].
- F-04: no like-for-like DOS values for thinner layers are given.
- Reporting: no data statement; device not labelled in Figs. 3, S6, S7; no superconductivity reported for a second device.

## 6. References

The reference on the finite residual resistance [20] and the comparison with trilayer superconductivity [6] support their use, as do the theory references for surface states [24, 25]. The 1-3 K benchmark [16] is correct but defined differently from the value compared with it. The summary of the early thick-film work [3] understates its thickness range. Reference [21] resolves to an arXiv record whose later version has a new title and first-listed author. Reference [5] carries a published correction to author affiliations [C-014]; no claim depends on it. Reference [21] was read in its first arXiv version [C-013]. Preprint versions were read for [3], [6], [16], [24] and [25].

## 7. Methods

- Capacitance: contrasts between regions are solid; absolute values depend on large subtracted offsets and on c taken from the data.
- Magnetometry: the polarity-difference scheme and field-motion checks are good practice; the magnetization conversion needs its convention.
- Transport: the usual superconductivity criteria are shown for the pockets, except dV/dI and B⊥ at D = 0; excitation currents and electron temperature are not stated.
- Replication: labelled superconducting data come from one device.
- Modelling: adequate qualitative support.
- Availability: no statement.

## 8. What would settle the open questions

1. R_xx of SC4 against B∥ with its zero-field T_c (I-1).
2. Inter-surface splitting against the gap at D = 0, or surface-contacted critical current (I-2).
3. Hall hysteresis against temperature at one gate point (E-06).
4. dV/dI against B⊥ at D = 0.
5. c from hBN thickness with offset uncertainties.
6. Reproduction of the superconductivity in a second device.

No Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: surface states detected by capacitance | established |
| B-01: valley-polarized quarter-metal-like state | established |
| B-02: broad regimes of spontaneous spin polarization | established |
| C-01: several single-surface superconducting states | established |
| C-08: the superconductors strongly violate the Pauli limit | established in part |
| C-09: they sit on the unpolarized side of spin transitions | established |
| D-02: superconductivity persists to D = 0 | established |
| D-03: this differs from previous multilayer studies | established |
| D-06: two independent surface superconductors coupled by tunneling | established in part |
| E-01: consistent with spin-triplet, valley-singlet pairing | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Surface states detected by layer-resolved capacitance | 2 | Supported | none | High |
| A-02 | Nearly all states are on the surfaces at low density | 2 | Partially Supported | Minor | Medium |
| A-03 | Graphite capacitance ratio and dielectric constant | 2 | Cannot Evaluate | Minor | High |
| A-04 | Enhanced dielectric constant attributed to remote bands | 2 | Unsupported | Minor | Medium |
| A-05 | Single-gate tracking from surface screening | 1 | Supported | none | High |
| A-06 | Negative compressibility at sharp features | 1 | Supported | none | Medium |
| B-01 | Valley-polarized quarter-metal-like state | 2 | Supported | none | High |
| B-02 | Broad regimes of spontaneous spin polarization | 2 | Supported | none | Medium |
| B-03 | Magnetization estimate from the fringe field | 2 | Partially Supported | Minor | Medium |
| B-04 | Superconductivity coincides with onset of spin polarization | 2 | Partially Supported | Minor | Medium |
| B-05 | Spin-polarized phases favoured by field | 1 | Supported | none | High |
| B-06 | Agreement with Hartree-Fock shows DOS-driven magnetism | 2 | Partially Supported | Minor | Medium |
| B-07 | Onset of spin polarization lies at finite doping | 1 | Supported | none | High |
| B-08 | Anomalous Hall signal to 8 K, above thinner layers | 2 | Partially Supported | Minor | High |
| B-09 | High Curie temperature from flat-band degeneracy | 2 | Unsupported | Minor | Medium |
| C-01 | Several superconducting states | 2 | Supported | none | Medium |
| C-02 | SC1 tied to a transition on a single surface | 2 | Supported | none | High |
| C-03 | In-plane field enlarges the SC1 domain | 2 | Supported | none | High |
| C-04 | Low-resistance state persists into the single-surface regime | 1 | Supported | none | Medium |
| C-05 | Critical temperature at most about 100 mK | 1 | Supported | none | High |
| C-06 | SC1 exceeds the Pauli limit at least fivefold | 2 | Supported | none | High |
| C-07 | Caption: Pauli field 140 mT exceeded sevenfold | 1 | Contradicted | Minor | High |
| C-08 | All the superconductors violate the Pauli limit | 2 | Partially Supported | Major | High |
| C-09 | Pockets sit on the unpolarized side of spin transitions | 2 | Supported | none | Medium |
| C-10 | SC1 emerges from an unpolarized normal state | 2 | Supported | none | High |
| C-11 | Finite resistance reported in other thick devices | 1 | Supported | none | High |
| D-01 | SC2 and SC3 on opposite surfaces | 2 | Supported | none | High |
| D-02 | Superconductivity persists to D = 0 | 2 | Supported | none | Medium |
| D-03 | Differs from previous multilayer studies | 2 | Supported | none | Medium |
| D-04 | Merged domain tuned by total density | 2 | Supported | none | High |
| D-05 | Simultaneous spin onset on both surfaces at D = 0 | 2 | Supported | none | Medium |
| D-06 | Two independent superconductors coupled by tunneling | 3 | Partially Supported | Major | Medium |
| D-07 | Bulk rhombohedral graphite is insulating at large N | 2 | Contradicted | Minor | High |
| E-01 | Pauli violation consistent with spin-triplet, valley-singlet pairing | 2 | Supported | none | Medium |
| E-02 | Weaker Coulomb repulsion in the triplet channel | 2 | Partially Supported | Minor | Low |
| E-03 | Similar phenomenology to thinner multilayers | 1 | Supported | none | High |
| E-04 | hBN alignment induces insulating symmetry-breaking phases | 2 | Partially Supported | Minor | Medium |
| E-05 | R13G approaches the flat-band density bound | 2 | Partially Supported | Minor | Medium |
| E-06 | Near order-of-magnitude rise in the critical temperature | 2 | Partially Supported | Minor | High |
| E-07 | Superconducting Tc comparable to other systems | 1 | Supported | none | High |
| E-08 | Decoupled temperature scales suggest an isotope effect analogue | 2 | Unsupported | Minor | Medium |
| F-01 | Surface states survive at infinite thickness | 1 | Supported | none | High |
| F-02 | Earlier work on 10 and 20 layers | 1 | Partially Supported | Minor | Medium |
| F-03 | Thicker layers have not been explored at low temperature | 2 | Partially Supported | Minor | Medium |
| F-04 | Peak DOS comparable to thinner multilayers | 2 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kumar et al., Superconductivity from dual-surface carriers in rhombohedral graphene (2025) | full_text | corrected |
| C-002 | Holleis et al., Fluctuating magnetism and Pomeranchuk effect in multilayer graphene, Nature 640, 355 (2025) | full_text | confirmed |
| C-003 | Shi et al., Electronic phase separation in multilayer rhombohedral graphite, Nature 584, 210 (2020) | full_text | corrected |
| C-004 | Heikkilä and Volovik, Dimensional crossover in topological matter, JETP Letters 93, 59 (2011) | full_text | confirmed |
| C-005 | Xiao et al., Density functional investigation of rhombohedral stacks of graphene, Phys. Rev. B 84, 165404 (2011) | full_text | corrected |
| C-006 | Zhou et al., Superconductivity in rhombohedral trilayer graphene, Nature 598, 434 (2021) | full_text | confirmed |
| C-007 | Zhou et al., Isospin magnetism and spin-polarized superconductivity in Bernal bilayer graphene, Science 375, 774 (2022) | full_text | confirmed |
| C-008 | Yang et al., Magnetic Field-Enhanced Graphene Superconductivity with Record Pauli-Limit Violation (2025) | full_text | confirmed |
| C-009 | Deng et al., Superconductivity and Ferroelectric Orbital Magnetism in Semimetallic Rhombohedral Hexalayer Graphene (2025) | full_text | confirmed |
| C-010 | Krötzsch et al., Surface-Selective Probe of Spin-Triplet Superconductivity in Rhombohedral Graphene (2026) | abstract | confirmed |
| C-011 | Pamuk, Baima, Mauri and Calandra, Magnetic gap opening in rhombohedral-stacked multilayer graphene from first principles, Phys. Rev. B 95, 075422 (2017) | full_text | confirmed |
| C-012 | Kumar et al., Pervasive spin-triplet superconductivity in rhombohedral graphene (2025) | abstract | confirmed |
| C-013 | Morissette et al., Superconductivity, anomalous Hall effect, and stripe order in rhombohedral hexalayer graphene (2025) | full_text | confirmed |
| C-014 | Zhou et al., Author Correction: Half- and quarter-metals in rhombohedral trilayer graphene, Nature (2021) | full_text | confirmed |

## Appendix C: Limits of this review

- Raw data and code are not available; all readings are from the figures.
- Preprint versions only for [3], [6], [16], [24], [25] and the Bernal bilayer paper [7] (OSTI manuscript).
- Several sources were searched for the statements used and read in the relevant passages rather than cover to cover.
- Most background references were not checked.
- The search for earlier reports of zero-displacement-field superconductivity was limited to the cited works and one web search.
- Citation verification is all: every outside source relied on was opened. C-010 and C-012 were read only at their abstracts and opening pages, and only the abstract-level statement is used.
