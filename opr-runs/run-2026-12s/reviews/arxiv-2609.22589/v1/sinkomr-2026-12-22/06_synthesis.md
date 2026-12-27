# Review of "Structural and magnetic properties of TbCuAs2 studied by X-ray and neutron scattering"

| | |
|---|---|
| Paper | arXiv:2609.22589v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the magnetic order of TbCuAs2 from resonant X-ray and neutron scattering on crystals, and its lattice from X-ray diffraction. The core result holds: incommensurate order near (0.3, 0, 0.5) below about 10 K, ++−− stacking along c and moments mainly along b. The case for the moment direction rests on the neutron intensities rather than on the X-ray null scan the paper argues from. The lattice interpretation is weaker than stated: in Fig. 3d most of the low-temperature rise happens above the ordering temperature, and both in-plane parameters increase, although the text says one contracts. The symmetry labels are also wrong: with the paper's own decomposition, moments along b cannot belong to Γ4.

**In plain language.** The crystals become magnetically ordered below about 10 degrees above absolute zero, in a wave-like pattern, and the paper identifies that pattern convincingly. One technical label for the pattern is wrong. The claimed link between the magnetism and small changes in the crystal's dimensions is not well shown. Nothing measured here explains the unusual electrical resistance.

## 2. What the paper establishes

- Order below TN ≈ 10 K with an incommensurate k near (0.3, 0, 0.5), seen by two probes (A-02, A-04, C-01, C-03).
- The (++−−) stacking, which the L dependence separates clearly from the alternative (B-03).
- Moments predominantly along b (B-02, C-04); the neutron intensities favour this over a or c (reviewer's calculation, methods Topic 2).
- A split (2,0,4) reflection from 300 to 6 K (D-01), and a levelling of c near 50 K (D-03).
- A magnetic structure closely like that reported for GdCuAs2 and unlike SmCuAs2 (E-04, E-05), and a smaller lattice response than in GdCuAs2 (D-11).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The X-ray argument does not fix the moment direction (B-01, B-06)

(0,0.3,5.5) is not a magnetic reflection of the q = (0.3,0,0.5) domain, so its absence says nothing unless another domain is shown to give intensity there at some azimuth. No such scan is shown, no azimuth is stated for the other X-ray data, and m ∥ a and m ∥ b give the same L dependence. The GdCuAs2 work used the same test but reported first seeing the reflection [C-002]. An azimuth scan would settle it. The direction itself survives on the neutron data.

#### I-2: Lattice behaviour read from Fig. 3d (D-05, D-06, F-05)

Both a and b increase on cooling below about 13 K, by about 1.0 and 0.7 parts in 10⁴. About 90% of the rise in a and 60% in b is complete by 10 K, against the statement that it coincides with the onset of order; a thermometer offset between cryostats could explain this and none is stated. c shows no resolved anomaly. The related statement that a expands while b contracts holds at most in a relative sense (D-09, Minor). A same-cryostat measurement of a lattice and a magnetic reflection would settle it.

#### I-3: Orthorhombic symmetry and coupled ground state (D-02, F-02)

Two in-plane spacings are seen, but from one reflection type, unchanged from 300 to 6 K. Two grains or compositions, which the paper invokes for the (0,0,4) asymmetry, are not excluded. The splitting does not respond to magnetic order, so a ground state governed by coupled magnetism and distortion is not shown. Control reflections or spatial mapping would help.

#### I-4: The powder result is not reconciled (E-03)

The paper says single crystals remove the powder ambiguity, but does not index the earlier data. The powder study saw peak pairs that no single vector fitted [C-001]. k = (0.302,0,0.5) reproduces the higher positions but not the pair at 0.55 and 0.60 Å⁻¹ (reviewer's calculation).

#### I-5: Transport and family-wide conclusions (F-03, F-04)

No resistivity is measured and no scattering mechanism is given. The "common underlying physics" is not stated; Gd resembles Tb, while Sm orders commensurately and stays tetragonal [C-003].

## 4. Minor and cosmetic points

- Representation labels (B-05): the Tb site lies on the mirror normal to b, and in the paper's decomposition Γ1 + 2Γ2 + Γ3 + 2Γ4 the b component forms the representations that occur once; Γ2 and Γ4 hold a and c. "Γ4 with m ∥ b" cannot be right. The physical model is unaffected. The GdCuAs2 paper prints a table with the same assignment [C-002].
- The plotted Γ2 (+−−+) curve of Fig. 1f is not reproduced at L = 5.5 by that stacking with in-plane moments (B-03; reviewer's calculation).
- "a expands while b contracts" (D-09): in Fig. 3d both increase; only the difference narrows.
- H shifts between 10 and 7 K, not "below 7 K" (A-03).
- The neutron model misses observed intensities by up to 37% and no figure of merit is given (C-02).
- The c changes below 50 K are smaller than the error bars (D-04).
- The GdCuAs2 paper reports no kink in a below TN and says it could not resolve changes there (D-08).
- Its (2,0,6) shoulder merges again near 25 K, which is omitted (E-06).
- Ref. [32] gives no lattice-distance rule; ref. [33] states it for iron arsenides (D-10).
- For Nd, ref. [19] reports no resistivity minimum and ref. [18] only a weak 1% upturn (E-01).
- Frustration is not shown by incommensurability alone (F-01).
- No characterization data for the measured crystals (A-06).
- "Fig. 2(f)" should be 2(e); a0, b0 undefined; NSLS-II 4-ID is acknowledged but not in the methods; ref. [16] prints no authors; "magentic" in the abstract.

## 6. References

Refs. [22], [23] and [27] support their use. Ref. [21] supports the structural comparison but not the kink, and only part of the splitting account. Refs. [18] and [19] support a pronounced upturn for four of the five members named. Ref. [32] does not support the lattice rule; [33] supports it for another material class. Refs. [20] (thesis), [24] and [30] were not read.

## 7. Methods

Two magnetic probes agree on TN and the stacking test is clean. Gaps: no azimuth data or basis vectors, no refinement statistics, a poor line shape at 300 K, no lattice values in Å, different cryostats for lattice and magnetism, and no data statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Azimuth dependence of a magnetic reflection (I-1).
2. Lattice and magnetic peaks in one cryostat run, with point-to-point errors (I-2).
3. (2,2,L) and (0,2,4) scans or a spatial map (I-3).
4. Index the powder data with the new k, or a wider reciprocal-space search (I-4).
5. Resistivity on the same crystals and a stated mechanism (I-5).

Basis vectors with corrected labels would also close the representation point (B-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: order below 10 K at k near (0.3,0,0.5) | established |
| B-02: moments along b | established |
| B-03: ++−− stacking | established |
| B-06: XRMS alone establishes the structure | established in part |
| C-04: neutrons independently support it | established |
| D-02: symmetry below tetragonal | established in part |
| D-06: lattice anomalies show coupling | established in part |
| E-03: powder ambiguity resolved | established in part |
| F-02: ground state governed by coupled magnetism and distortion | established in part |
| F-04: common physics in the family | established in part |
| F-05: magnetic structure and interplay determined | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Structure not previously established | 1 | Supported | none | High |
| A-02 | Order below 10 K at (0.3, 0, 0.5) | 2 | Supported | none | High |
| A-03 | Temperature dependence of H | 1 | Partially Supported | Minor | High |
| A-04 | Order parameter saturation | 1 | Supported | none | High |
| A-05 | Resonance at Tb L3 | 1 | Supported | none | Medium |
| A-06 | Bulk characterization | 1 | Cannot Evaluate | Minor | High |
| B-01 | Null at (0, 0.3, 5.5) | 2 | Unsupported | Major | High |
| B-02 | Moments along b | 2 | Supported | none | Medium |
| B-03 | (++−−) stacking | 2 | Supported | none | High |
| B-04 | Six representations | 1 | Supported | none | High |
| B-05 | Γ2 and Γ4 with m ∥ b | 2 | Contradicted | Minor | High |
| B-06 | XRMS alone establishes the structure | 2 | Partially Supported | Major | High |
| C-01 | Neutron peaks at q | 1 | Supported | none | High |
| C-02 | Γ4 reproduces intensities | 2 | Partially Supported | Minor | High |
| C-03 | Neutron order parameter | 1 | Supported | none | High |
| C-04 | Neutrons independently confirm | 2 | Supported | none | Medium |
| D-01 | (2,0,4) is split | 1 | Supported | none | High |
| D-02 | Symmetry below tetragonal | 2 | Partially Supported | Major | Medium |
| D-03 | c reaches a plateau near 50 K | 1 | Supported | none | High |
| D-04 | c changes at low temperature | 2 | Unsupported | Minor | High |
| D-05 | In-plane upturn at TN | 2 | Contradicted | Major | Medium |
| D-06 | Anomalies show coupling | 2 | Partially Supported | Major | Medium |
| D-07 | a kinks more than b | 1 | Supported | none | Medium |
| D-08 | Kink consistent with GdCuAs2 | 2 | Unsupported | Minor | High |
| D-09 | a expands, b contracts | 2 | Contradicted | Minor | High |
| D-10 | Mean-field lattice rule | 1 | Partially Supported | Minor | High |
| D-11 | Weaker than GdCuAs2 | 2 | Supported | none | Medium |
| E-01 | Which members show the upturn | 1 | Partially Supported | Minor | Medium |
| E-02 | Powder study found several vectors | 1 | Supported | none | High |
| E-03 | Powder ambiguity resolved | 2 | Partially Supported | Major | Medium |
| E-04 | Resembles GdCuAs2 | 1 | Supported | none | High |
| E-05 | Differs from SmCuAs2 | 1 | Supported | none | High |
| E-06 | GdCuAs2 splitting | 1 | Partially Supported | Minor | High |
| F-01 | Frustration | 2 | Partially Supported | Minor | Medium |
| F-02 | Coupled magnetism and distortion | 2 | Partially Supported | Major | High |
| F-03 | Microscopic basis for behaviour | 2 | Unsupported | Major | High |
| F-04 | Common physics in the family | 2 | Partially Supported | Major | Medium |
| F-05 | Interplay determined unambiguously | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Zhao et al., Magnetic structures of rare earth intermetallic compounds RCuAs2 (R = Pr, Nd, Tb, Dy, Ho, and Yb), J. Phys. Chem. Solids 111, 1 (2017) | full_text | confirmed |
| C-002 | A. Balodhi et al., Magnetic structure and resistivity minimum in GdCuAs2, Phys. Rev. B 108, 224425 (2023) | full_text | confirmed |
| C-003 | M. G. Kim et al., Low-temperature magnetic structure and lattice response in SmCuAs2, Phys. Rev. B 113, 064403 (2026) | full_text | confirmed |
| C-004 | E. V. Sampathkumaran et al., Enhanced Electrical Resistivity before Neel Order in the Metals RCuAs2 (R = Sm, Gd, Tb, and Dy), Phys. Rev. Lett. 91, 036603 (2003) | full_text | confirmed |
| C-005 | K. Sengupta et al., Magnetic and transport anomalies in the compounds RCuAs2, Physica B 348, 465 (2004) | full_text | confirmed |
| C-006 | Z. Wang et al., Resistivity Minimum in Highly Frustrated Itinerant Magnets, Phys. Rev. Lett. 117, 206601 (2016) | full_text | confirmed |
| C-007 | R. M. Fernandes et al., Effects of Nematic Fluctuations on the Elastic Properties of Iron Arsenide Superconductors, Phys. Rev. Lett. 105, 157003 (2010) | full_text | confirmed |
| C-008 | R. M. Fernandes et al., Unconventional pairing in the iron arsenide superconductors, Phys. Rev. B 81, 140501 (2010) | full_text | confirmed |
| C-009 | J. P. Hill and D. F. McMorrow, X-ray Resonant Exchange Scattering: Polarization Dependence and Correlation Functions, Acta Cryst. A52, 236 (1996) | abstract | confirmed |

## Appendix C: Limits of this review

No raw data or supplement exists to check. Values from figures are read by eye from enlarged crops (Fig. 3d also from the PDF marker coordinates). The structure-factor calculations assume the Tb position and cell of the powder study and omit absorption, extinction and resolution. Refs. [20], [24], [30] and the background references were not read. The core checklist benchmarks are not cited. The representation-analysis finding was derived twice by AI agents; an expert should still check it.
