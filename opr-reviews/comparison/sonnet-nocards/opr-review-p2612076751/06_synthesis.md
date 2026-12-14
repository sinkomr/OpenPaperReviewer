# Review of "Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb"

| | |
|---|---|
| Paper | arXiv:2612.07675v1 (cond-mat.str-el, 4 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page and the Crossref record of the journal version, doi:10.1103/lqnh-7d73, carry no correction or retraction) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: technique and claim checklist cards removed for an ablation test; only the seven core cards were used |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It is a draft for a qualified person to check. Phase 7 was run by the same agent that wrote the review (no fresh context); see Appendix C.

## 1. Summary

The paper combines magnetization, heat capacity, transport, infrared reflectivity and band-structure calculations on single crystals of the half-Heusler antiferromagnet DyPtSb (T_N = 2.2 K) and concludes that DyPtSb is a multiband, low-carrier antiferromagnet whose transport is closely tied to field-induced changes of its electronic structure, lying near a trivial/inverted boundary. The measured data are clear and broadly consistent with this being a low-carrier (about 10^18 cm^-3) antiferromagnet with more than one carrier type and a distinct magnetotransport change near 3-4 T. The interpretation that a Fermi-surface reconstruction causes the 4 T change, and several specific supporting statements, are not established: the abstract's statement that both the two-fold and four-fold angular components change sign at 4 T is contradicted by the paper's own Fig. S4(c) (only the four-fold part does), the three-band Hall parameters at 2 K imply a zero-field resistivity about 6.6 times smaller than measured, and the absence of a linear optical conductivity cannot exclude band crossings in a sample whose Drude plasma frequency is about five times that of the GdPtBi benchmark. The single most important reason is that no measurement or calculation in the paper is sensitive to the Fermi surface, so a reconstruction cannot be distinguished from ordinary changes in magnetic scattering and orbital magnetoresistance. No claim was rated Critical, because each headline claim survives in a narrower form.

**In plain language.** The authors measured how a rare-earth magnetic crystal conducts electricity and reflects infrared light, and they computed its electronic bands. They found that it has few charge carriers, that electrons and holes both conduct, and that the electrical resistance changes character when a magnetic field of about 3-4 tesla is applied. They suggest this is because the electronic structure itself changes in that field. The data show the change, but they do not show its cause; several ordinary explanations were not tested. A few specific statements, such as which angular components flip sign, do not match the paper's own supplementary figure.

## 2. What the paper establishes

- **Magnetic order and thermodynamics (A-02, A-05, A-07, A-08, A-09).** DyPtSb orders antiferromagnetically at 2.2 K, seen as a susceptibility maximum and a heat-capacity lambda anomaly; there is a metamagnetic maximum in dM/dB near 0.8 T, a Schottky-type hump near 8 K, and the AFM anomaly is gone by about 3 T. The Curie-Weiss temperature is about -14 K (A-03, in part).
- **Transport observations (B-03, B-07, B-12).** The 2 K TMR and LMR curves behave as described (negative TMR down to about -10 %, positive LMR reaching about +27 % at 9 T, both turning upward above about 3-4 T); the Hall resistivity is negative at low field and positive-sloped above about 1 T; the high-field Hall slope gives about 1.3 x 10^18 cm^-3 (recomputed). The negative MR is not specific to B parallel I, which argues against a chiral-anomaly origin (B-04).
- **Angular magnetoresistance (C-01, C-08).** The resistivity has a clear two-fold component at low field and higher harmonics at high field, with a crossover near 4 T at 4 K.
- **Optics (D-02, D-03, D-05, D-13).** A temperature-dependent plasma edge and Drude response are measured (screened plasma frequency 230 to 278 cm^-1 on cooling); the dc conductivity from the Drude fit is within about 10-26 % of transport; the plasma frequency trend is opposite to that of GdPtBi; no clear linear sigma_1 is seen above 130 cm^-1. Eq. (3) applied to the plotted Drude parameters reproduces the plotted optical sigma_dc.
- **Calculations (E-03, E-05).** The calculated band order depends strongly on the functional and on a 1 % lattice change, and the valence bands depend on magnetization direction in the ferromagnetic calculation. This sensitivity is honestly displayed.
- **Characterization (F-06, in part).** DyPtSb is an antiferromagnet with a low carrier density and Hall data compatible with more than one carrier type.

Methods done well: the paper uses several probes on one material, states the symmetrization of MR and Hall data, shows the supplementary Hall and AMR fits next to data, and states openly that the calculations are functional dependent and do not follow the Fermi surface in field.

## 3. Main problems

### 3.1 Critical

None. No claim is rated Critical: each headline claim that does not stand as written survives in a narrower form, so those are rated Major.

### 3.2 Major

**M1. The angular-magnetoresistance sign-change statement (C-02, C-03, C-04).** The abstract and Sec. III.C say that the two-fold and four-fold components 'both' change sign near 4 T at 2 K. In Fig. S4(c), C2 stays negative at all measured fields (about -0.09 to -0.14); only C4 crosses zero (between 3 and 4 T). The Eq. (2) fits also miss the 2 K data at 7 and 9 T (Fig. S4a), where the largest C4 values are drawn from, and the fits have free phases, so a sign of C4 depends on the phase convention and is not reported. The result that stands: C4 passes through zero near 4 T in a fit with free phases. This would be settled by reporting phi2, phi4 and fit residuals at every field, with more harmonics.

**M2. The three-band Hall analysis (B-08, B-09, B-10).** At 2 K the fit to sigma_xy (six parameters, no uncertainties) gives densities 1.3, 1.16 and 0.918 x 10^18 cm^-3 and mobilities 691, 3873 and 4571 cm2/Vs. My calculation from these parameters gives a zero-field resistivity of 0.65 mOhm cm against about 4.3 mOhm cm measured at 2 K (Fig. 2a), and a classical magnetoresistance of +520 % at 9 T against about -2.5 % measured (Fig. 2b). So the parameters cannot be the real pocket densities and mobilities. The low-field Hall sign change at 0.4-1 T coincides with the 0.8 T metamagnetic field, and an anomalous Hall term, which the paper cites for related compounds, is not considered. The result that stands: the nonlinear Hall data are compatible with at least two carrier types; the corroboration of a Fermi-surface reconstruction (B-10) is not shown. This would be settled by a joint fit of sigma_xx(B) and sigma_xy(B) that includes a Hall term proportional to M(B).

**M3. The Fermi-surface-reconstruction interpretation and the concluding statement (B-06, C-07, F-03, F-05).** The paper reasons that the MR upturn above about 4 T is 'unexpected because spin-disorder scattering should be substantially reduced once the moments become polarized'. Fig. 1(c) shows M of about 4.8 muB at 4 T and still rising to about 5.7 muB at 7 T, so the moments are not polarized at 4 T. The paper's own mobilities (up to 4571 cm2/Vs) give mu B of 1 at about 2.2 T, so positive orbital MR growing against a saturating negative magnetic term is an ordinary explanation. The MR and AMR 'two independent transport measurements' are the same resistivity of the same sample; the same crossover appears at 4 K, above T_N; the AFM state is gone at about 3 T. No Fermi-surface-sensitive probe (quantum oscillations, ARPES, a field-dependent Fermi-surface calculation) is presented. The result that stands: transport changes character at 3-4 T, in the window of the magnetic crossover. This would be settled by quantum oscillations or de Haas-van Alphen measurements across 4 T, or by a fit separating orbital and magnetic MR using M(B).

**M4. Absence of linear optical conductivity as evidence against band crossings (D-06, D-09, D-11).** The paper infers that DyPtSb 'lacks the three-fold band crossings present in GdPtBi'. Its own Drude plasma frequency (150-180 meV, 1210-1450 cm^-1) is about five times the GdPtBi value of about 300 cm^-1 that the cited work gives (spectral weight about 23 times), yet the paper calls the values 'slightly larger, but of the same order'. With the Hall net density and the Drude weight, my estimate (parabolic band, assumptions stated in D-06) puts E_F near 74 meV, so Pauli blocking below about 1200 cm^-1 would hide interband transitions in the window where GdPtBi shows linearity; the cited work says the chemical potential must be close to the node for linear sigma_1. The result that stands: no linear sigma_1 is seen and the Drude weight does not follow the neutral-Dirac scaling, which is expected for a doped sample. This would be settled by estimating E_F and computing sigma_1 with Pauli blocking.

**M5. What the calculations show (E-01, E-06, E-07, F-04).** The 27 meV gap is for a 'nonmagnetic' state (with the Dy 4f treatment unstated) at an optimized lattice parameter that is neither given nor compared with experiment; a 1 % lattice change gives 0.25 eV and the GGA result is inverted, so the numerical gap is not a robust prediction. The band anisotropy 'can account for the observed transport anisotropy' but no Fermi-surface or transport calculation is shown. The result that stands: the calculation shows strong sensitivity to magnetization direction, functional and lattice. This would be settled by stating the lattice parameter and f-electron treatment and calculating the Fermi surface for the measured geometry.

## 4. Minor and cosmetic points

- A-01: EDS composition Dy:Pt:Sb = 31.3:35:33.7 (6 % Dy-poor, 5 % Pt-rich relative) has no uncertainty; no diffraction or lattice parameter is given.
- A-03: the plotted Curie-Weiss line has slope giving about 9.7 muB (enlarged figure), against the quoted 10.41 muB.
- A-04 and A-06: the free-ion effective moment of Dy3+ is 10.65 muB, not 10.48 (calculated), and the 6 muB magnetization should be compared with the saturation moment of 10 muB.
- B-01: 'semiconductor-like' resistivity applies only between about 30 and 300 K, a rise of a factor 1.8, with a drop below the room-temperature value at 2 K.
- B-02, B-11: the resistivity maximum and the high-temperature positive MR are explained by assertion; 4f scattering and orbital MR are ordinary alternatives.
- B-05: the HLN fit uses four fields per temperature and a prefactor 'of the order of 10^6' without unit; the cusp is not shown in the main text; metamagnetism and magnetic scattering are not excluded.
- C-05, C-06: the 4 T coincidence is established only within about 1 T; the AMR geometry (rotation plane, angle origin) is described four different ways in text, caption and SI.
- D-01, D-08: the KK extrapolations are not stated; the Drude scattering rate rises 70 % on cooling with no explanation and no uncertainty; the Drude edge is near the lowest measured frequency (130 cm^-1).
- D-07: the optical sigma_dc varies by a factor 1.27 over 5-300 K against 1.85 in transport.
- D-10: the TaAs paper [52] supports a T^2 scattering rate, not a T^2 Drude weight; the scaling test applies near charge neutrality only.
- D-12: SI Fig. S6 calls a 2.4 eV band the energy gap while the main text gives 27 meV or zero.
- E-02: the claim about LuPtSb rests on [16], which could not be opened; the opened [62] lists LuPtSb as band-inverted under MBJLDA.
- Presentation: C-axis units on Fig. S4 (mOhm cm) conflict with Eq. (2); 'Sec. S6 Fermi surfaces' contains no Fermi surface; [35] and [55] are placeholder or incomplete citations; typos ("450 K", "drived", "and upward trend").
- No data or code availability statement; sample dimensions and the number of crystals are not stated.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

Seven references were opened (Phase 4): [46], [52], [51], [56], [60], [62] and [36]; an attempt on [16] failed (paywalled). [46] (GdPtBi optics) supports the trend and linear-sigma_1 statements but contradicts 'slightly larger' (about 5 times, D-09). [51] supports the T^2 Drude weight in Cd3As2 films. [52] supports a T^2 Drude width and an omega-linear conductivity, but not a T^2 Drude weight. [56] supports n proportional to T^3 for thermal carriers near neutrality in Na3Bi films. [60] supports the dependence of T^2 scaling on compensation. [62] supports functional dependence of half-Heusler band order and lists LuPtSb as band-inverted under MBJLDA. [36] supports the use of extrapolations in KK analysis. [16] (paywalled) and [53], [54] could not be read and are unverified. References [43], [44], [25], [33], [64], [6], [29], [17], [19], [30] were not read; the statements that lean on them (B-06, F-03, B-05, B-08) were judged on the paper's own evidence.

## 7. Methods

Growth and Laue characterization are described but phase purity, lattice parameter and composition uncertainty are missing. Thermodynamic measurements are sound for what is claimed; the moment normalization and CEF claims are thin. Transport data are clear; geometry and number of crystals are not reported. The multiband Hall analysis is the main methodological weakness (parameters fail the resistivity check). The AMR analysis has an inconsistent geometry description and fit failures at high field. The optics shows a consistent Drude description with the dc conductivity, but without extrapolation statement or parameter uncertainties. The calculations are transparent about sensitivity but omit the lattice parameter and 4f treatment, and no AFM calculation is done. No uncertainties are given on any fitted parameter, and no data or code statement is given.

## 8. What would settle the open questions

Smallest set that resolves the Major findings, most decisive first:
1. A joint fit of rho_xx(B) and rho_xy(B) (with a magnetization-proportional Hall term) that reproduces the zero-field resistivity and the MR at 2 K, with uncertainties (M2; B-09, B-10).
2. Fit the MR above 3 T with an orbital multiband term plus a magnetization-dependent magnetic term using M(B) from Fig. 1(c) (M3; B-06).
3. Quantum oscillations (or an equivalent Fermi-surface probe) across 4 T at 2 K, and AMR on a second geometry reported correctly (M3, M1).
4. Report the phases phi2, phi4 and residuals with more harmonics for each field, and state the correct statement about the C2 sign (M1).
5. Estimate E_F from Hall density and Drude weight, subtract the Drude and phonon terms and compare with sigma_1 computed with Pauli blocking (M4).
6. State the lattice parameter, the f-electron treatment and an AFM calculation; compute the Fermi surface for the measured field directions (M5).
Also: powder diffraction with a lattice parameter and multi-spot EDS with uncertainties; sample dimensions; a data availability statement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: AFM order at 2.2 K | established |
| B-08: Hall nonlinearity indicates multiband transport with hole and electron pockets | established in part |
| C-01: Two- and four-fold AMR components | established |
| C-04: Four-fold AMR component changes sign near 4 T (abstract: both components) | established in part |
| D-05: No clear linear-in-frequency optical conductivity | established |
| D-13: Plasma edge and Drude response consistent with transport | established |
| E-01: Narrow-gap semiconductor in calculation (27 meV) | established in part |
| E-05: Valence-band anisotropy and sensitivity to magnetization direction | established |
| F-03: Field-induced Fermi-surface reconstruction near 4 T | established in part |
| F-05: Transport governed by multiband conduction and field-induced electronic evolution | established in part |
| F-06: Multiband low-carrier antiferromagnet tied to its electronic structure | established in part |

The abstract's other headline statement, that the resistivity is 'semiconductor-like' (B-01), holds only between about 30 and 300 K. The abstract's statement that both angular components change sign (C-03) is contradicted for the two-fold component by Fig. S4(c). A recommendation in a journal's terms was not requested.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition close to nominal | 1 | Partially Supported | Minor | Medium |
| A-02 | Antiferromagnetic order at 2.2 K | 1 | Supported | none | High |
| A-03 | Curie-Weiss moment and temperature | 1 | Partially Supported | Minor | Medium |
| A-04 | Effective moment close to the free-ion value | 1 | Partially Supported | Cosmetic | High |
| A-05 | Metamagnetic transition at 0.8 T | 1 | Supported | none | Medium |
| A-06 | 6 muB at 7 T and the role of CEF | 1 | Partially Supported | Minor | Medium |
| A-07 | Lambda anomaly confirms bulk ordering | 1 | Supported | none | High |
| A-08 | Schottky hump from CEF splitting | 1 | Supported | none | Medium |
| A-09 | AFM state suppressed above about 3 T | 1 | Supported | none | Medium |
| B-01 | Semiconductor-like resistivity | 1 | Partially Supported | Minor | High |
| B-02 | Origin of the resistivity maximum | 1 | Unsupported | Minor | Medium |
| B-03 | Field dependence of TMR and LMR at 2 K | 2 | Supported | none | High |
| B-04 | Chiral anomaly unlikely as the origin of negative MR | 1 | Supported | none | Medium |
| B-05 | Weak antilocalization from HLN fits | 2 | Unsupported | Minor | Medium |
| B-06 | High-field MR upturn is unexpected and signals Fermi-surface change | 2 | Unsupported | Major | Medium |
| B-07 | Nonlinear Hall resistivity with sign change | 1 | Supported | none | High |
| B-08 | Nonlinear Hall effect indicates hole and electron pockets | 2 | Partially Supported | Major | Medium |
| B-09 | Three-band fit of the 2 K Hall conductivity | 2 | Partially Supported | Major | High |
| B-10 | Hall analysis corroborates Fermi-surface reconstruction | 2 | Unsupported | Major | Medium |
| B-11 | High-temperature positive MR from multiband transport | 1 | Unsupported | Minor | Medium |
| B-12 | Carrier density and mobility magnitudes | 1 | Supported | none | Medium |
| C-01 | Two- and four-fold AMR components exist | 2 | Supported | none | Medium |
| C-02 | Eq. (2) fits reproduce the data over the entire field range | 2 | Partially Supported | Major | High |
| C-03 | Both two- and four-fold components change sign near 4 T | 2 | Contradicted | Major | High |
| C-04 | The four-fold component changes sign around 4 T | 2 | Partially Supported | Major | Medium |
| C-05 | 4 T coincides with the MR upturn | 2 | Partially Supported | Minor | Medium |
| C-06 | B stays perpendicular to the current | 1 | Unsupported | Minor | Medium |
| C-07 | Common 4 T field scale implies an intimate connection | 2 | Partially Supported | Major | Medium |
| C-08 | At 4 K two-fold dominates below 4 T, higher order above | 1 | Supported | none | Medium |
| D-01 | Kramers-Kronig analysis | 1 | Partially Supported | Minor | Medium |
| D-02 | Screened plasma frequency 230 to 278 cm^-1 | 1 | Supported | none | Medium |
| D-03 | Plasma-frequency trend differs from GdPtBi | 1 | Supported | none | High |
| D-04 | Single Drude term consistent with hole-dominated Hall | 1 | Partially Supported | Minor | Medium |
| D-05 | No clear linear-in-frequency conductivity | 2 | Supported | none | Medium |
| D-06 | Absence of linear sigma_1 implies no three-fold band crossings | 2 | Unsupported | Major | Medium |
| D-07 | Drude dc conductivity reproduces the transport trend | 1 | Partially Supported | Minor | High |
| D-08 | Increasing scattering rate on cooling explains sigma_dc(T) | 2 | Partially Supported | Minor | Medium |
| D-09 | Plasma frequencies slightly larger than GdPtBi, same order | 1 | Partially Supported | Minor | High |
| D-10 | Dirac/Weyl Drude weight scaling and its experimental precedents | 2 | Partially Supported | Minor | Medium |
| D-11 | omega_p decreasing on warming argues against a dominant massless-Dirac contribution | 2 | Partially Supported | Minor | Medium |
| D-12 | SI: 2.4 eV absorption band as the energy gap | 1 | Contradicted | Minor | Medium |
| D-13 | Optics consistent with bulk transport | 2 | Supported | none | Medium |
| E-01 | Narrow-gap semiconductor, 27 meV, trivial order (MBJ-GGA, nonmagnetic) | 2 | Partially Supported | Major | Medium |
| E-02 | Trivial band order similar to LuPtSb [16] | 1 | Cannot Evaluate | Minor | Low |
| E-03 | GGA gives zero gap with inverted order; 1 % compression gives trivial order | 1 | Supported | none | Medium |
| E-04 | Ferromagnetic MBJ: partial inversion and a 15 meV gap | 1 | Partially Supported | Minor | Low |
| E-05 | Valence bands depend on magnetization direction | 1 | Supported | none | Medium |
| E-06 | Calculated band anisotropy accounts for the observed transport anisotropy | 2 | Unsupported | Major | Medium |
| E-07 | DOS consistent with the optical conductivity | 1 | Unsupported | Minor | Medium |
| E-08 | Calculations done at the optimized lattice parameter | 1 | Partially Supported | Minor | Medium |
| F-01 | DyPtSb largely unexplored | 1 | Supported | none | Low |
| F-02 | Sb weakens spin-orbit coupling and band inversion | 1 | Supported | none | Low |
| F-03 | Fermi-surface reconstruction becomes important near 4 T | 2 | Partially Supported | Major | Medium |
| F-04 | DyPtSb near the trivial/inverted boundary | 2 | Partially Supported | Minor | Medium |
| F-05 | Transport governed by multiband conduction and field-induced evolution of electronic states | 2 | Partially Supported | Major | Medium |
| F-06 | Characterized as a multiband low-carrier antiferromagnet closely tied to its electronic structure | 2 | Partially Supported | Major | Medium |

Totals: 19 Supported, 25 Partially Supported, 9 Unsupported, 2 Contradicted, 1 Cannot Evaluate (56 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hütt et al., Linear-in-Frequency Optical Conductivity in GdPtBi due to Transitions near the Triple Points, Phys. Rev. Lett. 121, 176601 (2018) | full_text | confirmed |
| C-002 | B. Xu et al., Optical spectroscopy of the Weyl semimetal TaAs, Phys. Rev. B 93, 121110(R) (2016) | full_text | confirmed |
| C-003 | H. T. Chorsi et al., Widely Tunable Optical and Thermal Properties of Dirac Semimetal Cd3As2, Adv. Opt. Mater. 8, 1901192 (2020) | full_text | confirmed |
| C-004 | C. Liu et al., Temperature-dependent n-p transition in a three-dimensional Dirac semimetal Na3Bi thin film, Phys. Rev. B 96, 235412 (2017) | full_text | confirmed |
| C-005 | Ya. I. Rodionov and S. V. Syzranov, Conductivity of a Weyl semimetal with donor and acceptor impurities, Phys. Rev. B 91, 195107 (2015) | abstract | confirmed |
| C-006 | W. Feng, D. Xiao, Y. Zhang and Y. Yao, Half-Heusler topological insulators: A first-principles study with the Tran-Blaha modified Becke-Johnson density functional, Phys. Rev. B 82, 235121 (2010) | full_text | confirmed |
| C-007 | D. B. Tanner, Use of x-ray scattering functions in Kramers-Kronig analysis of reflectance, Phys. Rev. B 91, 035123 (2015) | abstract | confirmed |
| C-008 | W. Al-Sawai et al., Topological electronic structure in half-Heusler topological insulators, Phys. Rev. B 82, 125208 (2010) | metadata | unverified |
| C-009 | H. Joshi et al., A theoretical analysis of elastic and optical properties of half Heusler MCoSb (M=Ti, Zr and Hf), Heliyon 5, e01155 (2019) | metadata | unverified |
| C-010 | M. B. Mansur et al., First-principles investigation of LiSnAl and LiSiIn half-Heusler compounds for optoelectronic applications, RSC Advances 15, 38562 (2025) | metadata | unverified |

## Appendix C: Limits of this review

- **Sources not opened.** [16] (paywalled), [53], [54] (publisher not reachable): unverified. [43], [44], [25], [33], [64], [6], [29], [17], [19], [30], [57]-[59] and the remaining background references were checked at record level only (Crossref match of every reference with a DOI; no correction or retraction notice found) and not read. Statements that lean on them were judged on the paper's own evidence. Of the sources opened, [36] and [60] were read at abstract level (with targeted passages), and for the others the passages relevant to the cited statements were read, not every page. The journal version of the paper (Phys. Rev. B 114, 154412) was not read; only v1 on arXiv was reviewed.
- **Figures read by eye.** Values read from figures (A-03 slope, B-03 curve values, B-09 resistivity at 2 K of about 4.3 mOhm cm, Fig. S3(f) densities, Fig. S4(c) amplitudes) are good to a few percent at best. The factor 6.6 in B-09 and the sign pattern in C-03 are large enough to stand against that.
- **Estimates of mine.** The Fermi energy of about 74 meV and effective mass of about 0.066 m_e in D-06 assume a single parabolic band, the net Hall hole density and the Drude weight; they set an order of magnitude only.
- **Not evaluated.** The first-principles results themselves were not reproduced; the 15 meV gap in E-04 could not be read from the figures. The raw data were not available.
- **Single agent.** No sub-agents were used and Phase 7 was done by the same agent in the same context, so the independence the method asks for in Phase 7 was not achieved. The method is the ablated variant (no technique or claim cards), so no field-specific checklist was applied beyond ad hoc items P-23 to P-27.
- **Search for prior work.** The statement that DyPtSb is largely unexplored (F-01) was tested with a single Crossref search.
