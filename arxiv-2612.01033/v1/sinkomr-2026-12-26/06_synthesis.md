# Review of "Structural, magnetic, and transport properties of Co/Cr/V co-intercalated single-crystal NbS2"

| | |
|---|---|
| Paper | arXiv:2612.01033v1 |
| Notices on the paper | none found (arXiv abstract page and Crossref record) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports growth of a NbS2 crystal intercalated with Co, Cr and V, and calls it a spin glass below about 31 K that shows Kondo scattering and a side-jump anomalous Hall effect. The measurements show a real, anisotropic magnetic anomaly near 31 K, a large negative magnetoresistance and a slightly nonlinear Hall resistivity. The interpretations go well beyond them. The spin-glass identification is not established, the Hall signal does not lie on a side-jump line, the specific-heat anomaly is not evidence for a glass, and calling c the easy axis needs qualification because the sample magnetizes more easily in the plane at low temperature. The single most important reason is that no measurement separates a spin glass from magnetic order with disorder, while the data shown leave order at least as likely.

**In plain language.** The authors made a new crystal and measured how it magnetizes, conducts and absorbs heat. Something magnetic clearly happens near 31 degrees above absolute zero. Whether it is a "spin glass", a frozen disordered magnet, has not been shown. Some numbers and statements also disagree with the paper's own graphs.

## 2. What the paper establishes

- A susceptibility cusp near 31.5 K for H ∥ c, which moves down and disappears with field (B-01, B-03).
- ZFC/FC irreversibility (weak at the cusp, larger at low temperature for H ∥ ab) and narrow hysteresis loops (B-04, B-06), and an AC imaginary part whose extremum moves up with frequency in the plotted curves (C-02).
- Field suppression of the low-temperature upturn and a negative magnetoresistance of 14–18 % at 9 T and 2 K, larger for H ∥ ab, well described by a two-parameter log form (D-04, D-05, D-08).
- A small anomaly in specific heat near 31 K that 5 T removes (F-01).
- An anomalous Hall conductivity, if the decomposition is right, far below that of the compared materials (E-04).

The crystals are c-oriented with sharp (00l) reflections, and both field orientations were measured, which is what makes several of the problems below checkable.

## 3. Main problems

### 3.1 Critical

#### I-1: The spin-glass state is not established (C-03, C-04, B-05)

The DC cusp appears in both ZFC and FC curves for H ∥ c, and the splitting between them there is about 2 % (Fig. 2b inset). For H ∥ ab the splitting is large but opens well below the cusp temperature (Fig. 2a inset). The AC real part is negative at 2 K and its peak above the high-temperature baseline grows about sixtyfold from 250 to 900 Hz; no units or background treatment are given (Fig. 2d). The AC freezing temperatures (28.3–29.2 K) lie below the DC value. No aging, memory, relaxation or diffraction test is reported. Antiferromagnetic order with some disorder, which the related Fe, Co and Ni intercalates show [C-013], is not excluded. A glass remains possible. Those tests would decide.

#### I-2: The side-jump assignment does not stand (E-02, E-03, E-05)

σxx is about 150 Ω⁻¹ cm⁻¹. Below about 10⁴ Ω⁻¹ cm⁻¹ the established picture is a dirty, bad-metal regime with σAxy ∝ σxx^1.6 [C-002], and ref. [35] of the paper says the same [C-001]. There is no side-jump line there, and the point lies some 40–80 times below the nearest plotted series in σxx. A scaling at 2 K and 15 K, where zero-field ρxx differs by 0.5 %, cannot separate the terms, and the method it cites varies the resistivity independently [C-003].

#### I-3: The specific-heat anomaly is not evidence for a spin glass (F-02)

Spin glasses show a broad maximum or no peak in specific heat, without sharp discontinuities [C-004]. Fig. 4d has a small sharp shoulder near 31 K on a broader excess that starts near 20 K, both removed by 5 T. The sharp part is a reason to test for long-range order, as in the lambda anomaly of Cr1/3NbS2 [C-005]; the broad part could come from glassy spins. Neither identifies the state. The confidence is Medium: the anomaly is small and no entropy analysis is available.

### 3.2 Major

#### I-4: "Easy axis" needs qualification (B-02, D-10)

The text takes the c-axis as easy because the cusp is seen for H ∥ c. The downturn of χc at Tf does point to a c-axis moment component. But at 2 K and 0.01–0.1 T, χab is about three or more times χc (Fig. 2a,b), and the H ∥ ab magnetization curve rises faster (Fig. 2c). Above Tf the two are nearly equal. The statement should say which sense of "easy axis" is meant and account for the in-plane response. The later statement that fluctuations are frozen "along the easy axis" by a ferromagnetic interaction rests on no measurement of either.

#### I-5: Composition is nominal only (A-06)

EPMA and ICP-MS are named but no value is reported, so the formula in the title-level statements is that of the starting powders.

#### I-6: The AC peak shift and Arrhenius barrier (C-01, C-07)

The χ′ maxima of Fig. 2d are at 31.0, 28.3, 28.7 and 29.0 K for 250, 500, 750 and 900 Hz: not a monotonic upward shift. Fig. 2f plots 28.3 K for 250 Hz. The Arrhenius fit reproduces Ea = 9.83 kJ/mol but implies an attempt frequency of 3.6×10²⁰ Hz, so Ea is not a physical barrier.

#### I-7: Kondo and s-d interpretations (D-03, D-06, D-12)

An upturn under 1 % of ρ is fitted by a five-parameter expression across the region of the magnetic anomaly. No Kondo scaling is shown and interaction, localization and spin-disorder effects are not tested. A two-parameter log fit of the magnetoresistance does not identify a third-order s-d process, and no resonance is measured.

#### I-8: The anomaly in the fit parameters is not resolved (D-07)

A1 and A2 are given at 2, 15, 30, 45 and 60 K without uncertainties. A slope change at Tf cannot be located from these.

#### I-9: The anomalous Hall component and its onset (E-01, E-06)

The 2 K residue peaks near 2 T and halves by 9 T while M still rises, and the way the ordinary part was obtained is not stated. No anomalous term is extracted at other temperatures, so its onset at Tf is not shown.

#### I-10: The summary picture (G-01, G-03)

The observations coexist, but the glass and Kondo labels are not established, and the conclusion also calls the system an anisotropic ferromagnet without showing ferromagnetic order.

## 4. Minor and cosmetic points

- c = 11.83 Å disagrees with Fig. 1d, which gives about 12.07 Å (A-02).
- The printed Eq. (1) parameters give 7.16–7.56 mΩ cm where the curve shows 6.77–6.98; A appears to be wrong by 10⁴ and one constant by about 0.1 mΩ cm (D-02).
- Fig. 2f gives a Mydosh parameter of 0.056, not 0.04, and C alone does not separate cluster from canonical glasses (C-05, C-06).
- The heavy-quasiparticle reading of γ ignores that 2H-NbS2 alone has γ = 18.4 mJ mol⁻¹ K⁻² [C-007], about 55 per Nb3S6, and that magnetic excitations add a linear term (F-04).
- The uniaxial order parameter does not follow from the fit parameters (D-11).
- γ × 2 K exceeds the plotted Cp at 2 K; β and δ are not given (F-03).
- XPS fits lack doublet partners and constraints, and the cited sources do not show comparable values (A-04, A-05).
- No parent pattern or refinement; the space group is assumed (A-01, A-03).
- The metallic description omits the rise between 100 and 40 K (D-01).
- MR anisotropy mixes longitudinal and transverse geometry (D-09).
- Weak spin-orbit scattering and "exceptional system" are asserted (E-07, G-02).
- Ref. [4] does not propose spin-glass materials for qubits (G-04). The Fe-intercalate temperatures were not checked (G-05).
- Ref. [52] is given as Sci. Adv. but its DOI is in Advanced Science [C-023]. Refs. [7] [C-022] and [31] [C-019] have titles unrelated to their sentences.
- Fig. 1 uses the panel letters f and g twice; "valance" and "EMPA" are typos; AC susceptibility has no units.
- Vogel–Fulcher and power-law fits could not be assessed (C-08), nor the EDX maps (A-07).

## 6. References

Ref. [35] contradicts the use made of its plot. Ref. [4] does not support its sentence. Refs. [46], [43], [41], [47] and [49] support a narrower statement, mostly in other materials. Ref. [17] supports its use. Refs. [24] [C-020], [26], [27], [29], [30] and [31] could not be judged from what was accessible. All 56 DOI records matched.

## 7. Methods

Sound practice: both field orientations for magnetization and MR, a field series, ZFC and FC, and specific heat in two fields. Gaps: no measured composition or refinement; AC data without units or background correction; fits without uncertainties and, for Eq. (1), with wrong printed values; an unstated Hall decomposition and a scaling without lever arm; a low-temperature specific-heat fit that does not match the data; data available only on request and no supplement on arXiv.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical findings.

1. Neutron (or resonant x-ray) diffraction below 31 K to test for long-range order, with AC susceptibility that is background-corrected over several decades, plus memory and aging.
2. The Hall decomposition stated, ρA against M, a two-carrier test, and either a disorder series or withdrawal of the mechanism.
3. χ and M(H) in both orientations on common axes, and the meaning of "easy axis" stated.
4. Measured composition and a structure refinement.
5. Specific heat with lattice reference and entropy; corrected Eq. (1) parameters; the supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: Easy direction | established in part |
| B-04: ZFC/FC splitting | established |
| C-01: Frequency shift of the AC peak | established in part |
| C-03: Spin-glass identification | not established |
| C-04: Spin-glass transition at 31 K | not established |
| D-03: Upturn as Kondo scattering | established in part |
| D-05: Khosla–Fischer fits | established |
| D-06: Mechanism inferred from the fit | established in part |
| E-01: Small anomalous Hall component | established in part |
| E-02: On a side-jump scaling line | contradicted |
| E-03: Side-jump assignment | not established |
| F-02: Anomaly as evidence for a spin glass | not established |
| G-01: Coexistence of three phenomena | established in part |
| G-03: Anisotropic ferromagnetism | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Same reflections as the parent | 1 | Partially Supported | Minor | High |
| A-02 | Value of the c lattice parameter | 1 | Contradicted | Minor | High |
| A-03 | Space group P6322 | 1 | Partially Supported | Minor | Medium |
| A-04 | Mixed valence from XPS | 2 | Unsupported | Minor | Medium |
| A-05 | Agreement with literature XPS values | 1 | Unsupported | Minor | Medium |
| A-06 | Measured composition | 2 | Unsupported | Major | High |
| A-07 | Uniform element distribution | 1 | Cannot Evaluate | Minor | High |
| B-01 | Cusp near 31.5 K for H ∥ c | 1 | Supported | none | High |
| B-02 | Easy direction | 2 | Partially Supported | Major | Medium |
| B-03 | Field suppression of the maximum | 1 | Supported | none | High |
| B-04 | ZFC/FC splitting | 1 | Supported | none | Medium |
| B-05 | Splitting as a spin-glass signature | 2 | Unsupported | Major | Medium |
| B-06 | Small hysteresis | 1 | Supported | none | Medium |
| C-01 | Frequency shift of the AC peak | 2 | Partially Supported | Major | High |
| C-02 | χ″ minimum | 1 | Supported | none | High |
| C-03 | Spin-glass identification | 2 | Unsupported | Critical | Medium |
| C-04 | Spin-glass transition at 31 K | 2 | Unsupported | Critical | Medium |
| C-05 | Mydosh parameter | 1 | Contradicted | Minor | High |
| C-06 | C discriminates canonical from cluster glass | 2 | Partially Supported | Minor | Low |
| C-07 | Arrhenius energy barrier | 2 | Unsupported | Major | High |
| C-08 | Vogel–Fulcher and power-law fits | 2 | Cannot Evaluate | Minor | High |
| D-01 | Metallic behaviour with an upturn | 1 | Partially Supported | Minor | High |
| D-02 | Printed Kondo-fit parameters | 1 | Contradicted | Minor | High |
| D-03 | Upturn as Kondo scattering | 2 | Partially Supported | Major | Medium |
| D-04 | Field suppression and negative MR | 1 | Supported | none | High |
| D-05 | Khosla–Fischer fits | 1 | Supported | none | Medium |
| D-06 | Mechanism inferred from the fit | 2 | Partially Supported | Major | Medium |
| D-07 | Anomaly in A1, A2 at Tf | 2 | Unsupported | Major | High |
| D-08 | Larger MR for H ∥ ab | 1 | Supported | none | High |
| D-09 | Anisotropic coupling from MR | 2 | Unsupported | Minor | High |
| D-10 | Frozen fluctuations along the easy axis | 2 | Unsupported | Major | High |
| D-11 | Uniaxial order parameter | 2 | Unsupported | Minor | Medium |
| D-12 | Kondo resonance at the Fermi level | 2 | Unsupported | Major | Medium |
| E-01 | Small anomalous Hall component | 2 | Partially Supported | Major | Medium |
| E-02 | On a side-jump scaling line | 2 | Contradicted | Critical | High |
| E-03 | Side-jump assignment | 2 | Unsupported | Critical | High |
| E-04 | Smallest σA among plotted systems | 1 | Supported | none | Medium |
| E-05 | TYJ fit at 2 K and 15 K | 2 | Cannot Evaluate | Major | Medium |
| E-06 | AHE onset at the transition | 2 | Unsupported | Major | High |
| E-07 | Weak spin-orbit scattering | 2 | Unsupported | Minor | High |
| F-01 | Specific-heat anomaly | 2 | Supported | none | High |
| F-02 | Anomaly as evidence for a spin glass | 2 | Unsupported | Critical | Medium |
| F-03 | Value of γ | 1 | Contradicted | Minor | Medium |
| F-04 | Heavy quasiparticles | 2 | Unsupported | Minor | Medium |
| G-01 | Coexistence of three phenomena | 2 | Partially Supported | Major | Medium |
| G-02 | Exceptional platform | 2 | Unsupported | Minor | Medium |
| G-03 | Anisotropic ferromagnetism | 2 | Partially Supported | Major | Medium |
| G-04 | Spin-glass materials for qubits | 2 | Unsupported | Minor | High |
| G-05 | Néel temperatures in FexNbS2 | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Miyasato, N. Abe, T. Fujii, A. Asamitsu, S. Onoda, Y. Onose, N. Nagaosa, Y. Tokura, Crossover behavior of the anomalous Hall effect and anomalous Nernst effect in itinerant ferromagnets, Phys. Rev. Lett. 99, 086602 (2007) | full_text | confirmed |
| C-002 | N. Nagaosa, J. Sinova, S. Onoda, A. H. MacDonald, N. P. Ong, Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) | full_text | confirmed |
| C-003 | Y. Tian, L. Ye, X. Jin, Proper scaling of the anomalous Hall effect, Phys. Rev. Lett. 103, 087206 (2009) | full_text | confirmed |
| C-004 | N. Tahriri, V. Mahdikhah, J. Abouie, D. Vashaee, Spin Glasses: Disorder, Frustration, and Nonequilibrium Complexity, arXiv:2512.19818 (2025) | full_text | confirmed |
| C-005 | N. J. Ghimire, M. A. McGuire, D. S. Parker, B. Sipos, S. Tang, J.-Q. Yan, B. C. Sales, D. Mandrus, Magnetic phase transition in single crystals of the chiral helimagnet Cr1/3NbS2, Phys. Rev. B 87, 104403 (2013) | full_text | confirmed |
| C-006 | H. Tanaka et al., Large anomalous Hall effect induced by weak ferromagnetism in the noncentrosymmetric antiferromagnet CoNb3S6, arXiv:2202.09280 (2022) | full_text | confirmed |
| C-007 | C. Witteveen, K. Gornicka, J. Chang, M. Månsson, T. Klimczuk, F. O. von Rohr, Polytypism and superconductivity in the NbS2 system, arXiv:2102.11933 (2021) | full_text | confirmed |
| C-008 | H. G. Katzgraber, F. Hamze, Z. Zhu, A. J. Ochoa, H. Munoz-Bauza, Seeking quantum speedup through spin glasses: the good, the bad, and the ugly, Phys. Rev. X 5, 031026 (2015) | full_text | confirmed |
| C-009 | R. P. Khosla, J. R. Fischer, Magnetoresistance in degenerate CdS: localized magnetic moments, Phys. Rev. B 2, 4084 (1970) | abstract | confirmed |
| C-010 | J. Kroder et al., Spin glass behavior in the disordered half-Heusler compound IrMnGa, Phys. Rev. B 99, 174410 (2019) | abstract | confirmed |
| C-011 | D. Gangwar, C. Rath, Spin dynamics of hydrothermally synthesized δ-MnO2 nanowhiskers, Phys. Chem. Chem. Phys. 22, 14236 (2020) | abstract | confirmed |
| C-012 | M. K. Ray et al., Zero-field Hall effect emerging from a non-Fermi liquid in a collinear antiferromagnet V1/3NbS2, Nat. Commun. 16, 3532 (2025) | full_text | confirmed |
| C-013 | R. H. Friend, A. R. Beal, A. D. Yoffe, Electrical and magnetic properties of some first row transition metal intercalates of niobium disulphide, Philos. Mag. 35, 1269 (1977) | abstract | confirmed |
| C-014 | V. Hien-Hoang, N.-K. Chung, H.-J. Kim, Electrical transport properties and Kondo effect in La1−xPrxNiO3−δ thin films, Sci. Rep. 11, 5391 (2021) | abstract | confirmed |
| C-015 | A. Gauzzi, H. Moutaabbid, Y. Klein, G. Loupias, V. Hardy, Fermi- to non-Fermi-liquid crossover and Kondo behavior in two-dimensional (Cu2/3V1/3)V2S4, J. Phys.: Condens. Matter 31, 31LT01 (2019) | abstract | confirmed |
| C-016 | B. A. Manning, J. R. Kiser, H. Kwon, S. R. Kanel, Spectroscopic investigation of Cr(III)- and Cr(VI)-treated nanoscale zerovalent iron, Environ. Sci. Technol. 41, 586 (2007) | abstract | confirmed |
| C-017 | E. Jiang et al., Zero- to one-dimensional transformation in a highly porous metal-organic framework to enhance physicochemical properties, J. Am. Chem. Soc. 147, 16766 (2025) | abstract | confirmed |
| C-018 | X. Sun et al., Optical properties of 2D 3R phase niobium disulfide and its applications as a saturable absorber, Adv. Opt. Mater. 8, 1901181 (2020) | abstract | confirmed |
| C-019 | J. Zheng et al., Vitrimers: current research trends and their emerging applications, Mater. Today 51, 586 (2021) | metadata | unverified |
| C-021 | N. Doi, Y. Tazuke, Spin glass phases in 2H-FexNbS2, J. Phys. Soc. Jpn. 60, 3980 (1991) | metadata | unverified |
| C-020 | T. Ivanova, A. Naumkin, A. Sidorov, I. Eremenko, and M. Kiskin, X-ray photoelectron spectra and electron structure of polynuclear cobalt complexes, J. Electron Spectrosc. Relat. Phenom. 156, 200 (2007). | metadata | unverified |
| C-022 | W. Shen, S. Zhou, A. D. R. Gopal, Y. Huang, X. Yin, B. Li, Y. Hou, W. Zhou, X. Xu, X. He, D. Qian, and C. Xu, Synthesis, physical properties, and metamagnetic transitions of the quasi-one-dimensional antiferromagnet Dy2Sb5, J. Alloys Compd. 1080, 190521 (2026). | metadata | unverified |
| C-023 | P. Shee, T. Halder, C.-J. Yang, N. Tickoo, R. Samal, R. Kulkarni, S. K. Pandey, V. Kashid, A. K. Nandy, A. Thamizhavel, et al., The interplay of magnetic order with the electronic scattering and crystal-field effects in a metallic ferromagnet, Sci. Adv. 13, e17704 (2026). | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1–S4 were not available (no arXiv ancillary files; publisher page refused access, publisher API host blocked). Claims resting only on them are Cannot Evaluate.
- The published version (J. Alloys Compd.) was not read; this review is of arXiv v1.
- Values were read from the figures (vector paths for the AC curves, crops at 600 dpi or more elsewhere); no raw data were available.
- Several outside sources were read only as preprints (C-001, C-002, C-003, C-005, C-008) or abstracts (C-009 to C-011, C-013 to C-018). C-019 to C-023 (refs. [31], [24], [11], [7], [52]) were not opened; only titles or records are used.
- The specific-heat argument (F-02) rests on a review preprint (C-004) rather than a primary or textbook source.
- Ref. [3] has no DOI and was not checked. Many background references were checked for their record only.
