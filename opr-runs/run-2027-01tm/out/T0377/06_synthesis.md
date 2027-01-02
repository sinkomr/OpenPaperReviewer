# Review of "Emergent Anomalous and Topological Hall Responses in an Epitaxial Ferromagnetic Weyl Nodal-Line metal Fe5Si3"

| | |
|---|---|
| Paper | arXiv:2512.00340v1 |
| Notices on the paper | none found on the arXiv abstract page; a journal version (PRB 114, 094426, doi:10.1103/flxb-4ktc) exists and was not read |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews arXiv v1; the journal version may differ.

## 1. Summary

The paper reports sputtered Fe5Si3 films on GaAs(100), their magnetization and Hall transport, and density-functional calculations, and concludes that the material is a Weyl nodal-line ferromagnet with a large intrinsic anomalous Hall effect, a chiral-anomaly magnetoresistance and chiral spin textures. The film orientation, a ferromagnetic transition near 370 K, the measured anomalous Hall conductivity (peak 504 S/cm) and Hall angle (5.5 %) stand. The textures and the chiral anomaly are not established, and the intrinsic origin and agreement with calculation hold only in part. The main reason is that the "topological Hall" signal equals the difference in shape between the paper's own Hall and magnetization curves, for which ordinary explanations such as two magnetic components are not excluded.

**In plain language.** The films are magnetic and give a sizeable sideways voltage, as measured. The claim that tiny swirling magnetic patterns exist inside them rests on subtracting one curve from another, without any picture of the patterns. The claim of exotic "Weyl" behaviour rests mainly on calculation.

## 2. What the paper establishes

- A (112̄1)-oriented film phase locked in plane to GaAs(100), with four variants (A-01, in part).
- Ferromagnetism with a transition near 370 K (B-01, in part) and direction-dependent magnetization (B-02, in part).
- Metallic resistivity (C-01); total anomalous Hall conductivity peaking at 504 S/cm at 200 K (D-01) and a Hall angle of 5.5 % at 350 K (D-03). These recompute from the plotted points, and the fitted scaling coefficient of 478 S/cm reproduces (D-09).
- Calculated bands with a nodal ring (E-02), Berry-curvature features (E-03) and σ_zx(E) (D-11).

## 3. Main problems

### 3.1 Critical

#### I-1: The Hall residual does not establish spin textures (F-01, F-02, F-03, F-04, B-05, G-02)

The text says ρ_A follows the magnetization. At 350 K and 0.3 T, ρ_A is at 37 % of saturation and M at 59 % (D-05, read from Figs. 4(d) and 3(b), ±3 %). The subtraction ρ_A − Rs·M then gives about −1.6 µΩ cm, the reported "topological" peak (F-01). The peak is 0.05 µΩ cm at 2-20 K, so it is not held across the range. Fig. 4(d) shows no resolvable hysteresis while M has a remanence, so the zero-field residual can arise from the subtraction (F-03; hypothesis). Fig. 6(c) and Fig. 6(a) disagree on squareness at 350 K (0.12 against about 0.29; F-04). Two magnetic components or a non-uniform anomalous Hall effect produce such residuals ([C-004], [C-005]), and the loop steps (B-05) and the moment above 370 K point to more than one component. A rough estimate, with assumed P = 0.3 and R0 = 10⁻¹⁰-10⁻⁹ m³/C since R0 is not reported, needs an emergent field of about 50-500 T, far denser textures than the ~100 nm scale of dipolar bubbles. No texture is imaged in these films; imaging in the cited work is of nanorod foils [C-011]. The conclusion of intertwined topologies (G-02) falls with this. To resolve: raw Hall loops and magnetometry on the same piece, minor loops, and real-space imaging.

![Normalized Hall resistivity and magnetization against field at 350 K](figures/hall_vs_M_350K.png)

*The two normalized curves differ below 1 T; the gap times ρ_A(sat) is the size of the reported signal. Redrawn from points read off Figs. 3(b) and 4(d) of Pati et al., arXiv:2512.00340v1; normalized and overlaid by this review.*

#### I-2: The chiral anomaly is not shown (C-04)

A negative, non-saturating longitudinal magnetoresistance in a ferromagnet has an ordinary source, the suppression of magnon scattering [C-006]. No angle dependence, planar Hall or low-temperature series is described, and the data are in supplementary material that was not available. To resolve: angle-resolved magnetoresistance at low temperature.

### 3.2 Major

#### I-3: Intrinsic origin and agreement with theory hold only in part (D-02, D-04, D-10, D-06, D-07, D-14)

The two-term fit gives 478 S/cm for the ρxx² term, yet the measured value at 2 K is 344 S/cm. The fit's constant term accounts for only about a third of the gap, and the curve misses the points: the form predicts a conductivity that keeps rising with resistivity, while the measured one falls above 200 K. The same 2 K value is then matched to the calculated 333 S/cm as confirmation of intrinsic origin (D-10). Reading the ρxx² coefficient as intrinsic follows [C-008], but that work tested its scaling on films of several thicknesses. The calculation is for magnetization along [010], about 66° from the film normal (D-04). Neither the rise of ρ_A with temperature (D-06) nor the departure from scaling with M (D-07; compare [C-007]) identifies a Berry-curvature or nodal-line origin (D-14). To resolve: several thicknesses, and the calculated tensor for the measured geometry.

#### I-4: Phase purity and a single ordering temperature are not shown (A-02, B-01)

Fe5Si3 is reported stable only at 1098-1303 K [C-001]. Epitaxial Fe3Si, with a Curie temperature of 567 °C [C-002], would be hidden under the GaAs reflections [C-003]. M(400 K) at 500 Oe is still about half its 2 K value (Fig. 3(a)). That a second phase is present is a hypothesis; it would be falsified by cross-section mapping showing only Fe5Si3 and by M(T) reaching background just above 370 K after background correction.

#### I-5: Anisotropy is not quantified by the data shown (B-02, B-03)

The loops are easier in plane by an amount mostly explained by film shape. Their area gives about 2×10⁵ J/m³, not 5.24×10⁵, and the formula is not given.

#### I-6: The band-topology claims rest on calculation (E-01, G-01)

The node table is in the unavailable supplement, and transport does not test the bands.

#### I-7: The magnetoresistance data could not be examined (C-03)

The curves are only in the supplementary material.

## 4. Minor and cosmetic points

- The text says ρ_A rises in proportion to M, which Figs. 3(b) and 4(d) do not show (D-05); the saturated values are unaffected.
- The 20 K curve in the main panel of Fig. 4(d) saturates near 0.3 µΩ cm, about half the value in its inset and Fig. 4(g).
- Space group should be P63/mcm (A-05). GaAs peaks labelled (100) and (200) are (200) and (400) (A-02).
- 700 emu/cm³ is 7.05 µB per formula unit, not 7.4 (B-04). 478/504 is 94.8 %, not 95.4 % (D-09). The log-log slope above 2 implies an extra term (D-08).
- S_H is largest at 300 K in Fig. 5(b), not 200 K (D-13). σ_THE is not monotonic (F-05).
- The 0.15 spin Hall angle is a theoretical, exchange-driven estimate, not an observation (D-16).
- The abstract invokes strong DMI; p. 15 says DMI is absent (F-08).
- RRR 2.8 does not indicate minimal disorder (C-02). Fe²⁺/Fe³⁺ is explained by oxide (A-04); no composition number is given (A-03). Berry phase is asserted only (E-04).
- Spin Hall calculations, 100 nm data and thermal-population argument: D-15, F-07, D-12. MnSi/kagome comparison has no numbers (F-06). Priority claim not checkable (G-03).
- Fig. 5(a) labels σ_A in S/m for values in S/cm; µ0H is given in Oe in Fig. 3; the AHC integral has (2π³) for (2π)³.
- References [17]/[22] and [40]/[54] are duplicates; [34] and [44] carry published corrections.

## 5. Concerns raised at intake

None (standard review; the intake question could not be asked).

## 6. References

[18] does not support the "observed" wording. [17] supports textures in nanorod foils only. [38] gives the scaling form and the reading of the ρxx² coefficient as intrinsic, but tested it on films of several thicknesses. [16] supports its background use. The other references were record-checked only. Records match for all entries; see 01_checklist_and_references.md.

## 7. Methods

Growth and XRD show orientation well; phase purity is open. Magnetometry lacks background treatment, and the in-plane loops stop at 0.5 T. The Hall conductivity and angle arithmetic is sound. The topological Hall extraction and the scaling analysis lack the controls that would separate alternatives. Calculations do not match the film geometry. There is no data statement and no replication.

## 8. What would settle the open questions

1. Smallest set for the Critical findings: (a) raw Hall loops and M(H) from the same piece with minor loops; (b) Lorentz TEM or MFM on the films; (c) angle- and temperature-resolved magnetoresistance.
2. Cross-section TEM/EDS and M(T) to high temperature.
3. AHE scaling across several thicknesses.
4. σ(M ∥ film normal), variant-averaged; the node table.
5. Torque magnetometry; ARPES.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: ferromagnetism and T_C | established in part |
| B-02: strong magnetocrystalline anisotropy | established in part |
| C-03: negative LMR | not established |
| C-04: chiral anomaly | not established |
| D-01: AHC value | established |
| D-02: intrinsic origin | established in part |
| D-03: anomalous Hall angle | established |
| D-04: agreement with DFT | established in part |
| E-01: six pairs of Weyl nodes | not established |
| F-01: size of topological Hall resistivity | not established |
| F-02: chiral spin textures | not established |
| G-01: Weyl nodal-line material | established in part |
| G-02: intertwined topologies | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | in-plane epitaxy | 2 | Partially Supported | Minor | High |
| A-02 | single phase | 2 | Unsupported | Major | High |
| A-03 | near-stoichiometry | 1 | Cannot Evaluate | Minor | Low |
| A-04 | valence states | 1 | Unsupported | Minor | Medium |
| A-05 | space group | 1 | Contradicted | Minor | High |
| B-01 | ferromagnetism and T_C | 1 | Partially Supported | Major | High |
| B-02 | strong magnetocrystalline anisotropy | 2 | Partially Supported | Major | Medium |
| B-03 | K_eff value | 2 | Unsupported | Major | Medium |
| B-04 | saturation magnetization | 1 | Partially Supported | Minor | High |
| B-05 | steps and topological textures | 3 | Unsupported | Major | High |
| C-01 | metallic resistivity | 1 | Supported | none | High |
| C-02 | RRR and order | 1 | Unsupported | Minor | Medium |
| C-03 | negative LMR | 2 | Cannot Evaluate | Major | Low |
| C-04 | chiral anomaly | 3 | Unsupported | Critical | Medium |
| D-01 | AHC value | 2 | Supported | none | High |
| D-02 | intrinsic origin | 2 | Partially Supported | Major | Medium |
| D-03 | anomalous Hall angle | 2 | Supported | none | High |
| D-04 | agreement with DFT | 2 | Partially Supported | Major | High |
| D-05 | field dependence follows magnetization | 1 | Contradicted | Minor | Medium |
| D-06 | enhancement with temperature | 2 | Unsupported | Major | Medium |
| D-07 | non-monotonic σ and M | 2 | Unsupported | Major | Medium |
| D-08 | log-log slope | 1 | Partially Supported | Minor | Medium |
| D-09 | TYJ coefficient share | 1 | Partially Supported | Minor | High |
| D-10 | low-T agreement proves intrinsic | 2 | Unsupported | Major | Medium |
| D-11 | computed AHC against energy | 1 | Supported | none | Medium |
| D-12 | thermal population of hotspots | 2 | Unsupported | Minor | Medium |
| D-13 | Hall factor peak | 1 | Contradicted | Minor | High |
| D-14 | nodal-line transport signature | 3 | Unsupported | Major | High |
| D-15 | spin Hall conductivities | 2 | Cannot Evaluate | Minor | Low |
| D-16 | observed spin Hall angle | 2 | Contradicted | Minor | High |
| E-01 | six pairs of Weyl nodes | 2 | Cannot Evaluate | Major | Low |
| E-02 | nodal line without SOC | 2 | Supported | none | Medium |
| E-03 | Berry curvature hotspots | 1 | Supported | none | Medium |
| E-04 | Berry phase | 2 | Unsupported | Minor | Medium |
| F-01 | size of topological Hall resistivity | 3 | Unsupported | Critical | Medium |
| F-02 | chiral spin textures | 3 | Unsupported | Critical | High |
| F-03 | zero-field textures | 3 | Unsupported | Major | High |
| F-04 | squareness | 2 | Unsupported | Major | Medium |
| F-05 | THC rises systematically | 1 | Partially Supported | Minor | High |
| F-06 | comparison with MnSi and kagome magnets | 2 | Unsupported | Minor | Medium |
| F-07 | 100 nm film | 2 | Cannot Evaluate | Minor | Low |
| F-08 | DMI in the abstract | 2 | Contradicted | Minor | High |
| G-01 | Weyl nodal-line material | 3 | Partially Supported | Major | Medium |
| G-02 | intertwined topologies | 3 | Unsupported | Critical | High |
| G-03 | first epitaxial films | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cao, Okamoto, Guo et al., Magnetocaloric Effect in Lightly-Doped Fe5Si3 Single Crystals, Adv. Phys. Res. 2, 2200047 (2023) | abstract | confirmed |
| C-002 | Jenichen, Kaganer, Braun et al., In situ x-ray diffraction study of epitaxial growth of ordered Fe3Si films, J. Mater. Sci.: Mater. Electron. 19, S199 (2008) | full_text | confirmed |
| C-003 | Jenichen, Jahn, Nikulin et al., Structure of Fe3Si/Al/Fe3Si thin film stacks on GaAs(001), Semicond. Sci. Technol. 30, 114005 (2015) | full_text | confirmed |
| C-004 | Kimbell, Kim, Wu, Cuoco, Robinson, Challenges in identifying chiral spin textures via the topological Hall effect, Commun. Mater. 3, 19 (2022) | full_text | confirmed |
| C-005 | Tai, Dai, Li et al., Distinguishing two-component anomalous Hall effect from topological Hall effect, arXiv:2103.09878 (ACS Nano 16, 17336, 2022) | full_text | confirmed |
| C-006 | Raquet, Viret, Sondergard, Cespedes, Mamy, Electron-magnon scattering and magnetic resistivity in 3d ferromagnets, Phys. Rev. B 66, 024433 (2002) | abstract | confirmed |
| C-007 | Zeng, Yao, Niu, Weitering, Linear Magnetization Dependence of the Intrinsic Anomalous Hall Effect, Phys. Rev. Lett. 96, 037204 (2006) | full_text | confirmed |
| C-008 | Tian, Ye, Jin, Proper Scaling of the Anomalous Hall Effect, Phys. Rev. Lett. 103, 087206 (2009) | full_text | corrected |
| C-009 | Belashchenko, Exchange-driven spin Hall effect in anisotropic ferromagnets, Phys. Rev. B 109, 054409 (2024) | full_text | confirmed |
| C-010 | Errandonea, Santamaría-Perez, Vegas, Nuss, Jansen, Rodríguez-Hernandez, Muñoz, Structural stability of Fe5Si3 and Ni2Si studied by high-pressure x-ray diffraction and ab initio total-energy calculations | full_text | confirmed |
| C-011 | Feng, Yan, Zhang et al., Spontaneous Skyrmion Bubbles in an Iron-Silicon Alloy with Uniaxial Magnetic Anisotropy, ACS Nano 18, 8475 (2024) | abstract | confirmed |
| C-013 | Bhattacharya et al., Giant Topological Hall Effect in Magnetic Weyl Metal Mn2Pd0.5Ir0.5Sn, Adv. Funct. Mater. 35, 2424841 (2025) | abstract | confirmed |
| C-014 | Seo, Lee, Jo et al., Room Temperature Ferromagnetism in Single-Crystalline Fe5Si3 Nanowires, J. Phys. Chem. C 113, 6902 (2009) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary material was not supplied and not on arXiv; the journal page returned 403, so neither it nor the journal version was read.
- [34], [36] and most background references were checked as records only, not for content; no statement of this review relies on them, and the citation-verification line covers the sources in Appendix B.
- C-001, C-006, C-011 (the paper's [17]), C-013 and C-014 were read as abstracts only.
- Plot values were read from images; uncertainties are reading uncertainties.
- Calculations were not re-run.
