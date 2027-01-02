# Review of "Giant anomalous Hall effect and topological Hall effect above Room-temperature in the quasi-kagome Weyl ferromagnet Fe2Ge"

| | |
|---|---|
| Paper | arXiv:2612.32012v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Hall and magnetization measurements on Fe2Ge crystals. A large anomalous Hall effect up to 320 K is established, with about 500 Ω⁻¹cm⁻¹ for field along c, and so is a hard c axis. The topological Hall effect is a residual of a decomposition that cannot be repeated from the text, and no measurement shows the proposed noncoplanar spin texture. The "quasi-kagome" lattice of the title does not follow from the stated structure type. The most consequential findings are that the proposed spin texture is not shown and that the title's lattice label does not follow. Behind them, the paper's own data sets disagree (in-plane magnetization, in-plane-field resistivity and Hall values).

**In plain language.** The crystals do produce a large sideways voltage in a magnetic field, even above room temperature. The paper attributes part of it to a twisted pattern of atomic magnets, but nothing measured shows that pattern, and ordinary causes were not ruled out. Several numbers disagree between figures and text.

## 2. What the paper establishes

- A large anomalous Hall effect to 320 K in two geometries (C-01), about 500 Ω⁻¹cm⁻¹ for B//c at 320 K (C-02; recomputes from Figs. 1d and 2e), and a trend with temperature in the B//ab data (C-06).
- Ferromagnetism at 320 K (B-04) and easy-plane anisotropy (B-07): the 3.5 T c-axis saturation field far exceeds the demagnetizing limit of about 0.57 T.
- For B//c, ρA linear in ρxx² with slope near 525 Ω⁻¹cm⁻¹ (D-03); this is an intrinsic-plus-side-jump term.
- A low-field Hall anomaly visible in the raw 2 K data (F-03 describes its field range).
- The symmetry argument that σxy vanishes for moments along y (E-02); the composition and lattice constant c (A-01, A-04). Raw total Hall resistivity is shown at all temperatures.

## 3. Main problems

### 3.1 Critical

#### I-1: The lattice is not shown to be quasi-kagome (A-02)

Fe atoms are said to form a quasi-kagome lattice in the ab plane (title, abstract, p. 3). In the Ni2In-type structure (drawn in Fig. 1a; reported for this phase [C-001, abstract only]), the z = 0 and 1/2 layers are Fe-only triangular lattices and the z = 1/4 and 3/4 layers are mixed Fe–Ge honeycombs [C-012]. Projected onto ab, Fe fills all sites of a triangular lattice, so there is no vacancy pattern that makes a kagome net. The net drawn in Fig. 1a passes through Fe and Ge at different heights. The paper could mean only a kagome-like net picked out in projection; in that sense the label is undefined. It gives no refined positions; a refinement showing a kagome layer would settle it. The Hall data do not depend on this label, but the title's framing does.

#### I-2: The topological Hall mechanism is not established (F-08)

The abstract says the measurements "suggest that the THE arises from the field-induced noncoplanar spin texture". No probe of the spin structure is reported. The phase diagram of Fig. 6c is a plot of the residual itself and Fig. 6d is a schematic. The same kinds of Hall anomaly come from two anomalous Hall channels or inhomogeneity [C-010, C-011]. The size is not impossible: 0.35 µΩ cm with R0 ≈ 0.028 µΩ cm/T (2 K value) needs an emergent field of about 13 T at unit polarization, a texture period of roughly 18 nm (reviewer's order-of-magnitude estimate), which Lorentz TEM or SANS could detect.

### 3.2 Major

#### I-3: The topological Hall signal and its size depend on an unshown decomposition (F-01, F-02)

ρA is "estimated" from M(H) with the procedure only in Fig. S2, which was not available. Whether M and ρxy come from the same specimen is not said. A demagnetizing-factor difference of 0.2 between the two specimens would produce about 0.04 µΩ cm at 0.7 T and 320 K, an eighth of the signal (reviewer's estimate, linear in the assumed difference), so this cause alone is unlikely to explain it all; two-channel AHE and the ρA formula are the larger unknowns. The 2 K anomaly is in the raw data (Fig. 2c) and stands as a Hall anomaly; the room-temperature value is model-dependent. The c-axis residual is also not monotonic in temperature (about 0.37 at intermediate T, 0.34 at 320 K).

#### I-4: Magnetization values disagree between figures (B-06)

At 2 K the in-plane saturation is about 1.50 µB/f.u. in Fig. 3a and 2.11 in Fig. 6a, with saturation near 0.9 T against below 0.2 T. The text gives 1.77. Prior bulk Fe1.67Ge has 1.59 µB per Fe [C-001, abstract only], against 0.89 per Fe here; the compositions differ, so this is a flag to explain.

![In-plane magnetization in Fig. 3a (top) and Fig. 6a,b (bottom)](figures/inplane_magnetization.png)

*Compare the green B//ab curves below with the 2 K and 300 K curves above: saturation value and field differ. From Figs. 3a and 6a,b of Ma et al., arXiv:2612.32012v1; CC BY 4.0; cropped and stacked.*

#### I-5: The in-plane-field scaling result does not match the paper's other data (D-02, D-04)

Fig. 4d uses resistivities of 48-93 µΩ cm for B//ab, while Fig. 1d shows 38-78 for I//c, and its low-temperature Hall values match total ρ⊥ rather than ρA of Fig. 3c. With Figs. 1d and 3c the slope is still about 210-230, close to 201.52, but σ at 2 K becomes about 478 (not 370), so the stated anisotropy depends on which inputs are used. The points also bend off the line at high temperature, where M has fallen by 30%.

#### I-6: Intrinsic origin is supported in part (D-01, D-05)

For B//c a ρ²-type term dominates. It includes side-jump. For B//ab, by the paper's own numbers, the slope is only 54% of the 2 K value. The nodal-line attribution depends on the calculation (I-7).

#### I-7: The calculations do not match the measured state (E-03, E-04, E-05, E-06)

The computed σxy = 228 Ω⁻¹cm⁻¹ is 44% of the measured value of the same component (523; it is near the 201.5 of the other geometry), and is computed with moments 65° from c, while the measured state is saturated along c. The 25° angle is said to be inferred from an anisotropy ratio that is never shown. Page 13 says the ground state is in the xy plane; page 16 says it is canted. Weyl points are found for one assumed angle and U, with no energies given.

#### I-8: Comparisons with other materials are not supported as written (C-04, F-09)

Fig. 4b does not map bars to sources or temperatures, and Fe5Sn3 exceeds Fe2Ge in it. [48] and [49] are general theory, cited as kagome materials with room-temperature AHE; [50] reports no AHC value in the text opened. No topological Hall values of other materials are given at all.

#### I-9: Frustration is asserted, not shown (F-07)

The proposed asynchronous spin rotation rests on magnetic frustration, for which there is no exchange estimate or simulation; the phase is a ferromagnet with high Tc.

## 4. Minor and cosmetic points

- B-01: text gives 37.94 µΩ cm at 320 K; Fig. 1d shows about 65 and 78.
- B-02, B-03: "sole electron-electron scattering" and the phonon assignment are not tested.
- A-03: residual resistivity ratio about 2. B-05: no hysteresis loop is visible.
- C-03, C-05: trend and saturation-field wording holds for one geometry or one figure only.
- E-01: no energies given. F-04: low-field bend is near 0.4 T, and saturation at 300 K near 2.7 T.
- F-05: bond DMI is allowed, but no uniform chiral DMI in a centrosymmetric crystal.
- F-06: the neutron source [29] could not be read. G-02: real-space part of the outlook depends on I-2.
- Ref. [38] is PBEsol, cited for PBE.

## 6. References

[30], [33], [35], [47] support their use. [14] and [60] support in part. [48], [49] do not support the use as kagome room-temperature examples, and [50] gives no AHC value. [29] could not be read. Other references were not checked.

## 7. Methods

Sound: oriented crystals checked by XRD and TEM; Hall and magnetization in two geometries over 2-320 K with raw Hall curves shown; easy-plane conclusion. Gaps: no uncertainties, dimensions or sample count; unshown Hall decomposition; inconsistent in-plane data; one assumed calculation state; data on request only.

## 8. What would settle the open questions

1. M(H) and ρxy(B) on the same weighed specimen, antisymmetrized, with the ρA formula, plus minor loops for two-channel AHE (smallest set for I-2, with item 2).
2. Direct detection of the spin texture (SANS or Lorentz TEM near 0.7 T at 300 K).
3. Atomic positions from refinement (resolves I-1).
4. One table of ρxx, ρzz, ρA and M for both specimens; explanation of Fig. 3a against Fig. 6.
5. σ calculated for M along c and in plane, with U and E_F scans.
6. A sourced table for the material comparisons.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: quasi-kagome Fe lattice | contradicted |
| C-01: AHE above room temperature | established |
| C-02: AHC 501.56 at 320 K | established |
| C-04: AHC above most kagome magnets | established in part |
| D-05: intrinsic, nodal-line origin | established in part |
| E-06: Weyl semimetal | established in part |
| F-01: THE above room temperature | established in part |
| F-02: 0.34 µΩ cm at 320 K | established in part |
| F-08: noncoplanar-texture mechanism | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | structure and lattice | 1 | Supported | none | Medium |
| A-02 | quasi-kagome Fe lattice | 2 | Contradicted | Critical | Medium |
| A-03 | crystal quality | 1 | Partially Supported | Minor | Medium |
| A-04 | composition | 1 | Supported | none | Medium |
| B-01 | stated resistivity values | 1 | Contradicted | Minor | High |
| B-02 | Fermi-liquid scattering | 2 | Unsupported | Minor | Medium |
| B-03 | phonon-dominated regime | 1 | Partially Supported | Minor | Medium |
| B-04 | high Curie temperature | 1 | Supported | none | High |
| B-05 | hysteresis loops | 1 | Unsupported | Minor | Medium |
| B-06 | saturation magnetization | 2 | Partially Supported | Major | Medium |
| B-07 | easy-plane anisotropy | 2 | Supported | none | High |
| C-01 | AHE above room temperature | 2 | Supported | none | High |
| C-02 | AHC at 320 K | 2 | Supported | none | Medium |
| C-03 | temperature trend | 1 | Partially Supported | Minor | High |
| C-04 | comparison with kagome magnets | 2 | Partially Supported | Major | Medium |
| C-05 | orientation-dependent saturation | 1 | Partially Supported | Minor | High |
| C-06 | in-plane-field trends | 1 | Supported | none | Medium |
| D-01 | intrinsic regime from σ–σ plot | 2 | Partially Supported | Major | High |
| D-02 | scaling linearity | 2 | Partially Supported | Major | High |
| D-03 | c-axis intrinsic AHC | 2 | Supported | none | Medium |
| D-04 | in-plane intrinsic AHC | 2 | Partially Supported | Major | Medium |
| D-05 | intrinsic nodal-line origin | 2 | Partially Supported | Major | Medium |
| E-01 | easy-plane ground state | 1 | Cannot Evaluate | Minor | Medium |
| E-02 | symmetry constraint | 1 | Supported | none | High |
| E-03 | canting angle from anisotropy | 2 | Unsupported | Major | High |
| E-04 | canted ground state | 2 | Contradicted | Major | Medium |
| E-05 | calculated against measured AHC | 2 | Contradicted | Major | Medium |
| E-06 | Weyl ferromagnet | 2 | Partially Supported | Major | Medium |
| F-01 | topological Hall effect observed | 2 | Partially Supported | Major | Medium |
| F-02 | topological Hall magnitude | 2 | Partially Supported | Major | Medium |
| F-03 | field range of the residual | 1 | Supported | none | High |
| F-04 | spin reorientation from M(H) | 2 | Partially Supported | Minor | Medium |
| F-05 | DMI allowed on Fe–Ge–Fe paths | 1 | Partially Supported | Minor | Medium |
| F-06 | neutron support | 1 | Cannot Evaluate | Minor | Low |
| F-07 | frustration drives the texture | 3 | Unsupported | Major | Medium |
| F-08 | topological Hall mechanism | 3 | Unsupported | Critical | Medium |
| F-09 | topological Hall record | 2 | Unsupported | Major | High |
| G-01 | first bulk transport study | 1 | Supported | none | Low |
| G-02 | platform for devices | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yasukochi 1961 | abstract | confirmed |
| C-002 | Forbes 2022 | full_text | confirmed |
| C-003 | Li 2020 (Fe5Sn3) | full_text | confirmed |
| C-004 | Belbase 2023 | full_text | confirmed |
| C-005 | Liu 2020 | full_text | confirmed |
| C-006 | Onoda 2008 | full_text | confirmed |
| C-007 | Nagaosa 2010 | full_text | confirmed |
| C-008 | Li 2021 (YMn6Sn6) | full_text | confirmed |
| C-009 | Tian 2009 | full_text | confirmed |
| C-010 | Kimbell 2022 | full_text | confirmed |
| C-011 | Gerber 2018 | full_text | confirmed |
| C-012 | AFLOW prototype library 2017 | full_text | confirmed |
| C-013 | Perdew 2008 (PBEsol) | full_text | confirmed |
| C-015 | Adelson and Austin 1965 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Material (Figs. S1, S2, symmetry analysis, other canting angles) was not available.
- [29] was not read; [30] was read as an abstract only. Several sources were read as arXiv versions.
- Fig. 4b values other than Fe2Ge were mostly not checked; most background references were not checked.
- Values read from plots carry the reading uncertainties stated in the extraction.
- The DFT results were not reproduced.
