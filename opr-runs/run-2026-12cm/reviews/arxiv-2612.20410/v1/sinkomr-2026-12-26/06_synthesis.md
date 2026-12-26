# Review of "Self-Intercalation induced Triple-Q Noncoplanar Magnetic Order with Local Scalar Spin Chirality in van der Waals Cr4.92Te8"

| | |
|---|---|
| Paper | arXiv:2612.20410, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports single-crystal neutron diffraction, magnetization, specific heat and resistivity on Cr4.92Te8. Two transitions (165 and 75 K), c-axis ferromagnetism on Cr2/Cr3 between them, and new M-point antiferromagnetic reflections coexisting with ferromagnetism at 5 K are well supported. The identification of the low-temperature state as triple-q is not established, because the ferromagnetic moment used to exclude multi-domain single-q order already exists above the transition and no competing fit is shown. The statement that inversion symmetry makes the net scalar spin chirality vanish is contradicted by the paper's own Table 2, and with it the predicted absence of a topological Hall effect for fields along c. The most important reason for caution is that the refined model, with nine moment magnitudes all equal to 3.91 µB and no agreement factors, cannot be judged from what is reported.

**In plain language.** The material clearly changes its magnetic order twice as it cools. The paper proposes a particular twisted arrangement of spins for the coldest phase, but the data shown do not rule out a simpler one. One symmetry argument about an electrical effect the arrangement should produce is wrong. No electrical Hall measurements were made.

## 2. What the paper establishes

- Two bulk transitions, at 165 K and 75 K (A-03, A-07), and a c easy axis (A-04).
- A trigonal crystal structure with four Cr sites and about 28% occupancy of Cr4, with no structural transition seen down to 5 K (A-02; composition A-01 from the refinement).
- Between the transitions, ferromagnetism with the moment along c, mainly on Cr2/Cr3 (B-01, B-02).
- At 5 K, reflections at the three M-point wavevectors together with the ferromagnetic intensity (C-01).
- Within the proposed model, in-plane components along high-symmetry directions (C-10) and nonzero local chirality (D-01, in part).

The single-crystal neutron maps at three temperatures over several planes are a strong data set and show the new reflections directly.

## 3. Main problems

No finding is rated Critical: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Triple-q order is not separated from single-q domains plus ferromagnetism (C-03, C-04, C-05, C-09, D-01)

The paper's first argument is that a finite ferromagnetic moment distinguishes triple-q from single-q order (p. 14). The source of the criterion applies it to antiferromagnetic order where single-q symmetry forbids any net moment or Hall response [C-001]. Here a q = 0 ferromagnetic order exists from 165 K, with 1.75 µB/Cr at 100 K and 1.78 µB/Cr in Table 2 at 5 K, so it is present for either choice. The remaining arguments are an unreported search ("none yields a satisfactory fit") and a preference for the higher-symmetry description. Noncoplanarity itself depends less on this choice: domains built from Table 2's own Fourier components are also noncoplanar, whereas a model with collinear M-point moments would not be, and none is reported. What is established is antiferromagnetic M-point order coexisting with ferromagnetism. To resolve: fit statistics for both model classes, and a measurement that breaks the domain equivalence (arm intensities under strain or in-plane field, or polarimetry). The temperature dependence of an M-point peak, not shown, is also needed to tie the neutron order to 75 K.

#### I-2: Net scalar chirality does not vanish, so the Hall selection rule fails (D-02, D-04, D-05, D-06)

Spins are axial vectors and do not change under inversion, and inversion through a point keeps the in-plane circulation of a triangle. A triad and its inversion partner therefore carry the same, not opposite, S1·(S2×S3). Expanding Table 2 by P-3m′1 and summing unit-spin triple products over nearest-neighbour Cr2/Cr3 triangles (counter-clockwise about +c) gives −2.62 in the layer at z = 0.25 and −2.62 at z = 0.75. The group also allows the ferromagnet's σxy, and Hall responses follow the same symmetry as a magnetic dipole [C-007]. So a topological Hall contribution is not forbidden for H along c. The summed solid angle over each layer is zero, so it could be small; the paper does not make that argument. The proposed contrast between field geometries, and the reading of Cr5Te8 transport [C-004, C-005] as support for it, then lack their basis; anisotropy is still possible. No Hall data are presented. To resolve: correct the argument and measure ρxy and ρzx with M(H) on the same axes.

#### I-3: The refined structure is not adequately supported or described (C-07, C-12)

All nine inequivalent moments in Table 2 have |M| = 3.908–3.917 µB. No equal-magnitude constraint is stated, no R factor is given, and the value is well above the 2.76 µB of the group's earlier crystals [C-002] and a 1.8 µB/Cr saturation in trigonal Cr5Te8 [C-003]; the latter is an averaged net value and so a looser comparison. The Cr4 order is called 120°, but half of its nearest-neighbour pairs are at 60°, which also undercuts the frustration argument for Cr4. To resolve: report constraints and agreement factors, refine magnitudes freely, deposit the magCIF, and measure Mc(H).

#### I-4: The role of Cr4 is not shown (E-01, E-02, E-05, F-03)

The evidence is one comparison with Cr4.67Te8, taken as 12% Cr4 occupancy. That number follows from WDS; the refined x-ray table of the same work lists 0.38(1), above the present 0.277, while noting WDS is the more reliable [C-002]. Cr4 sites form a kagome net, and 28% occupancy is far below its nearest-neighbour site percolation threshold of 0.653 [C-009]; in the refined model the average Cr4–Cr4 nearest-neighbour correlation is zero. The exchange argument uses a Cr4–Te–Cr2 angle of 48°, while Table 1 gives 66.6–70.3°, close to the Cr3–Te–Cr1 angle (65.6°) assigned the opposite coupling. The design-principle conclusion rests on these and on I-1. To resolve: a composition series measured one way, corrected geometry, and exchange constants from inelastic scattering or calculation.

## 4. Minor and cosmetic points

- In-plane ZFC/FC curves separate well above 75 K (A-05).
- The Mab steps do not by themselves show a structural change; no loops are shown (A-06).
- The comparison of specific-heat anomalies with Cr4.67Te8 is not plotted (A-08); a T³ magnetic term cannot be excluded by a linear C/T–T² plot (A-10).
- The plotted dρab/dT shows no feature at 75 K (A-12).
- The WDS value is missing (A-01). The 100 K average is 1.75, not 1.73 µB (B-03). The earlier magnetic refinement was at 5 K, not 100 K (B-04).
- Table 2 also has c-axis antiferromagnetic components (Fourier amplitudes 0.7–1.0 µB) that the description omits (C-11).
- The extinctions constrain only net transverse amplitudes; (½½0), listed as absent, is strong in Table 2 and (−½½0) is evidently meant (C-02).
- S1c alone cannot show the fit is good. Table 2 predicts very little magnetic intensity at (100), where Fig. 5c shows a clear rise at 4 K; without a common scale this cannot be tested (C-06). Stoichiometry gives an average valence near +3.25, not 2+ (C-08). 41° is one of three Cr2 canting angles (C-13).
- Cr5Te8 orders at 230–237 K, not a similar temperature to 165 K (D-07).
- The Cr2/Cr3 arrangement does not stay ferromagnetic (E-03). Some Cr2–Cr2 distances are 3.63 Å (E-04). The sign of the Cr2–Cr4 coupling is not fixed by geometry (E-06). Novelty depends on I-1 (F-01).
- Cosmetic: the Cp/T axis is labelled J where mJ is meant; "mol" is not defined, and Cp at 200 K exceeds 3NR for Cr4.92Te8 by 19%. The 100 peak is said on p. 16 to grow "below TC", where p. 11 and Fig. 5c show it grows only below Tt. Fig. 2c says 1.8 K and its legend 1.85 K; Fig. 5c says 5 K and its legend 4 K. "Down to 0 K" overstates a measurement range.

## 6. References

Cao et al. [21] supports the earlier ferromagnetic structure but not an unambiguous Cr4 occupancy. Park et al. [25] does not support using a ferromagnetic moment to choose triple-q here. Liu et al. [22] supports the structure type, not a "similar" ordering temperature. Wang et al. [14] (abstract only) and Liu and Petrovic [13] (preprint; a published correction was not read) report the Hall observations cited. Nocerino et al. [32] proposes, but does not establish, high-spin Cr2+.

## 7. Methods

Structure solution from single-crystal neutron data is sound. Gaps: no agreement factors or constraints (topic 1); no discrimination of multi-q from domains (topic 2); a chirality argument not checked against the table (topic 3); no Mc(H), although χc at 1 T (about 2.7 µB per mole taken as Cr) exceeds the 1.78 µB/Cr net moment of the model and a field effect would need to be shown (topic 4); one bond angle wrong and no bond table (topic 5); no M-point order parameter or deposited data (topic 6).

## 8. What would settle the open questions

1. Refinement statistics, stated constraints and magCIF files for triple-q and single-q-plus-FM models.
2. A domain-sensitive neutron measurement (strain, in-plane field or polarimetry).
3. A corrected chirality analysis and Hall measurements in both geometries.
4. M-point intensity from 5 to 100 K.
5. Mc(H) to saturation.
6. A composition series with Cr4 occupancy determined one way.

Items 1–3 address most of the Major findings on the magnetic state and Hall claims.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: Two specific-heat anomalies | established |
| B-01: FM order on Cr2/Cr3 below TC | established |
| C-03: Triple-Q state below 75 K | established in part |
| D-01: Local scalar chirality | established in part |
| D-03: AHE in FM phase | established |
| D-04: Field-configuration-dependent THE | established in part |
| D-06: Consistent with Cr5Te8 transport | established in part |
| E-01: Cr4 stabilizes triple-Q | established in part |
| F-03: Intercalation induces noncoplanar order | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition Cr4.92Te8, agrees with WDS | 1 | Partially Supported | Minor | High |
| A-02 | No structural transition to 5 K | 1 | Supported | none | Medium |
| A-03 | Magnetic transition at 165 K | 1 | Supported | none | High |
| A-04 | Easy axis along c | 1 | Supported | none | High |
| A-05 | ZFC/FC difference below 75 K | 1 | Contradicted | Minor | High |
| A-06 | Field-induced transformation in Mab | 2 | Partially Supported | Minor | Medium |
| A-07 | Two specific-heat anomalies | 2 | Supported | none | High |
| A-08 | Higher Cr favors second transition | 2 | Partially Supported | Minor | Medium |
| A-09 | γ and β values | 1 | Supported | none | Medium |
| A-10 | Negligible magnetic specific heat | 2 | Unsupported | Minor | High |
| A-11 | Resistivity drops at TC | 1 | Supported | none | High |
| A-12 | Clear ρab anomaly at Tt | 1 | Unsupported | Minor | Medium |
| B-01 | FM order on Cr2/Cr3 below TC | 1 | Supported | none | Medium |
| B-02 | Moment along c | 1 | Supported | none | High |
| B-03 | 2.15 µB, average 1.73 µB | 2 | Partially Supported | Minor | High |
| B-04 | Resembles Cr4.67Te8 at 100 K | 1 | Partially Supported | Minor | High |
| C-01 | Three M-point wavevectors | 1 | Supported | none | High |
| C-02 | Extinctions fix moment directions | 2 | Partially Supported | Minor | Medium |
| C-03 | Triple-Q state below 75 K | 3 | Partially Supported | Major | Medium |
| C-04 | FM moment distinguishes triple-Q | 3 | Unsupported | Major | High |
| C-05 | No single-q model fits | 2 | Unsupported | Major | High |
| C-06 | P-3m′1 fits well | 2 | Partially Supported | Minor | Medium |
| C-07 | 3.91 µB per Cr | 3 | Unsupported | Major | Medium |
| C-08 | High-spin Cr2+ | 3 | Unsupported | Minor | Medium |
| C-09 | P1 alternative not justified | 2 | Unsupported | Major | Medium |
| C-10 | In-plane components along q directions | 1 | Supported | none | High |
| C-11 | FM along c, AFM in plane | 2 | Partially Supported | Minor | High |
| C-12 | 120° order on Cr4 | 2 | Contradicted | Major | High |
| C-13 | Typical 41° canting | 1 | Partially Supported | Minor | High |
| D-01 | Local scalar chirality | 2 | Partially Supported | Major | Medium |
| D-02 | Net chirality vanishes by inversion | 3 | Contradicted | Major | High |
| D-03 | AHE in FM phase | 1 | Supported | none | Medium |
| D-04 | Field-configuration-dependent THE | 3 | Partially Supported | Major | Medium |
| D-05 | No THE for H along c | 3 | Contradicted | Major | Medium |
| D-06 | Consistent with Cr5Te8 transport | 2 | Partially Supported | Major | Medium |
| D-07 | Cr5Te8 similar, 220 K | 1 | Partially Supported | Minor | High |
| E-01 | Cr4 stabilizes triple-Q | 3 | Partially Supported | Major | Medium |
| E-02 | 15% more Cr4 suffices | 3 | Unsupported | Major | Medium |
| E-03 | Cr2/Cr3 FM arrangement intact | 2 | Contradicted | Minor | High |
| E-04 | In-layer Cr–Cr beyond 3.75 Å | 1 | Partially Supported | Minor | High |
| E-05 | Cr4–Te–Cr2 angle 48° | 1 | Contradicted | Major | High |
| E-06 | Cr2–Cr4 coupling AFM | 2 | Partially Supported | Minor | Medium |
| F-01 | New in Cr–Te binaries | 2 | Partially Supported | Minor | Low |
| F-02 | Triple-Q chirality is rare | 1 | Supported | none | Medium |
| F-03 | Intercalation induces noncoplanar order | 3 | Partially Supported | Major | Medium |
| F-04 | Head-to-head texture | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Park, P. et al., Tetrahedral triple-Q magnetic ordering and large spontaneous Hall conductivity in the metallic triangular antiferromagnet Co1/3TaS2, Nat. Commun. 14, 8346 (2023) | full_text | confirmed |
| C-002 | Cao, G. et al., Structure, chromium vacancies, and magnetism in a Cr12-xTe16 compound, Phys. Rev. Materials 3, 125001 (2019) | full_text | confirmed |
| C-003 | Liu, Y. et al., Magnetic anisotropy and entropy change in trigonal Cr5Te8, Phys. Rev. B 100, 245114 (2019) | full_text | confirmed |
| C-004 | Wang, Y. et al., Magnetic anisotropy and topological Hall effect in the trigonal chromium tellurides Cr5Te8, Phys. Rev. B 100, 024434 (2019) | abstract | confirmed |
| C-005 | Liu, Y.; Petrovic, C., Anomalous Hall effect in the trigonal Cr5Te8 single crystal, Phys. Rev. B 98, 195122 (2018) | full_text | confirmed |
| C-006 | Nocerino, E. et al., Unusually large magnetic moment and tricritical behavior of the CMR compound NaCr2O4, J. Phys. Mater. 6, 035009 (2023) | full_text | confirmed |
| C-007 | Suzuki, M.-T.; Koretsune, T.; Ochi, M.; Arita, R., Cluster multipole theory for anomalous Hall effect in antiferromagnets, arXiv:1611.06042 (2016) | full_text | corrected |
| C-008 | Takagi, H. et al., Spontaneous topological Hall effect induced by non-coplanar antiferromagnetic order in intercalated van der Waals materials, Nat. Phys. 19, 961 (2023) | full_text | confirmed |
| C-009 | Ziff, R. M.; Gu, H., Universal condition for critical percolation thresholds of kagomé-like lattices (2008) | full_text | confirmed |
| C-010 | Vaninger, M. et al., Observation of a Canted Antiferromagnetic Modulation in Cr5Te8 and its Role in Magnetoresistance (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Wang et al. (C-004) was read only as an abstract. Other sources were read as preprints or repository manuscripts where noted in citations.json. The correction to Liu and Petrovic was not read.
- No refinement files or raw data are available, so no refinement was repeated. The structure-factor, chirality, correlation and bond-angle numbers were computed from the printed Tables 1 and 2; they inherit any typographical error there. Structure factors omit magnetic form factors and domain weights.
- The chirality sum is over unit spins on nearest-neighbour triangles of the Cr2/Cr3 layer treated as a flat net.
- References with no identifier in the paper that no finding rests on were not checked.
- The (100) comparison omits form factors and uses no common intensity scale.
- No person has checked this review.
