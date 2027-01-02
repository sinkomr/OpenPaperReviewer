# Review of "Robust Antiferromagnetic Ordering above 500 K in a Family of Bilayer van der Waals Materials"

| | |
|---|---|
| Paper | arXiv:2611.20133v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Supplementary material was not available.

## 1. Summary
The paper presents Sr3Fe2O5X2 (X = F, Cl, Br) as cleavable layered antiferromagnets ordering above 500 K, with a record 580 K for F. Antiferromagnetic order in the Br compound at room temperature, the lattice structure trend, centimetre Cl crystals, atomic imaging of the Br bilayers and gaps near 2 eV are supported; Cl ordering near 545 K agrees with earlier independent work. The F results are much weaker: its O/F content is not measured and its 580 K rests on one broad susceptibility minimum. The susceptibility data also disagree among themselves for Cl and Br, the plotted AFM step is about 3.75 nm rather than one unit cell, and isotropic exchange constants cannot by themselves give a monolayer ordering temperature.

**In plain language.** The authors make three related iron materials and say they stay magnetically ordered far above room temperature. That looks likely for two of them, one of which was already known. The headline "record" for the fluorine version rests on indirect evidence from a sample whose exact chemical make-up was not checked. The claim that a single atomic block would keep the order is a calculation that leaves out an ingredient it needs.

## 2. What the paper establishes
- Crystals: Cl up to about 20 mm and Br about 5 mm (A-01, A-02).
- I4/mmm structure with a and c rising from F to Br, and non-monotonic in-bilayer geometry (A-03, A-07).
- Atomically resolved bilayers and halide gap in Br (B-01).
- Magnetic Bragg peaks with k = (1/2,1/2,0) in Br at 4 and 300 K (C-07); Cl TN consistent with the Moessbauer value of 545 K (C-03); short-range correlations offered with suitable hedging (C-10).
- Optical gaps that agree between methods to about 0.1-0.2 eV and fall slightly from F to Cl/Br; an ARPES lower bound for Br (D-02, D-03, D-05).
- Within DFT, J1 and J2 dominate and change little on thinning; halogen states lie below the O p band top (E-01, E-03, E-07, E-08).

## 3. Main problems

### 3.1 Critical
None.

### 3.2 Major

#### I-1: The F compound: composition and Néel temperature are not established (C-02, A-05)
Powder XRD cannot separate O from F, and no other composition or valence probe is reported (Methods p. 12). The related oxyfluoride made by fluorination had x = 0.44 and TN = 390 K (C-004, abstract). The only magnetic-transition evidence is a broad chi(T) minimum labelled 580(6) K with a steep rise above 650 K (Fig. 3a). Moessbauer or neutron data against temperature, fluorine analysis, and XRD before and after heating would resolve it.

#### I-2: The record claim holds at most for van der Waals materials, and tentatively (F-01)
Layered-perovskite Fe3+ antiferromagnets with TN of 660 K and 735 K are cited in full-text literature (C-002). The paper's body restricts the claim to vdW materials; even that depends on I-1.

#### I-3: Family-wide magnetic statements go beyond the data (C-01, C-04)
Neutron data exist for Br only. F has no order-sensitive measurement, yet the text says the G-type structure is revealed for the family. Cl has prior independent support (C-001).

#### I-4: Susceptibility data are inconsistent and the TN criterion is indirect (C-05, C-06)
At 400 K, chi from Fig. 3b,c (3.55 and 2.92 x10^-3 emu/mol/Oe) exceeds M/H from Fig. 3e,f (2.68 and 2.30), while F agrees (2.68 both ways). Crystals give 2.05 (Cl) and 3.93 (Br). The crystal-powder mismatch alone is Minor (C-06), since feature temperatures agree. chi rises on cooling below the assigned TN, so another contribution shapes the minima; prior work ascribes such a rise to defect spins and finds TN hard to fix from magnetisation alone (C-001). For Cl (Moessbauer) and Br (neutrons) there is independent support; for F there is none. An antiferromagnet's transition is normally located from d(chi T)/dT (C-006, abstract).

#### I-5: The AFM step is not one unit cell (B-02)
The dashed lines labelled "3 nm" in Fig. 1d are 3.75 ± 0.15 nm apart on the plotted axis, about three bilayers (c = 2.54 nm, bilayer 1.27 nm). A substrate offset could account for part of this; steps between terraces would decide. Single-unit-cell exfoliation of the Cl compound was reported earlier (C-001) and is not mentioned.

#### I-6: Monolayer ordering is not established by the calculation (E-04)
A 2D isotropic Heisenberg model with finite-range exchange has no antiferromagnetic order at T > 0 (C-005, abstract). Table 2 has no anisotropy term; SI Note 4, which may describe the method, was not available. What stands is that the computed couplings stay strong in thin slabs.

## 4. Minor and cosmetic points
- Table 1 vdW gaps for F and Cl (1.652, 2.132 A) should be about 1.91 and 2.25 A from the paper's own c, Fe-O1 and Fe-X; Br is consistent (A-06).
- "Both optical and electronic bandgaps larger than 2 eV": several optical values are 1.78-1.98 eV and ARPES covers Br only (D-01).
- "F2 and Br2 display a further increase": Br TN falls in Table 2, and the preceding sentence swaps the bulk Cl and Br values (E-05).
- Bulk lattice constants are DFT inputs, so their agreement with experiment is not a test (E-02).
- The five-fold rise from Sr3Fe2O7 is mainly the Fe4+ to Fe3+ change: Sr3Fe2O6 already orders near 550 K (C-003) (E-06).
- F-disorder sensitivity is inferred across different compositions (C-11).
- DASF index 0.29 for F is omitted from the text (D-04). Linear M(H) does not show antiferromagnetism (C-09). Moment angle lacks an uncertainty and symmetry discussion (C-08). Phase purity is not quantified (A-04). Cleavage is not shown for F (B-03). Device and flake statements are untested (F-02).
- The d-d discussion cites Figs. 6(a,d,g) where Fig. 5 panels are meant (E-09).
- Outside the claims: Fig. 5j points differ by up to about 0.05 eV from the panel labels.

## 6. References
May et al. (C-001) supports the Cl TN and reports a smaller moment angle (9.1 deg). Peets et al. (C-003) supports the parent TN and also gives the Sr3Fe2O6 value the discussion omits. Tsujimoto et al. 2011 (C-004, abstract) supports 390 K for a different composition. Knee et al. 2004 (C-009), Ackerman 1991 (C-010) and Hancock et al. 2012 (C-011) could not be read; nothing negative rests on them.

## 7. Methods
Crystal growth, imaging and cross-checked optical analyses are sound. Gaps: F composition; refinement statistics; magnetometry background and consistency; neutron coverage (Br only); spin-model anisotropy and convention; data availability.

## 8. What would settle the open questions
1. Moessbauer or neutron measurements on the F powder against temperature, with fluorine analysis (I-1, I-2, I-3).
2. Repeat chi(T) and M(H) with background subtraction on the same samples, and analyse d(chi T)/dT (I-4).
3. Terrace-to-terrace AFM steps on several flakes (I-5).
4. Anisotropy from DFT with spin-orbit coupling and a 2D-capable TN calculation (I-6).

There are no Critical findings; items 1 and 2 address the largest ones.

## 9. Assessment of the headline claims
| Headline claim | Assessment |
|---|---|
| A-01: centimetre-scale Cl crystals | established |
| B-01: vdW gap resolved in Br | established |
| C-01: family orders above 500 K | established in part |
| C-02: F compound TN about 580 K | established in part |
| C-04: G-type structure and TN determined | established in part |
| E-01: J1, J2 responsible for high TN | established |
| E-04: order persists at the monolayer | established in part |
| F-01: highest TN among layered antiferromagnets | established in part |

## Appendix A: Verdict for every claim
| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Centimetre-scale crystals | 1 | Supported | none | High |
| A-02 | Br crystals by a modified flux route | 1 | Supported | none | High |
| A-03 | Tetragonal I4/mmm and lattice trend | 1 | Supported | none | High |
| A-04 | Phase purity | 2 | Partially Supported | Minor | Medium |
| A-05 | Apical halide ordering from XRD | 2 | Partially Supported | Major | High |
| A-06 | Table 1 van der Waals gaps | 1 | Contradicted | Minor | High |
| A-07 | Non-monotonic in-bilayer geometry | 1 | Supported | none | Medium |
| B-01 | Atomic-resolution vdW gap in Br | 2 | Supported | none | Medium |
| B-02 | One-unit-cell flakes | 2 | Partially Supported | Major | Medium |
| B-03 | Easy cleavage | 2 | Partially Supported | Minor | High |
| C-01 | Family orders above 500 K | 2 | Partially Supported | Major | Medium |
| C-02 | TN of the F compound is 580 K | 3 | Partially Supported | Major | Medium |
| C-03 | Cl TN agrees with Mössbauer | 1 | Supported | none | High |
| C-04 | G-type structure and TN determined for the family | 2 | Partially Supported | Major | High |
| C-05 | Susceptibility minima mark TN | 2 | Partially Supported | Major | Medium |
| C-06 | Crystals behave like powders | 2 | Partially Supported | Minor | High |
| C-07 | Neutron magnetic peaks and k | 2 | Supported | none | Medium |
| C-08 | Moment direction and size | 2 | Partially Supported | Minor | Medium |
| C-09 | Linear M(H) confirms AFM | 1 | Partially Supported | Minor | High |
| C-10 | Short-range correlations above TN | 1 | Supported | none | Medium |
| C-11 | F-disorder sensitivity | 2 | Unsupported | Minor | Medium |
| D-01 | Semiconducting with gaps above 2 eV | 1 | Contradicted | Minor | High |
| D-02 | ARPES lower bound for Br | 2 | Supported | none | Medium |
| D-03 | Tauc and DASF agree | 1 | Supported | none | High |
| D-04 | DASF index indicates direct gap | 2 | Partially Supported | Minor | Medium |
| D-05 | Gap trend | 1 | Supported | none | High |
| E-01 | J1 and J2 dominate | 2 | Supported | none | Medium |
| E-02 | Computed TN and properties match experiment | 2 | Partially Supported | Minor | High |
| E-03 | Exchange and properties barely change on thinning | 2 | Supported | none | Medium |
| E-04 | Order persists or strengthens at the monolayer | 3 | Partially Supported | Major | Medium |
| E-05 | F and Br TN increase when thinned | 2 | Contradicted | Minor | High |
| E-06 | Halide substitution explains five-fold TN rise | 2 | Partially Supported | Minor | High |
| E-07 | Halogen states and constant gap | 1 | Supported | none | Medium |
| E-08 | Indirect gap, small offset | 1 | Supported | none | Medium |
| E-09 | d-d absorption and Laporte relaxation | 1 | Partially Supported | Cosmetic | Medium |
| F-01 | Highest TN among layered antiferromagnets | 3 | Partially Supported | Major | Medium |
| F-02 | Platform for 2D magnetism and devices | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources
| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | May et al. 2025 | full_text | confirmed |
| C-002 | de Irujo-Labalde et al. 2021 | full_text | confirmed |
| C-003 | Peets et al. 2013 (arXiv) | full_text | confirmed |
| C-004 | Tsujimoto et al. 2011 | abstract | confirmed |
| C-005 | Mermin and Wagner 1966 | abstract | confirmed |
| C-006 | Fisher 1962 | abstract | confirmed |
| C-007 | Toby 2006 | abstract | confirmed |
| C-008 | Makuła et al. 2018 | metadata | unverified |
| C-009 | Knee et al. 2004 | metadata | unverified |
| C-010 | Ackerman 1991 | metadata | unverified |
| C-011 | Hancock et al. 2012 | metadata | unverified |
| C-012 | Knee and Weller 2001 (the paper's ref. [28]) | abstract | confirmed |
| C-013 | Tsujimoto et al. 2022 (the paper's ref. [34]) | metadata | unverified |

## Appendix C: Limits of this review
Supplementary figures and Notes 3-4 were not available. The published journal version was not located. C-001 was read as a repository proof and C-003 as arXiv v2. C-004 to C-007 and C-012 were read as abstracts. C-008 (band-gap method) and C-013 were checked as records only. Refs. [33]-[37] were not opened. Values read from plots carry the stated reading uncertainties; no raw data were available. No sweep of the literature for vdW antiferromagnets above 580 K was exhaustive.
