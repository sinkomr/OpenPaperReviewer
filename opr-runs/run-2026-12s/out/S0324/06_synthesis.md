# Review of "Phase-Resolved Electronic Structure of van der Waals ferromagnet Fe5−xGeTe2"

| | |
|---|---|
| Paper | arXiv:2612.13319v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines STM, spatially resolved Ge 3d photoemission and micro-ARPES on one commercial crystal of nominal Fe5−xGeTe2 and reports two kinds of region with different electronic structures, one matching a bulk Fe4GeTe2 reference. That central photoemission observation is well supported. What is weaker is the wrapping around it: the STM assignment of dark patches to Fe4GeTe2, the purity and exclusivity statements, the attribution of the temperature dependence to Fe(1) ordering, the contrast with the Fe4 domain, and the novelty and device implications. The most important single reason is that no measurement in the paper determines Fe content, and earlier STM and ARPES work shows that Fe(1) site order and vacancies alone produce 1×1 areas and different temperature behaviour.

**In plain language.** The crystal seems to contain patches that behave electronically in two different ways, and one kind looks like a related compound with less iron. The paper does not measure how much iron is in any patch. Some of its explanations have other possible causes that it does not test.

## 2. What the paper establishes

- Two surface appearances, smooth and mottled, and √3 ordering in the smooth and light areas (B-02, B-04, B-05, B-07).
- Two Ge 3d line shapes in separate places and two clearly different Fermi surfaces at 20 K (C-02, C-04).
- The minority termination closely resembles a bulk Fe4GeTe2 reference in core level and ARPES (C-05). This comparison against a reference crystal, under stated settings, is a solid control.
- Sharp features of the majority domain weaken on warming and return on a second ramp (within D-01, D-02); the transition temperature range agrees with the literature (D-04, D-07).
- Background statements on Curie temperature trend, split-site order and beam footprint stand (A-01, A-05, C-01).

## 3. Main problems

### 3.1 Critical

None. Every headline claim survives in a narrower form.

### 3.2 Major

#### I-1: STM does not establish that dark areas are Fe4GeTe2 (B-03, B-09)

The assignment rests on absent √3 order and a ≈0.5 Å step. Fe5GeTe2 with uniform or vacant Fe(1) also gives 1×1. The study cited as agreeing, Luo et al., assigns its 1×1 region to Fe5GeTe2 (UUU with Fe(1) vacancies), not to Fe4GeTe2 [C-003]. The paper's next sentence does report Luo's all-up Fe5 reading of the clean region, yet calls the conclusions similar. Sinha et al. assign 1×1 areas to Fe(1) deficiency [C-004], which favours missing Fe but not a separate phase. Photoemission does find an Fe4-like termination, but in ~100 µm patches not registered to these nm-scale areas. The lattice-parameter explanation of the step would need about 17 aligned Fe4 monolayers (B-08). Resolve with bias-dependent STS on both areas against the reference crystal.

#### I-2: Composition, purity and exclusivity are not measured (C-06, C-07, C-08)

No EDX, WDS or core-level quantification appears. The "Fe4" Ge 3d trace has a shoulder; a reviewer fit assigns it about 0.2–0.3 of a second, Fe5-like component for shifts of the reference by 0.02–0.05 eV (≈0.1 at zero shift, ≈0.34 at 0.07 eV; calculation assuming rigid line shapes). STM and photoemission are never registered to the same regions. Point vacancies within Fe5 areas are not excluded, and single-crystal refinement of the nominal Fe5 compound finds about 87% of the fifth Fe present (Fe4.87) [C-001]. What stands: spatially separate, electronically different terminations exist. Resolve with intensity-ratio composition on the same spots.

#### I-3: Abruptness and the Fe4 contrast are overstated (D-01, D-03)

Fig. 3b shows the peak still present at 101 K and gone at 143 K; the maps fade steadily from 24 to 125 K. Fig. 3d has no temperatures. The Fe4 control uses a different cut (Γ–K vs Γ–M), polarization and photon energy, and its inner peaks largely wash out by 200 K. What stands: the Fe5 features weaken strongly by about 100–140 K, and the Fe4 cut measured shows no step. Resolve with matched fine-step series and fitted widths.

#### I-4: The link to Fe(1) ordering is a temperature coincidence (E-01)

No order parameter is measured on this crystal and no band is shown to shift, split or appear. Wu et al. report the 100 K discontinuity in the site-disordered phase and a smooth evolution in the √3 site-ordered phase at equal Fe content [C-005]; the paper identifies its Fe5 areas by √3 order. This tension needs to be addressed, for example by checking site order in the ARPES spot.

#### I-5: Earlier phase-resolved work is not discussed (F-01)

Wu et al. and Gao et al. report temperature-dependent ARPES of two Fe5−xGeTe2 site-order phases [C-019, C-005, C-006]. A limited search found no earlier ARPES separating Fe4 and Fe5 domains, so the narrower statement on p. 2 (first view of how Fe deficiency is accommodated) may hold if limited to that comparison.

#### I-6: Implications for torques, chirality and devices exceed the data (F-02, F-03)

No torque, DMI, spin or transport measurement, and no control of the phases, is presented. What stands: knowing which phase is probed matters for reproducibility.

## 4. Minor and cosmetic points

- A-02: the premise that uniform vacancies versus domains was unclear should state what Ni et al. [C-007] and STM studies [C-003, C-004] had already found.
- D-08 (contradicted by its source): ref. [36] shows roughly linear resistivity below ≈120 K and nearly flat above, not quadratic-to-linear [C-002].
- D-06 (contradicted by its source): ref. [24] reports magnetic intensity on existing (101) and (104) reflections and a diminishing hyperfine field, not a new reflection [C-001].
- D-05, D-09: "fluctuates" and "order-disorder" are stated more firmly than the sources allow.
- E-02: exchange splitting is not favoured by the unshifted momentum distribution peak. E-03: the "within 10 K" Stoner statement has no source; mean-field theory gives about half saturation there.
- E-04, B-10, F-05: could not be evaluated from the sources reached. F-06: asserted without evidence.
- A-03: the source puts the stability limit above n = 6, not 5. A-04: c depends on thermal history. B-01: the reference crystal is a second crystal. B-06: histogram not shown. F-04: ordering temperatures do not differ "markedly".
- C-03, D-02: shoulder on the Fe4 trace; unlabelled Fig. 3d and a vertical intensity seam in its last panel.
- Fig. 1e scale bar implies lattice spots 1.32 times farther out than a = 4.04 Å gives (Methods, Topic 1).
- Fig. 2 caption panel letters for the maps and ARPES do not match the figure; the E−E_F axes of Fig. 2 show positive values below E_F.
- Ref. [14] concerns Fe3GeTe2 and is cited for Fe5GeTe2 properties (A-01).

## 6. References

Refs. [39] and [43] support their use; [29] supports the off-stoichiometry statement; [35] supports the reorientation and states the stability limit differently. [36] contradicts the resistivity statement, [24] the neutron statement, [37] the corroboration of the phase assignment. [31], [42], [44] and [3], [4], [8], [45], [46] could not be judged from what was reached.

## 7. Methods

The ARPES comparison of terminations with a reference crystal is sound and the repeated temperature ramp is a useful check. Gaps: no methods section, no composition or thermal history, no STM spectroscopy or calibration statement, no core-level quantification, a temperature series without fits, drift control or a matched control, and no data statement.

## 8. What would settle the open questions

No Critical finding needs resolving. In order of value:

1. Core-level intensity-ratio composition (Fe, Ge, Te) on the same spots as ARPES, referenced to the Fe4GeTe2 crystal.
2. Bias-dependent STS on 1×1 and √3 areas, compared with the reference crystal.
3. Matched, fine-step temperature series on both domain types with fitted widths and position tracking.
4. Site-order and magnetization characterization; slow-cooled versus quenched pieces.
5. A methods section, data deposit and corrections to the descriptions of refs. [24], [36], [37].

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: mottled areas are Fe5 + Fe4 | established in part |
| C-06: pure Fe5 and Fe4 regions coexist | established in part |
| C-07: deficiency sits in segregated domains | established in part |
| C-08: distinct phases, not point disorder | established in part |
| D-01: features vanish abruptly at 100–125 K | established in part |
| D-03: Fe4 domain unchanged to 200 K | established in part |
| E-01: Fe5 reconstruction tied to Fe(1) order | established in part |
| F-01: phase-resolved structure for the first time | established in part |
| F-02: parameters governing SOT/DMI states | established in part |
| F-03: materials-design pathway | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fe content raises ordering temperature | 1 | Supported | none | High |
| A-02 | Uniform vacancies or domains unclear | 2 | Partially Supported | Minor | Medium |
| A-03 | x>5 compounds unstable | 1 | Partially Supported | Minor | High |
| A-04 | c-axis lattice parameters | 1 | Partially Supported | Minor | High |
| A-05 | Split-site √3 superstructure observed | 1 | Supported | none | Medium |
| B-01 | Same crystal, fresh cleaves | 1 | Partially Supported | Minor | High |
| B-02 | Two surface appearances | 1 | Supported | none | High |
| B-03 | Mottled = Fe5 + Fe4 | 2 | Partially Supported | Major | Medium |
| B-04 | √3 order in smooth Fe5 area | 1 | Supported | none | High |
| B-05 | Light √3, dark 1x1 at 4 K | 1 | Supported | none | Medium |
| B-06 | Dark regions lower by 0.5 Å | 1 | Cannot Evaluate | Minor | Medium |
| B-07 | Fe4 lacks split site and √3 | 1 | Supported | none | Medium |
| B-08 | Height step from accumulated c | 2 | Unsupported | Minor | High |
| B-09 | Luo corroborates assignment | 2 | Contradicted | Major | High |
| B-10 | Ly attribution of Fe4 regions | 1 | Cannot Evaluate | Minor | Low |
| C-01 | Beam footprint | 1 | Supported | none | Medium |
| C-02 | Two domain types in Ge 3d maps | 1 | Supported | none | High |
| C-03 | Fe4 domain spectrum matches bulk reference | 2 | Partially Supported | Minor | Medium |
| C-04 | Very distinct Fermi surfaces | 2 | Supported | none | High |
| C-05 | Minority termination is Fe4GeTe2 | 2 | Supported | none | Medium |
| C-06 | Pure Fe5 and Fe4 regions coexist | 2 | Partially Supported | Major | Medium |
| C-07 | Deficiency in segregated domains | 2 | Partially Supported | Major | Medium |
| C-08 | Distinct phases not point disorder | 2 | Partially Supported | Major | Medium |
| D-01 | Features vanish abruptly 100-125 K | 2 | Partially Supported | Major | High |
| D-02 | Two ramps reproduce transition | 1 | Partially Supported | Minor | Medium |
| D-03 | Fe4 domain unchanged to 200 K | 2 | Partially Supported | Major | Medium |
| D-04 | Matches known transition | 1 | Supported | none | High |
| D-05 | Fifth Fe fluctuates until 120 K | 1 | Partially Supported | Minor | High |
| D-06 | New neutron reflection evidence | 1 | Contradicted | Minor | High |
| D-07 | Transition in other probes; Co | 1 | Supported | none | Medium |
| D-08 | Resistivity quadratic to linear | 2 | Contradicted | Minor | High |
| D-09 | Fe4 transition is reorientation | 1 | Partially Supported | Minor | High |
| E-01 | Fe5 reconstruction tied to Fe(1) ordering | 2 | Partially Supported | Major | Medium |
| E-02 | Exchange splitting simplest | 2 | Unsupported | Minor | Medium |
| E-03 | Stoner splitting abrupt within 10 K | 2 | Unsupported | Minor | Medium |
| E-04 | Similarity to Fe3GeTe2 | 2 | Cannot Evaluate | Minor | Low |
| F-01 | Phase-resolved structure for the first time | 2 | Partially Supported | Major | Medium |
| F-02 | Stoichiometry and order govern SOT/DMI states | 2 | Partially Supported | Major | Medium |
| F-03 | Materials-design pathway | 2 | Partially Supported | Major | High |
| F-04 | Fe5 and Fe4 ordering temperatures differ markedly | 1 | Partially Supported | Minor | High |
| F-05 | Co/Ni alloys prone to phase separation | 2 | Cannot Evaluate | Minor | Low |
| F-06 | Disorder helps SOT and textures | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | May et al., Ferromagnetism Near Room Temperature in the Cleavable van der Waals Crystal Fe5GeTe2, ACS Nano 13, 4436 (2019) | full_text | confirmed |
| C-002 | May, Bridges, McGuire, Physical properties and thermal stability of Fe5-xGeTe2 single crystals (2020 arXiv version of Phys. Rev. Materials 3, 104401, 2019) | full_text | confirmed |
| C-003 | Luo et al., Direct evidence of coupling between charge density wave and Kondo lattice in ferromagnet Fe5GeTe2, Nat. Commun. 16, 5080 (2025) | full_text | confirmed |
| C-004 | Sinha et al., Nanoscale Electronic Phase Separation Driven by Fe-site Ordering in Fe5-xGeTe2 (2026) | full_text | confirmed |
| C-005 | Wu et al., Dichotomy of flat bands in the van der Waals ferromagnet Fe5GeTe2 (2025) | full_text | confirmed |
| C-006 | Gao et al., Interaction-driven flat band and charge order in Fe5GeTe2 (2025) | full_text | confirmed |
| C-007 | Ni et al., Mesoscale Magnetostructural Phase Separation in Fe-deficient Fe5GeTe2, Advanced Materials 38, e15150 (2026) | abstract | confirmed |
| C-008 | Seo et al., Nearly room temperature ferromagnetism in a magnetic metal-rich van der Waals metal, Science Advances 6, eaay8912 (2020) | full_text | confirmed |
| C-009 | Ly et al., Direct Observation of Fe-Ge Ordering in Fe5-xGeTe2 Crystals and Resultant Helimagnetism, Advanced Functional Materials 31, 2009758 (2021) | abstract | confirmed |
| C-010 | May et al., Tuning Magnetic Order in the van der Waals Metal Fe5GeTe2 by Cobalt Substitution (2020) | full_text | confirmed |
| C-011 | Tian et al., Tunable magnetic properties in van der Waals crystals (Fe1-xCox)5GeTe2 (2020) | full_text | confirmed |
| C-012 | Sobota, He, Shen, Angle-resolved photoemission studies of quantum materials (arXiv version 2020; Rev. Mod. Phys. 93, 025006, 2021) | full_text | confirmed |
| C-013 | Shard, Practical guides for x-ray photoelectron spectroscopy: Quantitative XPS, J. Vac. Sci. Technol. A 38, 041201 (2020) | abstract | confirmed |
| C-014 | Chen et al., Pervasive beyond Room-Temperature Ferromagnetism in a Doped van der Waals Magnet, Phys. Rev. Lett. 128, 217203 (2022) | abstract | confirmed |
| C-015 | Ngaloy et al., Strong In-Plane Magnetization and Spin Polarization in (Co0.15Fe0.85)5GeTe2/Graphene van der Waals Heterostructure Spin-Valve at Room Temperature, ACS Nano 18, 5240 (2024) | abstract | confirmed |
| C-016 | Zhao et al., Coexisting Non-Trivial Van der Waals Magnetic Orders Enable Field-Free Spin-Orbit Torque Magnetization Dynamics, Advanced Materials 37, 2502822 (2025) | abstract | confirmed |
| C-017 | Wang et al., Layer-Number-Dependent Magnetism in the Co-Doped van der Waals Ferromagnet Fe3GaTe2, Nano Letters 24, 4141 (2024) | abstract | confirmed |
| C-018 | Cho et al., Polymorphic Spin Ordering in a Single-Crystalline Cobalt-Doped Fe3GaTe2, ACS Nano 19, 41033 (2025) | abstract | confirmed |
| C-019 | Wu et al., Reversible non-volatile electronic switching in a near-room-temperature van der Waals ferromagnet, Nat. Commun. 15, 2739 (2024) | full_text | confirmed |
| C-020 | Xu et al., Signature for non-Stoner ferromagnetism in the van der Waals ferromagnet Fe3GeTe2, Phys. Rev. B 101, 201104 (2020) | metadata | unverified |
| C-021 | Gao et al., Spontaneous (Anti)meron Chains in the Domain Walls of van der Waals Ferromagnetic Fe5-xGeTe2, Advanced Materials 32, 2005228 (2020) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists for the paper; its data are not available.
- Full text of ref. [31] and of [3], [4], [8], [29], [42], [45], [46] was not read; ref. [44] was not read at all. The publisher versions of [36] and [23] were not opened (preprints were). The supplement of ref. [37] was not read.
- Refs. [1], [2], [5]–[22], [25]–[28], [30], [32]–[34], [38], [40], [41] were checked for record only at most.
- The literature search for earlier phase-resolved work was limited.
- Values read from figures come from rendered images of the PDF.
