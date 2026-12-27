# Review of "Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3/SrTiO3 heterointerface"

| | |
|---|---|
| Paper | arXiv:2612.16445, version v1 (10 Dec 2026) |
| Notices on the paper | none found (arXiv landing page opened; no correction, expression of concern or retraction) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: technique and claim checklist cards removed for an ablation test; only the 7 core cards used |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It is a draft for a qualified person to check. Seven outside sources were opened (five in full text, two as abstracts), one more was opened but could not settle the point it was used for, and two were checked only as bibliographic records; the statements that rest on those three are marked below.

## 1. Summary

The paper reports epitaxial SrTaO3 (STA) films of 8-57 nm on SrTiO3 (STO), a magnetoresistance of about 1200% in the thinnest film, a hole-like interfacial two-dimensional electron gas (2DEG) with a mobility of about 3000 cm2/Vs from a three-carrier Hall fit, and a "giant interfacial" Rashba parameter of 1.2e-12 eV m from weak-antilocalization (WAL) fits. The structural and basic transport measurements are credible and show a very conductive, high-RRR system whose low-temperature transport runs partly outside the STA film. The three headline spin-orbit and 2DEG results do not stand as written. The WAL fit uses a free prefactor of about 1e6 and the analysed magnetoconductance is of the size of the classical magnetoresistance itself; the Rashba parameter is not shown to belong to the interface (an STA film on an insulating substrate gives the same value [C-001]); the paper's own Fig. 5d does not place the value among the highest; and the 2DEG parameters come from a constrained Hall fit that is inconsistent with the measured low-temperature conductance. The single most important reason is that none of the headline quantities is separated from the film and the substrate by a control or by a fit consistent with the sample's own resistance.

**In plain language.** The authors made very thin films of a heavy-metal oxide on a common crystal and measured how their electrical resistance changes with temperature and magnetic field. The films conduct very well and show a large change of resistance in a magnetic field. From small features in these curves the authors infer a strong spin-orbit effect at the boundary between film and crystal and a fast-moving layer of carriers there. A closer look at their own numbers shows that the curves are dominated by ordinary magnetic-field effects, that a similar spin-orbit strength has been seen in the same film material on a crystal with no such boundary, and that the fast-carrier layer is a fitted description that does not match the sample's resistance. The large spin-orbit and mobility claims are therefore not demonstrated by this work.

## 2. What the paper establishes

- **Structure (A-01, A-03, A-05).** The films are c-axis epitaxial STA on STO with cube-on-cube alignment, a coherently strained (103) reciprocal-space map for the film mapped, and an XPS Ta4+ shoulder that grows as pO2 falls (about 5.6 to 10.7%). Rocking-curve widths of about 0.08 deg at all six thicknesses show a small mosaic spread (A-02, in part).
- **Transport (B-01, B-06).** The films are metallic with large RRR (up to 3897 in the 8.3 nm film), and low-temperature conduction runs partly through the STO substrate and interface rather than the STA film alone. This rests on the insulating-substrate controls of other work ([C-002], [C-001], [C-007]), not on a control in this paper; it is the most useful physical result for the field, and it changes how every low-temperature quantity must be read.
- **Magnetoresistance (D-01).** The 11.4 nm film shows about 1200% positive MR at 2 K and 9 T. Larger values are known for related systems ([C-004], [C-002]).
- **Hall effect at high temperature (F-01, F-07).** Linear negative Hall slopes at 100-300 K (single band, n about 2e21 cm^-3, about 13% of one electron per cell), and a nonlinear low-temperature Hall curve that a three-parameter model follows closely.
- **Spin-orbit length (E-01, E-04, E-10).** The fitted spin-orbit field and phase-coherence field values are as plotted, and an alpha_R of the order 1e-12 eV m is expected for STA films, in line with [C-001] and [C-006] (E-07, in part).
- **Citation to the 2DEG origin (F-10).** The existence of an interfacial electron accumulation at STA/STO is inferred in [C-002] from calculation and transport.

## 3. Main problems

### 3.1 Critical

**1. The magnetoconductance analysed as WAL is not a weak-antilocalization signal (D-05, D-06; consequences for E-01 to E-10, G-01, G-02).** In Fig. 5a and S8 the analysed change in conductivity reaches about -5e2 S/um for the 22.3 nm film, which is about 11 S per square or 9e5 times the quantum scale e2/(pi h); for the 11.4 nm film it is -2.7e3 S/um, essentially the whole zero-field conductivity (2.9e3 S/um from Table S1), as expected for a magnetoresistance of 1200%. A weak-antilocalization correction is of order e2/h per square, and the HLN theory describes small corrections. The paper reaches the plotted size with a free prefactor alpha of about 1e6, stated to be "commonly observed" for "numerous parallel conduction channels", although it writes alpha = -1 per channel in the same paragraph and the films contain at most about 1e2 unit-cell layers. No cusp is resolved, classical orbital MR is not removed, and the other known source of a large low-field linear MR in this family ([C-004]) is not excluded. What would resolve it: sheet magnetoconductance below about 0.5 T with the prefactor fixed near one, the classical MR modelled or subtracted, and a field-orientation or gate dependence.

**2. The Rashba parameter is not shown to be interfacial, and no spin splitting is observed (E-08, G-01).** The WAL fit is of the total film. Okuma et al. grew STA on an insulating LSAT substrate "to exclude interface conduction" and found alpha_R of 8.8e-13 to 1.7e-12 eV m [C-001], the same size as claimed here, so a Rashba-type parameter of this size arises in STA films with no STO interface. The paper has no insulating-substrate control, no gating, no angle dependence, and its l_so does not change with film thickness (11.4-41.2 nm), as a film-wide quantity would not. The title and abstract speak of "giant Rashba spin splitting" being observed, but no spin splitting is measured or even calculated (2 alpha_R k_F), and "giant" is not supported by Fig. 5d. What would resolve it: WAL on STA/STO next to STA on an insulating substrate, plus gate or angle dependence.

**3. The ranking claim contradicts the paper's own Fig. 5d (E-09).** The abstract says alpha_R ranks "among the highest reported for oxide heterointerfaces". In Fig. 5d, five of seven other oxide points (LaAlO3/STO at about 2e-3, Al/KTO, EuO/KTO, CaZrO3/STO and one more at 7e-3 to 1.2e-2 eV nm) lie above STA at about 1.2e-3 eV nm; only SrNbO3 and SrIrO3 lie below, and the STA/LSAT values of [C-001] are not plotted. STA ranks with SrNbO3 among metallic oxide films.

**4. The 2DEG mobility and its hole-like nature are not established (F-04, F-05, F-06).** The Hall fit (i) fits Rxy only; (ii) fixes mu_STA at the 300 K value of about 25 cm2/Vs at 2 K, although the same films' resistivity falls by a factor of 1e3-4e3 at nearly constant n (Fig. S9c), so mu_STA(2 K) would be 2e4-9e4 cm2/Vs; (iii) yields channel conductances that sum to under 0.2 S, whereas the measured 2 K sheet conductance of the 11.4 nm film is about 32 S (Table S1); (iv) sets the hole sign as an input; and (v) reuses the procedure and nearly the same values (n_2DEG, mu about 3700, mu_STO = 1000) of [C-002], whose authors call the analysis "semi-qualitative" with large errors and state that the hole-like band exists "despite no physical hole-like pockets". The sample's own Rxy and sheet resistance imply an effective Hall mobility of about 3e5 cm2/Vs. What would resolve it: a joint fit of rho_xx(B) and rho_xy(B) with the zero-field conductance as constraint and uncertainties; a sign-sensitive measurement of the interface.

**5. The summary claim (G-02).** The abstract's "high-mobility platform with exceptionally strong spin-orbit coupling" combines results 2 and 4; they come from different analyses (film-wide WAL fit and a Hall fit of a fitted channel), and no one channel is shown to have both properties.

### 3.2 Major

**6. alpha_R = 1.2e-12 eV m (E-07).** The mass in alpha_R = hbar^2/(2 m l_SO) is not stated, and the temperature and thickness are not given (l_so spans 4-12 nm). The value follows from m = 2.8 m0 (used in [C-001] for SrNbO3) with l_so near 11 nm, not from anything in the paper. The relation matches [C-005] but is valid for Dyakonov-Perel relaxation, which is not tested. An order of magnitude of 1e-12 is corroborated by [C-001]; the specific value and its uncertainty are not established.

**7. Hole and electron channels (F-03).** The nonlinear Hall curve shows multi-channel conduction; it does not by itself show coexisting holes. [C-002] also notes that curved Fermi surface regions can give hole-like Hall behaviour.

**8. LAO/STO mobility comparison (F-08).** The paper says 3000 cm2/Vs is "an order of magnitude higher" than LaAlO3/STO, citing [31]. The abstract of [31] reports "extremely high carrier mobility exceeding 10,000 cm2 V-1 s-1" [C-003], and [C-002] notes STO 2DEG mobilities above 100,000 cm2/Vs. A comparison to typical rather than best LAO/STO samples might be intended, but it is not stated.

## 4. Minor and cosmetic points

- A-02: dislocation density is not measured; only mosaic spread.
- A-04: the "~80 nm critical thickness [30]" is not in [C-001] (which studies a different substrate and finds a near-relaxed lattice); strain is shown by one RSM only.
- A-06, B-09: pO2 controls Ta4+ (surface XPS), but carrier density versus pO2 is not measured, XPS is missing for the Td series, and substrate reduction at low pO2 is an uncontrolled alternative.
- A-07: "stoichiometric" is asserted from a survey scan; no Sr:Ta ratio; about 89% of Ta is 5+.
- A-08: the main text says c falls as Td falls; Fig. S4b and its caption show c rising as Td falls.
- A-09: SEM and elemental-homogeneity data are referred to but not shown.
- B-02: Fig. 3a shows a roughly 25% rise from 4 K to 2 K in the pO2 = 3e-4 Torr film, against "complete absence of any ... upturns".
- B-03, B-04, B-05: the reduction is "five orders" in the text, "four" in the caption, 4.7 at 2 K and 2.4 at 300 K in Fig. 3a; 2 K resistivity is 3.5e-8 to 1.9e-7 Ohm cm (Table S1), not "approximately 1e-8"; resistivity rises again at 8.3 nm.
- B-07, B-08: a polynomial with three free parameters does not show electron-electron scattering, BT^3 exceeds AT^2 above about 19 K in three films, the A and B in the main text do not match Table S1, and the low-temperature resistivity includes STO-side conduction.
- D-02, D-03, D-04: the "tenfold" MR ratio is 3.5-6.7 in Fig. 4; [43] concerns SrNbO3 at much larger MR; MR above 50 K is described but not shown.
- E-02, E-03, E-05, E-06: B_so and B_phi ranges for LAO/STO could not be confirmed; B_phi exceeds or equals B_so at 50 K in two films; l_phi is not a measure of structural quality; the T^-1/2 law is compatible with six points only.
- F-02, F-09: the Hall density is 13% of the one-electron-per-cell value (close to the Ta4+ fraction), not "in reasonable agreement"; n_2DEG in Fig. 6d varies by factors of 3-4.5, not "nearly temperature independent".
- Presentation: thickness lists differ (41.2 vs 44.6 nm, 8.3 vs 8.6 nm, 56.8 vs 56.2 nm); [28] is listed twice as [28] and [37]; [30] is cited for a SrNbO3 value though it concerns STA.

## 5. Concerns raised at intake

None: this is a standard review (stated in the request; automated run, so no questions were asked).

## 6. References

Read in full text or abstract in this run: [30] (full text of the arXiv preprint; supports the alpha_R comparison, does not contain the 80 nm critical thickness, and reports STA on an insulating substrate), [28]=[37] (full text; supports the 2DEG and the model but calls the analysis semi-qualitative), [31] (abstract; contradicts the mobility comparison), [43] (abstract; concerns SrNbO3 and much larger MR), [59] (abstract; supports), [56] (full text; supports the alpha_R relation; numerical LAO/STO ranges not in text), [41] (full text; warns that STO substrates can carry low-temperature conduction). [55] was opened but gave the field values only in figures. Not read: [29], [57], [45], [60], [61], [46]-[54], [33], [62]-[65]; their records exist as cited, and [31] and [61] carry an erratum and a correction on the record (not read). [28] and [37] are the same work.

## 7. Methods

Sound: epitaxial growth and XRD/RSM/AFM characterization at the level shown; transport measured with standard symmetrization steps; large dataset in the supplement. Gaps: no insulating-substrate or other control; one sample per condition and no uncertainties anywhere; the WAL analysis (free prefactor, no cusp, no classical-MR removal, no mass, mechanism or uncertainty); the three-carrier fit (mu_STA fixed, no rho_xx fit, no uniqueness); internal inconsistencies (Table S1 against main text, Fig. S4b against text, Fig. 5d against abstract); data on request only. See 05_methods.md.

## 8. What would settle the open questions

Most decisive first. The first three together would resolve the Critical findings 1 to 4.
1. An STA film on an insulating substrate grown in the same run, measured the same way (resistivity, MR, Hall, WAL), as in [C-001] and [C-002].
2. Low-field sheet magnetoconductance for each film, in units of e2/(pi h), with the prefactor fixed near one, classical MR modelled or removed, fit ranges and uncertainties, the mass and the mechanism test (tau_so against tau).
3. A joint fit of rho_xx(B) and rho_xy(B) with the measured zero-field conductance, with parameter uncertainties, and at least one sign-sensitive or dimensionality-sensitive measurement of the interface (gating, field-angle dependence, quantum oscillations).
4. A benchmark table for alpha_R and mobility with the values and sources (including [C-001]).
5. Replicate samples, the SEM/EDS data, a Sr:Ta quantification and depth-resolved XPS, RSMs at several thicknesses.
6. A consistent edit of text, captions and tables (Table S1, Fig. S4b, Fig. 3 captions, Fig. 6d description).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: MR approaching 1200% at 2 K, 9 T | established (larger values exist in related systems) |
| F-03: nonlinear Hall effect shows multi-channel conduction with holes and electrons | established in part (multi-channel yes; hole sign is a model input) |
| F-05: a high-mobility hole-like interfacial 2DEG is present | not established |
| F-04: 2DEG mobility of about 3000 cm2/Vs | not established |
| D-05: a pronounced WAL effect | not established |
| E-07: alpha_R = 1.2e-12 eV m | established in part (order of magnitude corroborated by [C-001]; specific value not reproducible) |
| E-08: the Rashba parameter is interfacial | not established |
| E-09: alpha_R is among the highest for oxide interfaces | contradicted (by the paper's Fig. 5d) |
| G-01: observation of giant Rashba spin splitting | not established |
| G-02: a high-mobility platform with exceptionally strong SOC | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial c-axis growth without secondary phases | 1 | Supported |  | Medium |
| A-02 | Narrow rocking curve implies minimal mosaic spread and dislocation density | 1 | Partially Supported | Minor | Medium |
| A-03 | RSM shows coherent in-plane strain | 1 | Supported |  | Medium |
| A-04 | Films fully strained below an ~80 nm critical thickness, per [30] | 1 | Partially Supported | Minor | Medium |
| A-05 | Ta4+ fraction of ~10.7% at optimal pO2, falling with pO2 | 1 | Supported |  | Medium |
| A-06 | pO2 gives precise control of Ta4+/Ta5+ and carrier density | 2 | Partially Supported | Minor | Medium |
| A-07 | Survey spectra show stoichiometric Sr, Ta and O | 1 | Unsupported | Minor | Medium |
| A-08 | Text states c falls with decreasing Td; Fig. S4b shows the opposite | 1 | Contradicted | Cosmetic | High |
| A-09 | Smooth, pinhole-free films with homogeneous elemental distribution | 1 | Partially Supported | Minor | High |
| B-01 | Resistivity falls monotonically on cooling: metallic | 1 | Supported |  | Medium |
| B-02 | No low-temperature resistivity upturn in any film | 1 | Contradicted | Minor | Medium |
| B-03 | Five-order-of-magnitude resistivity reduction with pO2 | 1 | Partially Supported | Cosmetic | High |
| B-04 | 2 K resistivity about 1e-8 Ohm cm, four orders below room temperature | 1 | Partially Supported | Minor | High |
| B-05 | Resistivity decreases with decreasing thickness; RRR rises | 1 | Partially Supported | Minor | High |
| B-06 | Parallel interfacial and substrate channels carry low-temperature transport | 2 | Supported |  | Medium |
| B-07 | T^2 law shows electron-electron scattering dominates STA transport | 2 | Unsupported | Minor | Medium |
| B-08 | Fitted rho0, A and B values quoted in the main text | 1 | Unsupported | Minor | Medium |
| B-09 | Resistivity correlates with Ta4+ XPS; optimal condition maximizes Ta4+ | 2 | Partially Supported | Minor | Medium |
| D-01 | Positive MR approaching 1200% at 2 K and 9 T | 2 | Supported |  | High |
| D-02 | 1200% is a tenfold enhancement over thicker films | 1 | Contradicted | Minor | High |
| D-03 | MR consistent with values for high-purity STA and SrNbO3 [43] | 1 | Partially Supported | Minor | Medium |
| D-04 | Classical parabolic MR above 50 K (Kohler) | 1 | Unsupported | Minor | High |
| D-05 | Low-field dip is a WAL cusp from strong SOC | 2 | Unsupported | Critical | Medium |
| D-06 | Prefactor alpha ~1e6 is normal for multi-channel 3D conductors | 2 | Unsupported | Critical | Medium |
| E-01 | The HLN expression fits the magnetoconductance at all T below 50 K | 1 | Supported |  | Medium |
| E-02 | B_SO and B_phi ranges comparable to LAO/STO | 1 | Cannot Evaluate | Minor | Low |
| E-03 | Below 50 K, B_SO exceeds B_phi: spin-orbit dominates | 1 | Partially Supported | Minor | High |
| E-04 | l_phi about 35 nm at 10 K falling to about 10 nm at 50 K | 1 | Supported |  | Medium |
| E-05 | l_phi exceeding film thickness shows exceptional quality | 1 | Unsupported | Minor | Medium |
| E-06 | l_phi ~ T^-1/2 above 10 K means e-e dephasing | 2 | Partially Supported | Minor | Medium |
| E-07 | alpha_R = 1.2e-12 eV m from alpha_R = hbar^2/(2 m l_SO) | 2 | Partially Supported | Major | Medium |
| E-08 | The extracted Rashba parameter is interfacial | 3 | Unsupported | Critical | Medium |
| E-09 | alpha_R among the highest for oxide heterointerfaces (Fig. 5d) | 3 | Contradicted | Critical | High |
| E-10 | alpha_R comparable to the 1.0e-12 eV m of SrNbO3 | 1 | Supported |  | Medium |
| F-01 | Linear negative Hall slope at 100-300 K: electron-like single channel | 1 | Supported |  | High |
| F-02 | n about 2e21 cm^-3 in reasonable agreement with n_theory 1.55e22 | 1 | Partially Supported | Minor | High |
| F-03 | Nonlinear Hall effect shows multi-channel conduction with holes and electrons | 2 | Partially Supported | Major | Medium |
| F-04 | Interfacial 2DEG mobility of about 3000 cm2/Vs at 2 K | 3 | Unsupported | Critical | Medium |
| F-05 | A high-mobility hole-like interfacial 2DEG is present | 3 | Unsupported | Critical | Medium |
| F-06 | Constraining three parameters gives a unique and physically meaningful fit | 2 | Unsupported | Critical | Medium |
| F-07 | Three-carrier model reproduces the Hall data | 1 | Supported |  | Medium |
| F-08 | mu_2DEG is an order of magnitude above LAO/STO | 2 | Contradicted | Major | Medium |
| F-09 | n_2DEG nearly independent of temperature, slight decrease on cooling | 1 | Contradicted | Minor | High |
| F-10 | STA on STO gives a high-mobility 2DEG by interfacial charge transfer [28] | 1 | Supported |  | Medium |
| G-01 | Observation of giant Rashba spin splitting | 3 | Unsupported | Critical | High |
| G-02 | STA/STO is a high-mobility platform with exceptionally strong SOC | 3 | Unsupported | Critical | Medium |

Verdict counts: 12 Supported, 14 Partially Supported, 13 Unsupported, 6 Contradicted, 1 Cannot Evaluate (46 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Okuma, Y. Katayama, F. Kadowaki, Y. Tokumoto, K. Ueno, Large Rashba spin-orbit coupling in metallic SrTaO3 thin films, Appl. Phys. Express 17, 093001 (2024) | full_text | confirmed |
| C-002 | J. Zhang, Y.-Y. Pai, J. Lapano, A. R. Mazza, H. N. Lee, R. G. Moore, B. J. Lawrie, T. Z. Ward, G. Eres, V. R. Cooper, M. Brahlek, Design and realization of ohmic and Schottky interfaces for oxide electronics, Small Sci. 2, 2100087 (2021) | full_text | confirmed |
| C-003 | A. Ohtomo, H. Y. Hwang, A high-mobility electron gas at the LaAlO3/SrTiO3 heterointerface, Nature 427, 423-426 (2004) | abstract | confirmed |
| C-004 | J. Zhang, J. M. Ok, Y.-Y. Pai, J. Lapano, E. Skoropata, A. R. Mazza, H. Li, A. Huon, S. Yoon, B. Lawrie, M. Brahlek, T. Z. Ward, G. Eres, H. Miao, H. N. Lee, Extremely large magnetoresistance in high-mobility SrNbO3/SrTiO3 heterostructures, Phys. Rev. B 104, L161404 (2021) | abstract | confirmed |
| C-005 | A. D. Caviglia, M. Gabay, S. Gariglio, N. Reyren, C. Cancellieri, J.-M. Triscone, Tunable Rashba spin-orbit interaction at oxide interfaces, Phys. Rev. Lett. 104, 126803 (2010) | full_text | confirmed |
| C-006 | H. Okuma, Y. Katayama, K. Ueno, Large Rashba parameter for 4d strongly correlated perovskite oxide SrNbO3 ultrathin films, Phys. Rev. Mater. 8, 015001 (2024) | abstract | confirmed |
| C-007 | D. Oka, Y. Hirose, S. Nakao, T. Fukumura, T. Hasegawa, Intrinsic high electrical conductivity of stoichiometric SrNbO3 epitaxial thin films, Phys. Rev. B 92, 205102 (2015) | full_text | confirmed |
| C-008 | S. Hurand et al., Field-effect control of superconductivity and Rashba spin-orbit coupling in top-gated LaAlO3/SrTiO3 devices, Sci. Rep. 5, 12751 (2015) | full_text | unverified |
| C-009 | W. Lin et al., Interface-based tuning of Rashba spin-orbit interaction in asymmetric oxide heterostructures with 3d electrons, Nat. Commun. 10 (2019) | metadata | unverified |
| C-010 | S. Hikami, A. I. Larkin, Y. Nagaoka, Spin-orbit interaction and magnetoresistance in the two dimensional random system, Prog. Theor. Phys. 63, 707 (1980) | metadata | unverified |

## Appendix C: Limits of this review

- Full text could not be read for [31] (paywalled, abstract read), [43] (abstract only) and [59] (abstract read). The IOP version of [30] was blocked by a bot check; the arXiv preprint was read, and a difference between preprint and published text is possible.
- [55] was opened but its B_so and B_phi values are in figures only; [57] and the HLN paper [45] were not opened. References [29], [60], [61], [46]-[54], [33], [62]-[65] were not read.
- The review worked from the paper's PDF and figures at 100-250 dpi; values read from figures (for example MR maxima, rho at 2 K and 4 K, B_so and B_phi, n_2DEG) are accurate to roughly 10% and are given to that precision.
- The paper's raw data and fit parameters are not public, so none of the fits was redone; the checks of the HLN amplitude and of the Hall model use unit conversions and simple sums of the paper's own numbers (shown in 07_verification.md).
- No supplementary items were missing, except the SEM and elemental-distribution data referred to in Sec. III.A and the MR above 50 K described in the text.
- Phases 0 to 7 were run by a single agent in one session with web access (no sub-agents).
