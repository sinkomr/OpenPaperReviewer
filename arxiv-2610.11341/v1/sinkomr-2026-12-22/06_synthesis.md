# Review of "Strain-engineered long-distance supercurrent in an altermagnetic CrSb based-Josephson junction"

| | |
|---|---|
| Paper | arXiv:2610.11341v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a long-range supercurrent through 10 nm of strained CrSb between Nb electrodes 150 nm apart and attributes it to spin-triplet pairs. A zero-voltage state with a temperature-dependent switching current is shown for one device. The rest does not yet follow. The interference map offered as proof of Josephson coupling shows no zero-resistance state, with resistance and current scales that do not match the transport figure. One device per film cannot attribute the effect to strain or exclude a short. The singlet length used to call the range anomalous rests on an unsourced diffusion coefficient and a formula not shown to apply to an altermagnet. The most important single reason is the mismatch between Figs. 3 and 4.

**In plain language.** The authors passed a current with no voltage drop through a thin magnetic film between two superconductors. One graph shows that. Another graph meant to confirm it does not appear to describe the same state. Stronger claims, that strain causes it and that an unusual kind of electron pair carries it, have not been demonstrated.

## 2. What the paper establishes

- The films are ordered (A-01) and the two films compared differ in out-of-plane spacing by about 2.4% (A-02, in the narrower sense of d(0002)).
- One film shows a hysteretic Hall response and the other does not (A-05).
- The device geometry is a planar Nb/CrSb structure with a gap near 150 nm (B-01).
- One junction shows zero resistance and switching currents that fall with temperature (B-03, B-05); the other junction does not reach zero resistance.
- A dV/dI map shows field-modulated lobes (C-01).
- The cited prior work on CrSb supercurrent exists and reports zero resistance (E-03).

The I-V curves in Fig. 3(c) are clear raw-looking evidence of a zero-voltage state, and four-terminal measurement was used.

## 3. Main problems

### 3.1 Critical

#### I-1: The interference data do not belong to the reported supercurrent (C-04, C-02, C-03)

At 250 mK, Fig. 4 reads about 2.6 ohm at zero field and current, about 22 ohm at 9.5 uA, and its lobes end near 7 uA. Fig. 3 at the same temperature shows zero voltage up to about 43 uA and a normal resistance of 0.27-0.40 ohm. So the dashed "switching current" lines have no zero-resistance boundary to follow. The lines roughly follow an 8-10 ohm contour, which is not a switching current. The pattern is also not the Eq. (2) form: an 8 mT period puts the first Fraunhofer nodes at ±8 mT, the observed ones are near -3.8 and +4.9 mT. The node spacing (7.4-8.7 mT) is close to 8 mT, as a non-uniform current would allow [C-009], but no effective area is given. Resolution: raw dV/dI traces, the device identity, and I_c(B) of the Fig. 3 device.

#### I-2: Attribution to strain (E-01)

One junction on each of two films whose difference is not described, with normal resistances of 0.27 and 3-9 ohm, cannot support "strain-engineered". Resolution: replicated junctions on films differing only in measured strain.

#### I-3: Long range beyond the singlet length, and triplets (D-04, D-05, D-02, D-01, D-03)

The cited source for D = 0.01 m2/s reports no diffusion coefficient [C-001]. The 3 nm figure takes k_B T_N as an exchange scale, as ref. [10] does for a non-collinear antiferromagnet [C-004]; this is not shown to hold for an altermagnet. Theory for diffusive d-wave altermagnets with a small splitting parameter gives a much longer, antiferromagnet-like decay length [C-006]. It does not cover g-wave CrSb with large splitting, so the singlet length here is unknown, not shown to be long. The triplet inference rests on this comparison, no spin-sensitive test is made, and the conclusion's own wording is only "possible evidence". Resolution: measured D, a length series, and a test that changes the spin configuration.

### 3.2 Major

#### I-4: Whether the supercurrent crosses CrSb (B-02, B-06)

The strained junction's resistivity, about 2 uohm cm for uniform current, equals that of clean bulk crystals [C-001] although a reported sputtered CrSb film is far dirtier (residual resistance ratio 1.7) [C-011]. A bridge or shunt in this device would explain low resistance and large I_c, and a different device without it cannot exclude this.

#### I-5: Strain and symmetry (A-03, A-04, A-06)

In-plane strain and its symmetry are not measured. Both films are on Al2O3 and the difference between them is not given. A Hall loop does not by itself show lateral strain or a new spin-orbit coupling [C-003, C-012].

#### I-6: Proposed mechanism (D-06)

Spin mixing and rotation are described without calculation; the cited theory concerns inhomogeneous ferromagnets [C-005]. Related spin-orbit theory is not cited [C-010].

#### I-7: The outlook (E-02)

Stray-field-free platforms are a fair motivation, but the long-range supercurrent is not yet established and the film's magnetization is not measured.

## 4. Minor and cosmetic points

- A-02: the quoted 0.278 and 0.285 nm are d(0002), half the c lattice constant; the "pristine" film is itself about 1.8% above the reported bulk c [C-011].
- B-04: zero-voltage branches persist to about 700 mK, above the 0.55 K transition; state the R(T) excitation (about 30 uA would reconcile them).
- C-05: edge supercurrent is asserted in a caption without current reconstruction.
- D-07: P63/mmc is centrosymmetric, so inversion is not broken in bulk.
- E-04: "removes the outstanding obstacles" should be a prospect.
- The paper's prior-work sentence omits that ref. [31] reports supercurrent over 2 um [C-002].
- Eq. (1) uses 4 pi for the thermal length where ref. [10] uses 2 pi [C-004].

## 5. Concerns raised at intake

None (standard review).

## 6. References

Ref. [36] does not support D [C-001]. Ref. [31] supports its use [C-002]. Refs. [21] [C-003, C-012], [10] [C-004], [13] [C-005], [24] [C-007] and [39] [C-008] support their use in part. Ref. [38] supports it [C-009]. The other references were checked only as records, and refs. 28 and 37 were not checked.

## 7. Methods

Structural imaging and four-terminal I-V are sound. Gaps: undefined film difference; no magnetometry; one device per film and one gap; no excitation amplitude; interference map inconsistent with transport; unsourced D; no data availability statement.

## 8. What would settle the open questions

1. Raw dV/dI traces and I_c(B) for the Fig. 3 device (smallest set for I-1).
2. Several junctions and a length series on films of measured, differing strain, with R_N(L) (I-2, I-3, I-4).
3. Measured film resistivity and D.
4. Cross-section of the measured gap.
5. Growth recipes, reciprocal-space maps and magnetometry.
6. A spin-sensitive control.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: supercurrent across 150 nm of CrSb junction | established in part |
| C-04: interference proves Josephson coupling | not established |
| D-04: two orders beyond singlet length | not established |
| D-05: spin-triplet pairs | not established |
| E-01: strain-engineered | not established |
| E-02: route to stray-field-free long supercurrents | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystalline CrSb films | 1 | Supported | none | Medium |
| A-02 | XRD shift and c-axis expansion | 2 | Partially Supported | Minor | High |
| A-03 | Meaning of strained and pristine | 2 | Unsupported | Major | High |
| A-04 | Strain tunes symmetry, keeps order | 3 | Unsupported | Major | Medium |
| A-05 | Hall loop only in strained film | 2 | Supported | none | Medium |
| A-06 | AHE taken to show lateral strain and SOC | 3 | Unsupported | Major | Medium |
| B-01 | Device geometry | 1 | Supported | none | Medium |
| B-02 | Supercurrent across 150 nm | 2 | Partially Supported | Major | Medium |
| B-03 | R(T) of the two junctions | 2 | Supported | none | Medium |
| B-04 | Complete superconductivity at 0.55 K | 1 | Partially Supported | Minor | High |
| B-05 | I-V curves and I_c(T) | 2 | Supported | none | High |
| B-06 | Pristine control excludes short or pinhole | 2 | Unsupported | Major | High |
| C-01 | Field modulation in dV/dI map | 2 | Supported | none | Medium |
| C-02 | Dashed lines track I_c | 2 | Contradicted | Major | High |
| C-03 | Fraunhofer period matches geometry | 2 | Partially Supported | Major | Medium |
| C-04 | Pattern proves Josephson origin | 2 | Unsupported | Critical | Medium |
| C-05 | Side lobes from edge supercurrent | 3 | Unsupported | Minor | Medium |
| D-01 | Diffusion coefficient from [36] | 2 | Unsupported | Major | High |
| D-02 | Singlet length of 3 nm | 3 | Unsupported | Major | Medium |
| D-03 | Triplet thermal length 160 nm | 2 | Unsupported | Major | Medium |
| D-04 | Two orders beyond singlet length | 3 | Unsupported | Critical | Medium |
| D-05 | Spin-triplet pairs | 3 | Unsupported | Critical | High |
| D-06 | Spin mixing and rotation mechanism | 3 | Unsupported | Major | Medium |
| D-07 | Inversion breaking and FFLO | 2 | Contradicted | Minor | High |
| E-01 | Strain engineering enables the supercurrent | 3 | Unsupported | Critical | High |
| E-02 | Route to stray-field-free long supercurrents | 2 | Partially Supported | Major | Medium |
| E-03 | Prior work on CrSb proximity supercurrent | 1 | Supported | none | High |
| E-04 | Removes obstacles for superconducting spintronics | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Long et al., 3D bulk-resolved g-wave altermagnetic order parameter in CrSb, arXiv:2601.14526 (2026) | full_text | corrected |
| C-002 | V. D. Esin et al., Josephson diode and spin-valve effects on the surface of altermagnet CrSb, JETP Letters 123, 556 (2026); arXiv:2602.08766 | full_text | confirmed |
| C-003 | Z. Zhou et al., Crystal design of altermagnetism, arXiv:2403.07396 (2024) | full_text | confirmed |
| C-004 | K.-R. Jeon et al., Long-range supercurrents through a chiral non-collinear antiferromagnet in lateral Josephson junctions, Nature Materials 20, 1358 (2021) | full_text | confirmed |
| C-005 | F. S. Bergeret, A. F. Volkov, K. B. Efetov, Long-range proximity effects in superconductor-ferromagnet structures, Phys. Rev. Lett. 86, 4096 (2001) | full_text | confirmed |
| C-006 | R. de las Heras et al., Interplay between superconductivity and altermagnetism in disordered materials and heterostructures, arXiv:2512.04819 (2025) | full_text | corrected |
| C-007 | S.-B. Zhang, L.-H. Hu, T. Neupert, Finite-momentum Cooper pairing in proximitized altermagnets, Nature Communications 15, 1801 (2024) | full_text | confirmed |
| C-008 | Y.-H. Li, R. Cheng, Quantum interference in a superconductor-MnBi2Te4-superconductor Josephson junction, Phys. Rev. Research 4, 033227 (2022) | abstract | confirmed |
| C-009 | R. C. Dynes, T. A. Fulton, Supercurrent density distribution in Josephson junctions, Phys. Rev. B 3, 3015 (1971) | abstract | confirmed |
| C-010 | F. S. Bergeret, I. V. Tokatly, Singlet-triplet conversion and the long-range proximity effect in superconductor-ferromagnet structures with generic spin dependent fields, arXiv:1211.3084 (2012) | full_text | corrected |
| C-011 | S. P. Bommanaboyena et al., Single-crystalline CrSb(0001) thin films grown by dc magnetron co-sputtering, arXiv:2502.21113 (2025) | full_text | confirmed |
| C-012 | Z. Zhou et al., Manipulation of the altermagnetic order in CrSb via crystal symmetry, Nature 638, 645 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

No supplementary material exists and no raw data are available. Values were read from figures; Fig. 4 resistances come from matching pixel colours to the colour bar and assume it applies to the map. Ref. [21] was read as an abstract plus a related preprint; refs. [38] and [39] as abstracts. Background references were checked as records only. The diffusive-altermagnet theory used as a counterexample is a recent preprint valid for weak splitting parameter.
