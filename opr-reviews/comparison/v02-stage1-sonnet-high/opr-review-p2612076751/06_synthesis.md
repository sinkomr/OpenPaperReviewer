# Review of "Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb"

| | |
|---|---|
| Paper | arXiv:2612.07675, v1 (PDF with the supplement bound in) |
| Notices on the paper | none found; the Crossref record of DOI 10.1103/lqnh-7d73 shows publication in Phys. Rev. B and no correction or retraction (C-017, metadata only) |
| Review | standard; 2026-12-16 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 4498b87), unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a combined magnetic, transport, optical and first-principles study of the half-Heusler antiferromagnet DyPtSb (T_N = 2.2 K) and concludes that it is a multiband, low-carrier antiferromagnet whose transport is tied to a field-induced change of electronic structure near 4 T. The measurements themselves largely hold: the antiferromagnetic transition, the nonlinear Hall response, the negative transverse and positive longitudinal magnetoresistance, a sign change of the four-fold angular-magnetoresistance amplitude near 4.1 T, a damped plasma edge with a Drude response, and the absence of a clear linear-in-frequency conductivity in the measured window. What does not hold is the interpretation that carries the abstract: the 4 T features also appear above T_N, no magnetic anomaly at 4 T is shown, ordinary orbital magnetoresistance turns on at 2-3 T for the stated mobilities, and no probe of the Fermi surface is offered (F-01, Critical). The most important concrete defect is that the printed three-band Hall parameters at 2 K imply a zero-field conductivity about 6.6 times the measured one (B-11), and that the abstract's statement that both angular harmonics change sign is contradicted by the paper's own supplement for the two-fold one (C-03).

**In plain language.** The authors cool a crystal of a magnetic compound and measure how its electrical resistance responds to magnetic field and to light. Several of those measurements are clean and match the text. They then suggest that a magnetic field of about 4 tesla reshapes the electron states of the material. The data show that something changes in the resistance near that field, but the same change occurs at a temperature where the material is not magnetically ordered, and a more ordinary explanation fits at the same field, so the suggestion is not shown. Some numbers in the fits also do not add up.

## 2. What the paper establishes

- Magnetism (A-02, A-04, A-05, A-08, A-10): an antiferromagnetic transition at T_N = 2.2 K seen in susceptibility and as a lambda-type heat-capacity anomaly that shifts to lower temperature in field, an effective moment close to the free Dy3+ value, and a weak metamagnetic anomaly near 0.8 T. The recomputed Dulong-Petit limit matches the measured heat capacity near 200 K.
- Transport phenomenology (B-03, B-04, B-05, B-08): the field dependence of the magnetoresistance (rise to about 1 T, decrease, upturn near 3-4 T), the sign difference between transverse (about -27 %) and longitudinal (about +27 %) magnetoresistance at 2 K, and the nonlinear low-temperature Hall response. The net hole density of the three-band fit (1.54 x 10^18 cm^-3) agrees with the 9 T Hall slope.
- Angular magnetoresistance (C-01, C-02, C-04): two-fold and four-fold components are visible in the raw polar plots, and the four-fold amplitude crosses zero near 4.1 T at 2 K (between data at 3, 4 and 5 T) with a matching change of pattern; at 4 K the four-fold part grows through the two-fold one without changing sign.
- Optical response (D-01 to D-04, D-06, D-08, E-05): a plasma edge whose screened frequency rises from about 234 to 278 cm^-1 on cooling, a Drude description whose dc limit reproduces the transport conductivity within 8-29 % with a smaller temperature variation, a trend opposite to GdPtBi, and no clear linear-in-frequency sigma_1 between about 130 and 2000 cm^-1 (D-06). The plotted Drude parameters are consistent with the paper's Eq. (3).
- Calculations (E-02, E-04, E-05): the band structures depend strongly on the functional and on a 1 % lattice change, and in the ferromagnetic state the valence bands near Gamma depend on the magnetization direction. The paper shows this dependence openly.
- Methods done well: symmetrization and antisymmetrization of MR and Hall data, display of raw polar plots next to fits, a stated DFT setup, and an openly reported dependence of band order on functional and lattice.

## 3. Main problems

### 3.1 Critical

**F-01 Field-induced modification of the electronic structure near the AFM to polarized crossover (headline, Unsupported).** The claim rests on the coincidence of the magnetoresistance upturn and the four-fold sign change near 4 T (B-04, C-02, C-05, F-02), a model-order change in the Hall fit (B-13) and ferromagnetic-state band calculations (E-05, E-06). Against this: (i) the paper shows M(B) to 7 T with M still rising and dM/dB only to 2 T (maximum at 0.8 T), so no magnetic change at 4 T is documented (Fig. 1c); (ii) the MR upturn is visible at 2.5, 3 and 4 K, and the AMR crossover occurs at 4 K, above T_N (B-04, C-04), so it cannot mark an exit from the antiferromagnetic state; (iii) for the printed 2 K mobilities the orbital condition mu B = 1 is reached at 2.2-2.6 T, so ordinary orbital magnetoresistance competing with saturating magnetic scattering gives a minimum and a sign change of angular harmonics at a few tesla without any Fermi-surface change (recomputation in 07_verification.md; the mobilities come from fits that fail B-11, so this is an order-of-magnitude point); (iv) the two "independent" measurements are slices of one rho(B, theta) data set (F-02); (v) the cited precedents (C-006, C-007) tie their suggestions to metamagnetic transitions or leave them untested. What survives is the narrower statement that a transport crossover occurs at 3-5 T. Resolution: dM/dB and heat capacity from 2 to 9 T at 2 and 4 K, quantum oscillations or field-dependent ARPES or optics, and a transport model with orbital and magnetic terms.

### 3.2 Major

- **F-03 Transport governed by multiband conduction plus field-induced evolution (headline, Partially Supported).** The multiband half has support at 30 K and above (B-09); the second half rests on F-01 and nothing apportions the mechanisms (F-04).
- **B-09 Multiband transport with electron and hole pockets (headline, Partially Supported).** The nonlinear Hall effect is clear; the pocket assignment at 2 K rests on unconstrained fits (B-10, B-11).
- **B-10, B-11 Three-band Hall description at 2 K.** The printed densities and mobilities give sigma_xx(0) = 1536 S/cm against a measured 233 S/cm (a factor of 6.6); the 4-50 K two-band fits miss sigma_xx by 1.5-2.2 (B-12). Resolution: a joint fit with the sigma_xx constraint.
- **B-13 Hall evolution as corroboration of Fermi-surface reconstruction (Unsupported, blocked by B-11).** A change from three to two fitted bands across T_N reflects the choice of model.
- **C-03 Both angular harmonics change sign (Contradicted).** In Fig. S4(c) the two-fold amplitude stays between -0.085 and -0.145 mOhm cm at all fields; only the four-fold amplitude changes sign. The abstract and text say both do.
- **C-05 The AMR crossover coincides with the MR upturn.** The two features lie within 3-5 T; a coincidence is not shown.
- **E-01 Calculations show a narrow-gap semiconductor (headline, Partially Supported).** True for one functional and the nonmagnetic state; GGA gives zero gap with inversion, the ferromagnetic state gives a 15 meV gap with partial inversion, a 1 % lattice change gives 0.25 eV, and the AFM ground state is not calculated.

## 4. Minor and cosmetic points

- A-03: mu_eff = 10.41 mu_B has no fit range or uncertainty, and my read of the Curie-Weiss slope gives about 9.8-10.0 mu_B; the Hund's-rule free-ion value is 10.65 mu_B against the quoted 10.48.
- B-01, B-02: the resistivity rises on cooling only down to about 35 K and is metal-like below; the thermally activated to metallic crossover is asserted.
- B-06: the weak-antilocalization label rests on four points per curve and an alpha of order 10^6 that is not a channel count (recomputed: about -3.4 x 10^7 m^-1).
- B-07, B-12, B-14: the chiral-anomaly argument compares geometries that differ by about a factor of 2 above T_N; the two-band parameters jump with temperature; the semiclassical-MR claim has no calculation.
- C-06: the two-harmonic fits miss structure at 7-9 T at 2 K.
- D-05: the unscreened plasma frequency of DyPtSb at 5 K is about 4.8 times that of GdPtBi at 10 K, not "slightly larger" (C-001).
- D-07, D-09, D-10, D-12: the missing linear sigma_1 shows the chemical potential is away from any node, not that crossings are absent; the T^2 Drude-weight law is the high-temperature neutral limit; the rising gamma on cooling is unexplained.
- D-11: the cited optical studies [53, 54] were read at abstract level only (Cannot Evaluate).
- E-03, E-06, E-07, F-02, F-04, F-05, F-06: the LuPtSb comparison rests on an abstract-only source and [62] lists LuPtSb as inverted; band anisotropy is not linked by a calculation to the measured angular MR; the DOS comparison is qualitative; the two 4 T measurements are not independent; no analysis ranks the mechanisms; band order proximity is a property of the calculations; one compound supports a family-wide statement.
- Cosmetic: the Fig. 3 caption names the (001) plane while the text says (010) and Fig. S4 says I along [100] with B in the (100) plane (equivalent by symmetry); the panel labels of Fig. S5 differ from its caption; two reference records differ from the printed text ([32] "J. Phys. Commun." against Commun. Phys. 6, 346; [11] "Phys. B" against Z. Phys. B 80, 353).

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

Twelve references and one uncited related work were examined (04_references). Support in use: [51] supports; [62] supports its stated use. Supports in part: [46] (the linearity needs the chemical potential near the nodes, and the plasma-frequency scale differs by a factor of 4.8), [59] (the T^2 law is the high-temperature limit, with a decrease at finite doping in the same paper), [52] (the T^2 law refers to the Drude width), [56] (regime T above the Fermi temperature), [60] (impurity transport, nothing on the Drude weight), [44] and [43] (possibilities tied to metamagnetic transitions or left untested). Could not read in full: [16], [53], [54] (abstracts only). Two cited references carry erratum records ([48] and [59]) that were not opened. Record check: 62 of 64 printed references matched Crossref; two differ in venue ([11], [32]).

## 7. Methods

The sample is characterized only by Laue diffraction and one Dy-deficient EDS composition (31.3:35:33.7) with no uncertainty, and the number of crystals is not stated (Topic 1). Magnetization and heat capacity are sound for the zero-field transition but give no information at 4 T (Topic 2). Transport processing is standard but geometry labels differ and no uncertainties are given (Topic 3). The Hall fits are not constrained by the zero-field conductivity (Topic 4). The angular harmonic fits omit phases and higher harmonics (Topic 5). The optical analysis is internally consistent with Eq. (3) but starts at about the Drude width and lacks epsilon_inf and a parameter table (Topic 6). The calculations are clearly specified and show their functional dependence openly but do not treat the AFM state or follow a Fermi surface (Topic 7). There is no data availability statement (Topic 8). Of 32 checklist items, 2 comply, 2 cannot be told from the detail given and 28 depart (05_methods.md).

## 8. What would settle the open questions

1. (Smallest set for the Critical finding F-01) dM/dB and specific heat from 2 to 9 T at 2 K and 4 K; a transport model with an orbital multiband term plus a saturating magnetic term fitted to MR and AMR together.
2. Quantum oscillations, ARPES or magneto-optics across 3-5 T to test a Fermi-surface change directly.
3. A joint fit of rho_xx(B) and rho_xy(B) at 2, 2.5, 3 and 4 K with the sigma_xx constraint and parameter uncertainties.
4. Phases, uncertainties and higher harmonics in the angular fits; a corrected abstract for the two-fold component.
5. Optical data below 100 cm^-1 or a stated extrapolation, epsilon_inf and a full Drude-Lorentz table with uncertainties, a Drude-subtracted sigma_1 with a bound on a linear term.
6. Calculations for the AFM ground state with a U scan, a computed Fermi surface and sigma_1, and a measured lattice parameter.
7. Sample disclosure: lattice parameter, EDS uncertainty, flux exclusion, number of crystals, a data availability statement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: clear anomaly at T_N = 2.2 K | established |
| B-09: multiband transport, hole and electron pockets | established in part |
| C-01: two-fold and four-fold angular MR components | established |
| C-02: four-fold component changes sign near 4 T at 2 K | established |
| D-03: temperature-dependent plasma edge and Drude response consistent with transport | established |
| D-06: no clear linear-in-frequency conductivity | established, within the measured window |
| E-01: calculations give a narrow-gap semiconductor | established in part |
| E-05: anisotropic valence bands, sensitive to magnetic polarization | established |
| F-01: field-induced modification of the electronic structure near 4 T | not established |
| F-03: transport governed by multiband conduction and field-induced evolution | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The measured composition, Dy:Pt:Sb = 31.3:35:33.7, is close to the nominal... | 1 | Supported | none | Medium |
| A-02 (headline) | exhibits a clear anomaly at TN ≈ 2.2 K [Fig. 1(a)],... | 1 | Supported | none | High |
| A-03 | yielding an effective magnetic moment µeff = 10.41 µB and a... | 1 | Partially Supported | Minor | Medium |
| A-04 | close to the free-ion value of Dy3+ (10.48 µB ), while... | 1 | Supported | none | High |
| A-05 | dM/dB, reveals a weak anomaly around 0.8 T, indicating the occurrence... | 1 | Supported | none | Medium |
| A-06 | the magnetization gradually approaches saturation, reaching approximately 6 µB in 7... | 1 | Supported | none | High |
| A-07 | indicating a strong influence of CEF on the magnetic ground state | 1 | Supported | none | Medium |
| A-08 | A pronounced λ-type anomaly is observed at TN , confirming the... | 1 | Supported | none | High |
| A-09 | a broad hump centered around 8 K is visible, which can... | 1 | Supported | none | Medium |
| A-10 | the ordering temperature shifts to lower temperatures with increasing field, and... | 1 | Supported | none | Medium |
| B-01 | The electrical resistivity exhibits semiconductor-like behavior | 1 | Partially Supported | Minor | High |
| B-02 | reflects a crossover between thermally activated carriers at high temperatures and... | 2 | Unsupported | Minor | Medium |
| B-03 | both transverse and longitudinal magnetoresistance initially increase with magnetic field and... | 1 | Supported | none | High |
| B-04 | this trend changes above approximately 4 T, where the resistivity starts... | 2 | Supported | none | Medium |
| B-05 | the transverse magnetoresistance remains negative up to 9 T, the longitudinal... | 1 | Supported | none | High |
| B-06 | The low-field magnetoconductivity exhibits a cusp-like behavior similar to that reported... | 2 | Unsupported | Minor | Medium |
| B-07 | negative magnetoresistance is observed in both transverse and longitudinal configurations with... | 2 | Partially Supported | Minor | Medium |
| B-08 | At low temperatures, ρxy (B) exhibits pronounced nonlinearity. The Hall signal... | 1 | Supported | none | High |
| B-09 (headline) | the Hall response becomes strongly nonlinear at low temperatures, indicating multiband... | 2 | Partially Supported | Major | Medium |
| B-10 | at 2 K, σxy is best described by a three band... | 2 | Partially Supported | Major | Medium |
| B-11 | nh1 = 1.3×1018 cm−3 , nh2 = 1.16×1018 cm−3 , ne... | 2 | Contradicted | Major | Medium |
| B-12 | σxy can be adequately fitted using a two-band model comprising one... | 2 | Partially Supported | Minor | Medium |
| B-13 | This temperature dependent evolution of the Hall conductivity further corroborates the... | 3 | Unsupported | Major | Medium |
| B-14 | The positive magnetoresistance at high temperatures can be explained by the... | 1 | Unsupported | Minor | Medium |
| C-01 (headline) | Angular magnetoresistance measurements revealed occurrence of two-fold and four-fold symmetry components | 2 | Supported | none | Medium |
| C-02 (headline) | both of which change sign near magnetic field of 4 T... | 2 | Supported | none | Medium |
| C-03 | At 2 K, the two-fold component and four-fold component exhibits a... | 2 | Contradicted | Major | High |
| C-04 | At T = 4 K, ρ(φ) exhibits two-fold symmetry up to... | 1 | Supported | none | High |
| C-05 | Remarkably, this field coincides with the field above which the magnetoresistance... | 2 | Partially Supported | Major | Medium |
| C-06 | The solid lines in Figs. S4(a) and (b) [35] show that... | 1 | Partially Supported | Minor | High |
| D-01 | The plasma edge is clearly visible in the far-infrared … (FIR)... | 1 | Supported | none | High |
| D-02 | The value of ωpscr changes from approximately 230 cm−1 at 295... | 1 | Supported | none | Medium |
| D-03 (headline) | The optical spectroscopy revealed a temperature-dependent plasma edge and a Drude... | 2 | Supported | none | Medium |
| D-04 | This trend, the increase of ωpscr with decreasing temperature, is distinct... | 1 | Supported | none | High |
| D-05 | Their absolute values are slightly larger, but of the same order... | 1 | Partially Supported | Minor | Medium |
| D-06 (headline) | does not exhibit clear linear-in-frequency behavior at low energy | 2 | Supported | none | Medium |
| D-07 | The absence of such power-law behavior suggests that DyPtSb lacks the... | 2 | Partially Supported | Minor | Medium |
| D-08 | Both ωpscr and ωp increase as temperature decreases, consistent with the... | 1 | Supported | none | Medium |
| D-09 | The resulting Drude spectral weight is therefore expected to follow WD... | 2 | Partially Supported | Minor | Medium |
| D-10 | the absence of a Dirac-like optical power law, the opposite trend... | 2 | Partially Supported | Minor | Medium |
| D-11 | Comparable optical responses, resembling the measured spectra of DyPtSb, … have... | 1 | Cannot Evaluate | Minor | Low |
| D-12 | According to Eq. 3, the combined evolution of ωp and γ... | 2 | Partially Supported | Minor | Medium |
| E-01 (headline) | The results of ab-initio electronic band structure calculations revealed that the... | 2 | Partially Supported | Major | Medium |
| E-02 | suggests that this compound is a semiconductor with a very narrow... | 1 | Supported | none | Medium |
| E-03 | A topologically trivial band order is predicted (the s-type Γ6 states... | 1 | Partially Supported | Minor | Medium |
| E-04 | The GGA-derived results (see Fig. S7(a) [35]) indicate DyPtSb as a... | 1 | Supported | none | Medium |
| E-05 (headline) | showing pronounced anisotropy of valence bands and strong sensitivity to magnetic... | 2 | Supported | none | Medium |
| E-06 | reveals a strong anisotropy of the electronic bands, which can account... | 3 | Partially Supported | Minor | Medium |
| E-07 | The overall DOS obtained from the calculations is consistent with the... | 2 | Partially Supported | Minor | Medium |
| F-01 (headline) | suggesting a field-induced modification of the electronic structure near the crossover... | 3 | Unsupported | Critical | Medium |
| F-02 | the magnetoresistance and angular magnetoresistance identify a common characteristic field near... | 2 | Partially Supported | Minor | Medium |
| F-03 (headline) | the transport properties of DyPtSb are governed by the combined influence... | 3 | Partially Supported | Major | Medium |
| F-04 | The combined results presented here allow us to assess the relative... | 2 | Unsupported | Minor | Medium |
| F-05 | the present results suggest that it lies close to the boundary... | 2 | Partially Supported | Minor | Medium |
| F-06 | Sb-based half-Heusler compounds provide an interesting regime in which relatively small... | 2 | Unsupported | Minor | Medium |
| F-07 | the electronic and transport properties of singlecrystalline DyPtSb remain largely unexplored | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Hütt, A. Yaresko, M. Schilling, C. Shekhar, C. Felser, M. Dressel and A. Pronin, Linear-in-Frequency Optical Conductivity in GdPtBi due to Transiti... (doi:10.1103/PhysRevLett.121.176601) | full_text | confirmed |
| C-002 | C. J. Tabert, J. P. Carbotte and E. J. Nicol, Optical and transport properties in three-dimensional Dirac and Weyl semimetals, Phys. Rev. B 93, 085426... (doi:10.1103/PhysRevB.93.085426) | full_text | confirmed |
| C-003 | B. Xu, Y. M. Dai, L. X. Zhao, K. Wang, R. Yang, W. Zhang, J. Y. Liu, H. Xiao, G. F. Chen, A. J. Taylor, D. A. Yarotski, R. P. Prasankumar and X. G. Qi... (doi:10.1103/PhysRevB.93.121110) | full_text | confirmed |
| C-004 | H. T. Chorsi, S. Yue, P. P. Iyer, M. Goyal, T. Schumann, S. Stemmer, B. Liao and J. A. Schuller, Widely Tunable Optical and Thermal Properties of Dira... (doi:10.1002/adom.201901192) | full_text | confirmed |
| C-005 | C. Liu, J. Hellerstedt, M. T. Edmonds and M. S. Fuhrer, Temperature-dependent n-p transition in a three-dimensional Dirac semimetal Na3Bi thin film, P... (doi:10.1103/PhysRevB.96.235412) | full_text | confirmed |
| C-006 | S. Malick, H. Świątek, J. Bławat, J. Singleton and T. Klimczuk, Large magnetoresistance and first-order phase transition in antiferromagnetic single-c... (doi:10.1103/PhysRevB.110.165149) | full_text | confirmed |
| C-007 | C. Dhital, R. L. Dally, R. Ruvalcaba, R. Gonzalez-Hernandez, J. Guerrero-Sanchez, H. B. Cao, Q. Zhang, W. Tian, Y. Wu, M. D. Frontzek, S. K. Karna, A.... (identifier:arXiv:2302.05596) | full_text | confirmed |
| C-008 | W. Feng, D. Xiao, Y. Zhang and Y. Yao, Half-Heusler topological insulators: A first-principles study with the Tran-Blaha modified Becke-Johnson densit... (doi:10.1103/PhysRevB.82.235121) | full_text | confirmed |
| C-009 | W. Al-Sawai, H. Lin, R. S. Markiewicz, L. A. Wray, Y. Xia, S.-Y. Xu, M. Z. Hasan and A. Bansil, Topological electronic structure in half-Heusler topol... (doi:10.1103/PhysRevB.82.125208) | abstract | confirmed |
| C-010 | H. Joshi, D. Rai, L. Hnamte, A. Laref and R. Thapa, A theoretical analysis of elastic and optical properties of half Heusler MCoSb (M=Ti, Zr and Hf), ... (doi:10.1016/j.heliyon.2019.e01155) | abstract | confirmed |
| C-011 | M. B. Mansur, T. Akter, I. A. Ovi, J. Islam and W. R. Sajal, First-principles investigation of LiSnAl and LiSiIn half-Heusler compounds for optoelectr... (doi:10.1039/d5ra04779j) | abstract | confirmed |
| C-012 | Y. I. Rodionov and S. V. Syzranov, Conductivity of a Weyl semimetal with donor and acceptor impurities, Phys. Rev. B 91, 195107 (2015) (doi:10.1103/PhysRevB.91.195107) | full_text | confirmed |
| C-013 | K. Ciesielski et al., Structural, thermodynamic and magnetotransport properties of half-Heusler compound HoPtSb, J. Alloys Compd. 829, 154467 (2020) (doi:10.1016/j.jallcom.2020.154467) | abstract | confirmed |
| C-014 | S. Hikami, A. I. Larkin and Y. Nagaoka, Spin-Orbit Interaction and Magnetoresistance in the Two Dimensional Random System, Prog. Theor. Phys. 63, 707 ... (doi:10.1143/PTP.63.707) | metadata | unverified |
| C-015 | S. L. Dudarev, G. A. Botton, S. Y. Savrasov, C. J. Humphreys and A. P. Sutton, Electron-energy-loss spectra and the structural stability of nickel oxi... (doi:10.1103/PhysRevB.57.1505) | metadata | unverified |
| C-016 | M. Beck and J. R. Anderson, Determination of electrical transport properties using a novel magnetic field-dependent Hall technique, J. Appl. Phys. 62,... (doi:10.1063/1.339780) | metadata | unverified |
| C-017 | S. Chatterjee et al., Crossref record of the paper under review, Phys. Rev. B (2026) (doi:10.1103/lqnh-7d73) | metadata | unverified |
| C-018 | C. J. Tabert, J. P. Carbotte and E. J. Nicol, Erratum: Optical and transport properties in three-dimensional Dirac and Weyl semimetals, Phys. Rev. B 9... (doi:10.1103/physrevb.94.039901) | metadata | unverified |
| C-019 | P. Hosur et al., Erratum: Charge Transport in Weyl Semimetals, Phys. Rev. Lett. 123, 079901 (2019) (doi:10.1103/physrevlett.123.079901) | metadata | unverified |

## Appendix C: Limits of this review

- The supplement is bound into the PDF; the arXiv page lists no ancillary files, and no data or code were available.
- Full texts of [16], [53] and [54] were not reachable (publisher access blocked), so those were read at abstract level only; the HLN, Dudarev and Beck-Anderson sources (C-014 to C-016) and the two erratum records (C-018, C-019) are record-only, and the erratum for [59] was not opened, so the arXiv v1 text of [59] may differ from the published version.
- Values read from figures (Fig. S3(f), S4(c), Fig. 4 and 5) carry reading uncertainty; the Fermi-temperature and mu B estimates use stated assumptions.
- The review was done by a single agent in one context, without a second reader and with no human check.
- The "no earlier DyPtSb study" check (F-07) covers Crossref and OpenAlex only.
