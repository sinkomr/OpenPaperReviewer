# Review of "Field-free superconducting diode and tunable vortex dynamics in NbN/FePt stripe-domain heterostructures"

| | |
|---|---|
| Paper | arXiv:2610.30556v1 |
| Notices on the paper | none found on the arXiv listing. A journal version exists (doi:10.1088/1361-6668/aecbba, no update notice in Crossref); it was not opened or reviewed |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports field-free superconducting diode behaviour in NbN/FePt and NbN/AlN/FePt bridges, set by remanent stripe domains, and studies the flux-flow instability under perpendicular field. The central transport result holds: the nonreciprocity is large, follows the preparation angle, survives the AlN spacer and exchanges branches when the magnetization is reversed. The weaker parts are in the instability analysis and the closing interpretation. The abstract says the apparent velocities are below those of bare NbN, but gives no bare-film number, and Fig. 8c reaches about 19 km/s where one source, read as an abstract, reports up to 6 km/s for NbN bridges near Tc. Parallel-stripe velocities in Fig. 8f (19 mT) and Fig. 9b (28 mT) differ by a factor of about 1.8. The conclusion that internal pinning controls the onset of dissipation was not tested.

**In plain language.** A thin superconductor under a magnetic film carries more current one way than the other, with no external magnet, and the preferred direction can be set beforehand. That result is convincing for the devices shown. Some statements about how fast magnetic vortices move in these devices, and why, are less firmly supported.

## 2. What the paper establishes

- Both stacks show zero-field nonreciprocity that depends on the preparation angle and nearly vanishes for stripes along the current at 4.5 K (F-01, C-01, C-02, C-03, C-06). The efficiency reaches about 62% at 8–9 K in NbN/FePt and about 38% at 13 K with the spacer; at 4.5 K the values are about 43% and 24% (C-01, C-05, C-11).
- The effect is tied to the FePt magnetization (C-04), and reversal of M exchanges the branches, shown at 6 mT (E-01).
- The AlN spacer restores Tc from 9.7 to 15.5 K while the diode effect remains (A-06, A-08).
- The micromagnetic model gives edge fields of opposite sign from a coherent in-plane remanence, which is a sound basis for an edge-barrier picture (B-01 to B-04). As an interpretation, the proposed mechanism is consistent with the data (D-01). An order-of-magnitude estimate made for this review agrees that regular stripes need not hold spontaneous vortices (D-03).
- The superconducting length scales, self-field and depairing estimate reproduce (B-05, D-05, D-07).
- Method strengths: the preparation angle is varied finely, raw I–V points are shown, the velocity is labelled apparent, and the text states that transport cannot map the vortex distribution.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The comparison with bare-NbN velocities is not shown (E-15)

The abstract states that the apparent velocities are below those reported for bare NbN films. No bare-film value appears in the paper. With negative current, Fig. 8c reaches about 19 km/s at 4.5 mT for perpendicular stripes (15 km/s at 6 mT) and at 3 mT for 45° stripes. A study of bare NbN microbridges cited elsewhere in the paper reports velocities up to 6 km/s [C-001, abstract only]; its title places it near Tc, so it is not a matched comparison at 4.5 K. The two sources cited for the comparison could not be read for values [C-012, C-011], and they may report larger low-field values. The paper does call these velocities apparent (p. 11), but the abstract compares them all the same. The Fig. 9 values, 5.4 km/s or less from 16 mT, are compatible with the statement. Resolution: overlay bare-NbN data at matched field and temperature.

#### I-2: Figs. 8 and 9 give different velocities for the same sample at nearby fields (E-09)

For NbN/AlN/FePt with stripes parallel to the current, Fig. 8f gives 2.9–3.3 km/s at 18–19 mT, while Fig. 9b gives 1.6 km/s at 28 mT and 2.1 km/s at 42 mT, both at 4.5 K. Fig. 9 starts from configuration II and Fig. 8f from configuration I; for an ideal bridge the matching Fig. 8f series is negative current, near 2.9 km/s, and the other polarity is farther off. NbN/FePt also differs (Fig. 8c against Fig. 9a near 16–18 mT). Reading errors are 0.1–0.3 km/s. Near 19 mT, Fig. 8 gives a similar perpendicular-to-parallel ratio (about 1.3, negative current) in both stacks, whereas Fig. 9 gives 2.3 with the spacer (28 mT) and 1.1 without (16 mT). The larger, longer-lasting contrast that the conclusions assign to the spacer sample rests on Fig. 9; above about 50 mT nothing contradicts it, but its repeatability is not shown. Different preparations, field sources or VLO criteria, or edges that are not mirror images (p. 11), could explain the gap; the paper does not say how large these effects are. Resolution: tabulated VLO for both figures and repeat preparations.

![Fig. 8f beside Fig. 9b](figures/fig8f_vs_fig9b.png)

*Compare the parallel-stripe points (circles; open circles in the right panel) near 20–30 mT. From Figs. 8f and 9b of Zapata et al., arXiv:2610.30556v1; cropped and placed side by side. Note the different axis units (mT and T).*

## 4. Minor and cosmetic points

- A-07: effective superconducting thickness below 5 nm rests on sources that could not be read.
- A-11: a sharp reversal at Hc does not show coherent reorientation.
- C-07: Fig. 6c is flat from about 40° to 90°, its highest point is at 53°, and it plots eleven angles offset to 3, 13, …, 93° while the legend lists ten from 0 to 90°.
- C-12: the larger critical current with the spacer is about 4.5 mA in Fig. 7, not 4 mA; D-06 then gives about 21%, not 19%.
- C-15, C-16: preparation above Tc and pulse-duration independence are asserted without data.
- D-08: stronger pinning in NbN is one candidate cause of the resistive foot.
- D-11: the conclusions' split between an edge asymmetry that selects the polarity and an internal pinning landscape that controls the onset is half tested. Polarity follows the magnetization; internal pinning was never varied or measured, which the paper's own caveats on pp. 10–11 and 13 largely allow for. Bridges of different width or stripe-defect density would test it.
- D-10, F-06: internal-vortex activation and the design outlook are untested proposals.
- E-07: Fig. 9a peaks near 5.4 km/s, not 5.7.
- E-13: the saturation-field statement could not be checked in [40].
- Uncapped NbN Tc is given as about 16 K (p. 1) and about 17 K (p. 2), both citing [39].
- No uncertainties in Figs. 8 and 9; no data or code availability statement; number of devices unstated; Fig. 5 has no scale bar.

## 6. References

All 52 identifiers looked up match the printed references; [29] was not looked up, and [35] carries an erratum that does not bear on any claim. The preprints on Mo2N/FePt [23] and [27], and [10], [17], [50], [51], support their use. [14], [18] and [41] were read as abstracts only and support the main point cited, not every parameter or detail. [37] and [48] could not be read; [53]'s abstract gives no velocity.

## 7. Methods

The angle dependence and branch exchange are good internal controls. The critical current uses a single 5 µV criterion on broad transitions, without tabulated values. One device per stack appears to be shown. The velocity analysis states no criterion for VLO, and at millitesla fields the applied field is not a vortex density. The simulation is fully parameterized, with cells about equal to the exchange length and no convergence test.

## 8. What would settle the open questions

1. VLO values behind Figs. 8 and 9 in one table, with repeat preparations (I-2).
2. Bare-NbN vLO(H) from the same growth and geometry (I-1).
3. Bridges with different widths or stripe-defect density (D-11).
4. A zero-field I–V pair for configurations I and II.
5. Ic± table at two criteria, and the angle calibration of Fig. 6c.
6. Vortex imaging or time-dependent Ginzburg–Landau modelling of the edge picture.

No Critical finding was made.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-08: Role of the AlN spacer | established |
| C-01: Zero-field efficiency in NbN/FePt | established |
| C-02: Suppression for parallel stripes | established |
| C-03: Persistence with the spacer | established |
| C-04: Magnetic origin | established |
| D-01: Proposed mechanism | established |
| E-14: Field modifies the instability | established |
| E-15: Velocities below bare NbN | established in part |
| F-01: Reconfigurable field-free diode | established |
| F-02: Route to control | established |

## Appendix A: Verdict for every claim

66 claims: 51 Supported, 9 Partially Supported, 4 Unsupported, 0 Contradicted, 2 Cannot Evaluate.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | NbN lattice parameters | 1 | Supported | — | High |
| A-02 | NbN coherent thickness | 1 | Supported | — | High |
| A-03 | Surface roughness | 1 | Supported | — | Medium |
| A-04 | Stripe period | 1 | Supported | — | High |
| A-05 | Matching field | 1 | Supported | — | High |
| A-06 | Critical temperatures | 1 | Supported | — | High |
| A-07 | Proximity attribution and effective thickness | 2 | Cannot Evaluate | Minor | Low |
| A-08 | Role of the AlN spacer | 2 | Supported | — | Medium |
| A-09 | Saturation magnetization | 1 | Supported | — | High |
| A-10 | Remanence and coercivity | 1 | Supported | — | High |
| A-11 | Coherent reversal | 2 | Partially Supported | Minor | Medium |
| A-12 | Programmable stripe angle | 1 | Supported | — | Medium |
| B-01 | Transverse field profile | 1 | Supported | — | Medium |
| B-02 | Edge enhancement | 2 | Supported | — | Medium |
| B-03 | Robustness across two calculations | 1 | Supported | — | Medium |
| B-04 | Magnetostatic basis for polarity reversal | 1 | Supported | — | High |
| B-05 | Self-field is small | 1 | Supported | — | High |
| C-01 | Zero-field efficiency in NbN/FePt | 2 | Supported | — | High |
| C-02 | Suppression for parallel stripes | 2 | Supported | — | High |
| C-03 | Persistence with the spacer | 2 | Supported | — | High |
| C-04 | Magnetic origin | 2 | Supported | — | Medium |
| C-05 | 4.5 K values, NbN/FePt | 1 | Supported | — | High |
| C-06 | Angular dependence | 2 | Supported | — | High |
| C-07 | Position of the maximum | 1 | Partially Supported | Minor | High |
| C-08 | Temperature dependence at 90° | 2 | Supported | — | High |
| C-09 | Temperature dependence at 45° | 1 | Supported | — | High |
| C-10 | Temperature dependence at 0° | 2 | Supported | — | High |
| C-11 | Efficiency with spacer at 4.5 K | 1 | Supported | — | High |
| C-12 | Larger critical current with spacer | 1 | Partially Supported | Minor | Medium |
| C-13 | Temperature dependence with spacer, 90° | 1 | Supported | — | High |
| C-14 | Spacer sample at 0° | 1 | Supported | — | High |
| C-15 | Preparation above Tc | 1 | Unsupported | Minor | High |
| C-16 | Pulse duration | 1 | Unsupported | Minor | High |
| D-01 | Proposed mechanism | 2 | Supported | — | Medium |
| D-02 | Interior vortices matter little | 2 | Supported | — | Medium |
| D-03 | Few or no vortices in regular stripes | 2 | Supported | — | Medium |
| D-04 | Hc1 comparison is not enough | 1 | Supported | — | High |
| D-05 | Length and field scales | 1 | Supported | — | High |
| D-06 | Fraction of depairing current | 1 | Partially Supported | Minor | Medium |
| D-07 | Well below depairing | 1 | Supported | — | High |
| D-08 | Pinning in NbN | 2 | Partially Supported | Minor | Low |
| D-09 | Bifurcations may host vortices | 1 | Supported | — | High |
| D-10 | Activation of internal vortices | 2 | Unsupported | Minor | Medium |
| D-11 | Edge selects polarity, interior controls onset | 2 | Partially Supported | Minor | Medium |
| D-12 | Why rotation suppresses the effect | 1 | Supported | — | High |
| E-01 | Branch exchange on reversal | 2 | Supported | — | High |
| E-02 | Field dependence, NbN/FePt | 1 | Supported | — | High |
| E-03 | Field dependence, spacer sample | 1 | Supported | — | High |
| E-04 | Persistence to 18 mT | 2 | Supported | — | High |
| E-05 | Polarity contrast in velocity | 2 | Supported | — | High |
| E-06 | Lower velocities with spacer | 1 | Supported | — | High |
| E-07 | Peak velocity in Fig. 9a | 1 | Partially Supported | Minor | High |
| E-08 | Fields where orientation contrast vanishes | 1 | Supported | — | High |
| E-09 | Low-field velocities by orientation, spacer sample | 2 | Partially Supported | Major | Medium |
| E-10 | Instability field range | 1 | Supported | — | High |
| E-11 | Power density at instability | 1 | Supported | — | Medium |
| E-12 | Plateau and LO limit | 1 | Supported | — | Medium |
| E-13 | Field below FePt perpendicular saturation | 1 | Cannot Evaluate | Minor | Medium |
| E-14 | Field modifies the instability | 1 | Supported | — | High |
| E-15 | Velocities below bare NbN | 1 | Partially Supported | Major | Medium |
| F-01 | Reconfigurable field-free diode | 2 | Supported | — | Medium |
| F-02 | Route to control | 2 | Supported | — | Medium |
| F-03 | Benchmark comparison | 2 | Supported | — | Medium |
| F-04 | Extension to higher temperatures | 1 | Supported | — | High |
| F-05 | Earlier Mo2N result | 1 | Supported | — | High |
| F-06 | Design outlook | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Haberkorn N, Lee Y, Lee C, Yun J, Verón Lagger F, Sirena M, Kim J, Probing the quasiparticle relaxation time in ultrathin NbN microbridges via Larkin–Ovchinnikov instability near Tc, ACS Appl. Electron. Mater. 6, 5077 (2024) | abstract | confirmed |
| C-002 | Cruz J S, De Biasi E, Zapata J C, Lee Y, Kim J, Haberkorn N, High-efficiency field-free superconducting diodes in Mo2N/FePt bilayers (2026) | full_text | confirmed |
| C-003 | Hou Y et al., Ubiquitous superconducting diode effect in superconductor thin films, Phys. Rev. Lett. 131, 027001 (2023) | full_text | confirmed |
| C-004 | Li J et al., Field-free superconducting diode enabled by geometric asymmetry and perpendicular magnetization, Adv. Mater. 38, e11414 (2026) | full_text | confirmed |
| C-005 | Zapata J C, De Biasi E, Sirena M, Kim J, Haberkorn N, Field-free memory-programmable superconducting diode, Adv. Funct. Mater. 36, e75836 (2026) | abstract | confirmed |
| C-006 | Carapella G, Sabatino P, Costabile G, Asymmetry, bistability, and vortex dynamics in a finite-geometry ferromagnet-superconductor bilayer structure, Phys. Rev. B 81, 054503 (2010) | abstract | confirmed |
| C-007 | Di Giorgio C et al., Observation of superconducting vortex clusters in S/F hybrids, Sci. Rep. 6, 38557 (2016) | full_text | confirmed |
| C-008 | Bobba F et al., Vortex-antivortex coexistence in Nb-based superconductor/ferromagnet heterostructures, Phys. Rev. B 89, 214502 (2014) | full_text | confirmed |
| C-009 | Chockalingam S P et al., Tunneling studies in a homogeneously disordered s-wave superconductor: NbN, Phys. Rev. B 79, 094509 (2009) | full_text | confirmed |
| C-010 | Hazra D et al., Superconducting properties of very high quality NbN thin films grown by high temperature chemical vapor deposition, Supercond. Sci. Technol. 29, 105011 (2016) | full_text | confirmed |
| C-011 | Haberkorn N, Zapata J C, Lee Y, Lee C, Yun J, Kim J, Phonon bottleneck limits vortex-induced quasiparticle relaxation in epitaxial NbN thin films, J. Mater. Chem. C 13, 21860 (2025) | abstract | confirmed |
| C-012 | Zapata J C, Lee Y, Kim J, Haberkorn N, Vortex critical velocities in metallic-capped epitaxial NbN thin films, Thin Solid Films 824, 140710 (2025) | metadata | unverified |
| C-013 | Blatter G et al., Influence of thickness and domain structure on the vortex instability of superconducting/ferromagnetic bilayers, Supercond. Sci. Technol. 37, 035007 (2024) | abstract | confirmed |
| C-014 | Zapata J C, Troiani H, Kim J, Haberkorn N, Inverse-proximity Tc collapse at transparent NbN/permalloy interfaces, Solid State Commun. 416, 116492 (2026) | metadata | unverified |
| C-015 | Zapata J C, Lee Y, Kim J, Haberkorn N, Uncapped few-unit-cell NbN films for two-dimensional superconducting electronics, Mater. Lett. 422, 141285 (2026) | metadata | unverified |
| C-016 | Clem J R, Kogan V G, Kinetic impedance and depairing in thin and narrow superconducting films, Phys. Rev. B 86, 174521 (2012) | full_text | confirmed |
| C-017 | Dobrovolskiy O V et al., Ultra-fast vortex motion in a direct-write Nb-C superconductor, Nat. Commun. 11, 3291 (2020) | full_text | confirmed |
| C-018 | Vansteenkiste A et al., The design and verification of MuMax3, AIP Adv. 4, 107133 (2014) | full_text | confirmed |
| C-019 | Blatter G, Sirena M, Lee Y, Kim J, Haberkorn N, Tuning vortex critical velocity in Mo2N thin films via striped magnetic domain configuration, Phys. Lett. A 494, 129284 (2024) | full_text | confirmed |
| C-020 | Zapata J C, Do N T, Moon K-W, Lee Y, Lee C, Hwang C, Kim J, Haberkorn N, Vortex dynamics and GHz-range washboard frequencies in NbN/ferromagnet hybrids without vortex-magnon coupling, Mater. Sci. Eng. B 328, 119334 (2026) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; all plot values were read from the PDF figures, with the stated reading uncertainties.
- [37], [38], [45], [48] were not reached beyond their records after OpenAlex and arXiv searches; [53], [41], [18], [14], [40] were read as abstracts only.
- [10], [17], [23], [27] and others were read as arXiv versions.
- The journal version of the paper was not opened; it may differ from v1.
- The vortex-energy and screening-current considerations are the review's own estimates, not validated by simulation.
