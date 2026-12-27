# Review of "Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb"

| | |
|---|---|
| Paper | arXiv:2612.07675 v1 |
| Notices on the paper | none found on the arXiv page (the arXiv comment says "Published in Phys. Rev. B"; the journal page was not opened) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), unmodified |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It was run as one agent in one context, without sub-agents and without a fresh context for Phase 7 (see 07_verification.md).

## 1. Summary

The paper reports magnetization, heat capacity, transport, angular magnetoresistance, infrared reflectivity and DFT results for DyPtSb crystals grown from Bi flux, and argues that DyPtSb is a multiband, low-carrier antiferromagnet whose transport reflects a field-evolving electronic structure, rather than a Dirac or Weyl semimetal. The measurements are largely credible as descriptions: the antiferromagnetic order at 2.2 K, the non-monotonic resistivity and magnetoresistance, the nonlinear Hall effect, the plasma edge and the absence of a visible linear optical conductivity are all shown in the data (30 of 64 claims are Supported). The interpretation is less secure: the three-band Hall parameters at 2 K contradict the paper's own measured conductivity and magnetoresistance (B-13), the claim that both angular-MR components change sign is contradicted for the two-fold component by Fig. S4(c) (C-04), and the link between a 4 T transport scale and a change of electronic structure is a hypothesis, not a result (C-08, B-09, F-01). The most important single reason is the 2 K Hall analysis, because the multiband, Fermi-surface-change story is built on it.

**In plain language.** The authors grew crystals of a rare-earth compound that becomes magnetic below 2.2 K and measured how it conducts electricity and reflects infrared light. The data show that several kinds of charge carriers are involved and that the compound does not behave like the exotic Dirac and Weyl materials it is related to. The claim that a magnetic field reshapes the electronic structure at about 4 T is suggested by the data but not demonstrated, and some numbers from the fits do not agree with the paper's own measured resistivity. One statement about the angular measurements is contradicted by the supplementary figure.

## 2. What the paper establishes

- Growth and magnetic state (A-01, A-02, A-04, A-05, A-08, A-09, A-11): the crystals are single-grained by Laue (A-03 in part), and the susceptibility maximum, the field-dependent specific-heat anomaly and a negative Weiss temperature support antiferromagnetic order at 2.2 K that is suppressed by about 3 to 5 T. The Curie-Weiss moment is close to the Dy3+ value (A-04, A-07, A-06 with caveats).
- Transport descriptions (B-01, B-04, B-05, B-06, B-07, B-10, B-15): the resistivity has the described maximum near 35 K, the MR has a low-field maximum and, at 2 K, a high-field upturn above about 4 T; the transverse MR is negative where the longitudinal MR is positive at 2 K; the Hall effect is nonlinear below about 100 K. Single-band estimates at 120 K (n about 1.6e18 cm^-3, mu about 670 cm2/Vs) agree with the optical mobility (about 610 cm2/Vs).
- Angular MR (C-01, C-02, C-06, C-09, C-10): two-fold and higher-order components are present and their field dependence is as described; the four-fold fit amplitude C4 crosses zero near 4 T at 2 K and is positive at 4 K.
- Optics (D-01, D-03, D-04, D-06, D-08, D-10): a temperature-dependent plasma edge with screened plasma frequencies of about 230 and 278 cm^-1, two phonon modes, no linear sigma1, and a plasma frequency that rises on cooling, unlike the scaling expected for Dirac semimetals. Eq. 3 reproduces the optical dc conductivity (D-05 in part).
- Calculations (E-02, E-04, E-05, E-06): the MBJ and GGA calculations give a narrow gap and a zero-gap inverted structure respectively, and the strong dependence on the lattice parameter and functional is shown. The paper presents this openly.
- Novelty (F-05): one database search found no earlier property study of DyPtSb crystals; this is not a full literature review.

## 3. Main problems

### 3.1 Critical

None. No headline claim was judged Unsupported or Contradicted. The Contradicted findings below are Major or Cosmetic.

### 3.2 Major

**B-13 (Contradicted, Major; supports B-11, B-12, B-14, C-08, F-01).** The 2 K three-band Hall parameters (SM Sec. S3) imply a zero-field conductivity of 1536 S/cm against 233 S/cm measured (a factor 6.6), and a classical transverse MR of +16 % at 1 T, +125 % at 3 T and +520 % at 9 T against measured values of about +14 %, -5 % and -2 %. The fit to sigma_xy alone is reproduced (I recomputed sigma_xy(9 T) = 10.1 kS/m), so the problem is that sigma_xy does not constrain the longitudinal response. The paper cites no check against sigma_xx or the MR. Basis: paper: SM Sec. S3 values against Fig. 2(a), 2(b); C-014 on the need to analyse Hall and MR together. Reply the authors might make: the measured MR contains spin-disorder and metamagnetic contributions that cancel the classical term. That would mean the multiband parameters cannot be read as the carrier system, which is the point (B-14). Would settle it: a simultaneous fit to rho_xx, rho_xy and MR, with uncertainties.

**C-04 (Contradicted, Major).** The text says both the two-fold and four-fold amplitudes change sign near 4 T; Fig. S4(c) shows C2 at 2 K negative at every field. Only C4 crosses zero (C-05, Partially Supported, Major: free phase, six points, and a fit that misses 7 and 9 T features, C-03). Would settle it: refit with phases fixed, additional harmonics, and finer field steps.

**B-09 and C-08, F-01 (Unsupported; Partially Supported; Partially Supported; headline C-08 and F-01).** The paper infers a field-induced Fermi-surface or electronic-structure change from an MR upturn above 4 T, an AMR crossover at 4 T and a Hall analysis that changes from three bands at 2 K to two bands at 4 K. The upturn is as well explained by orbital MR of the paper's own high-mobility carriers (B-09); the 4 T scale appears in components of one dataset (C-07); the same AMR crossover occurs at 4 K, above TN (C-08, C-10); and the Hall analysis is not constrained (B-13, B-14). The cited support [43, 44] suggests such a reconstruction only as a possibility (C-007, C-008). Would settle it: quantum oscillations, a field-dependent Hall and MR fit with common parameters, ARPES or optical data at 5 to 9 T, or a control above TN.

**B-11 (Partially Supported, Major, headline).** Multiband transport is credible at 30 to 50 K, but below 10 K an anomalous Hall contribution near the metamagnetic field is not excluded and the fitted parameters have no uncertainty (B-12).

**D-02 and D-07 (Partially Supported, Major, headline).** The optical dc conductivity is within 26 % of transport at 295 K but changes less with temperature, which the paper itself calls less pronounced than in transport (D-02, D-05). The absence of a visible linear sigma1 under a broad Drude term shows no evidence for triple points but does not exclude them, and the paper's own calculation has a linear conduction band (D-07, D-09). The reference [46] sees linear sigma1 only where the Drude weight is small, and its plasma frequency is 5 to 8 times lower at 10 K (C-001, D-11).

**E-01 (Partially Supported, Major, headline).** The narrow gap of about 27 meV is an MBJ result at a relaxed lattice parameter, without AFM configuration and without a measured gap; the GGA result is a zero-gap inverted structure, and a 1 % lattice compression gives a gap of about 0.2 to 0.25 eV (E-02, E-04, E-05). The paper reports all this, but the abstract's wording is stronger than the evidence. [16] supports the lattice-parameter dependence from its abstract, but the LuPtSb band order could not be verified (C-002).

**C-03, C-07, E-07, F-02, B-14 (Major).** The two-harmonic fit misses features at 7 and 9 T; the MR and AMR scales are not independent; the calculation does not compute any transport anisotropy; and no analysis weighs the multiband, magnetic-scattering and field-induced contributions against one another.

## 4. Minor and cosmetic points

- A-06: the plotted Curie-Weiss slope gives about 9.6 muB, not 10.41 muB.
- A-07: the free-ion value for Dy3+ is 10.65 muB, not 10.48 muB; A-10 compares the 7 T moment with an effective moment, not gJ = 10 muB.
- A-03, A-10: no diffraction lattice parameter or entropy balance; B-02, B-03, B-08: the semiconductor-like and activated wording and the HLN weak-antilocalization fits are not supported.
- C-11: inconsistent geometry labels; Fig. S5 is not referred to in the text.
- D-11: 'slightly larger' than GdPtBi holds only near 300 K.
- D-13 (Contradicted, Cosmetic): the SM calls the 2.4 eV band 'the energy gap'.
- D-12, D-14, E-03, E-08, F-03, F-04: the narrow-gap wording, the single Drude term, the LuPtSb comparison, the DOS-optics comparison and the family-wide claim are each limited as stated in the group files.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

[46] supports the existence of linear sigma1 in GdPtBi and the phonon assignment, but not the inference drawn from its absence (C-001). [56] gives T^3 carrier density for T above the Fermi temperature in a Dirac film (C-003); [51] supports a quadratic Drude weight in Cd3As2 (C-004); [52] gives T^2 for the Drude width, not the weight (C-005); [60] supports in part (C-006); [43] and [44] suggest a Fermi-surface reconstruction only as a possibility, in other compounds (C-007, C-008). [36] supports the KK method (C-009). [53], [54], [47] and [62] were read as abstracts only (C-010, C-011, C-012, C-013), and [16] was read as an abstract and could not be verified for the LuPtSb statement (C-002). [57-59] were not opened. Two uncited sources were used as standards: C-014 (analysis of Hall and MR together) and C-015 (current jetting).

## 7. Methods

Nine topics were assessed (05_methods.md). Sound practice: two independent probes of the antiferromagnetic transition, directly visible plasma edge and its temperature dependence, agreement of optical and Hall mobilities at 120 K, and open presentation of both GGA and MBJ results. Gaps: no diffraction lattice parameter, no uncertainties, no jetting test, no number of samples, no Hall-MR joint fit, no harmonic-order test, and no low-frequency KK extension statement.

## 8. What would settle the open questions

1. A simultaneous fit of rho_xx, rho_xy and MR at 2 K with parameter uncertainties and a two-band comparison (settles B-13, B-11, B-14, C-08 together). This is the smallest set for the Contradicted B-13.
2. A refit of the angular data with phases fixed, higher harmonics and finer fields; plus data above TN and on a second rotation plane (C-03, C-04, C-05, C-07, C-08).
3. Quantum oscillations, or optical data at 5 to 9 T, to test a Fermi-surface change directly (C-08, F-01).
4. Powder or single-crystal XRD with a lattice parameter, and DFT at the measured lattice parameter with AFM and spin-polarized configurations (E-01, E-05, E-07).
5. Optical analysis with two Drude terms and a stated low-frequency extension (D-02, D-07, D-14).
6. A lattice-subtracted entropy balance and a corrected Curie-Weiss analysis (A-05, A-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: antiferromagnetic order at 2.2 K | established |
| B-11: multiband transport from the Hall effect | established in part |
| C-01: two-fold and four-fold angular components | established |
| C-08: field-induced change of electronic structure | established in part |
| D-01: temperature-dependent plasma edge | established |
| D-02: optical results consistent with transport | established in part |
| D-06: no linear optical conductivity | established |
| D-07: no triple-point crossings | established in part |
| E-01: narrow-gap semiconductor from the calculations | established in part |
| F-01: transport tied to the electronic structure | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bi-flux growth | 1 | Supported | none | High |
| A-02 | EDS composition | 1 | Supported | none | Medium |
| A-03 | Laue characterization | 1 | Partially Supported | Minor | Medium |
| A-04 | AFM order at 2.2 K | 1 | Supported | none | Medium |
| A-05 | Bulk nature of the transition | 1 | Supported | none | Medium |
| A-06 | Curie-Weiss fit | 1 | Partially Supported | Minor | Medium |
| A-07 | Free-ion comparison | 1 | Partially Supported | Cosmetic | High |
| A-08 | Schottky hump | 1 | Supported | none | Medium |
| A-09 | Metamagnetic anomaly | 1 | Supported | none | Medium |
| A-10 | Reduced magnetization and CEF | 1 | Partially Supported | Minor | Medium |
| A-11 | AFM suppression with field | 1 | Supported | none | Medium |
| B-01 | rho(T) shape | 1 | Supported | none | High |
| B-02 | Semiconductor-like resistivity | 1 | Partially Supported | Minor | High |
| B-03 | Activated-to-metallic crossover | 1 | Unsupported | Minor | Medium |
| B-04 | Low-field MR maximum | 1 | Supported | none | High |
| B-05 | MR upturn above 4 T | 1 | Supported | none | High |
| B-06 | TMR negative, LMR positive | 1 | Supported | none | High |
| B-07 | Chiral anomaly unlikely | 2 | Supported | none | Medium |
| B-08 | Weak antilocalization | 2 | Unsupported | Minor | Medium |
| B-09 | MR upturn and Fermi-surface change | 2 | Unsupported | Major | Medium |
| B-10 | Hall nonlinearity observed | 1 | Supported | none | High |
| B-11 | Multiband transport from Hall | 2 | Partially Supported | Major | Medium |
| B-12 | Three-band fit at 2 K | 2 | Partially Supported | Minor | High |
| B-13 | Three-band parameters | 2 | Contradicted | Major | High |
| B-14 | Fermi-surface reconstruction from Hall fits | 2 | Unsupported | Major | Medium |
| B-15 | Carrier density and mobility scale | 1 | Supported | none | Medium |
| C-01 | Two-fold and four-fold components | 1 | Supported | none | High |
| C-02 | Evolution with field | 1 | Supported | none | High |
| C-03 | Quality of the harmonic fit | 1 | Partially Supported | Major | Medium |
| C-04 | Two-fold sign change | 2 | Contradicted | Major | High |
| C-05 | Four-fold sign change | 2 | Partially Supported | Major | Medium |
| C-06 | Coincidence of 4 T scales | 1 | Supported | none | Medium |
| C-07 | Connection of MR and AMR scales | 2 | Partially Supported | Major | Medium |
| C-08 | Field-induced electronic-structure change | 2 | Partially Supported | Major | Medium |
| C-09 | Four-fold term at 4 K | 1 | Supported | none | High |
| C-10 | Two-fold to higher-order at 4 K | 1 | Supported | none | Medium |
| C-11 | Rotation geometry | 1 | Partially Supported | Cosmetic | Medium |
| D-01 | Plasma edge and Drude response | 1 | Supported | none | High |
| D-02 | Consistency with transport | 2 | Partially Supported | Major | Medium |
| D-03 | Screened plasma frequency values | 1 | Supported | none | High |
| D-04 | Phonon modes | 1 | Supported | none | Medium |
| D-05 | Eq. 3 accounts for sigma_dc | 2 | Partially Supported | Minor | High |
| D-06 | No linear sigma1 | 2 | Supported | none | Medium |
| D-07 | No triple-point crossings | 2 | Partially Supported | Major | Medium |
| D-08 | No Dirac/Weyl scaling of wp | 2 | Supported | none | Medium |
| D-09 | Against a dominant Dirac contribution | 2 | Partially Supported | Minor | Medium |
| D-10 | Plasma frequencies on cooling | 1 | Supported | none | High |
| D-11 | Comparison with GdPtBi values | 1 | Partially Supported | Cosmetic | Medium |
| D-12 | Low-carrier narrow-gap state | 2 | Partially Supported | Minor | Medium |
| D-13 | 2.4 eV band called the gap | 1 | Contradicted | Cosmetic | High |
| D-14 | Single Drude term | 1 | Partially Supported | Minor | Medium |
| E-01 | Narrow-gap semiconductor from DFT | 2 | Partially Supported | Major | Medium |
| E-02 | MBJ gap 27 meV | 1 | Supported | none | Medium |
| E-03 | Trivial band order, LuPtSb | 1 | Partially Supported | Cosmetic | Medium |
| E-04 | GGA zero gap, inversion | 1 | Supported | none | Medium |
| E-05 | Lattice-parameter sensitivity | 1 | Supported | none | Medium |
| E-06 | FM near the boundary | 2 | Supported | none | Medium |
| E-07 | Band anisotropy explains transport anisotropy | 2 | Unsupported | Major | Medium |
| E-08 | DOS consistent with optics | 1 | Partially Supported | Minor | Medium |
| F-01 | Transport tied to electronic structure | 2 | Partially Supported | Major | Medium |
| F-02 | Relative importance of mechanisms | 2 | Unsupported | Major | Medium |
| F-03 | Near trivial-inverted boundary | 2 | Partially Supported | Minor | Medium |
| F-04 | Sensitivity to polarization in Sb HH | 2 | Unsupported | Minor | Medium |
| F-05 | Novelty | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Hutt et al., Linear-in-frequency optical conductivity in GdPtBi due to transitions near the triple points, arXiv:1803.00840 (2018) (arXiv:1803.00840) | full_text | confirmed |
| C-002 | W. Al-Sawai et al., Topological electronic structure in half-Heusler topological insulators, Phys. Rev. B 82, 125208 (2010) (doi:10.1103/PhysRevB.82.125208) | abstract | unverified |
| C-003 | C. Liu, J. Hellerstedt, M. T. Edmonds, M. S. Fuhrer, Temperature dependent n-p transition of 3 dimensional Dirac semimetal Na3Bi thin film, arXiv:1709.01209 (2017) (arXiv:1709.01209) | full_text | confirmed |
| C-004 | H. T. Chorsi et al., Widely tunable optical and thermal properties of Dirac semimetal Cd3As2, arXiv:1907.12105 (2019) (arXiv:1907.12105) | full_text | confirmed |
| C-005 | B. Xu et al., Optical signatures of Weyl points in TaAs, arXiv:1510.00470 (2015) (arXiv:1510.00470) | full_text | confirmed |
| C-006 | Ya. I. Rodionov and S. V. Syzranov, Conductivity of a Weyl semimetal with donor and acceptor impurities, arXiv:1503.02078 (2015) (arXiv:1503.02078) | full_text | confirmed |
| C-007 | C. Dhital et al., Multi-k magnetic structure and large anomalous Hall effect in candidate magnetic Weyl semimetal NdAlGe, Phys. Rev. B 107, 224414 (2023) (arXiv:2302.05596) | full_text | confirmed |
| C-008 | S. Malick et al., Large magnetoresistance and first-order phase transition in antiferromagnetic single-crystalline EuAg4Sb2, Phys. Rev. B 110, 165149 (2024) (arXiv:2406.18252) | full_text | confirmed |
| C-009 | D. B. Tanner, Use of x-ray scattering functions in Kramers-Kronig analysis of reflectance, arXiv:1411.2061 (2014) (arXiv:1411.2061) | full_text | confirmed |
| C-010 | A. Joshi et al., A theoretical analysis of elastic and optical properties of half Heusler MCoSb (M = Ti, Zr and Hf), Heliyon 5, e01155 (2019) (doi:10.1016/j.heliyon.2019.e01155) | abstract | confirmed |
| C-011 | Mansur et al., First-principles investigation of LiSnAl and LiSiIn half-Heusler compounds for optoelectronic applications, RSC Adv. 15, 38562 (2025) (doi:10.1039/d5ra04779j) | abstract | confirmed |
| C-012 | Hermet et al., A first-principles investigation of the thermodynamic and mechanical properties of Ni-Ti-Sn Heusler and half-Heusler materials, RSC Adv. 3, 22176 (2013) (doi:10.1039/c3ra43990a) | abstract | confirmed |
| C-013 | S. Feng et al., Half-Heusler topological insulators: a first-principles study with the Tran-Blaha modified Becke-Johnson density functional, Phys. Rev. B 82, 235121 (2010) (doi:10.1103/PhysRevB.82.235121) | abstract | confirmed |
| C-014 | G. Eguchi and S. Paschen, Robust scheme for magnetotransport analysis in topological insulators, arXiv:1609.04134 (2016) (arXiv:1609.04134) | full_text | confirmed |
| C-015 | N. P. Ong and S. Liang, Experimental signatures of the chiral anomaly in Dirac-Weyl semimetals, arXiv:2010.08564 (2020) (arXiv:2010.08564) | full_text | confirmed |

## Appendix C: Limits of this review

Phases were run in one agent and one context, without sub-agents, and Phase 7 was not done in a fresh context. Sources read as abstract only: [16], [53], [54], [47], [62]. References not opened: [57]-[59] and the rest not on the reading list. The journal version of the paper was not opened; only the arXiv v1 PDF with the appended Supplementary Information was reviewed. No data or code were available. Values read from figures by eye are approximate. The review's own calculations are in 07_verification.md.
