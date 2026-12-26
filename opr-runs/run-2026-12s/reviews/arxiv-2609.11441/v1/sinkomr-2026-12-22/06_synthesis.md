# Review of "Vacancy order and physical properties of a ternary compound Fe0.68Pd0.80Te with α-Fe1+xTe-type structure"

| | |
|---|---|
| Paper | arXiv:2609.11441v1 |
| Notices on the paper | none found on the arXiv page; journal page not reachable |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The paper's Supporting Information (Tables S1, S2; Figs. S1-S5) was not available to this review.

## 1. Summary

The paper reports a new layered Fe-Pd-Te phase of the Fe1+xTe structure type, a 3×3×3 Pd-vacancy order, a spin glass below about 40 K and a small-gap semiconducting state. The average structure and composition are reasonably supported, and period-3 satellite reflections are visible. The semiconductor claim is not supported: the resistivity stays at 0.64 mΩ cm at 2 K, the Hall data imply about 5×10²¹ carriers per cm³ there, and the "activation energies" are several times smaller than kBT. That the superstructure is Pd-vacancy order is assumed, not measured, and the argument excluding Fe order does not establish this. The quoted Curie-Weiss parameters do not reproduce the plotted susceptibility, clearly so for H∥c.

**In plain language.** The authors made a new crystal and its basic atomic framework looks sound. They say some atoms are missing in a regular pattern and name which ones; the pattern is visible but which atoms make it is not shown. They also call the material a semiconductor, but their own electrical data look more like a poor metal. Some magnetic numbers do not match their own graph.

## 2. What the paper establishes

- A layered tetragonal Fe-Pd-Te phase with an average P4/nmm cell, a = 3.936 Å and c = 6.441 Å, about 3% larger than Fe1+xTe, with Pd on the square net and about 0.68 Fe on interstitial sites (A-01, A-02, A-04).
- Satellite reflections at one third in H or K and in L (B-01).
- Clear ZFC/FC irreversibility in the susceptibility below about 40 K (C-02).
- Negative dρ/dT, a small negative magnetoresistance below room temperature and a positive Hall slope (D-01, D-05, D-07); the paper's own hedged "possibly also a bad metal" fits these (D-04).

## 3. Main problems

### 3.1 Critical

#### I-1: No evidence for a semiconducting gap (D-03, D-02, D-08)

ρ rises only by a factor of 1.23 from 400 to 2 K and remains finite. RH = 1.2×10⁻⁹ m³/C at 2 K gives n ≈ 5×10²¹ cm⁻³ (single band), about 0.26 holes per formula unit, with no freeze-out. The fitted Ea of 8.5 and 2.9 meV come from windows where kBT is 28-34 and 18-24 meV and ln ρ changes by a few hundredths; they are slopes, not gaps. RH changing by a factor of 2 is not semiconductor behaviour either. A heavily doped narrow-gap semiconductor could look like this, but then these data cannot give a gap. The text itself allows a bad metal (p. 12), but the abstract and conclusion state a semiconductor (Fig. 4). Resolution: tunnelling spectroscopy or optical conductivity; otherwise describe it as a disordered poor metal.

### 3.2 Major

#### I-2: The ordering species is not identified (B-05, B-03, B-04)

XRD satellites show a period-3 modulation but no refinement says which atoms cause it. The nc-AFM reading starts from the assumption that bright means Pd, although Pd lies in the middle of the slab, under Te, and interstitial Fe sits at the cleaved surface of the parent compound [C-001]. The reason given against Fe order, different atomic distances, does not exclude it: the interstitial Fe net has spacing a, so a 3×3 order on it has the same 11.82 Å period, and the dark sites drawn in Fig. 2e are spaced by a. The finer zigzags could involve Te contrast. In addition, (1/3,1/3,L) reflections expected for a 3×3 in-plane order are not shown. What survives is a threefold superstructure, probably from vacancy order on one or both metal sublattices. Resolution: superstructure refinement or resonant diffraction, and termination-resolved imaging with simulations.

#### I-3: Spin-glass identification and AC data (C-01, C-03)

The ZFC/FC split is clear. The frequency test is not: the 1 Hz curve has no defined maximum, the 10 and 500 Hz maxima differ by about 1 K, and χ′ is larger at higher frequency (clearly so for 500 Hz) up to 70 K, which relaxation cannot produce [C-002]. No χ″, memory or ageing data are shown. Glassy freezing is credible; a spin-glass ground state as distinct from cluster or short-range order is not yet shown. Resolution: state any offsets, show χ′ and χ″ with fitted peak temperatures, add a memory or relaxation measurement.

#### I-4: Curie-Weiss parameters do not match Fig. 3a (C-04)

At 250 K the plot shows χ = 1.23×10⁻² (ab) and 1.59×10⁻² (c), per formula unit by comparison with Fig. 3b. The quoted θ and µeff per Fe predict 0.80×10⁻² for both. If χ were per mole of Fe instead, they predict 1.18×10⁻²: close for ab, still 1.34 times low for c. A free fit over the stated 250-300 K window gives θ ≈ +25 K for ab and −24 K for c. The ab moment looks like a per-formula-unit value labelled per Fe; the c values match neither. An unstated constant term might account for c; it must then be given. The moment comparison with Fe2+ and the inference of ferromagnetic interactions depend on these numbers. Resolution: show 1/χ with the fit function and constants.

#### I-5: Neutron search and magnetic anisotropy (C-05, C-08)

The neutron data are unavailable and only nuclear Bragg positions are described, so order at other wave vectors, such as that of Fe1+xTe [C-001], is not addressed; the scans bear only on uniform order. The in-plane anisotropy claim runs against χc > χab in the paramagnetic range and M∥c > M∥ab at 2 K; the supporting neutron signal is weak and not shown. Resolution: wave-vector survey and diffuse scattering; torque or polarized neutrons.

## 4. Minor and cosmetic points

- A-03: the composition cross-checks are circular or fail; the EDS value itself stands.
- A-05: larger Pd radius is not isolated as the cause of expansion.
- A-06: absence of a structural transition needs low-temperature XRD.
- B-02: HK0 absences are H+K odd, not H,K both odd (Cosmetic).
- B-06, B-07, B-08: 7/9 does not discriminate; the supercell model could not be seen; short-range order has no measured correlation length.
- C-06, C-07: follow from I-4.
- C-09: the 3.3 T feature is a broad inflection; the inset says dM/dT for dM/dH.
- D-06: no onset at 40 K in MR; Figs. 4a and 4b disagree on size, and 4a shows positive MR above 320 K.
- D-09: the ρxy axis must be µΩ cm, not mΩ cm.
- D-10: the 320 K order-disorder idea is untested; a second kink near 265 K is not mentioned.
- E-02, E-03, E-04: 7 K superconductivity shown without data; "ideal" for heterostructures and "quantum phenomena" are not substantiated.
- Fig. 3a labels the compound Te2.

## 6. References

Ref. 28 supports the superlattice statement in part; its compounds differ. Ref. 22 supports its use. Ref. 43 supports the tetragonal-to-hexagonal evolution attributed to it (read in full). Most other references were not checked.

## 7. Methods

Sound: crystal growth is described in usable detail; the average-structure refinement has good statistics; ZFC/FC, M(H) and transport were measured along defined directions. Gaps: no superstructure refinement or surface-termination analysis; unreported Curie-Weiss constants; AC data without χ″; activation analysis outside its range; unit error in Fig. 4c; no data deposit and no accessible supplement.

## 8. What would settle the open questions

Smallest set for the Critical finding: a low-temperature spectroscopic measurement of the density of states or optical gap.

Then, in order: superstructure refinement or resonant XRD; termination-resolved nc-AFM with simulation or STEM; released χ(T) data and fit; χ′/χ″ frequency series and a memory test; neutron wave-vector survey.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: new compound of Fe1+xTe type | established |
| A-02: Pd net, ~68% interstitial Fe | established |
| B-05: 3×3×3 Pd-vacancy order | established in part |
| C-01: spin glass below ~40 K | established in part |
| D-03: semiconductor, gap < 10 meV | not established |
| D-05: weak negative MR | established |
| D-07: hole-like carriers | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | New compound, Fe1+xTe type | 2 | Supported | none | Medium |
| A-02 | Pd net, 68% Fe | 2 | Supported | none | Medium |
| A-03 | Composition cross-checks | 1 | Unsupported | Minor | High |
| A-04 | 3% expansion | 1 | Supported | none | High |
| A-05 | Pd radius explains it | 1 | Unsupported | Minor | Medium |
| A-06 | No structural transition | 2 | Partially Supported | Minor | Medium |
| B-01 | Third-order satellites | 1 | Supported | none | High |
| B-02 | Odd-odd extinction | 1 | Contradicted | Cosmetic | High |
| B-03 | nc-AFM is Pd vacancies | 2 | Unsupported | Major | Medium |
| B-04 | Fe order excluded | 2 | Unsupported | Major | Medium |
| B-05 | 3×3×3 Pd-vacancy order | 2 | Partially Supported | Major | Medium |
| B-06 | 7/9 verifies model | 1 | Unsupported | Minor | High |
| B-07 | Model explains satellites | 2 | Cannot Evaluate | Minor | High |
| B-08 | Short-range order | 1 | Unsupported | Minor | Medium |
| C-01 | Spin-glass ground state | 2 | Partially Supported | Major | Medium |
| C-02 | ZFC/FC split | 1 | Supported | none | High |
| C-03 | χ′ peak shift | 2 | Partially Supported | Major | Medium |
| C-04 | Curie-Weiss values | 2 | Contradicted | Major | High |
| C-05 | Neutron: no long-range order | 2 | Partially Supported | Major | Medium |
| C-06 | Moment near Fe2+ | 1 | Unsupported | Minor | High |
| C-07 | FM interactions | 1 | Unsupported | Minor | Medium |
| C-08 | In-plane anisotropy | 2 | Unsupported | Major | Medium |
| C-09 | Metamagnetic transition | 2 | Partially Supported | Minor | Medium |
| D-01 | ρ rises on cooling | 1 | Supported | none | High |
| D-02 | Activation energies | 2 | Partially Supported | Major | High |
| D-03 | Semiconductor, small gap | 2 | Unsupported | Critical | High |
| D-04 | Possibly bad metal | 1 | Supported | none | Medium |
| D-05 | Weak negative MR | 1 | Supported | none | Medium |
| D-06 | Stronger below 40 K | 1 | Partially Supported | Minor | Medium |
| D-07 | Hole-like carriers | 1 | Supported | none | Medium |
| D-08 | RH like semiconductor | 1 | Unsupported | Major | Medium |
| D-09 | Hall coefficients | 1 | Partially Supported | Minor | High |
| D-10 | 320 K order-disorder | 2 | Unsupported | Minor | High |
| E-01 | New phase | 2 | Supported | none | Low |
| E-02 | 7 K superconductivity | 2 | Unsupported | Minor | High |
| E-03 | Ideal for heterostructures | 1 | Unsupported | Minor | Medium |
| E-04 | Quantum-phenomena potential | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Trainer et al., Sci. Adv. 2019 | full_text | confirmed |
| C-002 | Topping and Blundell, JPCM 2019 | full_text | confirmed |
| C-003 | Koz et al., PRB 2013 | full_text | confirmed |
| C-004 | Penacchio et al., arXiv:2511.15584 | full_text | confirmed |
| C-005 | Karki et al., PNAS 2013 | full_text | confirmed |
| C-006 | Qi et al., Sci. Bull. 2021 | full_text | confirmed |
| C-007 | Yan et al., arXiv:2603.16115 (paper ref. 11; triage only) | full_text | confirmed |

## Appendix C: Limits of this review

Supplementary material unavailable (publisher page refused, figshare blocked). The published journal version was not read. No raw data. Plot values were read from rendered figures. Most of the paper's references were not checked. The space-group extinction rule and the spin-only moment are standard knowledge not tied to an opened source. The comparison with nc-AFM practice rests on an STM study.
