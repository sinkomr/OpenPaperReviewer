# Review of "Field-driven phase transition crossover in kagome antiferromagnet Mn3-xCoxSn"

| | |
|---|---|
| Paper | arXiv:2610.16189v1 |
| Notices on the paper | none found on the arXiv listing. A published version (Phys. Rev. B 114, 334423, online 24 Dec 2026) exists and was not opened [C-009] |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews the arXiv preprint; the journal version may differ.

## 1. Summary

The paper compares a Mn3Sn crystal with a Co-substituted one (Mn2.75Co0.25Sn) by resistivity, magnetization and magnetocaloric analysis, and reports a field-driven change from first-order to second-order transition. The measurements show that the two crystals behave very differently: the Co crystal has new magnetic anomalies near 210 and 175 K and an entropy change of opposite sign and about 200 mJ/kg K at 6 T. The change of transition order is not established. The main reason is that its tests do not discriminate as applied: the exponent criterion is used without the overshoot that defines it, and the rescaled curves do not follow the stated construction, so a field-broadened merging of two features explains the data equally well.

**In plain language.** Adding a little cobalt changes how this magnetic crystal responds to temperature and magnetic field, and that change is measured. The paper also says a magnetic field turns an abrupt transition into a gradual, continuous one of a particular kind. The analysis shown cannot tell that apart from two overlapping transitions simply blurring together.

## 2. What the paper establishes

- Crystals of the hexagonal phase at both compositions, with EDS values close to nominal (A-01, A-02).
- Mn3Sn is metallic with a spin-reorientation anomaly at 278 K, seen in two probes, and order persisting above 400 K (B-01, C-01).
- The Co crystal's susceptibility anisotropy at 150 K is near 1 (C-06).
- Opposite signs of the entropy change: inverse for Mn3Sn (29 mJ/kg K, 4 T) and conventional for the Co crystal (207 mJ/kg K, 6 T), with a much broader peak (D-01, D-03, D-04, D-09). This comparison with a parent crystal measured in the same work is a useful design.
- The susceptibility anomaly of Mn3Sn moves up by about 10 K at 6 T (G-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The first-to-second-order crossover is not shown (E-10, E-01, E-03, E-04, E-05, E-07, E-08, E-09, G-02)

The claim rests on four readings of one M(H) data set.

- *Exponent n.* The cited criterion is a maximum of n above 2 near the transition, with n tending to 2 in the paramagnet and very low fields excluded [C-001]. Fig. 5b instead has minima at the transitions and n of 3.3 to 4.2 far from them. By the rule as the paper applies it, 75 K would be first order (E-01, E-03, E-05). In Mn3Sn, n just below T_S also falls from above 2 to below 2 with field, so the parent crystal does not serve as a control for this test (E-04).
- *Universal curve.* Eq. (4) puts every curve at 0.5 when θ = 1. Fig. 5e spans about 0.2 to 0.7 there, and the Co high-field curves sit near 0.33 (E-08). The visual overlap above 1-2 T is then of unknown construction (E-07).

![Fig. 5e: rescaled Mn3Sn curves that do not pass through one point at θ = 1](figures/fig5e.png)

*At θ = 1 (just left of the dashed θ = 1.3 line) the curves should all equal 0.5. Panel from Fig. 5e of Paul and Sow, arXiv:2610.16189v1; cropped.*

- *Dispersion.* The 73% to below 5% figures have no plot, θ or reference set (E-09).
- *Fig. 6b.* The boundaries at 0.2 and 2 T follow a second peak moving past the chosen θ = 1.3 (G-02).

What is seen is that two low-field features become one broad peak at high field. A field-broadened merging, or a first-order line ending in a crossover, gives this without any second-order transition. Resolving it needs hysteresis or latent heat followed as a function of field.

### 3.2 Major

#### I-2: The Co crystal's transitions and spin states are not identified (C-04, C-10)

A transition near 210-220 K and one near 175 K are measured. That cobalt induces the first is not shown. The authors' own undoped crystal shows no such transition (Fig. 3a), which counts for their reading, but it is one crystal, and undoped Sn-flux Mn3Sn can have a transition at 200-214 K [C-003, C-008]. The 175 K anomaly is called the shifted spin reorientation, yet the susceptibility below it is about 40 times that of Mn3Sn's spiral state. An independent study of Co-substituted Sn-flux crystals reports only a single antiferromagnetic transition at 385 K for x = 0.33, and states the same for its other Co contents including 0.26 [C-008; those curves are in its supplement, not read]. Growth differences may explain this; the paper does not discuss the study, which was published some months before the preprint. Neutron diffraction and a concentration series would settle it.

#### I-3: The phase diagram mixes measured lines with unmeasured labels (G-03)

The lines in Fig. 6a are susceptibility anomaly positions. The spin-structure labels have no diffraction behind them, and the regions of Fig. 6b depend on I-1.

#### I-4: The cause of the transition shift is not tested (C-12)

The Conclusions attribute the shift to 175 K to lattice contraction and disorder scattering; page 4 gives symmetry breaking instead. No pressure, substitution series or calculation separates these from a change of electron count or exchange.

#### I-5: Kagome symmetry breaking is asserted (A-06)

The Abstract and Conclusions state it, but both crystals are refined in the same space group and nothing shows a lowered symmetry. No measured result depends on it; the statement needs to be reduced to local substitutional disorder or given evidence.

## 4. Minor and cosmetic points

- A-04: a contracts 0.26%, not 0.17%; a and c give V = 126.42 and 125.47 Å³, against the tabulated 126.280 and 126.031 Å³.
- A-05: bond table is not consistent with one space group. A-03: no EDS map.
- B-04, B-05: ρ rises from 16.5 to 30 mΩ cm, against 21 to 234 µΩ cm for Mn3Sn: the residual value is about 760 times larger and the temperature-dependent part 63 times. An estimate of the Mott-Ioffe-Regel scale, 0.4-1.6 mΩ cm for assumed k_F of 0.5-1 Å⁻¹ and a 3 Å mean free path [C-011], is far below; cracks, geometry or a unit slip are not excluded. No measurement supports the density-of-states explanation. Neither number enters the Abstract or Conclusions.
- C-05: the c-axis response exceeds the in-plane one only slightly, below about 180 K (Fig. 3b), so "dominant" c-axis moments are not shown.
- F-01, F-02: β = 1/[1 + (1-n)δ] = 1/(1 + 0.14 × 4.89) = 0.594 and γ = β(δ-1) = 2.31, so the "Widom" δ = 4.83 is 1 + 2.3/0.6, the rounded values put back in. No fits are shown.
- E-04: n near T_S stays about 2, on the threshold, so it does not test for a crossover in Mn3Sn.
- B-02, B-03, B-06, B-07: stoichiometry argument, unshown resistivity fit, Kondo citation (the opened preprint favours electron-electron scattering [C-004]), hysteresis without rate test.
- C-02, C-03, C-07, C-08, C-11: "above 400 K", T_N shift, easy axis, unverified Fe ratios, merging versus smearing.
- C-09: suppression of spin-glass behaviour is not shown; low-temperature irreversibility is larger in the Co crystal (Fig. 3b).
- D-02, D-05, D-06, D-07, D-08: domain walls untested; Eq. (2) has the wrong sign; Fe values unverified; concentration argument; Mn3Sn peak width is about 8 K or more, not "within 5 K".
- E-02, E-06, F-03, G-04: see the scrutiny blocks.
- Wording: the abstract's "results inverse to conventional magnetocaloric effect" says the reverse of the Conclusions (IMCE to CMCE). "0.1 mT" should be 0.1 T; "Mn0.25Co0.25Sn" in Table I; references [2] and [9] are the same work.

## 6. References

[10] supports the exponent criterion only in its overshoot form. [13] (abstract) supports the collapse test. [33] (preprint) supports the Mn3Sn transition. [42] (preprint) does not support a Kondo reading. [41], [43] and [55] could not be read beyond the abstract. [55]'s title says "half Heusler" but its abstract concerns hexagonal Mn3Sn.

## 7. Methods

Sound: two-composition comparison, ZFC/FC and two field directions, heating and cooling resistivity. Gaps: one crystal per composition, no M(H) protocol at hysteretic transitions, no uncertainties on derived quantities, exponent and scaling analyses that depart from their stated rules, data on request only.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) specific heat, or warming and cooling M(T) and ρ(T), at fields from 0 to 6 T across 150-230 K; (2) n(T,H) with error bars tested for an overshoot, and the reference temperatures and residuals behind Fig. 5e,f.

Then: neutron diffraction at x = 0.25; several crystals and Co contents; bar-geometry resistivity with Hall data; corrected Table I; independent β and γ; a data repository.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Mn3Sn resistivity and SRT | established |
| C-04: Co-induced WFM transition | established in part |
| C-10: SRT shift to 175 K | established in part |
| D-04: IMCE to CMCE | established |
| E-10: FOPT to SOPT crossover | not established |
| G-03: New phase diagram | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystals and phase identity | 1 | Supported | none | Medium |
| A-02 | EDS composition | 1 | Supported | none | Medium |
| A-03 | Homogeneity from EDS mapping | 1 | Cannot Evaluate | Minor | High |
| A-04 | Lattice contraction | 1 | Contradicted | Minor | High |
| A-05 | Bond angle and length changes | 1 | Partially Supported | Minor | Medium |
| A-06 | Symmetry breaking by Co | 2 | Unsupported | Major | Medium |
| B-01 | Mn3Sn resistivity and SRT | 1 | Supported | none | High |
| B-02 | 278 K as evidence of stoichiometry | 1 | Partially Supported | Minor | Medium |
| B-03 | Fit of low-temperature resistivity | 1 | Unsupported | Minor | High |
| B-04 | Residual resistivity jump | 2 | Partially Supported | Minor | Medium |
| B-05 | Cause of the resistivity rise | 2 | Unsupported | Minor | Medium |
| B-06 | Kondo behaviour in Fe-doped Mn3Sn | 1 | Partially Supported | Minor | Medium |
| B-07 | Hysteresis in Co crystal | 2 | Partially Supported | Minor | Medium |
| C-01 | Mn3Sn transitions | 1 | Supported | none | High |
| C-02 | Decrease above 400 K | 1 | Contradicted | Cosmetic | High |
| C-03 | Néel temperature shift | 1 | Unsupported | Minor | Medium |
| C-04 | Co-induced WFM transition | 2 | Partially Supported | Major | Medium |
| C-05 | c-axis dominant moments | 2 | Partially Supported | Minor | Medium |
| C-06 | Anisotropy ratios | 1 | Supported | none | Medium |
| C-07 | Easy-axis reorientation | 2 | Partially Supported | Minor | Medium |
| C-08 | Fe-doped anisotropy ratio | 1 | Cannot Evaluate | Minor | Medium |
| C-09 | Spin-glass suppression | 2 | Unsupported | Minor | Medium |
| C-10 | SRT shift to 175 K | 2 | Partially Supported | Major | Medium |
| C-11 | Merging transitions | 2 | Partially Supported | Minor | Medium |
| C-12 | Cause of the T_S shift | 2 | Unsupported | Major | Medium |
| D-01 | Mn3Sn inverse MCE | 1 | Supported | none | Medium |
| D-02 | Reduction above 4 T | 2 | Unsupported | Minor | Medium |
| D-03 | Co crystal entropy change | 2 | Supported | none | Medium |
| D-04 | IMCE to CMCE | 2 | Supported | none | Medium |
| D-05 | Eq. (2) | 1 | Contradicted | Minor | High |
| D-06 | Fe-doped comparison values | 1 | Cannot Evaluate | Minor | Medium |
| D-07 | Concentration effect | 2 | Unsupported | Minor | Medium |
| D-08 | Width of Mn3Sn peak | 1 | Contradicted | Minor | High |
| D-09 | Width of Co peak | 1 | Supported | none | Medium |
| E-01 | The n > 2 criterion | 2 | Partially Supported | Major | High |
| E-02 | Mn3Sn: n > 2 shows FOPT | 2 | Unsupported | Minor | High |
| E-03 | Co: two minima indicate FOPTs | 2 | Unsupported | Major | High |
| E-04 | No crossover in Mn3Sn | 2 | Unsupported | Minor | Medium |
| E-05 | Co: n crosses 2 | 3 | Unsupported | Major | High |
| E-06 | Mn3Sn curves do not collapse | 2 | Partially Supported | Minor | Medium |
| E-07 | Collapse above 2 T | 2 | Partially Supported | Major | High |
| E-08 | Definition of θ | 1 | Contradicted | Major | High |
| E-09 | Dispersion values | 2 | Cannot Evaluate | Major | Medium |
| E-10 | FOPT to SOPT crossover | 3 | Unsupported | Critical | Medium |
| F-01 | Critical exponents | 2 | Unsupported | Minor | High |
| F-02 | Widom check | 2 | Unsupported | Minor | High |
| F-03 | Deviation from universality classes | 2 | Unsupported | Minor | Medium |
| G-01 | Mn3Sn T_S in field | 1 | Supported | none | Medium |
| G-02 | Region boundaries at θ = 1.3 | 3 | Unsupported | Major | High |
| G-03 | New phase diagram | 3 | Partially Supported | Major | Medium |
| G-04 | Quantitative framework | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Law et al., Nat. Commun. 9, 2680 (2018), doi:10.1038/s41467-018-05111-w | full_text | confirmed |
| C-002 | Bonilla et al., Phys. Rev. B 81, 224424 (2010), doi:10.1103/PhysRevB.81.224424 | abstract | confirmed |
| C-003 | Sung et al., Appl. Phys. Lett. 112, 132406 (2018), arXiv:1804.00116 | full_text | confirmed |
| C-004 | Low et al., Phys. Rev. B 106, 144429 (2022), arXiv:2210.14150 | full_text | confirmed |
| C-005 | Low et al., J. Phys.: Condens. Matter 37, 065701 (2024) | abstract | confirmed |
| C-006 | Han, Russ. J. Phys. Chem. A 99, 1071 (2025) | abstract | confirmed |
| C-007 | Hanggai et al., Phys. Rev. B 112, 014407 (2025) | abstract | confirmed |
| C-008 | Zhang et al., Adv. Sci. 13, e76226 (2026), doi:10.1002/advs.76226 | full_text | confirmed |
| C-009 | Paul and Sow, Phys. Rev. B 114, 334423 (2026), doi:10.1103/mhg9-p7xd | metadata | unverified |
| C-010 | Caron et al., J. Magn. Magn. Mater. 321, 3559 (2009), doi:10.1016/j.jmmm.2009.06.086 | metadata | unverified |
| C-011 | Hussey et al., Phil. Mag. 84, 2847 (2004), arXiv:cond-mat/0404263 | full_text | confirmed |

## Appendix C: Limits of this review

- The published version [C-009] was not opened (publisher refused access), so changes made in refereeing are unknown.
- No supplementary material or raw data; values were read from figures.
- [13], [41], [43], [55] read as abstracts; [33] and [42] as preprints; [C-010] not opened.
- The supplement of [C-008], with its x = 0.26 curves, was not read.
- Most background references were not looked up.
- The statement that a conjugate field rounds a ferromagnetic transition is textbook thermodynamics not checked against a source here.
