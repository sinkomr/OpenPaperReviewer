# Review of "Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3/SrTiO3 heterointerface"

| | |
|---|---|
| Paper | arXiv:2612.16445, version v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da, modified: technique and claim checklist cards removed for an ablation test) |
| Model | Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows epitaxial SrTaO3 (STA) films on SrTiO3 (STO) by pulsed laser deposition in low oxygen pressure and reports a 1200 % magnetoresistance at 2 K, a hole-like interfacial two-dimensional gas with mobility ~3000 cm2/Vs from a three-carrier Hall fit, and a weak-antilocalization (WAL) analysis giving a Rashba parameter alphaR ~1.2e-12 eV m, "ranking among the highest reported for oxide heterointerfaces". The measurements themselves hold: the films are phase-pure and coherently strained (A-01, A-02), the large MR and the sharp low-field cusp are real (C-01, C-05), and the high-temperature Hall data are clean (E-01, E-02). The interpretations do not. The WAL fit needs a prefactor of ~1e6 times the quantum correction one channel can give, so the cusp is not a WAL correction (C-06, C-07); alphaR cannot be reproduced from the stated inputs and no spin-relaxation mechanism test is made (D-01, D-02); the paper's own Fig. 5(d) places four oxide systems above this value (D-05); and the three-carrier fit uses fixed parameters that the paper's own data contradict and gives a zero-field conductance 20-300 times below the measured one (E-06, E-09). The single most important reason is that the films are grown on STO at low oxygen pressure, near the conditions known to reduce STO substrates, the paper's own model includes an oxygen-deficient substrate channel, and no insulating-substrate or bare-substrate control separates the film, the interface and the substrate (Topic 1).

**In plain language.** The authors made very thin, well-ordered crystal films and measured how their electrical resistance changes in a magnetic field. The measurements are real and some are striking. But the numbers they use to claim a strong "spin-orbit" effect at the interface come from a model applied far outside its range: the effect they fit is about a million times bigger than that model allows. The substrate itself can become conducting under these growth conditions, and the paper has no test that rules this out.

## 2. What the paper establishes

- **Phase-pure, coherently strained films (A-01, A-02, A-04).** theta-2theta scans show only (00l) reflections over 10-80 deg (Fig. 1(a), Fig. S3); the RSM puts the film at the substrate Qx (Fig. 1(e)); c falls monotonically with pO2 (Fig. S4(d)). Narrow rocking curves (0.08 deg) are shown across the thickness series (Fig. 1(c,f)).
- **Ta valence trend (A-11).** The Ta4+ fraction from Ta 4f XPS falls from 10.7 to 5.6 % as pO2 rises (Fig. 2(d)), at Medium confidence given three points without uncertainty.
- **Zero-field transport as measured (B-03, B-05, B-07).** RRR from 31 to 3897 is read correctly from Fig. 3; the nominal (thickness-normalized) rho(2 K) of 3e-8 to 1.5e-7 Ohm cm is read correctly (Fig. 3(c), Table S1) and is of the kind [28] reports for STA/STO; and the paper itself recognizes that parallel conduction channels must be included (Sec. III.B p. 5), which is the correct reading of the thickness trend.
- **Large MR and a low-field cusp (C-01, C-05, C-08).** MR approaches 1200 % at 2 K and 9 T in the 11.4 nm film (Fig. 4(a)); a sharp positive cusp is present at low field at 2-50 K; and the fitted curves do match the data.
- **High-temperature Hall (E-01, E-02, E-07).** Linear negative R_xy at 100-300 K with a temperature-independent n ~2e21 cm^-3 (Fig. 6(b), Fig. S9), and a non-linear R_xy at 2-20 K that Eq. 3 reproduces.
- **Sound framing (F-01, D-04).** STA on STO forming a conducting interface by charge transfer is what [28] reports; the SNO alphaR ~1e-12 eV m comparison is correct [C-003].
- **Methods done well.** Raw MR, magnetoconductance and R_xy curves are shown alongside fits (P-10); thickness, pO2 and Td series are given; symmetrization is stated; the paper names the oxygen-deficient substrate as a conduction channel rather than ignoring it.

## 3. Main problems

### 3.1 Critical

**3.1.1 The low-field cusp is not a weak-antilocalization correction (C-06, C-07; blocks C-09, C-11, D-03).** The paper fits HLN with a prefactor alpha ~1e6 (Sec. III.B p. 8). HLN describes a quantum correction of order e^2/(pi h) = 1.23e-5 S per phase-coherent 2D channel [C-010]; at LaAlO3/SrTiO3 the corrections are -1.2 to +0.4 in those units [C-004], and in STA on insulating LSAT the coefficient is "of the order of the quantum conductance" [C-001]. Fig. 5(a) shows Delta sigma ~ -5e8 S/m at 5 T and 2 K for the 22.3 nm film, a 45 % change of the zero-field conductivity, equal to the classical MR of Fig. 4(b); as a sheet conductance it is 11 S, 9e5 times e^2/(pi h). The film is 55 unit cells thick and its fitted l_phi exceeds the thickness, so it cannot contain ~1e6 independent channels (C-07). The fits also run to 5 T, outside the diffusive regime (Topic 4). What would resolve it: magnetoconductance per sheet in units of e^2/(pi h) after the classical background is removed, fitted with alpha of order one at fields well below the transport field, plus the in-plane-field MR.

**3.1.2 The Rashba parameter is not established (D-01, D-02, D-03, F-03).** With m = m_e, the stated l_so (4-12 nm, Fig. 5(f)) gives alphaR = 3.3-9.5e-12 eV m; the quoted 1.2e-12 needs an unstated m* of ~2.7-7.9 m_e (Sec. III.B p. 9). No test of D'yakonov-Perel against Elliott-Yafet relaxation is made, although that is how alphaR is established at LaAlO3/STO [C-004] and in SNO films [C-003]. No uncertainty is given. Since l_so itself comes from the fit rejected in 3.1.1, D-03 ("giant Rashba spin splitting at the interface", title) and the platform claim F-03 inherit both problems. What would resolve it: m* and l_so stated, tau_so against tau_p across the thickness series, an uncertainty, and ideally an independent measure of the splitting (SdH beating, ARPES).

**3.1.3 The ranking claim contradicts the paper's own comparison (D-05).** Fig. 5(d), read on its log axis, shows Al/KTO, EuO/KTO, CaZrO3/STO and LaAlO3/STO above this work; CaZrO3/STO is "about 12-15 × 10-12 eV*m" [C-006], ten times higher. Oxide heterointerfaces span 1e-12 to 1e-11 eV m [C-003]. The value ranks fifth of seven oxides in the paper's own figure. A related Major point: STA films on LSAT already reached 1.7e-12 eV m [C-001], so "exceeds values reported in other metallic oxide thin films" (D-06) does not hold either. What would resolve it: a ranking stated against Fig. 5(d) and [30].

**3.1.4 The hole-like 2DEG with mu ~3000 cm2/Vs is inconsistent with the paper's own data (E-06, E-09; Major: E-05, E-08).** The three-carrier fit fixes n_STA and mu_STA at their room-temperature values and mu_STO at 1000 cm2/Vs (Sec. III.B p. 10). Fig. S9(b) shows the single-band mobility rising 30-40 times from 300 to 100 K, so the room-temperature mu_STA is not valid at 2-20 K (E-06). The fitted parameter set gives a zero-field conductance 20-300 times smaller than the measured 32 S of the 11.4 nm film, and the Hall angle at 9 T (tan theta ~18 from Fig. 6(a), Fig. 4(a) and Table S1) requires a mobility of at least ~2e4 cm2/Vs, above the fitted maximum (E-09). A channel of order 1e4 cm2/Vs is what reduced STO gives at low temperature [C-008] and what [28] estimated from its MR [C-002]. The hole sign is assigned by elimination; [28] itself called its hole-like band present "despite no physical hole-like pockets" and its fit "semi-qualitative" [C-002]. What would resolve it: a joint fit of rho_xx(B) and rho_xy(B) with all parameters free and reported with uncertainties, and the same growth on an insulating substrate.

### 3.2 Major

**3.2.1 Substrate conduction is neither excluded nor measured (E-04, E-08; context for 3.1.1-3.1.4).** Growth at pO2 = 3e-5 Torr (4e-5 mbar) and 750 C without an oxygen post-anneal is within a factor of four of the pressure below which STO substrates were found to carry high-mobility 3D conduction through oxygen vacancies, whatever oxide is grown (below ~1e-5 mbar) [C-011, C-012]; the paper's own Eq. 4 includes an "oxygen-deficient STO substrate" channel. Comparable STA studies used insulating GdScO3 or LSAT for this reason [C-002, C-001]; [28] found that STA on GdScO3 has an RRR near 1, so the RRR ~10,000 on STO is not a film property. Here, E-04 (STA dominates at 100-300 K) holds only near 300 K: the 100 K single-band mobility already exceeds what an 11.4 nm STA film can carry (Fig. S9). n_STO (E-08) is a fit output with undefined depth and units. What would resolve it: the same film on an insulating substrate and a bare STO substrate through the same growth, both measured.

**3.2.2 Partial characterization of the interface channel (E-05).** Non-linear Hall shows at least two channels and a hole-sign contribution (Fig. 6(a)); it does not show that holes, or a 2D channel, carry it. Gate- or angle-dependent Hall, or a mobility-spectrum analysis, would settle it.

**3.2.3 Mobility comparison with LaAlO3/SrTiO3 (E-12).** The paper calls ~3000 cm2/Vs "an order of magnitude" above LAO/STO; the cited benchmark reports "extremely high carrier mobility exceeding 10,000 cm2 V-1 s-1" [C-005], a value later traced to substrate oxygen vacancies [C-011]. Medium confidence, as a different LAO/STO benchmark may have been intended.

## 4. Minor and cosmetic points

- A-03: the strain of -2.5 % uses a bulk a = 4.007 A from a calculation [33] cited as "previous structural studies"; with a measured relaxed STA a ~4.05 A [C-001] the strain is ~-3.6 %. The bulk value [33] was reached only as a record (C-015, unverified).
- A-05: the main text says c decreases as Td decreases; Fig. S4(b) and its caption show the opposite.
- A-06: "improved stoichiometry at reduced oxygen pressure" conflicts with the higher Ta4+ fraction (more oxygen deficiency) at low pO2.
- A-07: no ~80 nm critical thickness appears in [30], whose STA films on LSAT were relaxed [C-001].
- A-08 (cosmetic): the rocking width 0.08 deg is called comparable to [30], whose widths are 0.5-2 deg [C-001]; the comparison understates the present result.
- A-09: SEM and elemental maps are described but not shown; only AFM is given.
- A-10: the XPS survey is not quantified, and ~90 % Ta5+ is not what nominal SrTaO3 (Ta4+) implies; "confirms stoichiometric" is not shown.
- A-12: carrier density is not measured as a function of pO2, so "precise control of carrier density" is not shown.
- B-01: "no upturns in all films": the 3e-4 Torr film shows a slight upturn below ~8 K in Fig. 3(a).
- B-02 (cosmetic): "five orders of magnitude" is ~4.7 orders at 2 K and ~2.4 at 300 K.
- B-04: RRR ~3900 as a film-quality figure is contradicted by [28]'s GdScO3 control [C-002].
- B-06: the thickness trend is non-monotonic (rises again at 8.3 nm), single film per thickness.
- B-08: the main-text Fermi-liquid parameters do not describe any film in Table S1, and Table S1 parameters fail to reproduce the rho(250 K) plotted in Fig. S7 for three of six films.
- B-09: A and B have different units; with Table S1 values the T^3 term dominates above ~18 K, contradicting "dominant T^2".
- C-02: the "tenfold" enhancement in the "thinnest" film: the 11.4 nm film is not the thinnest (8.3 nm exists), and the ratio to thicker films is 3.6-6.9.
- C-03: the MR is the same kind as in [43] but 30-100 times smaller, and [43] has no STA data [C-009].
- C-04: "parabolic, Kohler-like MR above 50 K" is stated without a Kohler plot.
- C-10: l_phi longer than the thickness says nothing specific about structural quality.
- E-03: no cited source reports n for STA/STO; [29] is STA/KTO [C-007].
- E-10: n_2DEG falls 3-5 times from 20 to 2 K, not "nearly temperature-independent" (Fig. 6(d)).
- E-11: [29] reports at most 430 cm2/Vs and [65] is bulk CaIrO3; neither matches ~3000 cm2/Vs in STA [C-007, C-013].
- F-02: [30] concerns STA on LSAT, not the STA/STO interface.
- References [28] and [37] are the same work; no uncertainty is given on any fitted quantity (Topic 7).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Eleven references were read in Phase 4 (`04_references/`).

- Support their use: [59] Okuma PRM (SNO alphaR, DP test) [C-003]; [56] Caviglia (field ranges at LAO/STO) [C-004]; [49] Kwon (the value plotted for CaZrO3/STO) [C-006]; [63] Spinelli (n range of reduced STO) [C-008].
- Support in part: [28]=[37] J. Zhang, Small Science, supports the charge transfer and the multi-carrier framework but its GdScO3 control contradicts the RRR-as-quality reading, and it calls the hole-like assignment semi-qualitative [C-002]; [45] HLN (abstract only) [C-010]; [43] J. Zhang PRB (no STA data; much larger, mobility-driven MR) [C-009].
- Do not support: [30] Okuma APEX: no 80 nm critical thickness, rocking widths ten times broader, STA on LSAT, and its alphaR up to 1.7e-12 eV m contradicts D-06 [C-001]; [29] X. Zhang PRB: STA/KTO with at most 430 cm2/Vs [C-007].
- Contradicts: [31] Ohtomo and Hwang: LAO/STO mobility above 10,000 cm2/Vs [C-005].
- Could not access: [62] Reagor and Butko: the abstract gives no mobility value [C-014].
- Two relevant works not cited by the paper were read: Herranz et al. 2007 [C-011] and Kalabukhov et al. 2007 [C-012], both on substrate oxygen vacancies in low-pO2 growth on STO.

## 7. Methods

- **Topic 1, growth and substrate (gap).** No insulating-substrate or bare-substrate control; all low-temperature transport may include reduced STO.
- **Topic 2, structure and composition (sound for phase and strain; gaps in composition).** XRD, RSM and AFM support A-01 and A-02; composition is not quantified; SEM/EDS not shown.
- **Topic 3, zero-field transport (gap).** Thickness normalization assumes the film carries the current; Table S1 and the main text disagree.
- **Topic 4, WAL (gap, decisive).** alpha ~1e6, fits to 5 T, mean free path longer than l_so and l_phi.
- **Topic 5, alphaR (gap).** m* unstated; no mechanism test; no uncertainty.
- **Topic 6, multi-carrier Hall (gap).** Fixed parameters invalid at fit temperature; rho_xx not used as a constraint.
- **Topic 7, uncertainty and replication (gap).** No uncertainties; one film per condition; selection of films for analysis not explained. The series design is a strength.
- **Topic 8, availability (gap).** Data on request; no code; the fit parameters needed to recompute D-01 and E-09 are not given.

## 8. What would settle the open questions

1. **(Smallest set for the Critical findings, with 2 and 3.)** The same STA growth on an insulating substrate (GdScO3, LSAT or DyScO3) and a bare STO substrate taken through the same growth, both with rho(T), MR and Hall to 2 K and 9 T (Topic 1; C-06, E-09, F-03).
2. **(Smallest set.)** Magnetoconductance per sheet in units of e^2/(pi h), classical background removed, HLN with alpha of order one at fields below the transport field, plus in-plane-field MR (C-06, C-07).
3. **(Smallest set.)** A joint fit of rho_xx(B) and rho_xy(B) with all parameters free and their uncertainties, or a mobility-spectrum analysis (E-06, E-09).
4. m* and l_so stated, tau_so vs tau_p across the thickness series, and an uncertainty on alphaR (D-01, D-02).
5. The ranking restated against Fig. 5(d) and [30] (D-05, D-06).
6. Corrected Table S1, A-05 sentence and comparators [29], [30], [31], [65] (B-08, A-05, A-07, E-11, E-12).
7. Data and fit code deposited (Topic 8).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: films coherently strained (RSM) | established |
| C-01: MR approaching 1200 % at 2 K, 9 T | established |
| C-05: pronounced low-field MR cusp | established |
| C-06: the cusp is a weak-antilocalization effect | contradicted |
| D-01: alphaR ~1.2e-12 eV m | not established |
| D-03: giant Rashba spin splitting at the interface | not established |
| D-05: alphaR ranks among the highest for oxide heterointerfaces | contradicted |
| E-05: non-linear Hall shows coexisting hole- and electron-like carriers | established in part |
| E-09: hole-like interfacial 2DEG with mobility ~3000 cm2/Vs | contradicted |
| F-03: STA/STO as a high-mobility, strong-SOC platform | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase-pure c-axis growth | 1 | Supported | none | High |
| A-02 | Coherent strain from the RSM | 1 | Supported | none | Medium |
| A-03 | Strain value and expanded c | 1 | Partially Supported | Minor | Medium |
| A-04 | c falls with increasing pO2 | 1 | Supported | none | High |
| A-05 | Direction of the Td trend | 1 | Contradicted | Minor | High |
| A-06 | c trends reflect better stoichiometry at low pO2 | 1 | Unsupported | Minor | Medium |
| A-07 | Critical thickness ~80 nm from [30] | 1 | Unsupported | Minor | High |
| A-08 | Rocking-curve width "comparable to best values" in [30] | 1 | Partially Supported | Cosmetic | High |
| A-09 | Smooth, pinhole-free, homogeneous films | 1 | Partially Supported | Minor | High |
| A-10 | XPS survey "confirms stoichiometric" STA | 1 | Unsupported | Minor | High |
| A-11 | Ta4+ fraction falls with pO2 | 1 | Supported | none | Medium |
| A-12 | pO2 as a precise control of carrier density | 1 | Unsupported | Minor | High |
| B-01 | Monotonic metallic rho(T) in all films, no upturns | 1 | Contradicted | Minor | Medium |
| B-02 | "Five-order-of-magnitude" reduction with pO2 | 1 | Partially Supported | Cosmetic | High |
| B-03 | RRR from 31 to 3897 | 1 | Supported | none | High |
| B-04 | High RRR as a film-quality figure | 2 | Contradicted | Minor | High |
| B-05 | Nominal rho(2 K) ~1e-8 Ohm cm | 1 | Supported | none | High |
| B-06 | Resistivity falls with decreasing thickness | 1 | Partially Supported | Minor | High |
| B-07 | Parallel conduction channels must be included | 2 | Supported | none | High |
| B-08 | Fermi-liquid parameters | 1 | Contradicted | Minor | High |
| B-09 | "B orders of magnitude smaller than A", so T^2 dominates | 1 | Contradicted | Minor | High |
| C-01 | MR approaching 1200 % at 2 K, 9 T | 2 | Supported | none | High |
| C-02 | "Tenfold" enhancement in the "thinnest" film | 1 | Partially Supported | Minor | High |
| C-03 | MR "consistent with" STA and SNO literature [43] | 1 | Partially Supported | Minor | Medium |
| C-04 | Parabolic, Kohler-like MR above 50 K | 1 | Unsupported | Minor | High |
| C-05 | Low-field cusp | 1 | Supported | none | High |
| C-06 | The cusp is a weak-antilocalization effect | 2 | Contradicted | Critical | High |
| C-07 | alpha ~10^6 from "numerous parallel channels" | 3 | Contradicted | Critical | High |
| C-08 | The fits match the data | 1 | Supported | none | High |
| C-09 | B_SO > B_phi below 50 K, so spin-orbit scattering dominates | 1 | Unsupported | Minor | High |
| C-10 | l_phi > thickness confirms exceptional film quality | 1 | Unsupported | Minor | High |
| C-11 | l_phi ∝ T^-1/2 implies electron-electron dephasing | 1 | Unsupported | Minor | High |
| D-01 | alphaR ~1.2e-12 eV m | 2 | Unsupported | Critical | High |
| D-02 | The relation alphaR = hbar^2/(2 m l_SO) | 2 | Unsupported | Critical | High |
| D-03 | Giant Rashba spin splitting at the interface (title) | 2 | Unsupported | Critical | High |
| D-04 | SNO alphaR = 1.0e-12 eV m [30, 59] | 1 | Supported | none | High |
| D-05 | "Ranking among the highest reported for oxide heterointerfaces" | 2 | Contradicted | Critical | High |
| D-06 | alphaR exceeds other metallic oxide films | 2 | Contradicted | Major | High |
| E-01 | Linear negative Hall at 100-300 K | 1 | Supported | none | High |
| E-02 | n ~2e21 cm^-3, temperature-independent | 1 | Supported | none | High |
| E-03 | n consistent with STA/STO literature and with 1.55e22 cm^-3 | 1 | Unsupported | Minor | High |
| E-04 | At 100-300 K conduction is dominated by the STA layer | 2 | Partially Supported | Major | Medium |
| E-05 | Non-linear Hall shows coexisting hole- and electron-like carriers | 2 | Partially Supported | Major | High |
| E-06 | Fixed parameters of the three-carrier fit | 2 | Contradicted | Critical | High |
| E-07 | Eq. 3 reproduces R_xy | 1 | Supported | none | High |
| E-08 | n_STO ~1e16 cm^-3 | 2 | Unsupported | Major | High |
| E-09 | Hole-like interfacial 2DEG with mobility ~3000 cm2/Vs | 3 | Contradicted | Critical | Medium |
| E-10 | n_2DEG nearly temperature-independent | 1 | Contradicted | Minor | High |
| E-11 | Mobility "consistent with" STA and 5d oxide reports [29, 65] | 1 | Partially Supported | Minor | High |
| E-12 | Mobility an order of magnitude above LAO/STO | 2 | Contradicted | Major | Medium |
| F-01 | STA on STO forms a high-mobility 2DEG by charge transfer [28] | 1 | Supported | none | High |
| F-02 | Rashba quantification of STA/STO reported in few studies [30] | 1 | Partially Supported | Minor | High |
| F-03 | STA/STO as a high-mobility, strong-SOC platform | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Okuma et al., Appl. Phys. Express 17, 093001 (2024) [30] | full_text | confirmed |
| C-002 | J. Zhang et al., Small Science 2, 2100087 (2021) [28]=[37] | full_text | confirmed |
| C-003 | Okuma, Katayama, Ueno, Phys. Rev. Mater. 8, 015001 (2024) [59] | full_text | confirmed |
| C-004 | Caviglia et al., Phys. Rev. Lett. 104, 126803 (2010) [56] | full_text | confirmed |
| C-005 | Ohtomo and Hwang, Nature 427, 423 (2004) [31] | abstract | confirmed |
| C-006 | Kwon et al., Sci. Rep. 13 (2023) [49] | abstract | confirmed |
| C-007 | X. Zhang et al., Phys. Rev. B 108, 235114 (2023) [29] | abstract | confirmed |
| C-008 | Spinelli et al., Phys. Rev. B 81, 155110 (2010) [63] | abstract | confirmed |
| C-009 | J. Zhang et al., Phys. Rev. B 104, L161404 (2021) [43] | abstract | confirmed |
| C-010 | Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 63, 707 (1980) [45] | abstract | confirmed |
| C-011 | Herranz et al., Phys. Rev. Lett. 98, 216803 (2007) (not cited by the paper) | full_text | confirmed |
| C-012 | Kalabukhov et al., Phys. Rev. B 75, 121404 (2007) (not cited by the paper) | abstract | confirmed |
| C-013 | Fujioka et al., Nat. Commun. 10 (2019) [65] | abstract | confirmed |
| C-014 | Reagor and Butko, Nat. Mater. 4, 593 (2005) [62] | abstract | confirmed |
| C-015 | Ali et al., Mater. Chem. Phys. 162, 308 (2015) [33] | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary items referred to but absent: SEM images and elemental maps; three-carrier fit parameters with uncertainties; HLN fit parameters (alpha, D) for each curve; the effective mass used for alphaR. Raw data are available only on request.
- Values read from figures (Fig. 3, 5(b-d), 6) are approximate, read from rendered pages, and are marked as such in the claim blocks.
- References read at abstract level only: [31], [49], [29], [63], [43], [45], [62], [65], and Kalabukhov 2007; the publisher full texts were not reachable (IOP, Wiley, OUP and OSTI hosts blocked; others paywalled). [33] (C-015) was reached only as a record; A-03 rests mainly on C-001 and the paper itself.
- References not read beyond the Crossref record check in Phase 1: all others; [39], [40] and [44] were not record-checked.
- The run used a modified method (technique cards removed); ad hoc checklist items P-24 to P-28 stand in for WAL and multi-carrier Hall cards.
- The whole method ran in a single agent; Phase 7 was not done in a fresh context.
