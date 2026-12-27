# Review of "Magnetic order in Tb and Dy substituted La3Ni2O7 and effects of high-pressure high-temperature O2 annealing"

| | |
|---|---|
| Paper | arXiv:2611.25349v1 (journal version listed as doi:10.1016/j.jssc.2026.126435, not reviewed) |
| Notices on the paper | none found (arXiv page, Crossref) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper surveys La2.7Ln0.3Ni2O7 (and La2PrNi2O7) before and after high-pressure O2 annealing and reports that the Tb and Dy compositions order magnetically below about 13 and 11 K. The observations are largely there: low-temperature susceptibility features, field-induced inflections, extra neutron scattering that grows on cooling and is suppressed by 8 T, a clear loss of these features after annealing, and a clear change to metallic-like resistance. What is not established is the stronger reading of them. Long-range order, the 13 and 11 K transition temperatures and the attribution of the neutron peaks to the Amam 327 phase rest on weak, smooth signals without heat capacity, ac susceptibility or a magnetic structure. The stated impurity fractions do not conserve the lanthanide and the bond-length comparison relies on reference values that do not fit their own lattice. The tentative molecular-field parameters, on which no conclusion rests, are contradicted by the paper's own magnetization.

**In plain language.** Adding a little terbium or dysprosium to this nickel oxide makes it behave magnetically in a new way at very low temperature. The data show something magnetic happening. They do not yet show what kind of magnetic order it is or exactly when it starts. Some derived numbers in the paper need correction.

## 2. What the paper establishes

- Which compositions are single phase (A-01, A-03) and the contraction of the a and c axes from Eu to Dy (A-02).
- Annealing forms a substantial second phase whose identity is left open (A-04, A-05, A-06) and makes R(T) metallic-like (E-03).
- Gd, Eu and Pr samples show no magnetic ordering (B-02, B-03); Tb and Dy moments equal the free-ion values (C-05).
- Tb and Dy show a susceptibility shoulder and peak (C-01), low-temperature inflection fields near 1.1 and 0.8 T (C-02), and extra neutron scattering that appears on cooling and is suppressed by 8 T (D-02, D-05). The field test was checked at the same d-spacings on a second instrument.
- Annealing removes the Tb and Dy magnetization signatures (F-02).
- The binary lanthanide oxides are unlikely to be the source (C-07), and the departure from simple de Gennes scaling is fair (G-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Long-range order and its onset temperatures (D-06, D-04)

The neutron area in Fig. 5c rises smoothly through 13 K, with about a quarter of its total rise already present there; Fig. 5d has no feature at 11 K and no points between 13 and 30 K. No correlation length, ordered moment, propagation vector or heat capacity is given. Order near 13 K with the moment on one La site in ten would be unusual (the paper's Tb2O3 and Dy2O3 values are 2.42 and 1.2 K; a point-dipole estimate at about 8 Å spacing is of order 0.1 K), so it needs stronger evidence. A spin glass, reported for Tb-doped samples by another group [C-001], is not excluded. Additional low-temperature magnetic correlations with antiferromagnetic-like field response are what the data support. Specific heat and a correlation-length analysis through the transition would decide.

#### I-2: Attribution of the neutron signal to the 327 phase (D-07)

The field-induced intensity at 327 nuclear positions is present at 15 K too (Fig. S4), where the sample is above TN, so it shows paramagnetic polarization of the 327 lattice and not where the ordering peaks come from. The large magnetization (about half the free-ion maximum at 7 T) argues against a trace impurity for the magnetic signatures, but does not show that the neutron peaks are long-range order of the 327 phase. A refinement of the magnetic peaks on the 327 cell, or scaling with x, would resolve it.

#### I-3: Lanthanide held in impurity phases (B-05, B-06)

From the paper's weight fractions and nominal composition, about 29% (Ho), 80% (Er), 90% (Tm) and essentially all (Yb) of the lanthanide is in oxide impurities, not "23% – 55%". The quoted range is reproduced only if the main phase is assumed to keep its full 0.3 Ln. The Er, Tm and Yb data therefore say little about these ions in La3Ni2O7, and the paramagnetic list is established for Gd only (and, less firmly, Ho).

#### I-4: In-plane bond lengths and orbital hybridization (A-08)

The La3Ni2O7 column of Table 1 gives Ni-O3 and Ni-O4 of 2.006 and 2.042 Å with an in-plane Ni-Ni distance of 3.841 Å, which implies in-plane angles near 146° and 140° beside an apical angle of 168.6°. A La2.7Pr0.3 refinement [C-003] gives 1.923 and 1.933 Å, essentially the Tb and Dy values. The reported shrinkage, and the enhanced in-plane hybridization drawn from it, is not established. Refining the parent in the same way would settle it.

#### I-5: Density-wave temperature after annealing (E-04)

The markers in Fig. 7c,d rise by 3 to 20 K on annealing (for example Gd 103 to 121 K, Yb 120 to 140 K), comparable with the substitution shift the text calls significant, and the background changes from semiconducting to metallic. The anomaly survives; "only slightly" is not supported for several samples. A stated extraction rule with uncertainties is needed.

## 4. Minor and cosmetic points

- C-03, C-08, C-09 (hedged antiferromagnetic model; verdicts stand, no conclusion rests on them): the dm/dH peaks have nearly vanished at 8 K for Tb (TN = 13.2 K) and 10 K for Dy. Spin-flip fields of 11.1 and 8.4 T imply magnetization still rising to those fields, but Fig. 4 is close to saturation by about 4 T (slope at 6 T of order 0.01 emu/mol/Oe against about 0.14 expected for Tb), so C-08 is contradicted. The half-of-free-ion moment at 7 T points to strong single-ion anisotropy, against the reading of HA/HE = 0.02. The model and derived values should be dropped or labelled as untested.
- A-07: the angle ranking compares different temperatures and methods.
- A-09, A-10: room-temperature neutron values are not given; the bending compensation is untested.
- A-11: oxygen content is not measured.
- B-01: the Gd Curie-Weiss parameters give about 0.28 against 0.375 emu/mol/Oe at 2 K.
- C-04: no Brillouin fit is shown. C-06: a negative Weiss temperature also arises from crystal fields.
- D-03: non-indexability does not imply incommensurate order. D-08: matching of neutron and VSM batches is not shown.
- E-05: normalized resistance cannot show a higher resistivity.
- F-01: Gd changes by about 29% at 2 K on annealing. F-03, F-04: the cause of suppression is open; Dy keeps most of its Amam phase. F-05 depends on a source not read.
- G-01, G-02, G-04, G-05: comparisons and outlook need narrower wording.
- B-04 (supported observation): the 3.4 K step should be checked against indium contamination (recollection, not checked: Tc 3.41 K, Hc about 28 mT).
- Presentation (methods topics 1, 2): ref. [66] repeats [26], [40] is incomplete, and the c-axis uncertainty 20.48640(7) looks misplaced.

## 6. References

[44] supports the spin-glass attribution (abstract). [30] supports paramagnetic Nd samples (abstract). [34] supports second-phase formation on slow-cooled high-pressure annealing (preprint). The La2PrNi2O7 preprint supports the quoted Pr angle but its bond lengths cut against I-4. The Sm preprint supports the angle; its text shows no susceptibility data for Sm, although an author statement mentions such measurements. The 5 K reference structure attributed to [14] could not be traced in its preprint. [43] could not be read, so F-05 cannot be evaluated.

## 7. Methods

Phase identification by XRD and neutron refinement is sound for showing which samples are single phase. The before/after magnetometry and the field-dependent neutron test are informative. Gaps are a missing mass balance and occupancies, a parent structure from another source, no FC, ac or heat-capacity data for Tb and Dy, no propagation vector or correlation length, unstated density-wave extraction and unmeasured oxygen content. An OSF address is given; its contents were not reachable.

## 8. What would settle the open questions

Smallest decisive set, in order:

1. Specific heat and ac susceptibility of the Tb and Dy pellets from 2 to 30 K (I-1).
2. Fine-step neutron scans through 2 to 30 K with a k-search and width analysis (I-1, I-2).
3. A La occupancy refinement and mass balance for Ho to Yb (I-3).
4. An in-house 5 K refinement of undoped La3Ni2O7 with coordinates (I-4).
5. A stated TDW rule with errors (I-5); magnetization above 11 T (C-08); thermogravimetry before and after annealing; a quench-cooled annealing control.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: annealing forms La3Ni2O7 polymorphs | established |
| C-01: χ(T) shoulder and peak for Tb and Dy | established |
| D-02: extra neutron peaks appear on cooling | established |
| D-04: neutron intensity rises below 13 and 11 K | established in part |
| D-06: long-range order below 13 and 11 K | established in part |
| E-03: metallic-like R(T) after annealing | established |
| E-04: density-wave temperature changes only slightly | established in part |
| F-02: annealing suppresses the magnetic signatures | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single-phase Amam for Pr to Dy | 1 | Supported | none | High |
| A-02 | a and c contract, b nearly constant | 1 | Supported | none | High |
| A-03 | Ho to Yb are multiphase | 1 | Supported | none | High |
| A-04 | annealing produces new polymorph-like phases | 2 | Supported | none | Medium |
| A-05 | secondary fraction up to ~40 wt% (Gd) | 1 | Supported | none | Medium |
| A-06 | no secondary phase in the Pr sample | 1 | Supported | none | Medium |
| A-07 | strongest per-Ln angle suppression | 2 | Partially Supported | Minor | Medium |
| A-08 | in-plane bonds shrink on substitution | 2 | Unsupported | Major | High |
| A-09 | b unchanged on cooling | 1 | Partially Supported | Minor | Medium |
| A-10 | octahedral bending compensates b contraction | 2 | Unsupported | Minor | Medium |
| A-11 | oxygen content 6.9 to 7.0 | 2 | Partially Supported | Minor | Medium |
| B-01 | Curie-Weiss behaviour of Pr and Gd | 1 | Partially Supported | Minor | Medium |
| B-02 | no ordering anomaly in Pr, Gd, Ho, Er, Tm, Eu | 1 | Supported | none | Medium |
| B-03 | Eu is trivalent | 1 | Supported | none | High |
| B-04 | 3.4 K diamagnetic-like anomaly in Pr sample | 2 | Supported | none | Medium |
| B-05 | Ln fraction held in impurity phases | 2 | Contradicted | Major | High |
| B-06 | Gd, Ho, Er, Tm, Yb phases are paramagnetic | 2 | Partially Supported | Major | High |
| C-01 | shoulder and peak temperatures | 2 | Supported | none | Medium |
| C-02 | inflection fields 1.1 and 0.8 T | 2 | Supported | none | High |
| C-03 | antiferromagnetic transition at TN | 3 | Unsupported | Minor | Medium |
| C-04 | Brillouin form above TN | 1 | Unsupported | Minor | Medium |
| C-05 | effective moments match free ions | 1 | Supported | none | High |
| C-06 | negative TCW implies AFM interactions | 2 | Partially Supported | Minor | Medium |
| C-07 | binary oxides are not the origin | 2 | Supported | none | Medium |
| C-08 | molecular-field exchange, anisotropy and spin-flip fields | 2 | Contradicted | Minor | High |
| C-09 | exchange dominates anisotropy | 2 | Unsupported | Minor | Medium |
| D-01 | 30 K neutron patterns fit Amam plus NiO | 1 | Supported | none | High |
| D-02 | extra neutron scattering appears on cooling | 2 | Supported | none | High |
| D-03 | magnetic structure is incommensurate | 2 | Unsupported | Minor | High |
| D-04 | neutron intensity turns on at 13 and 11 K | 2 | Partially Supported | Major | High |
| D-05 | 8 T suppresses the extra reflections | 2 | Supported | none | Medium |
| D-06 | long-range order below 13 and 11 K | 3 | Partially Supported | Major | Medium |
| D-07 | order belongs to the Amam 327 phase | 2 | Partially Supported | Major | Medium |
| D-08 | neutron batches match the VSM batches | 1 | Unsupported | Minor | High |
| E-01 | two classes of R(T) before annealing | 1 | Supported | none | High |
| E-02 | TDW range before annealing | 2 | Supported | none | Medium |
| E-03 | more metallic after annealing | 1 | Supported | none | High |
| E-04 | annealing barely changes TDW | 2 | Partially Supported | Major | Medium |
| E-05 | higher resistivity confirms reduced hopping | 2 | Unsupported | Minor | High |
| E-06 | no transport signature of the order | 1 | Supported | none | Medium |
| F-01 | other compounds unchanged by annealing | 1 | Partially Supported | Minor | High |
| F-02 | annealing suppresses the magnetic signatures | 2 | Supported | none | High |
| F-03 | suppression may be tied to structural change | 2 | Partially Supported | Minor | Medium |
| F-04 | defects disrupt exchange pathways | 2 | Unsupported | Minor | Medium |
| F-05 | comparison with Jiao et al. points to structure | 2 | Cannot Evaluate | Minor | Low |
| F-06 | Jiang et al. attributed the peak to spin glass | 1 | Supported | none | Medium |
| G-01 | Pr, Nd, Sm do not induce order | 2 | Partially Supported | Minor | Medium |
| G-02 | promising platforms for order and superconductivity | 2 | Partially Supported | Minor | Medium |
| G-03 | factors beyond de Gennes scaling | 2 | Supported | none | Medium |
| G-04 | Tb to Dy ratios indicate de Gennes scaling | 2 | Unsupported | Minor | High |
| G-05 | Pr, Nd, Sm leave Pc, Tc and TDW nearly unchanged | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [44] Jiang et al. | abstract | confirmed |
| C-002 | [30] Feng et al. | abstract | confirmed |
| C-003 | [24] preprint | full_text | confirmed |
| C-004 | [34] preprint | full_text | confirmed |
| C-005 | [31] preprint | full_text | confirmed |
| C-006 | [14] preprint | full_text | confirmed |
| C-007 | [43] Jiao et al. | metadata | unverified |
| C-008 | Blundell, Magnetism in Condensed Matter | none | unverified |
| C-009 | Rodríguez-Carvajal 1993 | metadata | unverified |
| C-010 | Mydosh, Spin Glasses | none | unverified |

## Appendix C: Limits of this review

- The journal version and the text of [43] were not read; the OSF data were not reachable.
- Plot values were read from figure images; uncertainties are stated in the extraction.
- The dipole-energy, neutron-width and NiO-position figures are the reviewer's own estimates.
- The indium remark is from memory and unchecked.
- Most background references were not record-checked.
