# Review of "Transport evidence of surface states in magnetic topological insulator MnBi2Te4"

| | |
|---|---|
| Paper | arXiv:2512.04063v2 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The paper's Supporting Information could not be obtained.

## 1. Summary

The paper reports a resistance oscillation above about 40 T in exfoliated MnBi2Te4 Hall bars and assigns it to a two-dimensional topological surface state on the top face, from which it builds a band-bending picture. The oscillatory feature itself is well seen: it damps with temperature and stays put in field. The assignment is less secure. Only one maximum and one minimum are resolved; tilting to 30° rules out an isotropic bulk pocket but not an elongated one; and the separate argument from carrier density is numerically wrong (the bulk density for 167 T is about 1.2e19 cm^-3, not 8e17). A surface state remains a reasonable reading, but it is not singled out.

**In plain language.** The authors put very thin crystals of a magnetic material into a very strong magnet and saw the resistance wiggle. They argue the wiggle comes from electrons living only on the surface. That may be right, but the data shown also allow electrons inside the crystal, and one of the supporting calculations has an error.

## 2. What the paper establishes
- A temperature-damped, field-fixed feature above about 40 T in undoped MnBi2Te4 devices (B-03, B-06), on top of the expected low-field magnetic transitions and a 25.5 K resistance peak (A-03, A-04).
- The light mass, about 0.15 me, is compatible with either a Dirac surface state or a bulk band, and the paper says so (B-09).
- Earlier oscillations in undoped material had been attributed to other physics (B-01), and the difficulty of identifying surface states by transport is fair background (F-02); the outlook on the anomalous Hall effect is modest (F-05).
- Sound practice: temperature series, tilt series and a back-gate test were done (the last is in the SI).

## 3. Main problems

### 3.1 Critical
None.

### 3.2 Major

#### I-1: The surface-state assignment is suggestive, not established (D-01, F-03, F-04)
The abstract's "unveil surface states", the priority claim and the proposal of a new spectroscopic method all rest on the same assignment. The mass also fits a bulk band, no Berry phase can be extracted from one period, the gate test is only in the SI, and earlier oscillation studies in this family assigned them to bulk or Weyl bands. In favour: the angular behaviour, a Fermi energy near the ARPES Dirac-point depth, and (if the zero-field model applied) bulk-band frequencies that do not match 167 T. An index plot over more periods, gate or thickness dependence of the frequency, and larger tilt would decide it.

#### I-2: Neither tilt to 30° nor the mass establishes two dimensions (C-02, D-06)
The minimum stays at 48.4 to 48.7 T in B cos θ up to 15°, and near 48 T at 18 and 24°; an isotropic pocket would move to 44.4 T at 24°. But a pocket elongated along c by a factor of about 2 in Fermi wave vector would sit at 47.5 T there. The 30° trace does not reach the minimum. The agreement of m* = EF/vF² (0.148 me) with the fitted mass is offered as further confirmation, but 0.16 me also matches a bulk band, as the paper notes, so it does not test dimensionality.

#### I-3: The 3D-density argument is wrong by a factor of about 15 (C-03, C-04)
With kF² = 2 e fB/ħ and n = kF³/(3π²), 167 T gives 1.2e19 cm^-3. The printed 8e17 matches the same expression with h where ħ belongs (the printed prefactor 1/2π² would give 1.2e18). The pocket would hold a fifth of the Hall density (a tenth if spin-split), not one hundredth, which is ordinary for a multiband metal. This removes one of the two stated arguments for two dimensions in the Results; the tilt argument is unaffected.

#### I-4: The band model and bending are conditional (E-02, E-03)
The three-band input is calculated for the zero-field antiferromagnetic state; the oscillations are measured far above the 7 T saturation field. The bending of "more than 150 meV" also assumes the surface assignment and a 100 meV Dirac-point offset. The arithmetic is consistent; the premises are not shown. The uncertainty of the frequency (B-05) alone moves the bending between about 130 and 190 meV.

## 4. Minor and cosmetic points
- A-05: 91 nm (the imaged device) and the Fig. 2b slope give 6.1e19, not 6.7e19 cm^-3; Fig. 2 is the other device, whose thickness is not given.
- A-01, A-02, D-04: rest on the unavailable SI.
- B-05: 167 T has no uncertainty; the extrema drawn or traced in Figs. 3 and 4 give roughly 130 to 210 T, and the surface density, Fermi energy and bending inherit this.
- B-02: oscillations below 16 T were reported in less doped undoped flakes.
- B-04: one maximum and one minimum do not show periodicity in 1/B; 0.003 1/T is a half-period.
- B-07, D-07: mobility and mean free path are onset-field estimates.
- B-08: Fig. 3c's 43 T points are offset by 0.5 without a statement; the axis is labelled in ohm for a ratio; ±0.01 me is tight.
- C-01: the maxima scatter from 41 to 44 T although the text says positions are unaffected.
- D-02, D-03: no uncertainties; ref. [35] was not read and ref. [34] gave no Dirac-point value in the part read.
- D-05, E-04: untested suggestions.
- D-08: ref. [6] (arXiv version) gives 21 nm for bulk states and 28 nm for surface states; 11 nm is below both.
- E-01: both band energies are written as "below CB3"; one is evidently above CB1.
- F-01: the cited study is a Cr-doped film at raised temperature.
- Reference [24] is printed as article 104409; the record is 064202.
- Figs. 3 and 4 do not name the device; the measured quantity is two-terminal.

## 6. References
Refs. [22], [38] and [15] support their use. Refs. [31], [33], [37], [32] and [13] support part of it. Ref. [6] gives the quoted 21 nm for bulk states, not for surface states. Ref. [34] could not be judged from the part read and ref. [35] was not read. Other references were checked for record only.

## 7. Methods
High-field transport with temperature and tilt series is a good design for the question. The limits are the short oscillation record, the narrow tilt range, unlabelled devices, no uncertainty on the frequency, no data or code statement, and zero-field bands used at high field.

## 8. What would settle the open questions
The smallest set for the assignment is the first two.
1. Tilt to at least 60°, or a thickness series showing the frequency and amplitude do not scale with volume.
2. More oscillation periods (higher field, lower noise, more gate range on a thinner flake) with an index plot and Berry phase.
3. Gate dependence of fB with the oxide capacitance stated.
4. Bands for the field-polarised state, compared with the observed frequency.
5. Correct the density formula and state uncertainties on fB.

## 9. Assessment of the headline claims
| Headline claim | Assessment |
|---|---|
| B-03: oscillations appear above 40 T | established |
| C-02: they are two-dimensional | established in part |
| D-01: surface states are unveiled | established in part |
| E-03: upward band bending over 150 meV | established in part |
| F-03: first transport evidence of surface states | established in part |
| F-04: an alternative to photoemission | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal composition | 1 | Cannot Evaluate | Minor | High |
| A-02 | Two devices agree | 1 | Cannot Evaluate | Minor | High |
| A-03 | Neel transition | 1 | Supported | none | High |
| A-04 | Low-field magnetotransport | 1 | Supported | none | Medium |
| A-05 | Hall carrier density | 1 | Partially Supported | Minor | Medium |
| B-01 | Prior oscillations in pure MnBi2Te4 | 1 | Supported | none | Medium |
| B-02 | Why very high fields are needed | 1 | Partially Supported | Minor | Medium |
| B-03 | Oscillations above 40 T | 2 | Supported | none | Medium |
| B-04 | Periodicity in inverse field | 2 | Unsupported | Minor | High |
| B-05 | Magnetic frequency | 2 | Partially Supported | Minor | High |
| B-06 | Damping with temperature | 1 | Supported | none | High |
| B-07 | Quantum mobility | 1 | Partially Supported | Minor | High |
| B-08 | Effective mass | 2 | Partially Supported | Minor | Medium |
| B-09 | Mass does not discriminate | 1 | Supported | none | High |
| C-01 | Tilt scaling | 2 | Partially Supported | Minor | Medium |
| C-02 | Two-dimensional nature | 2 | Partially Supported | Major | Medium |
| C-03 | 3D density from the frequency | 1 | Contradicted | Major | High |
| C-04 | Density argument against a bulk pocket | 1 | Contradicted | Major | High |
| D-01 | Surface states revealed | 2 | Partially Supported | Major | Medium |
| D-02 | Surface sheet density | 1 | Partially Supported | Minor | High |
| D-03 | Fermi energy and ARPES | 1 | Partially Supported | Minor | Medium |
| D-04 | Top surface | 2 | Cannot Evaluate | Minor | High |
| D-05 | Bottom surface invisible | 1 | Unsupported | Minor | High |
| D-06 | Mass as a 2D check | 2 | Unsupported | Major | High |
| D-07 | Mean free path | 1 | Partially Supported | Minor | High |
| D-08 | Comparison with Bi2Se3 | 1 | Partially Supported | Minor | Medium |
| E-01 | Three-band input | 1 | Partially Supported | Minor | High |
| E-02 | Bulk Fermi level | 2 | Partially Supported | Major | Medium |
| E-03 | Upward band bending | 2 | Partially Supported | Major | Medium |
| E-04 | ARPES would underestimate | 2 | Unsupported | Minor | Medium |
| F-01 | Quantization and bulk carriers | 1 | Partially Supported | Minor | Medium |
| F-02 | Surface states hard to identify | 1 | Supported | none | Medium |
| F-03 | First transport evidence | 2 | Partially Supported | Major | Low |
| F-04 | Alternative to photoemission | 2 | Partially Supported | Major | Medium |
| F-05 | Importance for QAHE | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Dufouleur et al., doi:10.1021/acs.nanolett.6b02060 | full_text | confirmed |
| C-002 | Y. Gong et al., doi:10.1088/0256-307X/36/7/076801 | full_text | confirmed |
| C-003 | B. Xu et al., doi:10.1103/PhysRevB.103.L121103 | full_text | confirmed |
| C-004 | Y.-J. Hao et al., doi:10.1103/PhysRevX.9.041038 | full_text | confirmed |
| C-005 | X. Lei et al., doi:10.1103/PhysRevB.105.155402 | full_text | confirmed |
| C-006 | L. Veyrat et al., doi:10.1021/acs.nanolett.5b03124 | full_text | confirmed |
| C-007 | I. T. Rosen et al., doi:10.1103/PhysRevLett.129.246602 | full_text | confirmed |
| C-008 | L. Tomarchio et al., doi:10.1038/s41427-022-00429-w | full_text | confirmed |
| C-009 | S. H. Lee et al., doi:10.1103/PhysRevX.11.031032 | full_text | confirmed |
| C-010 | R. Xu et al., doi:10.1093/nsr/nwad313 | abstract | unverified |
| C-011 | D. A. Estyunin et al., doi:10.1063/1.5142846 | metadata | unverified |
| C-012 | J.-Q. Yan et al., doi:10.1103/PhysRevMaterials.3.064202 | abstract | confirmed |

## Appendix C: Limits of this review
- The Supporting Information was not obtained (publisher HTTP 403, PMC download stub, image-only file service), so the second device, gate data, composition figure and Fermi-level calculation were not checked.
- The review is of arXiv v2; the published version was looked at only for notices and supplementary links.
- Most outside sources were read as arXiv versions; ref. [34] only in part, ref. [35] not at all; both remain unverified, and D-03's verdict does not rest on them.
- Values traced from figures carry about ±0.4 T for minima and ±1 T for broad maxima. Raw data were not available.
- The novelty searches were not exhaustive.
