# Review of "Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb"

| | |
|---|---|
| Paper | arXiv:2612.07675 v1 (cond-mat.str-el, 4 Dec 2026); main text and Supplement in one 20-page PDF |
| Notices on the paper | none found (arXiv landing page opened on 2026-12-15) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (modified: technique and claim checklist cards removed for an ablation test; only the 7 core cards were used) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It was run in a single agent, with no sub-agents, and not in a fresh context for the verification phase.

## 1. Summary

The paper studies single crystals of the half-Heusler antiferromagnet DyPtSb (T_N = 2.2 K) with magnetization, heat capacity, resistivity, magnetoresistance, Hall effect, angular magnetoresistance, infrared reflectivity and band-structure calculations. It concludes that DyPtSb is a multiband low-carrier antiferromagnet, that a field scale near 4 T marks a field-induced change of the electronic structure, that the optical response is not that of a Dirac or Weyl semimetal, and that the transport is "governed by" multiband conduction together with a field-induced evolution of the electronic states. The measurements themselves are largely sound and the routine observations stand (59 claims: 23 Supported, 21 Partially Supported, 11 Unsupported, 4 Contradicted). What is not established is the causal chain from the 4 T transport scale to a changed electronic structure, which is the paper's central interpretive claim (G-03, Critical). The main reason is that the evidence for it is one transport channel with the same 4 T scale also present at 4 K above T_N, no probe of the Fermi surface, a three-band Hall model that fails its own consistency checks, and calculations of static ferromagnetic states that are not the measured state.

**In plain language.** The authors measured many properties of a magnetic crystal that carries few charge carriers, and the basic facts (it orders magnetically at 2.2 K, its resistance changes with a magnetic field in a complicated way, and its infrared reflectivity shows a free-carrier edge) are well supported. They then argue that the magnetic field reshapes the electron energy bands near 4 tesla, and that this and the presence of several kinds of carriers control the electrical behavior. The data are compatible with that idea but do not demonstrate it, because simpler explanations that use the same carriers and magnetic scattering are not excluded and no measurement looks at the bands directly.

## 2. What the paper establishes

- Antiferromagnetic order at 2.2 K, seen in two independent probes (A-02, A-07), with a metamagnetic anomaly near 0.8 T (A-05), suppression of the transition by field (A-09) and a Schottky-type hump from the crystal field (A-08). The composition is near 1:1:1 (A-01).
- Resistivity with a broad maximum near 30 K (B-02) and a magnetoresistance with a positive maximum near 1 T, a minimum near 4 T and an upturn above it, with negative transverse and positive longitudinal MR at 2-4 K (B-05, B-06). The data handling by symmetrization is stated (B-01).
- A nonlinear Hall resistivity at low temperature (C-01) and densities of order 1e18 cm^-3 with mobilities of order 1e3 cm^2/Vs (C-05); two kinds of carriers are needed for a two-band description below about 100 K, in a limited form (C-02).
- Two-fold and four-fold components in the angular MR, with a crossover from two-fold to four-fold dominance (D-02, D-03), a sign change of the four-fold component near 3.8 T at 2 K (read from Fig. S4(c); not in the abstract's "both" form), and a positive four-fold term at 4 K (D-06).
- A temperature-dependent plasma edge with omega_p^scr from 234 to 278 cm^-1 (E-01, E-02), a Drude term whose dc conductivity follows the transport trend in direction (E-05), no clear linear-in-frequency conductivity above 130 cm^-1 (E-08), and a plasma frequency that falls on warming (E-10).
- Band structures that depend on the functional, with an inverted zero-gap GGA result and a trivial MBJGGA result, strong sensitivity to 1% lattice compression and a direction dependence of the bands in the ferromagnetic state (F-03, F-04, F-06, G-04 in part).
- The recomputed numbers (Curie-Weiss slope, sigma_dc from omega_p and gamma, omega_p^scr values, the 2 K Hall model, HLN prefactor) are given in 07_verification.md.

## 3. Main problems

### 3.1 Critical

**Overall conclusion: transport "governed by" a field-induced change of the electronic states (G-03; with G-01, G-02, B-10, D-07, C-04, F-07, F-09).** The sentence "these observations show that the transport properties of DyPtSb are governed by the combined influence of multiband conduction and magnetic-field-induced evolution of the electronic states" is stronger than the abstract's "suggesting". Evidence in the paper: (i) the field scale near 4 T also appears at 4 K, above T_N = 2.2 K, where the four-fold term is already positive and the two-fold to four-fold crossover is at 3-4 T (D-06, Fig. S4(d)); the heat-capacity anomaly is gone by 3-5 T and M is about 5.7 mu_B and still rising at 7 T (A-06, A-09), so the scale is a general field scale of this 4f paramagnet as much as an AFM boundary; (ii) the only quantitative multiband model (S3, 2 K) predicts a zero-field conductivity 6.6 times too large and an orbital MR of +16% (1 T) to +519% (9 T) where the measured MR is -10% to +14% (C-03); (iii) no probe of the Fermi surface is shown and the authors state that the Fermi-surface evolution "is beyond the scope"; the calculations are of ferromagnetic and non-magnetic static states (F-07, F-09); (iv) the paper's own 4 K two-band parameters give an orbital MR of +19% (2 T) to +45% (9 T) with no field-induced band change; and field-dependent scattering by the 4f moments is the explanation that C-001 (full text on GdPtBi) points to. What stands is that the transport changes character near 4 T. What would resolve it is in section 8.

### 3.2 Major

**Hall analysis (C-03, C-04, C-02).** The three-band parameters at 2 K contradict the paper's own resistivity (conductivity 1.54e3 S/cm against 233 S/cm) and MR, and the Hall nonlinearity peaks at the 0.8 T metamagnetic field without a magnetization-proportional Hall term being considered. The multiband conclusion stands in a limited form (carriers of both signs); the quoted pocket densities and mobilities do not (checked against C-001, which fits Hall and MR together).

**Field-induced change of the electronic structure (G-01, G-02, B-10, D-07).** The hedged abstract form (G-01) is established only as a 4 T transport scale near the suppression of AFM order; the sentences that name Fermi-surface reconstruction as the mechanism (G-02, B-10) or call the link "intimate" (D-07) rest on no measurement of the Fermi surface. The paper's references for the idea ([43], [44]) were reached at abstract level only and their abstracts do not report such a change.

**Angular MR sign change (D-04, Contradicted).** The abstract says that both the two-fold and four-fold components change sign near 4 T at 2 K. Fig. S4(c) shows C2 negative (about -0.09 to -0.145 mOhm cm) at all fields from 2 to 9 T; only C4 crosses zero (near 3.8 T).

**Optics (E-04, E-09).** "Consistent with the bulk electrical transport" holds in direction only: the optical dc conductivity is 26% below the transport value at 295 K and changes by 26% over 35-295 K where transport changes by a factor of 1.85 (E-04, E-05). "DyPtSb lacks the three-fold band crossings present in GdPtBi" is inferred from a window that starts at 130 cm^-1, where the GdPtBi benchmark reads the linear conductivity from 50 cm^-1 (C-002); the Drude width is about 260 cm^-1 and a broad oscillator is included; no fit with a linear term is shown.

**Calculations (F-01, F-07, F-09).** The abstract says the calculations "revealed" a narrow-gap semiconductor, where the GGA result is an inverted zero-gap state (F-03) and the gap in MBJGGA is 27 meV (F-02); the text and the discussion are more careful than the abstract. The claim that band anisotropy "can account for the observed transport anisotropy" (F-07) and the "consistent framework" (F-09) rest on a static ferromagnetic calculation, with no transport quantity computed.

## 4. Minor and cosmetic points

- Curie-Weiss values: the plotted line gives about 9.75 mu_B and theta_P of about -19 K against 10.41 mu_B and -14 K (A-03, Contradicted, Minor); the free-ion value is 10.65 mu_B, not 10.48 (A-04).
- Magnetization at 7 T is about 5.7 mu_B and still rising, not "approaching saturation" (A-06).
- B-03 (semiconductor-like), B-04 (crossover explanation), B-07 and B-08 (WAL and an HLN prefactor "of the order of 10^6", recomputed to about -3.4e7 m^-1 with units of inverse length), B-09 (chiral anomaly "unlikely" from comparable magnitude).
- Optics: single Drude term while two carriers are present at low temperature (E-03); the HoPdBi source has no optical data (E-06); omega_p about 4.8 times GdPtBi's unscreened value at 10 K, not "slightly larger" (E-07); T^2 Drude-weight test applies near charge neutrality (E-10); predicted optical responses [53, 54] are for intrinsic semiconductors with gaps of 0.1-1 eV (E-12, Unsupported, Low); Fig. S6 labels a 2.4 eV band "Egap" beyond the measured range (E-13, Contradicted, Cosmetic).
- Calculations: the LuPtSb comparison cites a 2010 paper as "recent" and another source lists LuPtSb as inverted (F-02); the gap in Fig. 6(d) looks larger than 0.11 eV by eye (F-05, Low); the DOS compared with optics is for the FM phase (F-08).
- Geometry labels disagree between text, Fig. 3 caption and the Supplement (D-01); fit residuals are as large as C4 at 2 K above 7 T (D-05).
- No data or code availability statement; one crystal implied; no uncertainties on extracted parameters (Topics 1, 9, 10).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Twenty references were read. Full texts: [46] (GdPtBi optics; supports the linear-conductivity benchmark, but its unscreened plasma frequency of about 300 cm^-1 at 10 K is about five times smaller than the value here), [62] (MBJ functional dependence; supports the general statement and lists LuPtSb as inverted), [17] (GdPtBi magnetotransport; supports multiband use and points to 4f interactions), [6] (HoPdBi; supports the resistivity shape and the HLN practice, has no optical data and a prefactor of order 10^4), [56] (n(T) proportional to T^3; supports in the near-neutrality regime). Abstracts only: [52] supports the T^2 Drude weight in TaAs; [58] supports it for low temperature and/or small chemical potential; [25] and [33] support related-compound precedent. Could not settle from what was read: [16] (LuPtSb result not in the abstract), [51], [57], [59] (T^2 Drude weight not in the abstracts; [59] has an erratum whose contents were not read), [21], [43], [44], [53], [54], [60] (abstracts do not state what the paper cites them for), and [64] (record only). Records for all 62 references matched their identifiers except two venue errors in the reference list ([11], [32]), noted in 01_checklist_and_references.md.

## 7. Methods

Ten topics are in 05_methods.md. Sound: two independent probes for the ordering, stated symmetrization, raw angular and reflectivity data shown next to fits, two functionals in the calculations. Gaps: a single crystal implied and not described as replicated; no uncertainties on extracted parameters; an unconstrained three-band Hall fit; an HLN fit on four points; optical data starting at 130 cm^-1 with unstated extrapolations; no data or code availability statement.

## 8. What would settle the open questions

Smallest set that would resolve the Critical finding (G-03): (1) a measurement of the Fermi surface in field (quantum oscillations or ARPES) or an angular-MR calculation from field-dependent bands; (2) a simultaneous fit of rho_xx, rho_xy and MR with shared parameters and with and without a magnetization-proportional Hall term; (3) angular MR at several temperatures above T_N to separate a magnetic-scattering scale from an AFM-boundary scale.

Further, most decisive first: reflectivity to about 20 cm^-1 with a fit that includes a linear term (E-08, E-09); phases and uncertainties of C2 and C4, a second orientation and a second crystal (D-04, D-05); the AFM calculation and a test of the 4f treatment, with ARPES or a gap measurement (F-01, F-07); dense low-field data with angle dependence for the WAL claim and a unit-bearing prefactor (B-07, B-08); Curie-Weiss fit range and uncertainties (A-03); a data and code statement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Susceptibility and heat capacity show AFM order at T_N = 2.2 K | established |
| C-02: Hall nonlinearity indicates multiband transport with hole and electron carriers | established in part |
| C-05: Carrier densities of order 1e18 cm^-3 and mobilities of order 1e3 cm^2/Vs | established |
| E-04: Plasma edge and Drude response consistent with transport | established in part |
| E-08: No clear linear-in-frequency sigma_1 at low energy | established |
| F-01: Calculations show a narrow-gap semiconductor | established in part |
| F-06: Valence bands depend on the magnetization direction | established |
| G-01: Field-induced change of the electronic structure near the AFM to spin-polarized crossover | established in part |
| G-03: Transport is governed by multiband conduction and field-induced evolution of the electronic states | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition | 1 | Supported | none | Medium |
| A-02 | AFM transition at 2.2 K | 1 | Supported | none | High |
| A-03 | Curie-Weiss parameters | 1 | Contradicted | Minor | Medium |
| A-04 | Moment close to free ion | 1 | Partially Supported | Cosmetic | Medium |
| A-05 | Metamagnetic anomaly at 0.8 T | 1 | Supported | none | Medium |
| A-06 | Magnetization at 7 T | 1 | Partially Supported | Minor | Medium |
| A-07 | Heat-capacity lambda anomaly | 1 | Supported | none | High |
| A-08 | Schottky hump | 1 | Supported | none | Medium |
| A-09 | Field suppression of the ordering | 1 | Supported | none | Medium |
| B-01 | Symmetrization | 1 | Supported | none | Medium |
| B-02 | Resistivity maximum near 30 K | 1 | Supported | none | High |
| B-03 | Semiconductor-like resistivity | 1 | Partially Supported | Minor | High |
| B-04 | Crossover explanation of rho(T) | 1 | Unsupported | Minor | Medium |
| B-05 | MR extremum and upturn | 1 | Supported | none | High |
| B-06 | Transverse and longitudinal MR | 1 | Supported | none | Medium |
| B-07 | Weak antilocalization | 2 | Unsupported | Minor | Medium |
| B-08 | HLN prefactor | 1 | Unsupported | Minor | Medium |
| B-09 | Chiral anomaly unlikely | 2 | Partially Supported | Minor | Medium |
| B-10 | High-field upturn from Fermi-surface change | 3 | Unsupported | Major | High |
| C-01 | Nonlinear Hall resistivity | 1 | Supported | none | High |
| C-02 | Multiband transport from Hall data | 2 | Partially Supported | Major | Medium |
| C-03 | Three-band Hall parameters | 2 | Contradicted | Major | High |
| C-04 | Hall conductivity and Fermi-surface evolution | 3 | Unsupported | Major | Medium |
| C-05 | Carrier densities and mobilities | 1 | Supported | none | Medium |
| D-01 | Measurement geometry | 1 | Partially Supported | Cosmetic | High |
| D-02 | Two-fold to four-fold evolution | 1 | Supported | none | Medium |
| D-03 | Two-fold and four-fold components | 2 | Supported | none | Medium |
| D-04 | Sign change near 4 T | 2 | Contradicted | Major | High |
| D-05 | Fit of the angular dependence | 1 | Partially Supported | Minor | Medium |
| D-06 | Four-fold term at 4 K | 1 | Supported | none | High |
| D-07 | Same field scale in MR and angular MR | 2 | Unsupported | Major | High |
| E-01 | Plasma edge in reflectivity | 1 | Supported | none | High |
| E-02 | Screened plasma frequency | 1 | Supported | none | High |
| E-03 | Single Drude term | 1 | Partially Supported | Minor | Medium |
| E-04 | Optics consistent with transport | 2 | Partially Supported | Major | Medium |
| E-05 | Trend of sigma_dc | 2 | Partially Supported | Minor | Medium |
| E-06 | Scattering rate and HoPdBi | 2 | Partially Supported | Minor | Medium |
| E-07 | Comparison with GdPtBi values | 1 | Partially Supported | Minor | Medium |
| E-08 | No linear sigma_1 | 2 | Supported | none | Medium |
| E-09 | Absence of three-fold crossings | 2 | Partially Supported | Major | Medium |
| E-10 | Plasma frequency trend | 2 | Supported | none | Medium |
| E-11 | Not a dominant Dirac system | 2 | Partially Supported | Minor | Medium |
| E-12 | Predicted optical responses [53, 54] | 1 | Unsupported | Minor | Low |
| E-13 | Gap label in Fig. S6 | 1 | Contradicted | Cosmetic | Medium |
| F-01 | Narrow-gap semiconductor | 2 | Partially Supported | Major | Medium |
| F-02 | Non-magnetic MBJGGA gap and LuPtSb | 2 | Partially Supported | Minor | Medium |
| F-03 | GGA inversion and 1% compression | 1 | Supported | none | Medium |
| F-04 | Ferromagnetic partial inversion | 1 | Supported | none | Medium |
| F-05 | Gap with reduced lattice parameter | 1 | Partially Supported | Minor | Low |
| F-06 | Magnetization-direction dependence of bands | 2 | Supported | none | Medium |
| F-07 | Band anisotropy accounts for transport anisotropy | 3 | Unsupported | Major | Medium |
| F-08 | DOS and optics | 2 | Partially Supported | Minor | Medium |
| F-09 | Calculations as consistent framework | 3 | Unsupported | Major | Medium |
| G-01 | Field-induced modification of the electronic structure | 3 | Partially Supported | Major | Medium |
| G-02 | Fermi-surface reconstruction | 3 | Unsupported | Major | Medium |
| G-03 | Overall conclusion on governing factors | 3 | Unsupported | Critical | Medium |
| G-04 | Proximity to the trivial-inverted boundary | 2 | Partially Supported | Minor | Medium |
| G-05 | Novelty | 1 | Supported | none | Medium |
| G-06 | Broader Sb-based claim | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Schindler et al., Anisotropic electrical and thermal magnetotransport in the magnetic semimetal GdPtBi, Phys. Rev. B 101, 125119 (2020) (doi:10.1103/physrevb.101.125119) | full_text | confirmed |
| C-002 | F. Hütt et al., Linear-in-frequency optical conductivity in GdPtBi due to transitions near the triple points, Phys. Rev. Lett. 121, 176601 (2018) (doi:10.1103/physrevlett.121.176601) | full_text | confirmed |
| C-003 | W. Feng, D. Xiao, Y. Zhang, Y. Yao, Half-Heusler topological insulators: a first-principles study with the Tran-Blaha modified Becke-Johnson density functional, Phys. Rev. B 82, 235121 (2010) (doi:10.1103/physrevb.82.235121) | full_text | confirmed |
| C-004 | W. Al-Sawai et al., Topological electronic structure in half-Heusler topological insulators, Phys. Rev. B 82, 125208 (2010) (doi:10.1103/physrevb.82.125208) | abstract | confirmed |
| C-005 | B. Xu et al., Optical spectroscopy of the Weyl semimetal TaAs, Phys. Rev. B 93, 121110 (2016) (doi:10.1103/physrevb.93.121110) | abstract | confirmed |
| C-006 | C. Liu, J. Hellerstedt, M. T. Edmonds, M. S. Fuhrer, Temperature dependent n-p transition of 3 dimensional Dirac semimetal Na3Bi thin film, Phys. Rev. B 96, 235412 (2017) (arxiv:1709.01209) | full_text | confirmed |
| C-007 | O. Pavlosiuk, D. Kaczorowski, X. Fabreges, A. Gukasov, P. Wisniewski, Antiferromagnetism and superconductivity in the half-Heusler semimetal HoPdBi, Sci. Rep. 6, 18797 (2016) (doi:10.1038/srep18797) | full_text | confirmed |
| C-008 | H. Zhang et al., Field-induced magnetic phase transitions and the resultant giant anomalous Hall effect in the antiferromagnetic half-Heusler compound DyPtBi, Phys. Rev. B 102, 094424 (2020) (doi:10.1103/physrevb.102.094424) | abstract | confirmed |
| C-009 | J. Chen et al., Unconventional anomalous Hall effect in the canted antiferromagnetic half-Heusler compound DyPtBi, Adv. Funct. Mater. 32, 2107526 (2021) (doi:10.1002/adfm.202107526) | abstract | confirmed |
| C-010 | T. Suzuki et al., Large anomalous Hall effect in a half-Heusler antiferromagnet, Nature Physics 12, 1119 (2016) (doi:10.1038/nphys3831) | metadata | unverified |
| C-011 | C. Shekhar et al., Anomalous Hall effect in Weyl semimetal half-Heusler compounds RPtBi (R = Gd and Nd), Proc. Natl. Acad. Sci. U.S.A. 115, 9140 (2018) (doi:10.1073/pnas.1810842115) | abstract | confirmed |
| C-012 | H. Joshi et al., A theoretical analysis of elastic and optical properties of half Heusler MCoSb (M = Ti, Zr, Hf), Heliyon 5, e01155 (2019) (doi:10.1016/j.heliyon.2019.e01155) | abstract | confirmed |
| C-013 | M. B. Mansur et al., First-principles investigation of LiSnAl and LiSiIn half-Heusler compounds for optoelectronic applications, RSC Adv. 15, 38562 (2025) (doi:10.1039/d5ra04779j) | abstract | confirmed |
| C-014 | H. T. Chorsi et al., Widely tunable optical and thermal properties of Dirac semimetal Cd3As2, Adv. Opt. Mater. 8, 1901192 (2020) (doi:10.1002/adom.201901192) | abstract | confirmed |
| C-015 | Ya. I. Rodionov, S. V. Syzranov, Conductivity of a Weyl semimetal with donor and acceptor impurities, Phys. Rev. B 91, 195107 (2015) (doi:10.1103/physrevb.91.195107) | abstract | confirmed |
| C-016 | C. J. Tabert, J. P. Carbotte, Optical conductivity of Weyl semimetals and signatures of the gapped semimetal phase transition, Phys. Rev. B 93, 085442 (2016) (doi:10.1103/physrevb.93.085442) | abstract | confirmed |
| C-017 | C. J. Tabert, J. P. Carbotte, E. J. Nicol, Optical and transport properties in three-dimensional Dirac and Weyl semimetals, Phys. Rev. B 93, 085426 (2016) (doi:10.1103/PhysRevB.93.085426) | abstract | confirmed |
| C-018 | K. Ciesielski et al., Structural, thermodynamic and magnetotransport properties of half-Heusler compound HoPtSb, J. Alloys Compd. 829, 154467 (2020) (doi:10.1016/j.jallcom.2020.154467) | abstract | confirmed |
| C-019 | C. Dhital et al., Multi-k magnetic structure and large anomalous Hall effect in candidate magnetic Weyl semimetal NdAlGe, Phys. Rev. B 107, 224414 (2023) (doi:10.1103/physrevb.107.224414) | abstract | confirmed |
| C-020 | S. Malick et al., Large magnetoresistance and first-order phase transition in antiferromagnetic single-crystalline EuAg4Sb2, Phys. Rev. B 110, 165149 (2024) (doi:10.1103/physrevb.110.165149) | abstract | confirmed |
| C-021 | K. Ueda et al., Noncentrosymmetric half-Heusler family of RAuSn with controllable band spin texture and colossal magnetoresistance, Phys. Rev. B 111, 035140 (2025) (doi:10.1103/physrevb.111.035140) | abstract | confirmed |
| C-022 | O. Pavlosiuk, D. Kaczorowski, P. Wisniewski, Negative longitudinal magnetoresistance as a sign of a possible chiral magnetic anomaly in the half-Heusler antiferromagnet DyPdBi, Phys. Rev. B 99, 125142 (2019) (doi:10.1103/physrevb.99.125142) | abstract | confirmed |
| C-023 | P. E. C. Ashby, J. P. Carbotte, Chiral anomaly and optical absorption in Weyl semimetals, Phys. Rev. B 89, 245121 (2014) (doi:10.1103/physrevb.89.245121) | abstract | confirmed |
| C-024 | P. Hosur, S. A. Parameswaran, A. Vishwanath, Erratum: Charge transport in Weyl semimetals, Phys. Rev. Lett. 123, 079901 (2019) (doi:10.1103/physrevlett.123.079901) | abstract | confirmed |
| C-025 | S. Dan et al., Insulating half-Heusler TmPdSb with unusual band order and metallic surface states, Adv. Funct. Mater. 34, 2402415 (2024) (doi:10.1002/adfm.202402415) | abstract | confirmed |

## Appendix C: Limits of this review

- The arXiv PDF contains the Supplement, so supplementary material was available; the link in reference [35] is a placeholder and no ancillary files exist.
- References read at abstract level only: all except [46], [62], [17], [6] and [56]. Full texts of [53] and [54] could not be reached (the publisher and Europe PMC hosts were refused by the network proxy). Reference [64] was confirmed at record level only (C-010, unverified), which is why the citation verification is partial. The [59] erratum was not read.
- Values read from plots by eye (Fig. 1b slope, Fig. 5 values, Fig. S3f two-band parameters, Fig. S4 amplitudes, Fig. 6 gaps) carry reading errors of a few percent; the Fig. 6(d) gap reading is low confidence.
- No raw data or code were available, so fits could not be redone; recomputations use the numbers and curves shown.
- The novelty search (G-05) covered two indexes only.
- Run in a single agent without sub-agents; the verification phase was not done in a fresh context; the review has had no human check.
- The reviewer's physical-symmetry judgement on the angular harmonics (P-24, D-03) is unverified.
