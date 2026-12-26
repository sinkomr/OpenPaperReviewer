# Review of "Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3/SrTiO3 heterointerface"

| | |
|---|---|
| Paper | arXiv:2612.16445, v1 (10 Dec 2026) |
| Notices on the paper | none found (arXiv landing page opened 2026-12-17; no correction, expression of concern or retraction) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.351 (Claude Code) |
| Citation verification | partial (Phase 7 done by a separate agent; of the 12 outside sources used below, 5 were read in full and confirmed, 5 more confirmed from the abstract, and 2 remain unverified: C-010, abstract only and not used for any verdict, and C-011, record only; see Appendix B) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phase 7 (verification) was done by a separate agent that had not seen the reasoning behind the review; its log is `07_verification.md`.

## 1. Summary

The paper reports epitaxial SrTaO3 (STA) films, 8-57 nm, grown by PLD on SrTiO3 (STO), with very high residual resistivity ratios (up to ~3900), a positive magnetoresistance of ~1200% at 2 K and 9 T in an 11.4 nm film, a non-linear low-temperature Hall effect fitted with a three-carrier model that gives a hole-like interfacial 2DEG of ~3000 cm2/Vs, and a weak-antilocalization (HLN) analysis giving an interfacial Rashba parameter of 1.2e-12 eV m, said to be among the highest for oxide interfaces. What holds is the growth and structural characterization, the measured resistivity, the 1220% magnetoresistance, and the existence of a non-linear Hall response that requires more than one conduction channel. What does not hold is the extraction of the Rashba parameter and the 2DEG mobility. The "weak antilocalization" magnetoconductance is fitted with a prefactor of ~10^6, a million times the quantum-correction scale, so it is classical magnetoresistance; and the fitted three-carrier channels carry less than 0.1% of the measured conductance and cannot give the measured Hall angle. The paper's own Fig. 5(d) also contradicts the claim that the Rashba value ranks among the highest.

**In plain language.** The authors grew thin films of a metallic oxide on a common crystal and measured how their electrical resistance responds to temperature and magnetic field. They report a very large change of resistance in a magnetic field, and from two kinds of curve-fitting they claim a very mobile layer of charge at the interface and a very strong spin-orbit effect. The first measurements look sound. The fitted numbers behind the two headline claims are not reliable: one fit gives an amplitude a million times too large for the effect it is said to describe, and the other cannot reproduce the sample's own measured conductance. A figure in the paper also shows that the spin-orbit number is not among the highest.

## 2. What the paper establishes

- Growth and structure (A-01, A-02, A-04, A-05, A-09): phase-pure, c-axis, in-plane-aligned films with rocking-curve widths of ~0.08 degrees and sub-nanometre roughness. Coherent strain is shown for one film (A-06, in part).
- The Ta4+ surface fraction measured by XPS rises from 5.7% to 10.7% as the growth pressure falls from 3e-3 to 3e-5 Torr (A-12, A-13).
- The resistivity curves and ratios as measured (B-02): RRR of 31 and ~3900, rho(300 K) of 1.0-3.7e-4 ohm cm, rho(2 K) of 3e-8 to 2e-7 ohm cm.
- A positive magnetoresistance of 1220 +/- 30% at 2 K and 9 T in the 11.4 nm film, and above 100% in all four films shown (C-01, C-03).
- A linear Hall response at 100-300 K (D-01), and a non-linear response below 20 K that requires more than one band or channel, of both signs in a Drude description (D-05).
- The HLN curves follow the plotted magnetoconductance closely (E-02), which says only that the function describes the data.
- High-mobility transport is present in the 11.4 nm film at 2 K: the Hall angle of ~20 at 9 T, from the paper's own resistivity, MR and Hall data, needs a channel of at least ~2e4 cm2/Vs (D-08, F-02). This is stronger than the paper's 3000 cm2/Vs and is not located in the film, the interface or the substrate.

## 3. Main problems

### 3.1 Critical

#### I-1: The "weak antilocalization" signal is classical magnetoresistance, and the HLN extraction is invalid as applied (C-06, E-01, E-08)

Fig. 5(a) shows a magnetoconductance of ~-500 S/um at 2 K and 5 T for the 22.3 nm film. For one sheet of that thickness the weak-antilocalization correction is of order e^2/(pi h)/t = 5.5e-4 S/um, so the fitted signal is ~9e5 times larger, which the paper acknowledges by quoting alpha ~ 10^6 (p. 8) and justifying it with "numerous parallel conduction channels". Independent 2D channels add their e^2/(pi h) per sheet, so 10^6 sheets would be needed. Equivalently, a quantum correction of order 1e-5 S on the film's ~28 S sheet conductance is a relative effect of ~4e-7, against the ~40% change fitted. The low-field cusp itself is tens of per cent of the conductance (Fig. 4b). Opened sources that apply the 2D theory to oxide films and interfaces fit changes of order 0.1-0.4 e^2/(pi h) with alpha of order one ([C-004], [C-001]). The signal fitted is therefore the classical orbital magnetoconductance of a multi-band, high-mobility sample, a linear MR of the kind reported for the sister system SrNbO3/STO ([C-006], abstract only), and nothing in the paper distinguishes the two (no low-field zoom, no tilted-field test). The values of B_phi, B_so, l_phi, l_so and alpha_R follow from this fit (E-08), with the effective mass, film and temperature unstated. What would resolve it: low-field MR on its own scale, a per-sheet analysis in units of e^2/(pi h), and a tilted-field test.

#### I-2: The interfacial Rashba origin and the "spin splitting" are not tested (E-09, F-01)

No spin splitting is measured: there is no spectroscopy, no splitting energy, no gating, no spin-to-charge conversion. The WAL analysis is applied to the magnetoconductance of film, substrate and interface together and does not test Rashba against Elliott-Yafet scattering (no tau_so against tau_p). The nearest control in the literature, STA grown on insulating LSAT to exclude interface conduction, gives alpha_R of 8.8e-13 to 1.7e-12 eV m ([C-001], full text), the same size as this paper's 1.2e-12, so the same number is found without an STO interface. What would resolve it: the same series on an insulating substrate, tau_so against tau_p, and a direct spin-splitting measurement.

#### I-3: The three-carrier Hall fit is inconsistent with the sample's own resistivity and Hall angle (D-06, D-07, D-08, D-11)

The fit fixes the STA mobility at its 300 K value of 25 cm2/Vs for fits at 2-20 K, while Fig. S9(b) shows ~740 cm2/Vs already at 100 K and the resistivity falls 3900-fold with n flat (implied single-band mobility 7.9e4 cm2/Vs at 2 K) (D-06). For the 11.4 nm film at 2 K (rho = 3.3e-8 ohm cm, MR = 1220%, R_xy = -7.5 ohm at 9 T) the sheet conductance is ~34 S, against 0.016 S for the fitted 2DEG and ~0.1 S at most for all fitted channels, and the Hall angle rho_xy/rho_xx is ~20 at 9 T, which no sum of Drude channels with a largest mobility of 3050 cm2/Vs can give (mu B = 2.75), by a factor of 7 or more (D-08). The hole-like sign of the interfacial channel is imposed in the model, and the cited source also calls it a choice ([C-003], D-07). The comparison with LAO/STO (D-11) quotes no LAO/STO value. The paper's multi-channel Hall data stand (D-05); the value of ~3000 cm2/Vs and the interfacial assignment do not. What would resolve it: a joint fit of rho_xx(B) and rho_xy(B) with all parameters free, uncertainties, a free sign, and a control on an insulating substrate.

#### I-4: The claim that alpha_R ranks among the highest contradicts Fig. 5(d) (E-10)

Fig. 5(d) places this work at ~1.2e-3 eV nm, third lowest of seven oxide entries, below LaAlO3/STO (~2e-3), AlOx/KTO, EuO/KTO and CaZrO3/STO. A cited source states that oxide-interface values are 1e-12 to 1e-11 eV m and that 1e-12 is "comparable to or smaller than" them ([C-002]); LAO/STO reaches ~5e-12 eV m under gating ([C-004]). The Introduction words a narrower form ("exceeds values reported in other metallic oxide thin films"), and the figure does put 1.2e-3 eV nm above SrNbO3 and SrIrO3, but the margin over SrNbO3 (1.2 against 1.0e-12 eV m) carries no uncertainty, an STA film on an insulating substrate already gives 8.8e-13 to 1.7e-12 eV m ([C-001]), and the value itself is not established (I-1). No narrower form stands. What would resolve it: restate the comparison.

### 3.2 Major

#### I-5: The link between XPS Ta4+ and the transport is not shown (B-04)

Between 3e-4 and 3e-5 Torr the surface Ta4+ fraction changes by a factor of 1.35 while the 2 K resistivity changes by ~4e4 and RRR from 31 to ~3900. The XPS covers three pressures at one Td, is surface-sensitive, and has no uncertainties. A cited source finds that STA/STO low-temperature conduction is carried by substrate and interface channels and that RRR of the same film on an insulating substrate is ~1 ([C-003]); oxygen vacancies in the substrate also follow the growth pressure. What would resolve it: Hall n and rho of films at several pressures, on STO and on an insulating substrate.

#### I-6: The headline statements on mobility and platform outrun the evidence (F-02, F-03)

High-mobility transport is indicated (a channel above ~2e4 cm2/Vs by the Hall angle), but the quoted ~3000 cm2/Vs and its attribution to the film or the interface are not established (I-3), and strong spin-orbit coupling is not shown (I-1, I-2, I-4). What would resolve it: the items under I-1 to I-3.

## 4. Minor and cosmetic points

- A-03: the cited work reports broader rocking curves (about 0.6 degrees or more) on LSAT, so "comparable" is a loose comparison. A-07: the cited source reports no critical thickness of 80 nm and finds film degradation above ~25 nm on LSAT. A-08: strain is referenced to a calculated bulk lattice constant. A-10, A-11: SEM, elemental map and Sr:Ta ratio are not shown. A-14: the text reverses the temperature trend of c in Fig. S4(b). A-15: no carrier density versus growth pressure is shown.
- B-01: the pressure effect is ~4.6 orders at 2 K and ~2.6 at 300 K, not five (and four in the caption). B-03, B-10: RRR and the T^2 coefficient are properties of the composite sample, not the film; the coefficient comparison is unit-inconsistent and T^3 dominates above ~18 K in three films. B-05, B-06: rho(2 K) is 3e-8 to 2e-7, not ~1e-8; resistivity does not fall to 8.3 nm. B-07: parallel conduction is likely, but the thickness trend also appears on insulating LSAT. B-08, B-09: the Fermi-liquid fit range differs between text and supplement, and the text coefficients differ from Table S1 by one to two orders (A and B share the mantissa 5.54). B-11: an upturn is visible in the 3e-4 Torr film of Fig. 3(a). B-12: ohmic contacts are asserted.
- C-02: the MR enhancement is 3.6-6.9 times, not tenfold, and the 8.3 nm film is absent. C-04, C-05: the above-50 K regime is not shown, and the high-field MR is linear or sublinear, not parabolic.
- D-02, D-03, D-04: n is 0.8e21 in the 32.5 nm film, and a factor of 8 against 1.55e22 is not "reasonable agreement". D-09, D-10, D-12: n_STO depends on an unstated layer thickness; n_2DEG changes by 3-4 times; the 2DEG in the cited work is inferred, not observed.
- E-03, E-06, E-07, E-11: the cited LAO/STO B_so range reaches 1 T; l_phi above the thickness does not measure quality, and does not hold for the 32.5 and 41.2 nm films; the l_phi exponent is 0.75-0.9, not 0.5; reference [30] is cited for SrNbO3 but is the SrTaO3 paper.
- Presentation: thickness labels differ (8.3/8.6, 41.2/44.6, 56.8/56.2 nm); refs. [28] and [37] are one paper; the strain and the "orders of magnitude" values are loosely quoted.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Opened and compared: [30] (Okuma et al., STA on LSAT): supports the benchmark value but does not support the critical-thickness statement, reports a same-size alpha_R without an STO interface, and is cited for SrNbO3 in error (C-001). [59] (Okuma et al., SrNbO3): supports the 1e-12 value for SrNbO3 on LSAT, and states that interface values are higher (C-002). [28] (= [37]; Zhang et al.): supports parallel channels and the three-carrier framework, but treats the hole-like assignment as a choice, and shows RRR is not a film property (C-003). [56] (Caviglia et al.): LAO/STO alpha_R reaches ~5e-12 eV m and the fits are in units of e^2/(pi h) (C-004). [48] (Singh et al.): LAO/STO B_so of 0.1-1 T (C-005). Abstract only: [43] (large linear MR in SrNbO3/STO; C-006), [29] (STA/KTO, 430 cm2/Vs; C-007), [45] (HLN, a two-dimensional theory; C-008), [63] (doped STO mobilities up to 22 000 cm2/Vs; C-009), [60] (multi-carrier Hall analysis; C-012). Still unverified: [58] (C-010, abstract only, not used for any verdict) and [31] (C-011, record only, with an erratum; it carries no verdict). Refs. [28] and [37] are a duplicate entry.

## 7. Methods

Sound: phase and orientation by XRD, roughness by AFM, the XPS fit protocol, clear rho(T), MR and Hall data, and a measured non-linear Hall response. Gaps: no control on an insulating substrate or bare substrate (the paper itself relies on parallel channels), an HLN fit at a physically impossible amplitude with unstated mass and no mechanism test, a Hall fit with parameters fixed against the paper's own data and no joint fit of rho_xx(B), no uncertainties, no deposited data. See 05_methods.md.

## 8. What would settle the open questions

1. (Smallest set for the Critical findings.) Low-field magnetoresistance on its own scale, analysed per sheet in units of e^2/(pi h) with alpha of order one, and a tilted-field test (I-1).
2. The same film series on an insulating substrate, and a bare STO substrate taken through the growth, measured in the same way (I-2, I-3, I-5).
3. A joint fit of rho_xx(B) and rho_xy(B) with all channel parameters free, a free carrier sign, fit uncertainties, and the sample geometry (I-3).
4. tau_so against tau_p and a direct spin-splitting measurement (I-2).
5. A restated Rashba comparison (I-4); XPS of the Td series, Hall n versus growth pressure (I-5); RSM and composition of the thickness extremes; data deposition.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: giant positive MR approaching 1200% at 2 K (9 T) | established |
| C-06: pronounced weak antilocalization | not established |
| D-05: non-linear Hall effect reveals multi-channel conduction | established |
| D-07: high-mobility hole-like interfacial 2DEG in parallel with STA and STO | established in part (multi-channel conduction; assignment imposed) |
| D-08: 2DEG mobility of ~3000 cm2/Vs | not established |
| E-08: alpha_R = 1.2e-12 eV m from HLN analysis | not established |
| E-09: the Rashba coupling is interfacial | not established |
| E-10: ranking among the highest alpha_R for oxide heterointerfaces | contradicted |
| F-01: observation of giant Rashba spin splitting | not established |
| F-02: ultra-high carrier mobility | established in part (high-mobility channel indicated; value and location not) |
| F-03: a high-mobility platform with exceptionally strong SOC | established in part (high mobility indicated; SOC strength not) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase-pure, c-axis epitaxy | 1 | Supported | none | Medium |
| A-02 | Rocking-curve width | 1 | Supported | none | High |
| A-03 | "Comparable to best values in the literature [30]" | 1 | Partially Supported | Cosmetic | Medium |
| A-04 | Low mosaic spread | 1 | Supported | none | Medium |
| A-05 | In-plane alignment | 1 | Supported | none | High |
| A-06 | Coherent strain | 2 | Partially Supported | Minor | Medium |
| A-07 | "Critical thickness ~80 nm as demonstrated [30]" | 2 | Unsupported | Minor | High |
| A-08 | Strain of -2.5% | 1 | Partially Supported | Minor | Medium |
| A-09 | Smooth films | 1 | Supported | none | High |
| A-10 | Defect-free and homogeneous composition | 1 | Partially Supported | Minor | Medium |
| A-11 | Stoichiometric Sr, Ta, O | 1 | Partially Supported | Minor | Medium |
| A-12 | Ta4+ fraction of ~10.7% | 2 | Supported | none | Medium |
| A-13 | pO2 governs Ta valence | 2 | Supported | none | Medium |
| A-14 | c versus pO2 and Td | 1 | Partially Supported | Cosmetic | High |
| A-15 | Oxygen pressure controls carrier density | 2 | Unsupported | Minor | Medium |
| B-01 | "Five-order-of-magnitude reduction" | 1 | Partially Supported | Cosmetic | High |
| B-02 | RRR from 31 to 3897 | 1 | Supported | none | High |
| B-03 | RRR as a metric of crystalline defects | 1 | Unsupported | Minor | High |
| B-04 | Transport correlates with XPS Ta4+ | 2 | Partially Supported | Major | Medium |
| B-05 | Low-temperature resistivity of ~1e-8 ohm cm | 1 | Partially Supported | Minor | High |
| B-06 | Resistivity versus thickness | 1 | Partially Supported | Minor | High |
| B-07 | Parallel channels required by the thickness trend | 2 | Partially Supported | Minor | Medium |
| B-08 | Fermi-liquid fit | 2 | Partially Supported | Minor | Medium |
| B-09 | Quoted coefficients "consistent with" SrNbO3 | 1 | Contradicted | Minor | High |
| B-10 | Electron-electron scattering dominates | 2 | Unsupported | Minor | Medium |
| B-11 | No low-temperature upturn | 1 | Contradicted | Minor | High |
| B-12 | Ohmic contacts | 1 | Unsupported | Minor | Medium |
| C-01 | Giant positive MR approaching 1200% | 2 | Supported | none | High |
| C-02 | Tenfold enhancement over thicker films | 1 | Partially Supported | Minor | High |
| C-03 | MR above 100% in all films | 1 | Supported | none | Medium |
| C-04 | Classical parabolic MR above 50 K | 1 | Unsupported | Minor | High |
| C-05 | Low-field linear, high-field parabolic | 1 | Partially Supported | Minor | Medium |
| C-06 | Pronounced weak antilocalization | 2 | Unsupported | Critical | Medium |
| D-01 | Linear Hall response at 100-300 K | 1 | Supported | none | Medium |
| D-02 | n ~ 2e21 cm^-3, temperature independent | 1 | Partially Supported | Minor | High |
| D-03 | "Reasonable agreement" with 1.55e22 cm^-3 | 1 | Unsupported | Minor | Medium |
| D-04 | Bulk STA dominates at high temperature | 2 | Partially Supported | Minor | Medium |
| D-05 | Non-linear Hall effect shows multi-channel conduction | 2 | Supported | none | Medium |
| D-06 | Fixing n_STA, mu_STA and mu_STO gives a "unique and physically meaningful" fit | 2 | Contradicted | Major | High |
| D-07 | A high-mobility hole-like interfacial 2DEG in parallel with STA and STO | 3 | Partially Supported | Major | Medium |
| D-08 | 2DEG mobility of ~3000 cm2/Vs | 2 | Unsupported | Critical | Medium |
| D-09 | n_STO ~ 1e16 cm^-3 matches the literature | 1 | Partially Supported | Minor | Medium |
| D-10 | n_2DEG nearly temperature independent | 1 | Contradicted | Minor | High |
| D-11 | An order of magnitude above LAO/STO | 2 | Unsupported | Major | Medium |
| D-12 | Deposition of STA generates a high-mobility 2DEG [28] | 2 | Partially Supported | Minor | Medium |
| E-01 | HLN adapted to 3D with alpha ~ 10^6 | 2 | Unsupported | Critical | Medium |
| E-02 | The fit reproduces the data | 1 | Supported | none | Medium |
| E-03 | B_so and B_phi comparable to LAO/STO | 1 | Partially Supported | Minor | Medium |
| E-04 | Spin-orbit scattering dominates below 50 K | 1 | Supported | none | Low |
| E-05 | l_phi of ~35 nm at 10 K | 1 | Supported | none | Low |
| E-06 | l_phi > thickness confirms quality | 1 | Unsupported | Minor | High |
| E-07 | l_phi ~ T^-1/2, electron-electron dephasing | 2 | Contradicted | Minor | High |
| E-08 | alpha_R of 1.2e-12 eV m from the WAL analysis | 3 | Unsupported | Critical | Medium |
| E-09 | The Rashba coupling is interfacial | 3 | Unsupported | Critical | Medium |
| E-10 | Among the highest alpha_R for oxide heterointerfaces | 2 | Contradicted | Critical | High |
| E-11 | Comparable to alpha_R of SrNbO3 [30, 59] | 1 | Partially Supported | Minor | High |
| F-01 | Observation of giant Rashba spin splitting | 3 | Unsupported | Critical | High |
| F-02 | Ultra-high carrier mobility | 2 | Partially Supported | Major | Medium |
| F-03 | A high-mobility platform with exceptionally strong SOC | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Okuma et al., Large Rashba spin-orbit coupling in metallic SrTaO3 thin films, Appl. Phys. Express 17, 093001 (2024); doi:10.35848/1882-0786/ad7932; read at arxiv.org/pdf/2403.12612 | full_text | confirmed |
| C-002 | H. Okuma, Y. Katayama, K. Ueno, Large Rashba parameter for 4d strongly correlated perovskite oxide SrNbO3 ultrathin films, Phys. Rev. Mater. 8, 015001 (2024); read at arxiv.org/pdf/2209.09730 | full_text | confirmed |
| C-003 | J. Zhang et al., Design and realization of ohmic and Schottky interfaces for oxide electronics, Small Sci. 2, 2100087 (2021); read at arxiv.org/pdf/2110.12032 | full_text | confirmed |
| C-004 | A. D. Caviglia et al., Tunable Rashba spin-orbit interaction at oxide interfaces, Phys. Rev. Lett. 104, 126803 (2010); read at arxiv.org/pdf/0912.3731 | full_text | confirmed |
| C-005 | G. Singh et al., Effect of disorder on superconductivity and Rashba spin-orbit coupling in LaAlO3/SrTiO3 interfaces, Phys. Rev. B 96, 024509 (2017); read at arxiv.org/pdf/1610.01380 | full_text | confirmed |
| C-006 | J. Zhang et al., Extremely large magnetoresistance in high-mobility SrNbO3/SrTiO3 heterostructures, Phys. Rev. B 104, L161404 (2021); abstract via OpenAlex | abstract | confirmed |
| C-007 | X. Zhang et al., Quasi-two-dimensional electron gas and weak antilocalization at the interface of SrTaO3/KTaO3 heterostructures, Phys. Rev. B 108, 235114 (2023); abstract via OpenAlex | abstract | confirmed |
| C-008 | S. Hikami, A. I. Larkin, Y. Nagaoka, Prog. Theor. Phys. 63, 707 (1980); doi:10.1143/ptp.63.707; abstract via OpenAlex | abstract | confirmed |
| C-009 | A. Spinelli et al., Electronic transport in doped SrTiO3, Phys. Rev. B 81, 155110 (2010); abstract via OpenAlex | abstract | confirmed |
| C-010 | P. A. Lee and T. V. Ramakrishnan, Disordered electronic systems, Rev. Mod. Phys. 57, 287 (1985); abstract via OpenAlex | abstract | unverified |
| C-011 | A. Ohtomo and H. Y. Hwang, Nature 427, 423 (2004); doi:10.1038/nature02308; record shows an erratum (doi:10.1038/nature04773) | metadata | unverified |
| C-012 | I. Vurgaftman et al., Improved quantitative mobility spectrum analysis for Hall characterization, J. Appl. Phys. 84, 4966 (1998); doi:10.1063/1.368741; abstract via OpenAlex | abstract | confirmed |

## Appendix C: Limits of this review

- Not opened in full: [43] (publisher paywall; the OSTI copy is on a host this session may not reach), [29], [45], [58], [60], [63], [31], [55], [57]; verdicts that depend on them are marked with Medium or Low confidence or do not rest on them.
- The 3D weak-localization amplitude used in E-01 was computed from a formula recalled, not opened in any source (Phase 7 rechecked only the arithmetic); the argument does not depend on it (the 2D scale and the paper's own alpha ~ 10^6 are enough).
- Values read from plots carry the reading uncertainties given in `00_extraction.md`; whether the MR, Hall and resistivity curves come from the same sample and geometry is not stated, and the Hall-angle argument (D-08) assumes they do, within a factor of about 2.
- The supplement was supplied (appended to the PDF) and read; no data are available beyond the figures, so no fit could be repeated.
- Phase 7 was done; the sources still unverified are C-010 and C-011, and no verdict rests on either.
- This is an AI-assisted draft for a qualified person to check.
