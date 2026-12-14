# Review of "Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3 /SrTiO3 heterointerface"

| | |
|---|---|
| Paper | arXiv:2612.16445v1 |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-14; no correction, withdrawal or expression of concern) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows SrTaO3 (STA) films, 8 to 57 nm thick, on SrTiO3 (STO) and reports a magnetoresistance of about 1200% at 2 K and 9 T, a hole-like interfacial electron gas of mobility about 3000 cm2/Vs from a three-carrier fit of the Hall effect, and a Rashba parameter of 1.2e-12 eV m from a weak-antilocalization (WAL) fit, "among the highest" for oxide interfaces. The structural and chemical characterisation and the magnetoresistance observation hold. The interface mobility, the WAL attribution and the Rashba parameter do not. The single most important reason: the quantities that carry the headline are outputs of fits to films measured together with a conducting substrate, with no substrate control, and the WAL fit has a prefactor of about 1e6 (a million times the single-layer value) because the field dependence it fits is a classical magnetoresistance of order 45% of the conductance.

**In plain language.** The authors made very thin metallic films on a common oxide crystal and measured how their resistance changes in a magnetic field. The large resistance change is real. They then used mathematical fits to claim a special electron layer at the interface that moves electrons unusually well and has a very strong spin-orbit effect. But the film and the crystal underneath conduct together, the fits make assumptions that the data do not test, one fit has an unphysical parameter, and the paper's own figure shows its spin-orbit value is below several other oxide interfaces. These headline claims are therefore not established.

## 2. What the paper establishes

- Single-phase, c-axis, cube-on-cube epitaxial STA films with narrow rocking curves and smooth surfaces (A-01, A-08), grown with well-documented conditions, and a Ta4+ fraction that rises as growth pressure falls (A-03, A-04), which also matches the Hall carrier density (E-01, E-02; 10.7% of one electron per cell is 1.7e21 cm^-3 against 2e21 measured).
- Very high residual resistivity ratios (up to 3897) and a nominal 2 K resistivity of order 1e-8 to 1e-7 Ohm cm in the best films (B-02, B-04), with no low-temperature upturn (B-08).
- A large positive magnetoresistance, about 1200% at 2 K and 9 T for the 11.4 nm film (C-01).
- A nonlinear Hall response at low temperature, which shows several conduction channels with different mobilities (E-04, in part), and a single-band electron-like Hall signal near room temperature with n about 2e21 cm^-3, mu about 25 cm2/Vs (E-01).
- Charge transfer from STA into STO and a high-mobility metallic interface, as reported in the cited prior work (F-01, C-001).

## 3. Main problems

### 3.1 Critical

**No separation of film, interface and substrate (B-03, E-05 to E-08, D-09, F-02).** Every low-temperature quantity is a property of film plus substrate. The cited prior work (C-001, full text) showed that STA on an insulating substrate has resistivity near 1e-4 Ohm cm and no large RRR, so the high RRR and nominal 1e-8 Ohm cm come from conduction in the oxygen-reduced STO and interface. This paper has no bare-substrate or insulating-substrate control. Evidence: paper Sec. II-III.B; C-001. Resolves: same-cycle bare STO, STA on an insulating substrate.

**The "WAL" fit is not a weak-antilocalization correction (D-01, D-02, D-03).** The fitted Delta sigma at 5 T for the 22.3 nm film is about -5e2 S/µm against sigma0 of 1.1e3 S/µm (Table S1, Fig. 5a), about 45% of the conductance, and in sheet units about 11 S against the 2D WAL scale e^2/(pi h) = 1.2e-5 S, a ratio near 1e6, which is the prefactor alpha the authors report ("alpha ~ 10^6"). The HLN formula is a weak-correction theory; the cited benchmark (C-002) uses a prefactor of order one. The V-shaped cusp is equally produced by classical linear magnetoresistance (C-005). Resolves: weak-field fit of sheet conductance with an independently measured classical background, tilted-field data.

**The Rashba parameter and its attribution (D-08, D-09, D-10).** alpha_R = hbar^2/(2 m l_SO) is quoted without an effective mass (it implies 2.5 to 8 times the electron mass for the l_SO shown), without uncertainty, and from the fit above. By the paper's own Hall fit the interfacial channel carries about 0.05% of the current, and l_SO is almost independent of thickness, so nothing identifies the interface, and no spin splitting is measured (D-10). The value is also not new in magnitude: the prior STA study (C-003) reports 9.9e-13 eV m. Resolves: gate or thickness dependence of l_SO, tau_so against tau_p (as in C-002), spin-resolved probe.

**"Among the highest" is contradicted by Fig. 5d (D-11).** In the paper's own figure, STA/STO (1.2e-3 eV nm) lies below Al/KTO, EuO/KTO, CaZrO3/STO and LaAlO3/STO.

**The interfacial mobility of 3000 cm2/Vs and its hole-like character (E-05, E-06, E-07).** Only R_xy is fitted. Three parameters are fixed, including the STA mobility at its 300 K value (25 cm2/Vs) while the same film has RRR of about 2.9e3, which with constant density implies 9e4 cm2/Vs. The fitted channels have a total sheet conductance of about 0.1 S against 32 S measured, and the paper's own Hall angle at 9 T (R_xy/R_xx = 18) implies an effective mobility near 2e4 cm2/Vs. The sign of the channel is imposed (the cited source says "no physical hole-like pockets" and predicts electrons). The earlier work already fitted 3700 cm2/Vs with this model (C-001). Resolves: joint rho_xx/rho_xy fit with free parameters and uncertainties, gated Hall data.

**The platform conclusion (F-02)** rests on the four claims above.

### 3.2 Major

- **Nonlinear Hall evidence (E-04):** shows multi-channel conduction but not hole-like sign.
- **Parallel conduction and RRR (B-03, B-05):** the 300 K thickness trend is assigned to parallel channels in the same section that says parallel channels are negligible at 300 K (E-03).
- **Fit quality (D-03, D-04):** no residuals, uncertainties or correlations; B_SO > B_phi inherits the fit's status.
- **Mobility comparison with LAO/STO (E-11):** the cited source (C-004) reports above 10,000 cm2/Vs, not an order of magnitude below.

## 4. Minor and cosmetic points

- Contradiction between the text and Fig. S4b on the sign of dc/dTd (A-06); main-text A, B, rho0 do not match Table S1, and A and B share one mantissa (B-06); "five" versus "four" orders (B-01); n_2DEG "nearly temperature-independent" against Fig. 6d (E-09); tenfold MR against 3.5 to 6.7 (C-02).
- T^2 resistivity assigned to e-e scattering, whereas the cited source (C-007) assigns it to electron-phonon scattering (B-07).
- Ohmic contacts asserted without I-V (A-07); no MR above 50 K or Kohler test (C-04).
- Reference [28] and [37] are the same entry; [30] is cited as an SrNbO3 paper but is on SrTaO3 (D-12); thickness labels 41.2 / 44.6 and 8.3 / 8.6 nm differ between sections.
- 80 nm critical thickness attributed to [30] could not be verified (A-02).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Full text was read for [28]/[37] (C-001) and [59] (C-002); both are preprint versions. [28]/[37] supports charge transfer but reports the same STA/STO phenomena (RRR, MR, three-carrier fit, 3700 cm2/Vs) as the present paper presents, with caution about the fit. [59] provides the normalisation and method benchmark against which D-02 and D-08 are judged. For [30], [31], [43], [29], [42] only abstracts were read: [31] contradicts the LAO/STO comparison, [42] contradicts the mechanism assigned to the T^2 law, [43] reports far larger MR in SrNbO3, [29] reports lower mobility on KTaO3, [30] shows prior STA Rashba work. [45] and [58] were not opened.

## 7. Methods

The growth and structural work is sound (Topic 5), the XPS trend is sound (Topic 6), the transport instrumentation is standard, but contacts, excitation, uncertainties and the substrate control are not reported (Topics 1, 2, 7). The Hall and WAL analyses are the weak points (Topics 3, 4). Internal consistency lapses appear in the text-versus-figure details (Topic 8); data are on request only (Topic 9).

## 8. What would settle the open questions

Smallest set resolving the Critical findings (marked *):

1. *Bare STO substrate taken through the same growth cycle, and STA grown on an insulating substrate, measured with the same MR/Hall/WAL protocol.
2. *Joint rho_xx(B), rho_xy(B) fit of the multi-carrier model with free parameters and uncertainties, plus a gated or thickness-resolved Hall series.
3. *WAL fit on sheet conductance at weak fields with an independent classical background; tilted-field and in-plane-field MR; tau_so versus tau_p; effective mass and uncertainty.
4. Spin-resolved or angle-resolved probe of the claimed splitting.
5. Replicate films, RSMs across thickness, and raw data deposition.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: MR about 1200% at 2 K | established |
| D-01: Pronounced WAL | not established |
| D-08: alpha_R = 1.2e-12 eV m | not established |
| D-09: Interfacial Rashba from WAL | not established |
| D-10: Observation of Rashba spin splitting | not established |
| D-11: Among the highest alpha_R for oxide interfaces | contradicted |
| E-04: Hole- and electron-like channels from nonlinear Hall | established in part |
| E-06: mu_2DEG about 3000 cm2/Vs | not established |
| E-07: Hole-like interfacial 2DEG | not established |
| F-02: STA/STO established as high-mobility strong-SOC platform | not established |

No recommendation in a journal's terms is given, as none was requested.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial, high-quality perovskite film | 1 | Supported | none | Medium |
| A-02 | Coherent strain at all thicknesses | 1 | Partially Supported | Minor | Medium |
| A-03 | Ta4+ about 10.7% at best growth | 1 | Supported | none | Medium |
| A-04 | Ta4+ follows growth pressure | 1 | Supported | none | Medium |
| A-05 | pO2 controls Ta4+ ratio and carrier density | 1 | Partially Supported | Minor | High |
| A-06 | c versus Td and pO2 | 1 | Contradicted | Minor | High |
| A-07 | Ohmic Al-wire contacts | 1 | Unsupported | Minor | Medium |
| A-08 | Roughness below 1 nm | 1 | Supported | none | High |
| B-01 | Five-order resistivity drop with pO2 | 1 | Partially Supported | Cosmetic | High |
| B-02 | RRR 31 to 3897 | 1 | Supported | none | High |
| B-03 | RRR measures film defects | 2 | Unsupported | Major | Medium |
| B-04 | Nominal 2 K resistivity about 1e-8 Ohm cm | 2 | Partially Supported | Minor | Medium |
| B-05 | Thickness trend needs parallel channels | 2 | Partially Supported | Major | Medium |
| B-06 | Fermi-liquid fit values | 1 | Contradicted | Minor | High |
| B-07 | T^2 from e-e scattering | 2 | Contradicted | Minor | Medium |
| B-08 | No resistivity upturn | 1 | Supported | none | Medium |
| B-09 | rho(300 K) comparable to Pt | 1 | Partially Supported | Cosmetic | Low |
| C-01 | MR about 1200% at 2 K | 2 | Supported | none | High |
| C-02 | Tenfold MR enhancement | 1 | Partially Supported | Minor | High |
| C-03 | MR consistent with [43] | 1 | Partially Supported | Minor | Medium |
| C-04 | Parabolic MR above 50 K, Kohler | 1 | Unsupported | Minor | High |
| D-01 | Pronounced WAL | 2 | Unsupported | Critical | Medium |
| D-02 | HLN prefactor alpha about 1e6 | 2 | Contradicted | Critical | Medium |
| D-03 | HLN fits accurately | 2 | Partially Supported | Major | Medium |
| D-04 | B_SO exceeds B_phi | 2 | Unsupported | Major | Medium |
| D-05 | l_phi about 35 nm | 2 | Partially Supported | Minor | Medium |
| D-06 | l_phi exponent, e-e dephasing | 2 | Unsupported | Minor | Medium |
| D-07 | l_phi > t shows quality | 1 | Unsupported | Minor | Medium |
| D-08 | alpha_R = 1.2e-12 eV m | 3 | Unsupported | Critical | Medium |
| D-09 | Interfacial Rashba from WAL | 3 | Unsupported | Critical | Medium |
| D-10 | Observation of Rashba spin splitting | 3 | Unsupported | Critical | High |
| D-11 | Among the highest alpha_R for oxide interfaces | 3 | Contradicted | Critical | High |
| D-12 | Comparable to SrNbO3 value | 1 | Partially Supported | Cosmetic | Medium |
| E-01 | Hall at 100-300 K, n and mu | 1 | Supported | none | High |
| E-02 | n agrees with one electron per cell | 1 | Partially Supported | Minor | High |
| E-03 | Bulk STA dominates at high T | 1 | Partially Supported | Minor | Medium |
| E-04 | Hole- and electron-like channels from nonlinear Hall | 2 | Partially Supported | Major | Medium |
| E-05 | Three-carrier fit unique and meaningful | 2 | Unsupported | Critical | High |
| E-06 | mu_2DEG about 3000 cm2/Vs | 3 | Unsupported | Critical | Medium |
| E-07 | Hole-like interfacial 2DEG | 3 | Unsupported | Critical | Medium |
| E-08 | n_STO about 1e16 cm^-3 | 1 | Partially Supported | Minor | Medium |
| E-09 | n_2DEG nearly T-independent | 1 | Contradicted | Minor | High |
| E-10 | Mobility consistent with earlier STA | 1 | Partially Supported | Minor | Medium |
| E-11 | Mobility 10x LAO/STO | 2 | Contradicted | Major | Medium |
| F-01 | STA/STO forms a 2DEG [28] | 1 | Supported | none | Medium |
| F-02 | STA/STO established as high-mobility strong-SOC platform | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Zhang et al., Design and realization of ohmic and Schottky interfaces for oxide electronics (ref. [28]/[37]) | full_text (arXiv preprint) | confirmed |
| C-002 | H. Okuma et al., Large Rashba parameter for 4d strongly correlated perovskite oxide SrNbO3 ultrathin films (ref. [59]) | full_text (arXiv preprint) | confirmed |
| C-003 | H. Okuma et al., Large Rashba spin-orbit coupling in metallic SrTaO3 thin films (ref. [30]) | abstract | confirmed |
| C-004 | A. Ohtomo and H. Y. Hwang, A high-mobility electron gas at the LaAlO3/SrTiO3 heterointerface (ref. [31]) | abstract | confirmed |
| C-005 | J. Zhang et al., Extremely large magnetoresistance in high-mobility SrNbO3/SrTiO3 heterostructures (ref. [43]) | abstract | confirmed |
| C-006 | X. Zhang et al., Quasi-two-dimensional electron gas and weak antilocalization at the interface of SrTaO3/KTaO3 heterostructures (ref. [29]) | abstract | confirmed |
| C-007 | J. Coulter et al., Electron-phonon origins of unconventional resistivity in moderately correlated perovskite oxides (ref. [42]) | abstract | confirmed |
| C-008 | D. Oka et al., Intrinsic high electrical conductivity of stoichiometric SrNbO3 epitaxial thin films (ref. [41]) | abstract | confirmed |
| C-009 | S. Hikami, A. I. Larkin and Y. Nagaoka, Spin-orbit interaction and magnetoresistance in the two-dimensional random system (ref. [45]) | metadata | unverified |
| C-010 | P. A. Lee and T. V. Ramakrishnan, Disordered electronic systems (ref. [58]) | abstract | unverified |

## Appendix C: Limits of this review

- Full text could not be opened for [30], [31], [43], [29], [42], [41] (publisher paywalls or proxy blocks); abstracts only. [45] and [58] were not opened; the HLN validity conditions and the lφ exponent are therefore not checked against their sources.
- The arXiv preprint versions of [28] and [59] were read, not the published versions.
- Raw data were not available; read-offs from figures (for example Delta sigma, R_xy(9 T), RRR, n_2DEG) are approximate, to about 10%.
- Substrate thickness and the conducting thickness of the substrate were assumed (0.5 mm upper bound) in the sheet-conductance check (E-05).
- No sub-agents were available; all phases were run in a single agent, and Phase 7 was not run in a fresh context.
- Reference records not checked: those listed as not checked in `01_checklist_and_references.md`.
