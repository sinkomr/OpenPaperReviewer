# Review of "Growth and Interface Engineering of Superconducting TiN on Sapphire by Thermal-Laser Epitaxy"

| | |
|---|---|
| Paper | arXiv:2609.31721v1 |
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

The paper grows TiN on c-sapphire by thermal-laser epitaxy between 700 and 1300 °C, finds the best transport at 1150 °C, finds voids at the interface there, and reduces them with a 4-5 nm seed layer grown at 850 °C. The temperature trend, the interfacial voids, the sapphire reaction with NH3 at high temperature, the reduction of voids with the seed (in one pair of films) and Tc = 5.8 K, RRR about 12 for the two-step film all stand. Two headline statements need narrowing. The quoted 1.19 µΩ·cm does not match the plotted curve (about 1.11 µΩ·cm), and the panel, caption and curve give two different 300 K values. The statement that high ammonia pressure is required for good TiN and causes the voids is only tested for temperature, since one pressure was used.

**In plain language.** The authors make thin superconducting films on sapphire and show that hotter growth gives better conductors but damages the surface underneath. A thin cooler first layer reduces that damage. The main numbers are broadly right, but one does not quite match its own graph, and the role of gas pressure was not tested.

## 2. What the paper establishes

- Transport improves strongly with growth temperature up to 1150 °C and degrades above it (A-01, A-02, A-03, A-05).
- The films are (111) δ-TiN with two twin variants, rotated alternately by about ±0.6-0.7° in the thermal-laser films and not in a molecular-beam comparison film (B-01, B-02, B-05, B-06, B-07).
- The 1150 °C film has voids at the interface and the 850 °C film does not (C-02, C-03, C-04). Bare sapphire in NH3 is unchanged in terraces at 850 °C, pits at 1150 °C and shows AlN-like streaks at 1300 °C (C-05, C-06).
- A 4-5 nm seed covers the surface to AFM resolution (D-01, D-02), the seeded film has fewer voids in the pair compared (D-03), Tc = 5.8 K and RRR about 12 (D-05, D-06, E-04).
- No lower low-temperature resistivity for TiN on sapphire was found in this run (E-01).

Sound practice shown: a vacuum-annealed baseline for the sapphire exposures, wide-field STEM beside atomic-resolution views, a silicon reference for rocking-curve resolution, matched thickness in the seeded/unseeded transport comparison, and a stated residual-void limitation.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The low-temperature resistivity and its labels disagree with the plotted curve (D-07)

The abstract gives 1.19 µΩ·cm at 10 K; the body calls it a fitted ρ0. In Fig. 6c the curve sits at 1.11 ± 0.02 µΩ·cm from 10 to 30 K (pixel reading of the embedded image), below the figure's own dashed ρ0 line. The panel labels ρ300 = 14.5 µΩ·cm, the caption gives 13.6, and the curve ends at 13.6. RRR = 12.25 agrees with the curve; with the caption's 13.6 it implies 13.6/12.25 = 1.11, while 13.6/1.19 would give 11.4. The panel pair 14.5 and 1.19 also gives about 12.2, so the labels agree with each other but not with the curve or caption. Both mismatched labels are high by the same factor of about 1.07, which suggests two normalizations are mixed; that is an inference, and which value is right cannot be told from the paper. The effect on conclusions is small: either value is far below the 2.6 µΩ·cm benchmark [C-001]. It is rated Major because the rubric rates any narrowed headline value so; the correction itself is about 7 %. Resolution: release R(T), thickness and geometry factor and regenerate the labels.

#### I-2: "High ammonia pressure … required" and as the cause of the voids is not tested (C-01)

Only 1×10⁻³ Torr was used, so neither the need for high pressure nor its role is measured. The temperature dependence is shown (Figs. 4, 5). The vacuum-annealed surface is smooth, so NH3 plausibly takes part at 1150 °C. But the bare-substrate pits lie along step edges and look shallow (Fig. 5d, ±0.5 nm colour scale, which may saturate), unlike the dense voids roughly 10 nm deep under the film (Fig. 4a-c), so Ti or TiN contact or longer exposure may contribute; exposure times are not stated. Resolution: an NH3 pressure series and bare exposures for the full growth time.

## 4. Minor and cosmetic points

- 1150 °C film roughness is 3.4 nm rms, not "approximately 1.3 nm" as implied for lower-temperature films (B-04).
- "Highest reported growth temperatures for TiN on sapphire": the paper's own ref. 15 grew at 1150 °C [C-003] (B-08).
- Diffuse rocking-curve flattening agrees with the φ scans only above 1150 °C (B-10).
- The narrow rocking-curve intensity keeps rising with thickness, so an interface-only origin (SI III) is not shown (B-12).
- Dangling bonds are asserted, not measured (C-07).
- Attribution of the RRR gain to the seed rests on one pair of films (D-08).
- 1-3 nm/min over 25 min does not cover the 180 nm film; the 1150 °C STEM film is 54 nm against 76 nm for transport (A-06).
- Olson thesis Tc values could not be checked (E-03).
- Cosmetic: bulk 111 position is 36.73°, not 36.69° (B-13); the seed margin is 2.7 nm, not 3.4 nm (D-10); ref. 39 pages should be 5506-5509; refs. 12 and 28 are the same paper; the supplement's title differs from the main title.

## 6. References

Terai et al. supports the benchmark values as quoted [C-001]. Page et al. supports the AlN registry [C-006]. The Miceli-Palmstrøm and Kalanov abstracts support their use [C-004, C-005]. Smart et al. shows 1150 °C growth on sapphire, which bears on B-08 [C-003]. Kim et al. already report superconducting TiN on sapphire by this method (Tc 5.7 K, abstract only) [C-007]; the paper cites it for twinning and does not compare. The Olson thesis was not reached [C-002].

## 7. Methods

Transport: RRR is robust; thickness, uncertainties and the fit are missing. XRD: well chosen scans and references; rocking curves not fitted and no XRD of the two-step film. STEM: informative images, not quantified, one lamella per condition. Sapphire exposures: good baselines, one pressure, duration unstated. Replication: none reported. Data: on request only.

## 8. What would settle the open questions

1. Raw R(T), thickness and geometry factor of the two-step film (I-1).
2. NH3 pressure series with voids and transport; bare exposures for the growth duration (I-2).
3. Repeat seeded and unseeded growths with void line density and RRR.
4. XRD and rocking curve of the two-step film.
5. Integrated rocking-curve components against thickness under fixed counting.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: transport improves up to 1150 °C | established |
| A-05: 1150 °C is optimal | established |
| C-01: high NH3 pressure and temperature, required, cause voids | established in part |
| D-03: seed layer mitigates degradation | established |
| D-05: Tc 5.8 K | established |
| D-06: RRR 12.2 | established |
| D-07: 1.19 µΩ·cm at 10 K | established in part |
| E-01: lowest reported on sapphire | established |
| E-04: seed circumvents the trade-off | established |
| E-05: TLE grows high-quality TiN beyond typical MBE conditions | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | transport improves up to 1150 °C | 1 | Supported |  | High |
| A-02 | mobility and resistivity values | 1 | Supported |  | High |
| A-03 | RRR maximum and Tc plateau | 1 | Supported |  | High |
| A-04 | blue colour and oxygen | 1 | Supported |  | Low |
| A-05 | 1150 °C is optimal | 1 | Supported |  | Medium |
| A-06 | growth time and rate | 1 | Partially Supported | Minor | High |
| B-01 | rocksalt phase, 111 reflection | 1 | Supported |  | High |
| B-02 | out-of-plane lattice parameter | 1 | Supported |  | High |
| B-03 | Laue oscillations 700-1100 °C | 1 | Supported |  | High |
| B-04 | roughness of lower-temperature films | 1 | Partially Supported | Minor | High |
| B-05 | in-plane mosaic narrows | 1 | Supported |  | High |
| B-06 | twin domains | 1 | Supported |  | High |
| B-07 | alternating rotation of the two variants | 2 | Supported |  | Medium |
| B-08 | highest growth temperatures reported | 2 | Partially Supported | Minor | High |
| B-09 | narrow component is resolution limited | 1 | Supported |  | Medium |
| B-10 | diffuse component and disorder | 1 | Partially Supported | Minor | Medium |
| B-11 | line shapes consistent with Miceli-Palmstrøm | 1 | Supported |  | Medium |
| B-12 | narrow component comes from the interface region | 2 | Unsupported | Minor | Medium |
| B-13 | expected bulk 111 position | 1 | Contradicted | Cosmetic | High |
| C-01 | high NH3 pressure and temperature required and damaging | 2 | Partially Supported | Major | High |
| C-02 | voids under the 1150 °C film | 1 | Supported |  | High |
| C-03 | 850 °C interface continuous | 1 | Supported |  | High |
| C-04 | degradation strongly temperature dependent | 1 | Supported |  | High |
| C-05 | pits at step edges | 1 | Supported |  | High |
| C-06 | AlN streaks at 1300 °C | 1 | Supported |  | Medium |
| C-07 | consequences of the voids | 1 | Partially Supported | Minor | Medium |
| D-01 | seed thickness | 1 | Supported |  | Medium |
| D-02 | seed layer continuous | 2 | Supported |  | Medium |
| D-03 | seed layer mitigates degradation | 2 | Supported |  | Medium |
| D-04 | no distinct seed interface | 1 | Supported |  | Medium |
| D-05 | Tc of seeded film | 1 | Supported |  | High |
| D-06 | RRR 12.2 | 2 | Supported |  | High |
| D-07 | 1.19 µΩ·cm at 10 K | 2 | Partially Supported | Major | Medium |
| D-08 | higher RRR shows less scattering | 2 | Partially Supported | Minor | Medium |
| D-09 | Bloch-Grüneisen temperature | 1 | Supported |  | Medium |
| D-10 | 3.4 nm safety margin | 1 | Contradicted | Cosmetic | High |
| E-01 | lowest reported ρ on sapphire | 2 | Supported |  | Medium |
| E-02 | Terai benchmark values | 1 | Supported |  | High |
| E-03 | Olson Tc values | 1 | Cannot Evaluate | Minor | Low |
| E-04 | seed layer circumvents the trade-off | 2 | Supported |  | Medium |
| E-05 | TLE enables high-quality TiN beyond typical MBE conditions | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Terai et al., Superconducting quantum circuit technology based on nitride superconductors, Appl. Phys. Express 19, 060102 (2026) | full_text | confirmed |
| C-002 | G. A. Olson, Growth of titanium-nitride thin films for low-loss superconducting quantum circuits, PhD thesis, University of Illinois (2015) | none | unverified |
| C-003 | T. J. Smart et al., Highly crystalline superconducting TiN resonators grown on thermally reconstructed sapphire, arXiv (2026) | full_text | confirmed |
| C-004 | P. F. Miceli and C. J. Palmstrøm, X-ray scattering from rotational disorder in epitaxial films: An unconventional mosaic crystal, Phys. Rev. B 51, 5506 (1995) | abstract | confirmed |
| C-005 | D. Kalanov et al., On the interpretation of the XRD rocking curves of heteroepitaxial Ga2O3 thin films grown on c-plane sapphire, J. Appl. Phys. 139, 015302 (2026) | abstract | confirmed |
| C-006 | R. Page et al., Rotationally aligned hexagonal boron nitride on sapphire by high-temperature molecular beam epitaxy, Phys. Rev. Materials 3, 064001 (2019) | full_text | confirmed |
| C-007 | D. Y. Kim et al., Nitride thin films grown by thermal laser epitaxy, APL Materials 13, 011125 (2025) | abstract | confirmed |
| C-008 | K. Takiguchi et al., Electronic transport properties of titanium nitride grown by molecular beam epitaxy, Phys. Rev. B 112, 224520 (2025) | full_text | confirmed |
| C-009 | A. Ithepalli et al., High-Q superconducting microwave resonators using MBE titanium nitride, arXiv (2026) | full_text | confirmed |
| C-010 | R. Gao et al., Epitaxial titanium nitride microwave resonators, Phys. Rev. Materials 6, 036202 (2022) | full_text | confirmed |
| C-011 | A. Zintler et al., Enhanced Conductivity and Microstructure in Highly Textured TiN1-x/c-Al2O3 Thin Films, ACS Omega 7, 2041 (2022) | full_text | corrected |
| C-012 | A. Kozma, Thermodynamic, thermal and elastic properties of titanium nitride TiN, Technology Transfer: Fundamental Principles and Innovative Technical Solutions 4, 14 (2020) | abstract | confirmed |
| C-013 | P. Steneteg et al., Temperature dependence of TiN elastic constants from ab initio molecular dynamics simulations, Phys. Rev. B 87, 094114 (2013) | abstract | unverified |
| C-014 | J. R. Kim et al., High-temperature diffusion enabled epitaxy of the Ti-O system, Advanced Materials (2024) | abstract | confirmed |
| C-015 | F. Vaz et al., Structural, optical and mechanical properties of coloured TiNxOy thin films, Thin Solid Films 447-448, 449 (2004) | metadata | unverified |

## Appendix C: Limits of this review

Not reached: the Olson thesis; full text of Miceli-Palmstrøm, Kalanov, Kim et al. (TLE nitrides), Steneteg, Kozma (abstracts only); Vaz (record only). The ACS Omega figure with RRR values was not read. Background references without identifiers were not checked. The literature search for a lower resistivity was limited. No raw data were available. Void coverage and other image readings are by eye; the Fig. 6c values were re-measured by pixel position in the figure image embedded in the arXiv PDF.
