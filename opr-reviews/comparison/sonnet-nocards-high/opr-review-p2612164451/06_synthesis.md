# Review of "Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3/SrTiO3 heterointerface"

| | |
|---|---|
| Paper | arXiv:2612.16445v1 (with the supplementary material, S1 to S7, inside the PDF) |
| Notices on the paper | none found on the arXiv abstract page (v1 only, no notices, no ancillary files) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: the technique and claim checklist cards were removed for an ablation test, only the seven core cards were used |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The whole method was run by one agent; no sub-agents were available, and Phase 7 was not done in a fresh context (see `07_verification.md`).

## 1. Summary

The paper reports epitaxial SrTaO3 (STA) films, 8.3 to 56.8 nm thick, grown by pulsed laser deposition on SrTiO3 (STO) at low oxygen pressure. It claims a residual resistivity ratio up to about 3900, a magnetoresistance of about 1200 percent, a weak antilocalization (WAL) signal giving a Rashba parameter alpha_R of 1.2e-12 eV m, and a hole-like interfacial two-dimensional gas with a mobility of about 3000 cm2/Vs, and concludes that STA/STO is a high-mobility platform with exceptionally strong spin-orbit coupling. Of the 49 claims reviewed (11 Supported, 17 Partially Supported, 10 Unsupported, 9 Contradicted, 2 Cannot Evaluate), the growth, structure, high-temperature Hall data, the large magnetoresistance and the existence of more than one conducting channel at low temperature hold. The spin-orbit and 2DEG headlines do not. The most important reason is that the field dependence fitted as WAL is about 1e6 times larger than a quantum correction can be (the paper's own fitted prefactor, 1e6, shows it), so it is a classical magnetoresistance; the Rashba parameter, the interfacial mobility and the "giant spin splitting" derived from it are therefore not shown, and no control sample separates the STA film, the interface and the doped substrate.

**In plain language.** The authors made thin films of a heavy-metal oxide on a common crystal and measured how their electrical resistance changes with temperature and magnetic field. The films conduct very well, and their resistance rises a lot in a magnetic field. But the paper reads a very large, smooth change in conductance as a delicate quantum effect that should be about a million times smaller, and it uses that to claim a very large spin-orbit effect at the interface. The claim of a fast-moving interface layer also depends on a calculation whose inputs conflict with the paper's own data. Earlier papers on the same material already reported similar behaviour.

## 2. What the paper establishes

- **Growth and structure.** c-axis epitaxial, phase-pure films with a rocking-curve width of 0.08 degrees at all thicknesses, coherent in-plane registry with the substrate in the reciprocal space map, and sub-nanometre surface roughness (A-01, A-03, A-06, A-08); the strain of about -2.55 percent recomputes from the stated lattice parameters (A-02, with the caveat that the film reference value is a DFT result). The Ta4+ fractions of 5.6 to 10.7 percent in Fig. 2(d) match the text and fall with oxygen pressure (A-10, A-11 for the trend).
- **Metallic, low-resistivity transport.** The resistivity and RRR values are shown and the low-temperature resistivity of the 11.4 nm film (3.5e-8 ohm cm) matches the abstract (B-02, B-03, B-06 in the narrower forms stated in the Phase 3 files). Oxygen-deficient growth lowers the resistivity by several orders of magnitude (B-02).
- **Magnetoresistance.** A positive magnetoresistance of about 1220 percent at 2 K and 9 T is shown for one film, the 11.4 nm sample (C-01); the other films reach 180 to 345 percent, so the "tenfold" improvement is 3.5 to 6.7 times (C-02).
- **Hall measurements.** Linear, negative Hall slopes at 100 to 300 K show electron-dominated transport (E-01), and the nonlinear Hall curve at 2 to 20 K shows that more than one channel conducts (E-05, E-06 in that narrower form; B-05 for the extra channels). The same STA/STO phenomenology (an Ohmic interface, a very high RRR, a large MR, a nonlinear Hall effect and a hole-like 2DEG of several thousand cm2/Vs from the same three-carrier model class) was already reported in [28] (F-02; C-002).
- **Methods done well.** The XPS fitting constraints are stated (A-10), the structural data are shown for several thicknesses (A-01, A-06), the HLN curves are fitted to 5 T over a range of temperatures and the fits overlay the data (D-03; the visual agreement does not discriminate between mechanisms), and the comparison with SrNbO3 is correct to the order of magnitude (D-09; C-007).

In short, the paper establishes a good-quality, oxygen-deficient STA film on STO with high conductivity, a large MR and multi-channel conduction at low temperature. It does not establish where the current flows.

## 3. Main problems

### 3.1 Critical

#### 3.1.1 The fitted "WAL" is a classical magnetoresistance (D-01, D-02; consequences in D-05 to D-08, D-11, D-12)

*What is wrong.* In Fig. 5(a) the field-induced change of the 22.3 nm film at 2 K and 5 T is about 5e2 S/um (a three-dimensional conductivity, Fig. 5(a) axis). Against the zero-field conductivity from Table S1 (rho0 = 8.98e-8 ohm cm, about 1.1e3 S/um), that is a change of about 45 percent. As a sheet conductance (multiplying by t = 22.3 nm) it is about 11 S, which is about 9e5 times e^2/(pi h) = 1.23e-5 S. A WAL correction in a 2D conductor is of the order of e^2/(pi h) per coherent channel, with a prefactor alpha of order 1 (P-24; the quantity is plotted in these units in [30] (C-001) and [56] (C-008)). The paper's own fitted prefactor, alpha of about 1e6, is the same discrepancy, and the explanation that it counts "numerous parallel conduction channels" (D-02) cannot hold: 1e6 coherent 2D channels cannot be fitted into 56 unit cells, and the paper also says l_phi exceeds the film thickness.

*Evidence.* Fig. 5(a), Fig. S8, Table S1 (all in the paper); [30] and [56] for the expected scale; [28] (C-002) and [43] (C-004) for the large classical or linear MR of closely related oxide films. The curves in Fig. 5(a) are smooth and quadratic-like from zero field, with no separate low-field cusp, and no angular dependence is shown.

*What would resolve it.* The magnetoconductance below about 0.5 T in units of e^2/h per square after subtracting the classical background, with its dependence on field direction and temperature, and a fit with alpha fixed near its theoretical value.

#### 3.1.2 The Rashba parameter and the "observed spin splitting" are not shown (D-08, D-10, D-11, D-12)

*What is wrong.* alpha_R = hbar^2/(2 m l_SO) is calculated from a spin-orbit length that comes from the fit in 3.1.1; no effective mass, film or temperature is stated. I could reproduce 1.2e-12 eV m only with m = 2.8 m_e (the value borrowed in [30] from SrNbO3) and l_so of about 11.3 nm; the free-electron mass gives 3.4e-12, and the free-electron mass with l_so of 4 nm (the 12 K value in Fig. 5(f)) gives about 9.5e-12, so the value depends on unstated choices by a factor of about 8. The relation is larger by sqrt(2) than the D'yakonov-Perel relation of [56] (C-008), and no test shows that D'yakonov-Perel and not Elliott-Yafet relaxation applies, which matters for a 5d element. The value is of the same size as [30] (8.8e-13 to 1.7e-12 eV m) obtained on insulating LSAT with no STO interface (C-001), so it does not point to the interface (D-11); and no spin splitting is measured, only inferred (D-12). The ranking claim "among the highest" is contradicted by the paper's own Fig. 5(d), in which AlOx/KTO, EuO/KTO, CaZrO3/STO and LAO/STO lie above this work (D-10).

*What would resolve it.* The mass, film and temperature stated; tau_so versus the momentum scattering time; a direct probe (SdH, ARPES or spin pumping); a control on an insulating substrate.

#### 3.1.3 The three-carrier model is inconsistent with the paper's own data (E-07, E-08, E-09; E-12)

*What is wrong.* The fit fixes mu_STA at its room-temperature value (about 25 cm2/Vs), but Fig. S9(b) gives 740 cm2/Vs at 100 K and Table S1 with n = 2e21 cm^-3 implies about 9e4 cm2/Vs at 2 K. I evaluated Eqs. (3, 4) with the paper's inputs: the model sheet conductance is 0.01 to 0.02 S, against a measured t/rho0 of 32 S (11.4 nm film), so the model is 1600 to 3000 times too resistive and cannot describe the sample. The fit used Rxy alone, so nothing enforced the conductance sum that [28] (C-002) writes down. The sign of the interfacial channel (hole-like) is imposed, as in [28] where it is described as a modelling choice, the fitted n_2DEG falls three- to five-fold on cooling (Fig. 6(d)) and the 2DEG carries only about 0.04 to 0.15 percent of the sheet conductance. A mobility of 3000 cm2/Vs from this fit is therefore not a measurement of an interfacial mobility, and its existence as a two-dimensional gas is not shown.

*What would resolve it.* A fit to Rxy and rho_xx with the measured values for the STA channel and the conductance sum enforced, with uncertainties; the same measurement on control samples; quantum oscillations or gating.

#### 3.1.4 No control separates film, interface and substrate; the headline platform claim (F-01)

*What is wrong.* The conclusion that STA/STO is a high-mobility platform with exceptionally strong spin-orbit coupling (F-01) rests on D-08, D-11, D-12, E-08 and E-09. No STA film on an insulating substrate and no bare, equally treated STO substrate is shown, although oxygen-poor growth is known to dope STO and [28] (C-002) found that the same STA on insulating GdScO3 does not show the low resistivity. The abstract presents the hole-like 2DEG, the 3000 cm2/Vs mobility and the multi-channel conduction as new observations without saying that [28] obtained the same phenomenology with the same model, and [30] obtained alpha_R of the same size.

*What would resolve it.* The control samples above; a thickness series of the STO-side conductance; a clear statement of what is new relative to [28] and [30].

### 3.2 Major

- **B-05, parallel conduction channels.** Extra channels beyond the intrinsic STA film are plausible and supported by [28] (C-002), but the split between an interfacial 2DEG and a doped bulk substrate is not shown (Partially Supported, Major).
- **E-03, bulk STA dominates at high temperature.** Electrons dominate at 100 to 300 K, but n times thickness is about 2.3e15 cm^-2 for both the 11.4 nm and the 32.5 nm film, which is at odds with a bulk-doped layer of fixed density (Partially Supported, Major, Low confidence: two films, values read from a plot).
- **E-06, the nonlinear Hall effect means hole and electron channels.** Multi-channel conduction is shown; the hole-like sign is a model choice (Partially Supported, Major).
- **E-10, a mobility an order of magnitude above LAO/STO.** [31] (C-005) reports mobility above 10,000 cm2/Vs for LAO/STO, and [28] says STO 2DEGs reach above 100,000 cm2/Vs (Contradicted, Major).

## 4. Minor and cosmetic points

- A-02: the bulk STA lattice parameter 4.007 A is a DFT value, not a structural measurement.
- A-04: the "critical thickness about 80 nm" is attributed to [30], which reports no such value (it reports instability above 25 nm on LSAT).
- A-05: Fig. S4(b) shows c falling as Td rises; the text says the opposite.
- A-07: a narrow rocking curve does not give a dislocation density, and the substrate width is not shown.
- A-09: the SEM and elemental-map evidence is cited but not supplied.
- B-01: Fig. 3(a) and 3(c) show small low-temperature upturns, contrary to "complete absence".
- B-02: the orders of magnitude in text and caption disagree with Fig. 3(a) (about 4.6 at 2 K, 2.4 at 300 K).
- B-08: the text values A = 5.54e-6 and B = 5.54e-8 are not in Table S1 (A about 1e-4, B 1e-7 to 8e-6); B-09: B T^3 exceeds A T^2 above about 18 K for three films and [42] (C-003) attributes T^2 to electron-phonon scattering.
- C-02: the MR enhancement is 3.5 to 6.7 times, not tenfold, and the 8.3 nm film is the thinnest, not 11.4 nm; C-03: no data or Kohler scaling above 50 K.
- D-05: B_so does not exceed B_phi at 50 K; D-06 and D-07: the exponent and the "exceptional quality" statements depend on fits that do not show WAL.
- E-02, E-04: the density of 2e21 cm^-3 is 13 percent of the theoretical 1.55e22 cm^-3, not in "reasonable agreement"; E-12: the temperature independence of n_2DEG is a three- to five-fold drop.
- E-11: [29] reports 430 cm2/Vs (STA on KTaO3) and [65] over 60,000 cm2/Vs (bulk CaIrO3).
- D-04 (Cannot Evaluate): the LAO/STO field-scale ranges from [55] to [57] could not be checked.
- The pO2 range differs between Sec. II and Sec. III.A, [28] and [37] are the same work, and the film thickness of Figs. 3(a,b) and 6(b) is unstated.

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

- **[28] (= [37]), Zhang et al. (C-002, full text).** Supports the existence of an extra conducting channel and the modelling approach; it reports the same phenomenology and a three-carrier fit, states that the hole-like band is a choice, that the RRR is not a single-slab property, and that STO 2DEGs reach above 100,000 cm2/Vs. The paper under review does not credit it as a precedent in the abstract.
- **[30] Okuma et al. (C-001, full text).** Supports the order of magnitude of alpha_R and the relation used; reports it on insulating LSAT, and contains no 80 nm critical thickness.
- **[59] Okuma et al. (C-007, full text).** Supports the SrNbO3 comparison (D-09).
- **[31] Ohtomo and Hwang (C-005, abstract; erratum C-010 read in full, units label only).** Contradicts the statement that the present mobility is an order of magnitude above LAO/STO (E-10).
- **[42] Coulter et al. (C-003, full text).** Contradicts the electron-electron reading of the T^2 term (B-09).
- **[43] (C-004, abstract), [29] (C-006, abstract), [65] (C-009, abstract), [56] (C-008, full text).** [43] is consistent with the paper's use; [29] and [65] do not support "comparable" (E-11); [56] supports the D'yakonov-Perel relation and test used for D-08, but its quoted field-scale ranges were not extracted (D-04).
- **[45] (Hikami, Larkin, Nagaoka) and [33] (Ali et al.) could not be opened** (publisher access refused); no verdict rests on them.

## 7. Methods

(Details in `05_methods.md`.) Structural and XPS methods are sound as observations (Topics 2 and 3). Gaps: no control sample for the substrate (Topic 1), a resistivity analysis that conflicts with the table and with its own source (Topic 4), a magnetoconductance analysis whose amplitude is far beyond a quantum correction (Topic 5), an alpha_R extraction with unstated inputs (Topic 6), a three-carrier model whose conductance sum fails (Topic 7), no independent second probe for any exceptional claim (Topic 8), no uncertainties and no sample counts (Topic 9), and data on request only (Topic 10). On the 30 checklist items, 28 depart from good practice and 2 cannot be judged from the detail given.

## 8. What would settle the open questions

Most decisive first; the first three are the smallest set that would resolve the Critical findings.

1. The same film grown on an insulating substrate (LSAT or GdScO3) and the bare STO substrate taken through the same growth conditions, measured with the same protocol (resolves 3.1.4, B-05, D-11, E-09).
2. Low-field magnetoconductance in units of e^2/h per square, after subtracting the classical orbital term, with field-direction and temperature dependence and a fit with alpha fixed at its theoretical value (resolves 3.1.1).
3. A re-fit of the Hall data with Rxy and rho_xx together, the measured STA mobility and the conductance sum enforced, with uncertainties (resolves 3.1.3).
4. A statement of mass, film and temperature for alpha_R, the D'yakonov-Perel versus Elliott-Yafet test, and a direct probe of spin splitting (SdH, ARPES or spin pumping) (resolves 3.1.2).
5. Gated or thickness-resolved Hall data, quantum oscillations, or a mobility from a second technique for the interfacial channel.
6. SEM and EDS data, a substrate rocking-curve width, correction of the text values (A, B, c versus Td, pO2 ranges), Hall density versus pO2, and a data and code deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: MR approaching 1200 % at 2 K and 9 T | established (Supported, no severity); Fig. 4(a) shows about 1200 % at 2 K and 9 T for the 11.4 nm film only. |
| D-01: A pronounced WAL effect | not established (Unsupported, Critical); Fitted amplitude is about 1e6 times e^2/(pi h); the signal is classical MR, not a quantum correction. |
| D-08: alpha_R = 1.2e-12 eV m from l_SO | not established (Unsupported, Critical); Built on a non-WAL fit; mass, film, temperature unstated (factor about 8); formula differs by sqrt(2) from DP. |
| D-10: Ranking among the highest for oxide heterointerfaces | contradicted (Contradicted, Critical); Fig. 5(d) shows AlOx/KTO, EuO/KTO, CaZrO3/STO and LAO/STO above this work. |
| D-11: The Rashba parameter is interfacial | not established (Unsupported, Critical); Interface channel carries about 0.1 % of the film's sheet conductance; [30] finds a similar value without STO. |
| D-12: Rashba spin splitting observed | not established (Unsupported, Critical); No spin splitting is measured; only an inferred alpha_R. |
| E-08: Interfacial mobility of about 3000 cm2/Vs | not established (Unsupported, Critical); The 3000 cm2/Vs comes from a constrained Rxy-only fit with inconsistent fixed inputs and no uncertainty. |
| E-09: A hole-like interfacial two-dimensional gas | not established (Unsupported, Critical); Existence, hole sign and two-dimensionality of the interfacial channel are not shown. |
| F-01: STA/STO is a high-mobility platform with exceptionally strong SOC | not established (Unsupported, Critical); Rests on the Rashba and mobility claims, both unsupported; no device property is measured. |

No recommendation in a journal's terms was asked for and none is given.

## Appendix A: Verdict for every claim

Counts: 11 Supported, 17 Partially Supported, 10 Unsupported, 9 Contradicted, 2 Cannot Evaluate; severity: Critical 10, Major 4, Minor 21, Cosmetic 3, none 11.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase-pure c-axis epitaxy from theta-2theta XRD | 1 | Supported | none | Medium |
| A-02 | Compressive strain of about -2.5 % | 1 | Partially Supported | Cosmetic | Medium |
| A-03 | Coherent strain from the reciprocal space map | 1 | Supported | none | Medium |
| A-04 | Fully strained to 56.8 nm; critical thickness 80 nm from [30] | 1 | Partially Supported | Minor | Medium |
| A-05 | Direction of the c-axis change with Td | 1 | Contradicted | Cosmetic | High |
| A-06 | Rocking-curve width of 0.08 degrees | 1 | Supported | none | Medium |
| A-07 | Narrow FWHM taken to mean minimal mosaic spread and dislocation density | 1 | Partially Supported | Minor | Medium |
| A-08 | Sub-nanometre roughness | 1 | Supported | none | Medium |
| A-09 | SEM and elemental homogeneity | 1 | Cannot Evaluate | Minor | High |
| A-10 | Ta4+ fraction from XPS | 1 | Supported | none | Medium |
| A-11 | pO2 controls Ta4+ ratio and carrier density | 2 | Partially Supported | Minor | Medium |
| B-01 | No low-temperature resistivity upturn | 1 | Contradicted | Minor | Medium |
| B-02 | Orders of magnitude of resistivity versus pO2 | 1 | Partially Supported | Cosmetic | High |
| B-03 | RRR values and RRR as a defect metric | 1 | Partially Supported | Minor | High |
| B-04 | Thickness dependence of resistivity and RRR | 1 | Partially Supported | Minor | High |
| B-05 | Parallel conduction channels | 2 | Partially Supported | Major | Medium |
| B-06 | 2 K resistivity near 1e-8 ohm cm | 1 | Partially Supported | Minor | High |
| B-07 | Fermi-liquid form of rho(T) | 1 | Partially Supported | Minor | Medium |
| B-08 | Fit parameters stated in the text | 1 | Contradicted | Minor | High |
| B-09 | Electron-electron scattering dominates | 2 | Contradicted | Minor | High |
| C-01 | MR approaching 1200 % at 2 K and 9 T | 1 | Supported | none | Medium |
| C-02 | Tenfold enhancement and the 'thinnest' film | 1 | Partially Supported | Minor | High |
| C-03 | Parabolic orbital MR above 50 K | 1 | Unsupported | Minor | Medium |
| D-01 | A pronounced WAL effect | 2 | Unsupported | Critical | High |
| D-02 | alpha of 1e6 explained by many parallel channels | 2 | Contradicted | Critical | High |
| D-03 | Quality of the HLN fits | 1 | Supported | none | Medium |
| D-04 | B_SO and B_phi comparable to LAO/STO | 1 | Cannot Evaluate | Minor | Low |
| D-05 | B_SO above B_phi, l_so below l_phi, below 50 K | 1 | Partially Supported | Minor | High |
| D-06 | Dephasing exponent p = 1/2 and electron-electron dephasing | 2 | Partially Supported | Minor | Medium |
| D-07 | l_phi larger than thickness means exceptional quality | 1 | Unsupported | Minor | Medium |
| D-08 | alpha_R = 1.2e-12 eV m from l_SO | 3 | Unsupported | Critical | High |
| D-09 | Comparable to SrNbO3 | 1 | Supported | none | Medium |
| D-10 | Ranking among the highest for oxide heterointerfaces | 2 | Contradicted | Critical | High |
| D-11 | The Rashba parameter is interfacial | 3 | Unsupported | Critical | High |
| D-12 | Rashba spin splitting observed | 3 | Unsupported | Critical | High |
| E-01 | Single-band electron transport at 100 to 300 K | 1 | Supported | none | Medium |
| E-02 | Carrier density 2e21 cm^-3, temperature independent | 1 | Partially Supported | Minor | Medium |
| E-03 | Bulk STA dominates conduction at high temperature | 2 | Partially Supported | Major | Low |
| E-04 | Density consistent with literature and with 1.55e22 | 1 | Unsupported | Minor | Medium |
| E-05 | Nonlinear Hall effect at low temperature | 1 | Supported | none | Medium |
| E-06 | Nonlinear Hall means hole and electron channels | 2 | Partially Supported | Major | Medium |
| E-07 | Constraints make the three-carrier fit unique and physical | 2 | Contradicted | Critical | High |
| E-08 | Interfacial mobility of about 3000 cm2/Vs | 3 | Unsupported | Critical | High |
| E-09 | A hole-like interfacial two-dimensional gas | 3 | Unsupported | Critical | High |
| E-10 | Mobility an order of magnitude above LAO/STO | 2 | Contradicted | Major | High |
| E-11 | Mobility consistent with previous STA reports and other 5d oxides | 1 | Partially Supported | Minor | Medium |
| E-12 | n_2DEG nearly temperature independent | 1 | Contradicted | Minor | Medium |
| F-01 | STA/STO is a high-mobility platform with exceptionally strong SOC | 3 | Unsupported | Critical | High |
| F-02 | STA on STO forms a high-mobility 2DEG via charge transfer | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Okuma, Y. Katayama, F. Kadowaki, Y. Tokumoto, K. Ueno, Large Rashba spin-orbit coupling in metallic SrTaO3 thin films, Appl. Phys. Express (2024) [paper ref. 30] | full_text | confirmed |
| C-002 | J. Zhang et al., Design and Realization of Ohmic and Schottky Interfaces for Oxide Electronics, Small Science (2021/2022) [paper refs. 28 and 37, one work] | full_text | confirmed |
| C-003 | J. Coulter et al., Phys. Rev. Lett. (2026), electron-phonon origin of T^2 resistivity in perovskite oxide metals [paper ref. 42] | full_text | confirmed |
| C-004 | J. Zhang et al., Extremely large magnetoresistance in high-mobility SrNbO3/SrTiO3 heterostructures, Phys. Rev. B 104, L161404 (2021) [paper ref. 43] | abstract | confirmed |
| C-005 | A. Ohtomo, H. Y. Hwang, A high-mobility electron gas at the LaAlO3/SrTiO3 heterointerface, Nature 427, 423 (2004) [paper ref. 31] | abstract | confirmed |
| C-006 | X. Zhang et al., Quasi-two-dimensional electron gas and weak antilocalization at the interface of SrTaO3/KTaO3 heterostructures, Phys. Rev. B 108, 235114 (2023) [paper ref. 29] | abstract | confirmed |
| C-007 | H. Okuma, Y. Katayama, K. Ueno, Large Rashba parameter for 4d strongly correlated perovskite oxide SrNbO3 ultrathin films, Phys. Rev. Materials 8, 015001 (2024) [paper ref. 59] | full_text | confirmed |
| C-008 | A. D. Caviglia et al., Tunable Rashba spin-orbit interaction at oxide interfaces, Phys. Rev. Lett. 104, 126803 (2010) [paper ref. 56] | full_text | confirmed |
| C-009 | J. Fujioka et al., Strong-correlation induced high-mobility electrons in Dirac semimetal of perovskite oxide, Nat. Commun. 10, 362 (2019) [paper ref. 65] | abstract | confirmed |
| C-010 | A. Ohtomo, H. Y. Hwang, Corrigendum: A high-mobility electron gas at the LaAlO3/SrTiO3 heterointerface, Nature (2006) [erratum to paper ref. 31] | full_text | confirmed |

Record checks (first author, year and title) for 47 references with DOIs were run in Phase 1 with the method's script and all matched; those records are not listed above because no claim rests on them.

## Appendix C: Limits of this review

- The review is an AI-assisted draft, run by one agent without sub-agents, and Phase 7 was not run in a fresh context. No person checked it.
- HLN [45], Ali [33] and Lee and Ramakrishnan [58] could not be opened; the HLN formula and the scale of the quantum correction were taken from [30] and [56] and from the paper's own fitted amplitude. No verdict rests on them.
- The [55] to [57] field-scale ranges for LAO/STO were not verified (D-04 is Cannot Evaluate); [55] and [57] were not opened beyond the record check.
- [31], [43], [29] and [65] were read at the abstract level (C-005, C-004, C-006, C-009). Statements about them are limited to what their abstracts say. The full text of [30], [28], [59], [42], [56] was read via the arXiv versions, which may differ from the published articles.
- The erratum to [61] (doi:10.1063/5.0329983) was noticed in the record check and not read; [61] is a background reference for a fitting method and no claim leans on it.
- Values read from figures (B_phi, B_so, n_2DEG, mu_2DEG, MR ratios, RRR by thickness) are approximate readings from the rendered pages and are good to the stated sign and order of magnitude; the sheet-conductance recomputations use Table S1 and the paper's own numbers.
- SEM and EDS data, the film thickness of Figs. 3(a,b) and 6(b), the effective mass, the STO conducting thickness and the fit uncertainties are not in the paper; claims that depend on them are marked accordingly (A-09, D-08, E-07).
- The supplementary material was supplied inside the PDF (pp. 15 to 24); no separate data files or ancillary files exist.
