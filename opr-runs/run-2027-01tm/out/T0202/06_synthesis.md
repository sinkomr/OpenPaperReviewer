# Review of "Bismuth Films on EuO(111) as a Platform for Proximity-Induced Topological States"

| | |
|---|---|
| Paper | arXiv:2604.21862, v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ultrathin bismuth grown on the ferromagnetic insulator EuO(111), studied by diffraction, room-temperature tunnelling microscopy, magnetometry and magnetotransport, and presents it as a platform for magnetic higher-order topology. The structural work holds up: bilayer islands and films with the puckered (012) lattice are shown on EuO, and the EuO is ferromagnetic with an in-plane easy axis. The topological reading does not hold up. A spectroscopic gap and raised conductance at two points near one island edge do not establish a quantum spin Hall state or helical channels, no measurement probes magnetism in the bismuth, and the theory invoked is for a different (planar honeycomb) form of bismuthene. Several transport statements are not borne out by the paper's own figures: the antilocalization fits do not reproduce the plotted data, and an opposite-sign notch at zero field is not discussed.

**In plain language.** The authors have made a very thin bismuth layer on a magnetic material and imaged it atom by atom. They have not shown that it has the special "topological" electronic states that motivate the work. Some of the electrical-measurement plots say something different from the text.

## 2. What the paper establishes

- Atomically ordered bismuth bilayers with a (012) pseudo-square lattice on EuO(111) (A-02, A-05). The step height, the diffraction peak and the periodicities read from Fig. 1h in this review agree with each other and with literature cell constants.
- The EuO layer is ferromagnetic with easy-plane anisotropy (D-01).
- A low-density-of-states region around the Fermi level is seen at room temperature (B-03), and the spectra shown in Fig. 1i agree with each other.
- The 5 nm film has a near-linear magnetoresistance at 2 K, and the 20 nm film a larger one; the quoted percentages match the plots (E-01, E-04).
- The theoretical prediction of a 83 meV boundary gap is reported accurately (F-03), and no earlier realisation of this materials combination was found in a limited search (F-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The topological identification is not supported (B-02, C-03, F-02, E-08)

The quantum spin Hall assignment rests on the existence of a gap. A trivial insulator has a gap too. For this allotrope the topology depends on atomic buckling: Lu et al. (abstract read) report non-trivial phases with edge states in 2- and 4-monolayer Bi(110) films, so the reading is possible, but also that the topology is sensitive to buckling, and a later DFT and STM study (Liu et al., arXiv:2410.19369) finds buckled bilayers trivial and flat ones non-trivial. The paper neither measures nor calculates buckling. The edge evidence is two points near one edge of one island with higher dI/dV; it does not address extent along the boundary, spin or momentum. The prediction the paper builds on (Chen et al., arXiv:2004.02787) is for planar honeycomb bismuthene in a (√3×√3)R30° registry on EuO, not the rectangular puckered film grown here, so the "ingredients anticipated" for a second-order topological insulator are not shown to apply. The statement that the transport cusp reflects breaking of helical edge transport (E-08) concerns a 5 nm metallic film in which no edge conduction is isolated.

*What would resolve it:* measured buckling and a topology calculation for the structure on EuO; dI/dV maps of an edge mode along whole boundaries.

#### I-2: Proximity-induced magnetism is stated as demonstrated but was not measured (D-03)

Page 5 says the results "demonstrate" a topological gap "while simultaneously enabling proximity-induced magnetism". The same page says direct detection of proximity magnetism in bismuthene is beyond the scope of the measurements, and all tunnelling data were taken at room temperature, far above the Curie temperature of EuO.

*What would resolve it:* XMCD at the Bi edges, spin-polarised STS below TC, or an anomalous Hall signal assigned to the Bi layer.

#### I-3: The surface-dominated transport reading is not supported (E-03)

Only two thicknesses are compared and nothing isolates surface or confined states. The paper's carrier densities do not show it either: a surface channel common to both films could raise the volume density of the 5 nm film by at most four times over the 20 nm film, but the reported totals differ by about eleven (calculation from p. 8). Figs. 3c/3d and 4a/4b imply σ(0) of about 1.4 × 10⁶ and 1.0 × 10⁵ S/m (calculation), in line with those densities and so showing no higher mobility in the thicker film. The films sit on "highly conducting Si(100)" with 10 nm of oxygen-deficient EuO between, and no control excludes conduction through them. Substrate conduction is a hypothesis here, not a demonstrated fault; a bare EuO/Si measurement would test it.

### 3.2 Major

#### I-4: The edge enhancement is shown only weakly (C-01)

Only points A#5 and A#6 stand above the interior spectra, on one island, where the topographic profile of an island side slopes over several nanometres. Set point and normalisation are not given. Raised conductance at those points is what the data show.

#### I-5: The gap value and its benchmark (B-01, B-04)

The 400 meV marked on Fig. 1i has no stated criterion, and the interior spectra of Fig. 2d are V-shaped with a floor about 0.25 eV wide (read by eye, ±0.05 eV) although the text gives 390–400 meV for them. The paper calls this in "excellent agreement" with bismuthene on SiC; Reis et al. report about 0.8 eV, for a planar honeycomb layer.

![Fig. 1i and Fig. 2d compared](figures/fig1i_2d_gap.png)

*Top: Fig. 1i; bottom: Fig. 2d. Compare the region between −0.2 and +0.2 V and the lineshape below −0.25 V. From Figs. 1 and 2 of Naskar and Manna, arXiv:2604.21862v1; cropped and stacked, data unchanged.*

#### I-6: Antilocalization is not established, and the fits do not reproduce the data (E-05, E-06, E-12)

The 5 nm film does show a broad, sharp low-field conductivity maximum (a V-shaped positive magnetoresistance in Fig. 3c), the sign antilocalization would give. Its size and range do not fit that reading: with the plotted coherence lengths, the Hikami–Larkin–Nagaoka expression at |α| ≤ 1.2 gives 9 × 10² S/m at 2 T for the 5 nm film against 9.3 × 10³ plotted, and 18 S/m for the 20 nm film against 1.0 × 10³ (calculation; needs |α| of about 12 and 68). At the tip, Figs. 4a–d show a notch of the opposite sign within ±0.25 T that the paper does not discuss, and the drawn curves do not pass through zero at zero field. An unstated background term could explain the size, but then the fit described is not the fit made. The summary statement of phase-coherent transport depends on this analysis.

![Low-field region of Fig. 4](figures/fig4ac_lowfield.png)

*Look at the notch at H = 0 in (a) and the data points below the curves at H = 0 in (c). From Fig. 4 of Naskar and Manna, arXiv:2604.21862v1; cropped.*

#### I-7: Growth is shown, epitaxy is not (A-01)

θ–2θ diffraction fixes only the out-of-plane orientation. No in-plane measurement supports "epitaxial" or "single-crystalline" on a Si(100) substrate.

#### I-8: The platform claim needs narrowing (F-01)

What is shown is a candidate materials combination. Topology, exchange coupling and magnetic tuning remain to be shown.

#### I-9: The Hall sign reversal cannot be checked (E-02)

The Hall data are in supplementary Fig. S6, which is not available. The rating reflects that a headline observation cannot be judged, not that it is shown to be wrong.

## 4. Minor and cosmetic points

- The lattice parameter 5.14 Å is the bulk EuO value, so no strain is shown (A-03).
- 3.8 Å is not a/√2 = 3.63 Å; Fig. 1g is consistent with 3.63 Å (A-04).
- No comparison supports "exceptionally flat" (A-06).
- Nothing shows that the magnetic substrate stabilises the α phase; it forms on nonmagnetic substrates (A-07).
- Raman evidence of no oxide is in the missing supplement, and the XPS listed in the methods is not shown (A-08).
- The few spectra in Fig. 1i do not establish "minimal disorder" (B-05).
- The edge trend is closer to a step at the two outer points than a progressive closing (C-02); reproduction on other islands is not shown (C-04); the Tomonaga–Luttinger reading has no power-law or temperature analysis (C-05); island edges are not resolved atomically (C-06).
- The inset dM/dT of Fig. 3b has its minimum at 68 K, but the plotted M(T) is steepest near 53 K, by a factor of about six in slope; the text also gives 60 K and 70 K (D-02).
- The 100 K derivative in Fig. 4e levels off above about 2.5 T and Fig. 4f bends toward saturation, so these curves are not quadratic. The sloped line used for B* in Fig. 4e follows the 100 K points and the horizontal lines the 2 K plateaus (E-07).
- Kohler plots and two-band densities are in the missing supplement, and the densities have no uncertainties (E-09, E-10).
- 1.7 × 10¹⁹ cm⁻³ is not comparable with the quoted Cd3As2 range of 10¹⁶–10¹⁷ cm⁻³ (E-11).
- EuO exchange splitting: the cited source gives 0.54 eV (bulk) and 0.29 eV (3 nm), not 0.6 eV (F-05).
- Reference [21] does not discuss magnetism (F-04). Refs. [12]/[24] and [17]/[41] are duplicates. Ref. [40] is a theory paper cited for an experimental identification. The derivative axes in Fig. 4e,f carry the unit T⁻¹. The one-bilayer definition calls 2.8 × 10²² cm⁻³, a volume density, an areal density.

![Fig. 4e](figures/fig4e_bstar.png)

*The sloped black line runs through the red (100 K, right axis) points; the horizontal lines through the black (2 K, left axis) points. The top of Fig. 4f is visible below. From Fig. 4 of Naskar and Manna, arXiv:2604.21862v1; cropped.*

![Fig. 3b](figures/fig3b_tc.png)

*The main panel is steepest near 53 K; the inset derivative has its minimum at 68 K. From Fig. 3 of Naskar and Manna, arXiv:2604.21862v1; cropped.*

## 6. References

Chen et al. is quoted accurately but concerns another structure. Reis et al. contradicts the gap comparison. Ezawa does not support the sentence it is cited for. Santos et al. supports the EuO numbers only in part. Han et al. (abstract only) treats a buckled honeycomb lattice. Liu et al. (2012), the paper's [44], supplies the Hikami–Larkin–Nagaoka expression used here and shows that weak-localization and antilocalization terms can coexist with magnetic doping. The carrier-density sources span a wider range than quoted. Lu et al. (abstract only), Liu et al., Salehitaleghani et al., Stühler et al. and Swartz et al. were brought in by this review.

## 7. Methods

Thickness calibration by XRR and the atomic-resolution imaging are sound, and the magnetometry shows the expected easy-plane EuO. The gaps are: no in-plane diffraction or buckling determination; no acquisition parameters or statistics for the spectroscopy; no substrate-conduction control, resistivities or geometry for transport; fits and derivative constructions that are incompletely described and in places inconsistent with the plotted data; and no supplementary material.

## 8. What would settle the open questions

1. (Critical) Buckling of the measured Bi layer and a topology calculation for that structure on EuO.
2. (Critical) dI/dV maps of edges on many islands, and measurements below TC with a probe of exchange in Bi (spin-polarised STS or XMCD).
3. (Critical) Sheet resistance of bare EuO/Si and of the films, and films on an insulating substrate.
4. Raw σxx(H) near zero field, the HLN expression with any background, and fit parameters with errors.
5. The supplementary figures, including the Hall data.
6. In-plane diffraction; a stated gap criterion and set points.

Items 1–3 are the smallest set that addresses the Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: epitaxial Bi films on EuO(111) | established in part |
| A-02: (012) α-bismuthene bilayer | established |
| B-01: gap of about 400 meV | established in part |
| B-02: QSH insulating character | not established |
| C-01: enhanced edge states | established in part |
| C-03: 1D helical edge channels | not established |
| D-01: EuO ferromagnetism with in-plane anisotropy | established |
| D-03: topological gap with proximity magnetism | not established |
| E-01: linear magnetoresistance | established |
| E-02: Hall sign reversal | not established |
| E-03: confinement-driven surface transport | not established |
| F-01: platform for tunable topological phases | established in part |
| F-02: ingredients for higher-order topology | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Here, we report the experimental realization of epitaxial bismuth films… | 2 | Partially Supported | Major | High |
| A-02 | we observe atomically ordered bi-layer bismuth with a (012)-oriented quasi-square… | 2 | Supported | none | Medium |
| A-03 | The extracted lattice parameter, a = 5.14 Å is slightly… | 1 | Contradicted | Minor | High |
| A-04 | STM topograph reveals interatomic spacing 3.8 Å, equals to a/√2.… | 1 | Contradicted | Minor | High |
| A-05 | The STM height profiles in fig. 1(f) shows a step… | 1 | Supported | none | High |
| A-06 | The resulting film is exceptionally flat compared to conventional metallic… | 2 | Unsupported | Minor | High |
| A-07 | observe atomically-ordered bismuthene with a (012)-oriented quasi-square lattice corresponding to… | 2 | Unsupported | Minor | High |
| A-08 | Importantly, no signatures of oxide-related phases are detected, confirming the… | 1 | Cannot Evaluate | Minor | High |
| B-01 | Tunneling spectroscopy(STS) reveals a robust energy gap of about 400… | 2 | Partially Supported | Major | Medium |
| B-02 | provide direct evidence of a large and robust energy gap… | 3 | Unsupported | Critical | High |
| B-03 | Notably, this gap persists at room temperature, underscoring its robustness… | 2 | Supported | none | Medium |
| B-04 | The magnitude and stability of the observed gap are in… | 2 | Contradicted | Major | High |
| B-05 | gap of 400 meV that remains remarkably uniform across different… | 2 | Partially Supported | Minor | Medium |
| C-01 | Spatially resolved STS further identifies enhanced edge-localised states at the… | 3 | Partially Supported | Major | Medium |
| C-02 | the gap progressively closes as the measurement position approaches the… | 2 | Partially Supported | Minor | Medium |
| C-03 | Importantly, position-dependent STS measurement show progressive gap closing towards island… | 3 | Unsupported | Critical | High |
| C-04 | the distinct spectroscopic contrast between edge and interior regions is… | 2 | Unsupported | Minor | High |
| C-05 | The observed edge-enhanced conductance and zero-bias features are qualitatively consistent… | 3 | Unsupported | Minor | High |
| C-06 | resulting in well-isolated bilayer islands with atomically sharp edges.… | 1 | Partially Supported | Minor | Medium |
| D-01 | DC magnetic characterization reveals that the Bi/EuO heterostructure retains robust… | 1 | Supported | none | High |
| D-02 | magnetization in fig. 3(b) shows a clear ferromagnetic transition at… | 1 | Contradicted | Minor | High |
| D-03 | Our results thus demonstrate that bismuthene grown on a magnetic… | 3 | Unsupported | Critical | High |
| E-01 | magnetotransport measurements on ultrathin Bi films proximitized by EuO show… | 1 | Supported | none | Medium |
| E-02 | linear magnetoresistance and a Hall sign reversal… | 2 | Cannot Evaluate | Major | High |
| E-03 | indicative of quantum-confinement-driven surface-dominated transport.… | 2 | Unsupported | Critical | Medium |
| E-04 | the MR is is strongly suppressed ∼ 2.4% at 2… | 1 | Supported | none | High |
| E-05 | The magnetoconductivity curve for 5 nm film at 2 K… | 2 | Unsupported | Major | Medium |
| E-06 | The obtained value of the pre-factor (α) remains within -0.2… | 2 | Contradicted | Major | Medium |
| E-07 | This crossover vanishes at T = 100 K. All MC… | 2 | Contradicted | Minor | High |
| E-08 | The positive magnetoresistance with a sharp low-field cusp in a… | 3 | Unsupported | Major | High |
| E-09 | Kohler scaling (see fig. S5 b-c) further supports the coexistence… | 1 | Cannot Evaluate | Minor | High |
| E-10 | ne = 1.745 × 1019 cm−3 , and nh =… | 2 | Cannot Evaluate | Minor | High |
| E-11 | This value of carrier concentration is comparable with other Dirac… | 1 | Contradicted | Minor | High |
| E-12 | provide compelling evidence of spin–orbit-coupled, phase-coherent transport in Bi/EuO… | 2 | Unsupported | Major | High |
| F-01 | Our results establish bismuthene–magnetic-insulator heterostructures as a viable experimental platform… | 3 | Partially Supported | Major | Medium |
| F-02 | fulfills the key ingredients anticipated for realizing magnetic higher-order topological… | 3 | Unsupported | Critical | High |
| F-03 | bismuthene on a ferromagnetic insulator such as EuO(111) is predicted… | 1 | Supported | none | High |
| F-04 | the topological phase can be tuned across a transition from… | 1 | Unsupported | Cosmetic | High |
| F-05 | EuO has the virtues of a higher magnetic ordering temperature… | 1 | Partially Supported | Minor | High |
| F-06 | the experimental realization of epitaxial bismuthene on a magnetic insulating… | 2 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen et al. 2020 | full_text | confirmed |
| C-002 | Reis et al. 2017 | full_text | confirmed |
| C-003 | Lu et al. 2015 | abstract | confirmed |
| C-004 | Santos et al. 2008 | full_text | confirmed |
| C-005 | Swartz et al. 2012 | full_text | confirmed |
| C-006 | Salehitaleghani et al. 2023 | full_text | confirmed |
| C-007 | Liu et al. 2024 | full_text | confirmed |
| C-008 | Stühler et al. 2019 | full_text | confirmed |
| C-009 | Ezawa 2018 | full_text | confirmed |
| C-010 | He et al. 2014 | full_text | confirmed |
| C-011 | Feng et al. 2015 | full_text | confirmed |
| C-012 | Han et al. 2022 | abstract | confirmed |
| C-013 | S. Zhang et al. 2016 | abstract | confirmed |
| C-014 | Koch et al. 2024 | full_text | confirmed |
| C-015 | Nagao et al. 2004 | abstract | confirmed |
| C-016 | Marcano et al. 2010 | abstract | confirmed |
| C-017 | H. Zhang et al. 2018 | abstract | confirmed |
| C-018 | Xiong et al. 2015 | full_text | confirmed |
| C-019 | Liu et al. 2012 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1, S2, S5 and S6 were not supplied; the arXiv listing has no ancillary files and no published version was found.
- Published versions of the sources were mostly not opened; arXiv or repository copies were read. Lu et al., Han et al., Zhang et al., Nagao et al., Marcano et al. and H. Zhang et al. were read as abstracts only.
- Several background references were not record-checked, and the original HLN paper was not opened; the formula is taken from Liu et al. (2012).
- Values read from plots carry reading uncertainty. The Fourier analysis and the M(T) digitisation used the embedded figure images, not raw data.
- The novelty search was limited to title searches.
- E-02 is Cannot Evaluate and rated Major because it is a headline observation.
