# Review of "Anisotropic metamagnetism and magnetotransport of heavy rare-earth orthorhombic single-crystal TbAlGe"

| | |
|---|---|
| Paper | arXiv:2604.26758v1 |
| Notices on the paper | none found. A published version exists (doi:10.1103/z39k-8vrq); it was not opened or compared |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, heat capacity and transport on single-crystal TbAlGe, with magnetoresistance to 41.5 T for field along a. The basic results hold: two magnetic transitions near 40 and 8 K, hysteretic metamagnetism for field along a, and further sharp, hysteretic magnetoresistance steps near 17 and 18 T. What needs narrowing is the interpretation built on them. The phase diagram has boundaries that disagree with the paper's own traces and relies above 14 T on magnetoresistance alone. The quoted electronic coefficient γ comes from magnetic heat capacity. Nothing measured bears on semimetallic or topological character. No finding is Critical: each headline claim survives in a narrower form or as written.

**In plain language.** The material does switch between several magnetic states as the temperature and a strong magnetic field are changed, and the measurements show this. Some of the map of those states is less certain than it looks. Statements that the electrons are strongly correlated or "topological" are not backed by these measurements.

## 2. What the paper establishes

- Orthorhombic Cmcm crystals (A-01, A-03), RRR about 13 (A-04).
- Two antiferromagnetic transitions near 40 and 8 K, seen in susceptibility and heat capacity and agreeing with earlier and later independent work (B-01). The highest ordering temperature among the family members checked (B-11).
- Anisotropic Curie–Weiss behavior consistent with Tb crystal-field anisotropy (B-02, B-03), and a departure from de Gennes scaling (B-10).
- Field dependence of both transitions and a further anomaly T* near 17 K at 12–14 T for B ∥ a (B-04, B-05, B-13).
- Hysteretic magnetization steps at low field and near 11 T, with no saturation at 14 T (B-06).
- Transitions above 14 T, shown by sharp hysteretic steps in magnetoresistance near 17–18 T (C-06). This is the most distinctive result.
- Resistivity anomalies and the difference between B ∥ a and B ∥ b (C-01, C-02, C-08, C-09). No earlier high-field transport study on crystals was found (D-11).

Methods done well: three crystallographic directions compared, field sweeps in both directions, and three independent probes of the zero-field transitions.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The phase diagram is less secure than drawn (D-01, C-07, D-02)

The MMT3 line in Fig. 8 follows the sharp step near 11 T at most temperatures, but at 5 and 7 K it marks where the hysteresis loop below the step closes (10.4 and 9.5 T), while the step stays at about 10.8 T in Fig. 7. One smooth T* line joins anomalies of which only the 12 and 14 T ones are clear in the plotted susceptibility; the derivatives used are not shown. A dotted line from (14 T, 24 K) to (23 T, 7 K) has no data behind it. The count of "five distinct transitions" merges two sharp features under label 4 and includes a broad feature near 25 T that is not visible in the 5 and 7 K traces. The "field-polarized" region is not demonstrated: the moment at 14 T is about 4 of 9 μB and no magnetization was measured above 14 T. Figs. 6c and 7 assign the up sweep to opposite branches between 7 and 11 T. The low-temperature boundaries near 4–6, 11 and 17–18 T remain. Resolve with a table of points (probe, criterion, sweep direction, uncertainty), derivative curves, and magnetization or torque above 14 T.

![Fig. 6c 2 K panel above the low-field part of Fig. 7 at 1.5 K, showing the sweep-direction arrows](figures/sweep_arrows.png)

*Compare the arrows (the two field scales differ): at 7–11 T the up sweep is the upper branch in the top panel and the lower branch in the bottom panel. From Figs. 6c and 7 of R. Kumar et al., arXiv:2604.26758v1; cropped and stacked, each with its own field axis.*

#### I-2: Semimetal and topology framing has no supporting measurement (D-08, D-09, D-10)

There is no Hall effect, carrier density, quantum oscillation, photoemission or band calculation. The Weyl predictions for RAlGe concern the noncentrosymmetric tetragonal members [C-005], while TbAlGe is centrosymmetric Cmcm, as the paper itself shows. A nodal-line state has been proposed for isostructural GdAlGe [C-003], so topology in TbAlGe is possible but undetermined. The sentence claiming key insight into Fermi-surface topology (D-10) should be removed or backed by data.

#### I-3: "Only for fields along a" is established to 14 T (D-05)

M(B) for b and c reaches only 2.4 and 3.4 μB at 14 T, and the 17–18 T transitions found along a lie beyond that range. The harder axes could have transitions there. Add "up to 14 T" or measure b and c at high field.

#### I-4: The "strongly first-order transition near 6 T" (D-06)

The large, sharply hysteretic magnetization step is at 11 T. Near 6 T there are small loops up to about 7 K, and no step at 10 K.

#### I-5: γ = 88 mJ/mol-K² is not an electronic coefficient (B-12)

The fit covers about 2–2.8 K, inside the ordered state, with a slope of about 0.03 J/mol-K⁴. Read as phonons that is a Debye temperature of about 60 K, some 100 times too large a T³ term. The heat capacity there is magnetic, so the intercept says nothing reliable about correlations. Subtract LuAlGe and model the magnetic and nuclear terms, or drop the statement.

## 4. Minor and cosmetic points

- GdAlGe orders at 35 K, not 30 K [C-003]; the de Gennes estimate is about 23 K, not 20 K (B-09).
- MR at 1.5 K peaks near 131 % at about 17 T; "approximately 120 % around 18 T" describes the falling edge, not the value reached (C-05).
- The 14 T T* triangle in Fig. 6a points at most to a faint slope change near 10 K, and the clear 17 K kink is unmarked (C-03).
- The statement that TbAlGe differs from other heavy RAlGe in having a strongly first-order transition has no comparison behind it; an independent study finds hysteretic metamagnetism in DyAlGe and HoAlGe too [C-002] (D-07).
- A 10 K hysteresis loop in Fig. 6c sits against "only below 10 K" (C-04).
- The 11 T step moves up only above 10 K (B-07). "Spontaneous moment" should be "moment at 14 T" (B-08).
- The entropy sign change at the χ minimum is a Maxwell-relation identity (B-14); positive −ΔS above TN1 is ordinary paramagnetism, not reorientation (B-15); magnetocaloric "significance" has no benchmark (B-16); the 20 K sign change, unlike those near TN1 and TN2, is not a phase boundary (D-04).
- First-order character at 8 K is likely but not shown here (B-17).
- Transport and magnetic data agree for TN1 and the 11 T step, not for T* or MR size (D-03).
- The frustration ratio is about 1.3 (D-12). No XRD composition is given for the EDS comparison (A-02).
- The Fig. 4a "5 T" curve disagrees with Fig. 4c by about 1.2 K; the Fig. 5 caption's 0.025 T step does not match the curves.
- Absolute resistivity is 12–15 times that of an independent crystal [C-002]; check the geometry factor.
- Refs. [46]–[51] are not cited in the text; "[12? –18]" is unresolved; Fig. 1 panel references are wrong in the text and a mentioned crystal photograph is missing; "temeprature" in the abstract.
- The introduction should say that earlier single-crystal work already reported both transitions and the low-field hysteretic metamagnetism [C-001].

## 6. References

[25] supports its use. [23] supports the transition temperatures (abstract only). [24] supports the Dirac-dispersion statement but not the 30 K used for scaling. [47] is about a different structure from TbAlGe. [39] and [40], cited for the sign of the entropy change, were not opened, and the verdicts on B-14 and B-15 rest on thermodynamics and the paper's data, not on them.

## 7. Methods

Structure identification and magnetometry are sound. The gaps are: no refined occupancies and over-precise EDS; no lattice reference for γ; no protocol for magnetocaloric isotherms; no geometry, sweep history or symmetrization detail for transport; only one-line criteria and no derivative curves for transition fields; no data statement.

## 8. What would settle the open questions

No Critical finding needs resolving. In order of value:

1. Magnetization or torque for B ∥ a above 14 T (C-07, D-01, D-02).
2. A table and derivative plot of transition points with sweep direction; explain Fig. 6c against Fig. 7 (D-01).
3. Hall effect, band calculation or quantum oscillations (D-08 to D-10).
4. High-field data for b and c (D-05).
5. LuAlGe heat capacity and entropy analysis (B-12).
6. M(B) loops at 6–8 K (D-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: two AFM transitions near 40 and 8 K | established |
| B-11: highest ordering temperature in RAlX | established |
| C-06: additional transitions above 14 T | established |
| D-01: magnetic phase diagram | established in part |
| D-05: metamagnetism only for B ∥ a | established in part |
| D-06: strongly first-order transition near 6 T | established in part |
| D-08: platform for magnetic semimetal physics | established in part |
| D-09: member of the topological RAlGe family | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | orthorhombic Cmcm phase | 1 | Supported | none | High |
| A-02 | EDS composition against XRD | 1 | Unsupported | Minor | High |
| A-03 | isosceles Tb triangles | 1 | Supported | none | High |
| A-04 | RRR and crystal quality | 1 | Supported | none | Medium |
| B-01 | two AFM transitions | 1 | Supported | none | High |
| B-02 | Curie–Weiss moment and θ sign | 1 | Supported | none | High |
| B-03 | anisotropy from θ | 1 | Supported | none | Medium |
| B-04 | field dependence of TN1, TN2 | 1 | Supported | none | Medium |
| B-05 | field-induced T* | 1 | Supported | none | Medium |
| B-06 | hysteretic metamagnetic steps | 1 | Supported | none | High |
| B-07 | 11 T transition shifts with T | 1 | Partially Supported | Minor | High |
| B-08 | no saturation at 14 T | 1 | Partially Supported | Cosmetic | High |
| B-09 | de Gennes estimate from GdAlGe | 1 | Contradicted | Minor | High |
| B-10 | breakdown of de Gennes scaling | 1 | Supported | none | Medium |
| B-11 | highest ordering temperature | 2 | Supported | none | Medium |
| B-12 | Sommerfeld coefficient and correlations | 2 | Unsupported | Major | High |
| B-13 | shift and smearing of Cp peaks | 1 | Supported | none | High |
| B-14 | entropy sign change and competition | 2 | Partially Supported | Minor | High |
| B-15 | positive entropy change at high T | 2 | Unsupported | Minor | High |
| B-16 | magnetocaloric potential | 2 | Unsupported | Minor | Medium |
| B-17 | first-order transition near 8 K | 2 | Partially Supported | Minor | Medium |
| C-01 | resistivity anomalies | 1 | Supported | none | Medium |
| C-02 | T* in resistivity only for a | 1 | Supported | none | Medium |
| C-03 | T* markers in Fig. 6a | 1 | Contradicted | Minor | High |
| C-04 | hysteresis only below 10 K | 1 | Partially Supported | Minor | Medium |
| C-05 | MR value at 1.5 K | 1 | Partially Supported | Minor | High |
| C-06 | transitions above 14 T | 2 | Supported | none | Medium |
| C-07 | five distinct transitions | 2 | Partially Supported | Major | Medium |
| C-08 | first- and second-order transitions | 1 | Supported | none | Medium |
| C-09 | a-axis favoured for transport | 1 | Supported | none | Medium |
| D-01 | the phase diagram | 2 | Partially Supported | Major | High |
| D-02 | merger near 26 T and field-polarized phase | 2 | Unsupported | Major | Medium |
| D-03 | transport–magnetism agreement | 1 | Partially Supported | Minor | High |
| D-04 | entropy sign changes mark phases | 2 | Partially Supported | Minor | High |
| D-05 | metamagnetism only along a | 2 | Partially Supported | Major | Medium |
| D-06 | strongly first-order near 6 T | 2 | Partially Supported | Major | High |
| D-07 | unlike other heavy RAlGe | 2 | Unsupported | Minor | Medium |
| D-08 | platform for semimetal physics | 2 | Partially Supported | Major | High |
| D-09 | topological family membership | 2 | Partially Supported | Major | Medium |
| D-10 | insight into Fermi-surface topology | 2 | Unsupported | Major | High |
| D-11 | first high-field magnetotransport study | 2 | Supported | none | Medium |
| D-12 | moderate geometrical frustration | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Gouda and T. Nishioka, Angular-field magnetic phase diagram of b-plane at 4 K of YAlGe-type TbAlGe with zigzag-chain, Journal of Physics: Conference Series 2164, 012072 (2022), doi:10.1088/1742-6596/2164/1/012072 | full_text | confirmed |
| C-002 | T. J. Slade, L.-L. Wang, S. L. Bud'ko and P. C. Canfield, Anisotropic Magnetic and Transport Properties of RAlGe (R = Y, Gd-Tm, Lu), arXiv:2609.29794 (2026), arXiv:2609.29794 | full_text | confirmed |
| C-003 | A. Laha et al., Single-crystalline orthorhombic GdAlGe as a rare-earth magnetic Dirac nodal-line metal, Physical Review B 112, 125155 (2025), doi:10.1103/r7gz-kwqw | full_text | confirmed |
| C-004 | C. Wang, Y. Guo and T. Wang, Correlation between Slanted Magnetic Structure and Electromagnetic Responses in the RAlGe (R = Tb and Er) System, The Journal of Physical Chemistry C 125, 21764 (2021), doi:10.1021/acs.jpcc.1c07073 | abstract | confirmed |
| C-005 | G. Chang et al., Magnetic and noncentrosymmetric Weyl fermion semimetals in the RAlGe family of compounds (R = rare earth), Physical Review B 97, 041104 (2018), doi:10.1103/PhysRevB.97.041104 | full_text | confirmed |
| C-006 | D. E. Newbury and N. W. M. Ritchie, Performing elemental microanalysis with high accuracy and high precision by SEM/SDD-EDS, Journal of Materials Science 50, 493 (2015), doi:10.1007/s10853-014-8685-2 | full_text | confirmed |
| C-007 | M. Giguère et al., Direct Measurement of the "Giant" Adiabatic Temperature Change in Gd5Si2Ge2, Physical Review Letters 83, 2262 (1999), doi:10.1103/PhysRevLett.83.2262 | abstract | confirmed |

## Appendix C: Limits of this review

- The published version was not opened; some points may have changed there.
- [C-003] and [C-005] were read as preprints. [C-004] and [C-007] were read as abstracts only.
- [C-002] is a preprint posted after the paper; it is used as a comparison, not as something the authors could have cited.
- The novelty and ranking checks (B-11, D-11) rest on limited searches.
- Values read from plots carry roughly ±0.3 T, ±0.5 K and ±3 % MR. Raw data are not available.
- Refs. [39] and [40] and most background references were checked by record only, or not opened.
