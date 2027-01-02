# Review of "Evolution of Magnetoresistance in the magnetic topological semimetals NdSbxTe2-x"

| | |
|---|---|
| Paper | arXiv:2510.27634v1 (listed as Phys. Rev. B 112, 134443; published text not read) |
| Notices on the paper | none found (arXiv page; Crossref record of the published article) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures magnetotransport in NdSbxTe2−x crystals of nine compositions and reports that magnetoresistance (MR) varies non-monotonically with Sb content, with very large negative MR at x = 0.05 (about −99.9 %) and x = 0.34 (about −96 %) at 2 K and 9 T. Those measured results stand and agree across the figures. The explanation is weaker than stated. Spin scattering is excluded because no anomaly is seen at the Néel temperature, but the data stop at 2 K and TN is 2–3 K. The rise and fall of the "anomalous Hall" curves can largely be obtained, though not point by point, from an ordinary Hall effect whose carrier density rises as the resistance falls. Field-induced band modification therefore remains a plausible hypothesis, not a demonstrated mechanism. Several side statements disagree with the paper's own figures, and some citations point to the wrong work.

**In plain language.** These crystals conduct far better in a strong magnetic field at very low temperature, by up to about 1,700 times. How much this happens depends strongly on the ratio of antimony to tellurium. The measurements are convincing as measurements. Why it happens is not yet shown.

## 2. What the paper establishes

- All nine compositions are non-metallic below 300 K (B-01).
- A 9 T field lowers the low-temperature resistivity strongly in five compositions (C-01), and the MR evolves non-monotonically with x at 2 and 5 K (C-06, C-07, C-08, C-09).
- MR reaches about −99.9 % at x = 0.05 (C-10); two kinds of scan (field sweep and rotation) agree on it. It exceeds the values in the Pr and Ce works compared (C-11, C-12).
- Orthorhombic-range samples show a positive low-field MR followed by a decrease (C-02); x = 0.83 has small positive MR (C-05).
- The angular anisotropy is very large at x = 0.05 and fades at high x (D-01, D-02).
- The large negative MR occurs with H perpendicular to the current, so it is not a chiral-anomaly effect (E-02); an interlayer spin valve is unlikely (E-03).
- The field scales of the Hall extrema match those of the MR (E-11), and large negative MR persists above TN (E-08).
- CDW-induced partial gaps are reported in the Ce and Gd compounds the paper cites (E-07).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The mechanism is argued by elimination, and one elimination is not supported (E-01, E-05)

Spin scattering is excluded by "the absence of clear transport signatures at TN". The lowest temperature is 2 K, TN is 2–3 K (about 2.0 K near x = 0–0.10 in ref. 60), and Fig. 1a uses linear axes spanning up to 4×10^4 Ω cm. The data show only that large negative MR persists at 5 K, which spin-disorder scattering, magnetic polarons or delocalization of localized carriers can also do. Ref. 78, which the paper cites for another purpose, attributes giant negative MR in CeTe2−xSbx to magnetic polarons (abstract only read). No gap, activation energy or spectroscopy against field is reported. The narrower statement that stands: the large MR comes with a large field-induced change in the effective carriers and is connected to magnetism; it does not require long-range order.

#### I-2: The Hall data do not establish an anomalous Hall effect or single out band modification (E-10, E-12)

No ordinary contribution is separated. Reviewer estimate, assuming one carrier type and constant mobility (n ∝ 1/ρxx), so that ρyx = R0·B·ρxx(B)/ρxx(0), with R0 taken from Fig. 5:

| Sample | B (T) | estimate (Ω cm) | Fig. 5 magnitude (Ω cm) |
|---|---|---|---|
| x = 0.05, R0 ≈ 5 Ω cm/T | 0.3 / 0.5 / 1.0 / 1.5 | 1.1 / 1.2 / 0.4 / 0.2 | 1.3 / 1.0 / 0.15 / 0.0 |
| x = 0.34, R0 ≈ 0.45 Ω cm/T (fitted at 1.5 T) | 0.5 / 1.5 / 3 / 5 / 8 | 0.25 / 0.36 / 0.27 / 0.18 / 0.16 | 0.13 / 0.37 / 0.29 / 0.15 / 0.06 |

Reading uncertainty is about ±0.1 Ω cm and ±10 % in field. A hump and collapse arise without any anomalous term. The agreement is not close everywhere (x = 0.34 differs by a factor of two to three at 0.5 and 8 T), so an anomalous part, a second carrier or a field-dependent mobility remain possible, but none is demonstrated. The same estimate cuts the other way too: if only the mobility rose (fixed carrier number, one carrier type), ρyx would stay linear and reach about 40 Ω cm at 8 T for x = 0.05. So Fig. 5 does support a large field-induced rise in effective carrier density (or compensation), which is a useful result the paper could state. The paper also cites ref. 61 for anomalous Hall responses linked to field-induced band modification; the published text instead tentatively ascribes its anomalous Hall effect to collective spin excitation or short-range ferromagnetism (E-13, Minor).

#### I-3: The "suitable bandgap" window is not supported (E-09)

No gap or activation energy is measured in the present crystals. Zero-field resistivity does not sort the samples: x = 0.34 (1.9 Ω cm at 2 K, MR −96 %) is below x = 0.19 (about 5 Ω cm, MR +10 %). The window x ~ 0.05–0.10 and 0.30–0.45 describes where large MR was seen, not a measured gap. Refs. 61 and 69 do report CDW-induced partial gaps in Ce and Gd relatives, which makes the idea plausible, but they give no gap for NdSbxTe2−x.

#### I-4: The anisotropy comparison is weaker than described (D-07; also D-03)

At 9 T, ρmax/ρmin is about 190 for x = 0.05, but 1.9 (x = 0.12), 1.6 (x = 0.34), 1.6–1.9 (x = 0.44) and ≤ 1.2 (x ≥ 0.50). So x = 0.12 is not clearly more anisotropic than the "isotropic" intermediate samples; Fig. 4 percentages near −95 % hide factors of 2 in resistance. As drawn, the 90° position puts H parallel to the current, which mixes crystal anisotropy with the change from transverse to longitudinal MR. What stands: a very large anisotropy at x = 0.05 matching the c-axis moments reported for nearby compositions, and little anisotropy at high x.

## 4. Minor and cosmetic points

- B-02: x = 0.50 (0.72 Ω cm) matches x = 0.24, and x = 0.19 exceeds x = 0.34; only x = 0.44 is strongly enhanced.
- B-03: 3615 Ω cm belongs to the sample labelled 0.12 in the figures, not 0.10. Measurement details for such resistances are missing.
- B-04: the three-cause explanation of non-monotonic resistivity is untested.
- C-03 (contradicted by Fig. 1b): the low-field dip is not "strongly suppressed" at 5 K for x = 0.50, 0.34, 0.24 or 0.19.
- C-04: the turnover field rises only from x = 0.34 upward (x = 0.44 excepted); it is about 3 T at 0.19 and 0.45 T at 0.34.
- C-13: reproducibility rests on the supplement, not seen.
- D-03: x = 0.44 (ρmax/ρmin 1.6–1.9) is not more isotropic than x = 0.12; the statement holds better in MR percent than in resistance ratios.
- D-04: x = 0.05, not 0.44, has the largest change of anisotropy from 2 to 5 K.
- D-05: the removal of the positive MR component at x = 0.60 is not shown.
- D-06: consistency of the x = 0.83 anisotropy with an in-plane easy axis has no stated criterion.
- D-08: 2 K is not clearly below TN for the low-Sb samples.
- E-04: weak localization is excluded by the size of the effect, not by the saturation argument, which x = 0.05 does not meet.
- E-13: ref. 61 does not link its anomalous Hall effect to field-induced band modification; correct the attribution.
- E-06: the finite Fermi surface of ref. 89 is for NdSbTe only.
- A-01: growth details are cited to a paper on the Sm series.
- A-02, A-03, A-04: wrong references. Ref. 26 is on BiPd; ref. 51 is on SmSbTe; ref. 50 reports c-axis moments.
- F-01, F-02: outlook statements go beyond the measurements.
- Cosmetic: p. 4 gives "CeSb0.11Te0.89" where the Te content should be near 1.9; Fig. 1c plots the x = 0.83 sample near 0.80; Fig. 1a (about −40 %) and Fig. 1b (−60 %) differ for x = 0.44.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Support their use: refs. 40, 59, 69 (preprint), 78, 87, 88. Support in part: 58 (Sm series), 60 (different crystals and compositions), 61 (CDW partial gap yes; anomalous Hall linked to band modification no), 89 (x = 1 only). Do not support: 26 (BiPd), 51 (SmSbTe). Contradicts: 50 (easy axis, from its abstract). Only the references on the reading list, and ref. 69 (added in verification), were opened; the other background references were not. The paper's reference list carries no DOIs; they were supplied by this review.

## 7. Methods

Sound: wide composition series; MR at two temperatures and seven field orientations; figures agree on the large effects. Gaps: no composition table or uncertainty; no contact, geometry, excitation or linearity information for resistivities up to 4×10^4 Ω cm; no description of Hall antisymmetrization; rotation plane includes the current; one crystal per composition in the main text; no data-availability statement.

## 8. What would settle the open questions

1. ρ(T) from about 0.4 to 30 K and at several fields, with activation analysis and dρ/dT (I-1, I-3).
2. Conductivity-tensor analysis giving n(B) and μ(B), with M(H) of the same crystals (I-2).
3. Field-dependent optical or tunnelling measurement of the gap (I-1, I-3).
4. Rotation of H in the plane normal to the current, reported as ρ(θ)/ρ(0 T) (I-4).
5. EDS table, contact and linearity data, and replicate-crystal values.

No finding is Critical; items 1–3 are the smallest set that would decide the mechanism.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-06: MR evolves non-monotonically with composition | established |
| C-08: strong negative MR, 96 % at x = 0.34 | established |
| C-10: negative MR up to 99.9 % | established |
| D-07: transport anisotropy follows magnetic anisotropy | established in part |
| E-01: spin scattering excluded as primary origin | established in part |
| E-05: large MR from magnetism acting on band structure | established in part |
| E-12: Hall data support band engineering | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The composition and structure of the obtained crystals were examined… | 1 | Partially Supported | Minor | High |
| A-02 | A collinear inplane antiferromagnetic (AFM) ground states in nearly stoichiometric… | 1 | Partially Supported | Minor | High |
| A-03 | metamagnetic transitions have been observed in a few LnSbTe compounds… | 1 | Partially Supported | Minor | High |
| A-04 | these compositions also display metamagnetic transitions at low fields, which… | 1 | Partially Supported | Minor | High |
| B-01 | At zero magnetic field, all compositions (0 < x <… | 1 | Supported |  | High |
| B-02 | for samples with lower Sb content and well sit in… | 1 | Partially Supported | Minor | High |
| B-03 | sharp resistivity upturn appears again, reaching to even greater values… | 2 | Partially Supported | Minor | Medium |
| B-04 | The non-monotonic evolution of electronic transport with composition in NdSbxTe2-x… | 2 | Unsupported | Minor | Medium |
| C-01 | a strong reduction of resistivity, especially at low temperatures, is… | 1 | Supported |  | High |
| C-02 | For orthorhombic samples in the 0.19 ≤ x ≤ 0.60… | 1 | Supported |  | High |
| C-03 | such MR dip is strongly suppressed with slightly rising temperature… | 2 | Contradicted | Minor | High |
| C-04 | the increase in the spin polarization field with Sb content… | 2 | Partially Supported | Minor | Medium |
| C-05 | For the tetragonal, high-Sb sample (x = 0.83), positive MR… | 1 | Supported |  | High |
| C-06 | Our work reveals nonmonotonic evolution in magnetoresistance with varying composition… | 2 | Supported |  | High |
| C-07 | Above x > 0.60, i.e., the high-Sb tetragonal samples and… | 1 | Supported |  | High |
| C-08 | Strong negative MR develops in orthorhombic phases by lowering the… | 2 | Supported |  | High |
| C-09 | Further lowering the Sb content approaching the other tetragonal-orthorhombic phase… | 1 | Supported |  | High |
| C-10 | reducing Sb content x leads to strong negative magnetoresistance up… | 2 | Supported |  | Medium |
| C-11 | A similar complicate composition dependence for MR has also been… | 1 | Supported |  | Medium |
| C-12 | NdSb0.05Te1.95 displays the strongest negative MR.… | 2 | Supported |  | Medium |
| C-13 | Such nonmonotonic evolution of resistivity, negative MR and an exceptionally… | 2 | Cannot Evaluate | Minor | High |
| D-01 | AMR for the x = 0.05 sample displays strong anisotropy… | 1 | Supported |  | High |
| D-02 | The AMR anisotropy continues to evolve with further increasing Sb… | 1 | Supported |  | High |
| D-03 | For intermediate Sb compositions of x = 0.34 (Fig. 4c),… | 2 | Partially Supported | Minor | Medium |
| D-04 | The x = 0.44 sample appears to show stronger T-dependence… | 1 | Partially Supported | Minor | High |
| D-05 | As shown in Fig. 4f, the negative MR component, which… | 2 | Unsupported | Minor | High |
| D-06 | Despite such weak MR, its anisotropy is in general consistent… | 2 | Unsupported | Minor | Medium |
| D-07 | the evolution of anisotropy of the negative MR across a… | 2 | Partially Supported | Major | Medium |
| D-08 | Results at 2 K (Fig. 2) and 5 K (Fig.… | 1 | Partially Supported | Minor | Medium |
| E-01 | The absence of clear transport signatures at TN therefore exclude… | 2 | Partially Supported | Major | Medium |
| E-02 | chiral anomaly-induced large negative MR in TSMs occurs under parallel… | 1 | Supported |  | High |
| E-03 | spin valve effects generally require spin polarization in interlayer transport… | 1 | Supported |  | Medium |
| E-04 | weak localization should display quick MR saturation at lower fields… | 1 | Partially Supported | Minor | Medium |
| E-05 | Since magnetic scattering as an origin has been ruled out,… | 2 | Partially Supported | Major | Medium |
| E-06 | The non-metallic transport for the entire composition range for NdSbxTe2-x… | 2 | Partially Supported | Minor | High |
| E-07 | A similar scenario of CDW gap has been reported in… | 2 | Supported |  | High |
| E-08 | such band engineering depends on the strength magnetization rather than… | 2 | Supported |  | Medium |
| E-09 | the composition-dependent tetragonal-orthorhombic structural phases transition and CDW modulate the… | 2 | Unsupported | Major | High |
| E-10 | both samples display clear anomalous Hall features that emerge in… | 2 | Partially Supported | Major | Medium |
| E-11 | For the x = 0.05 sample, the anomalous Hall signal… | 1 | Supported |  | High |
| E-12 | The magnetic field-induced band engineering mechanism is supported by the… | 2 | Partially Supported | Major | Medium |
| E-13 | This behavior is also reported in related material CeSbxTe2-x [61],… | 2 | Unsupported | Minor | High |
| F-01 | establishes this material as a promising platform for investigating topological… | 1 | Partially Supported | Minor | Medium |
| F-02 | such a mechanism might be generic in various LnSbxTe2-x compounds… | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Sankar et al., Anisotropic Magnetic Properties of Nonsymmorphic Semimetallic Single Crystal NdSbTe, Cryst. Growth Des. 20, 6585 (2020) | abstract | confirmed |
| C-002 | S. Regmi et al., Observation of multiple nodal lines in SmSbTe, Phys. Rev. Mater. 6, L031201 (2022) | full_text | confirmed |
| C-003 | M. Neupane et al., Observation of the spin-polarized surface state in a noncentrosymmetric superconductor BiPd, Nat. Commun. 7, 13315 (2016) | full_text | confirmed |
| C-004 | S. Karki Chhetri et al., Evolution of magnetism in the magnetic topological semimetal NdSbxTe2−x+δ, Phys. Rev. B 109, 184429 (2024) | full_text | confirmed |
| C-005 | T. H. Salters et al., Charge density wave-templated spin cycloid in topological semimetal NdSbxTe2−x−δ, Phys. Rev. Mater. 7, 044203 (2023) | full_text | confirmed |
| C-006 | K. Pandey et al., Evolution of electronic and magnetic properties in the topological semimetal SmSbxTe2−x, Phys. Rev. B 105, 155139 (2022) | full_text | confirmed |
| C-007 | S. Regmi et al., Observation of gapless nodal-line states in NdSbTe, Phys. Rev. Mater. 7, 044202 (2023) | full_text | confirmed |
| C-008 | R. Singha et al., Colossal magnetoresistance in the multiple wave vector charge density wave regime of an antiferromagnetic Dirac semimetal, Sci. Adv. 9, eadh0145 (2023) | full_text | corrected |
| C-009 | G. Acharya et al., Large negative magnetoresistance in the off-stoichiometric topological semimetal PrSbxTe2−x, Phys. Rev. B 111, 024421 (2025) | full_text | confirmed |
| C-010 | G. Acharya et al., Insulator-to-Metal Transition and Isotropic Gigantic Magnetoresistance in Layered Magnetic Semiconductors, Adv. Mater. 36, 2410655 (2024) | full_text | confirmed |
| C-011 | Z. L. Sun et al., Field-induced metal-to-insulator transition and colossal anisotropic magnetoresistance in a nearly Dirac material EuMnSb2, npj Quantum Mater. 6, 94 (2021) | full_text | confirmed |
| C-012 | H. Murakawa et al., Giant negative magnetoresistance in the layered semiconductor CeTe2−xSbx with variable magnetic polaron density, Phys. Rev. B 107, 165138 (2023) | abstract | confirmed |
| C-013 | S. Lei et al., Band Engineering of Dirac Semimetals Using Charge Density Waves, Adv. Mater. 33, 2101591 (2021) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material was not obtained (publisher HTTP 403; no arXiv ancillary files), so replicate crystals and the x = 0.80 data are unseen.
- The published version of the paper was not read; findings refer to arXiv v1.
- Refs. 26, 40, 51, 58, 59, 60, 69, 87, 88 and 89 were read as preprints; refs. 50 and 78 as abstracts. Ref. 70 and the background references were not read.
- Values read from figures carry the reading uncertainties stated; the Hall estimate assumes one carrier type.
- No raw data were available.
