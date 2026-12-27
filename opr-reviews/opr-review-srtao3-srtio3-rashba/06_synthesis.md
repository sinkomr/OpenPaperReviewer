# Review of "Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3/SrTiO3 heterointerface"

| | |
|---|---|
| Paper | arXiv:2612.16445, v1 (10 Dec 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows SrTaO3 (STA) films on SrTiO3 (STO) and reports coherent strain, oxygen-pressure control of Ta valence, magnetoresistance up to ~1200 %, a non-linear Hall effect fitted with a hole-like interfacial 2DEG of mobility ~3000 cm²/Vs, and a Rashba parameter αR ≈ 1.2×10⁻¹² eV m from weak-antilocalization fits. The structural characterization, the MR values and the presence of an opposite-sign (hole-like) Hall contribution hold. The headline spin-orbit and 2DEG results do not. The paper's own numbers show the conducting channel does not scale with film thickness, so a reduced substrate or interface likely dominates transport, and no control separates the layers. The weak-antilocalization fit needs a prefactor of ~10⁶, so it describes classical magnetoresistance, not a quantum correction; αR also rests on an unstated mass. The three-carrier Hall fit cannot reproduce the measured zero-field conductance. The "among the highest" ranking is contradicted by the paper's own Fig. 5(d) and by a prior STA measurement [30].

**In plain language.** The authors grew a thin metallic oxide layer on a common crystal substrate and measured how electricity flows through it in a magnetic field. The films are well made and the electrical effects are real. But the measurements look like the current mostly flows through the substrate, which loses oxygen during growth, rather than through the film or a thin layer at the junction. The analysis that yields the headline "giant spin-orbit coupling" number uses a formula far outside the range where it applies, so that number is not established.

## 2. What the paper establishes

- **Film growth and structure.** The films are c-axis oriented and phase-pure by XRD with φ-scans and an RSM (A-02); the mapped film is coherently strained to STO (A-03); c does not change with thickness (A-04, partly); rocking-curve widths are ~0.08° (A-06); surfaces are sub-nm smooth (A-10). Growth parameters are reported in useful detail (Topic 5).
- **Valence trend.** The surface Ta4+ fraction rises from ~5.6 to ~10.7 % as pO2 falls (A-12, A-13), and c rises with falling pO2 (A-07).
- **Transport observations.** Growth at 3×10⁻⁵ Torr gives a highly conducting stack with a nominal RRR ≈ 3897 and a nominal 2 K resistivity ~10⁻⁸ Ω cm (B-03, B-06), in line with [37]. The paper correctly concludes that parallel channels must be included (B-08). The 11.4-nm sample shows MR ≈ 1200 % at 2 K, 9 T (C-01), with a sharp low-field cusp (C-05). Hall traces are linear and electron-like at 100-300 K (D-01, D-05), and at 2-20 K the low-field Hall slope is smaller than the high-field slope, which requires an opposite-sign (hole-like) contribution (D-06).
- **Imported claims.** STA/STO forms an ohmic, charge-transfer interface [28] (E-04); few prior studies quantified STA Rashba coupling [30] (E-03).

## 3. Main problems

### 3.1 Critical

**C1. The low-field magnetoresistance is not shown to be weak antilocalization, so αR is not established (C-06, C-07, C-15; E-01, E-02).**
The HLN fit requires a prefactor α ≈ 10⁶ (p. 8). With e²/πh = 1.23×10⁻⁵ S, the fitted correction is ≈12 S per square in amplitude; at 2 K and 5 T the fitted Δσ for the 22.3-nm film is ≈ −11 S against a total sheet conductance of ≈25 S (Fig. 5(a); Table S1). A quantum interference correction is of order e²/h per coherent layer, so a 45 % change in conductance is classical magnetoresistance, which the low-field cusp of a multi-carrier stack with very high-mobility carriers also produces (Section 3.2, M2). The claim that α ~10⁶ is "commonly observed" has no source; an earlier STA study fitted WAL in units of e²/πh [C-001]. On top of this, αR = ħ²/(2m lso) uses an unstated mass: lso ≈ 11-12 nm at 2 K (Fig. 5(f)) gives ≈3.3×10⁻¹² eV m with m = m₀, and the quoted 1.2×10⁻¹² needs m ≈ 2.8 m₀, the SrNbO3 value used by [30]. No D'yakonov-Perel vs Elliott-Yafet test (τso against τ) is made, as is standard for a Rashba attribution [C-003, C-005], and nothing places the spin-orbit scattering at the interface; [30] reported a comparable αR from STA on an insulating substrate with no interface conduction [C-001].
*What would resolve it:* magnetoconductance of STA on an insulating substrate (or with substrate conduction excluded) fitted with a physical prefactor; subtraction of the classical multi-carrier MR computed from the Hall parameters; field-angle dependence; τso against τ across thickness; the mass and lso used, with uncertainties.

**C2. The headline conclusions (E-01, E-02).** "Giant Rashba spin splitting and ultra-high carrier mobility in epitaxial SrTaO3 thin films" and "exceptionally strong spin-orbit coupling" depend on C1 and on the Hall analysis (M1-M3). No spin splitting is measured directly.

**C3. Headline statements on the 2DEG and on the comparisons with prior work (D-07, D-11, C-16, D-13).** The abstract's "hole-like interfacial two-dimensional gas" with mobility "∼ 3000 cm2 V−1 s−1", the ranking of αR "among the highest reported for oxide heterointerfaces", and the conclusion that the interfacial mobility is "an order of magnitude higher" than LAO/STO are headline statements that do not stand as written, so each is rated Critical. The evidence is set out under M2 (the Hall fit), M3 (location of the hole-like channel) and M4 (comparisons). What does stand is narrower: some channel of very high mobility and of opposite Hall sign is present (D-06).

### 3.2 Major

**M1. Which layer conducts is not established; the paper's own data point to a channel that does not scale with the film (B-04, D-04).** Sheet resistance ρ/t is 63-92 Ω at 300 K and 0.024-0.041 Ω at 2 K for films from 11.4 to 56.8 nm (Fig. 3(d); Table S1), and the 300 K sheet carrier density is ≈2.3×10¹⁵ cm⁻² for both 11.4 and 32.5 nm (Fig. S9(c)). A film-dominated stack would scale five-fold. This contradicts the statement that high-temperature conduction is "overwhelmingly dominated by the intrinsic bulk STA layer" (D-04) and makes RRR a property of the stack, not of the film (B-04). [37] showed the same STA grown on insulating GdScO3 has RRR ~1 [C-002]; growth of oxides on STO at low pO2 produces bulk-substrate conduction with Rsheet,4K ~10⁻² Ω and µ ~10⁴ cm²/Vs [C-004], matching the values here. No bare-substrate or insulating-substrate control is shown (Topic 1).

**M2. The three-carrier Hall fit is inconsistent with the paper's own data (D-08, D-10, D-11).** µSTA is fixed at its 300 K value (≈25 cm²/Vs) for 2-20 K, though Fig. S9(b) shows it at 730-1050 cm²/Vs by 100 K (D-08). For any set of parallel channels, |RH(0)|/Rs is bounded by the largest mobility; with |RH| ≈ 0.65 Ω/T (Fig. 6(a), 2 K) and Rs ≈ 0.031 Ω, some channel must have µ ≳ 2×10⁵ cm²/Vs, while the fit's largest is ~3000. The fitted parameters imply a zero-field sheet conductance of ≈0.1 S against ≈32 S measured (assuming a 0.5-mm substrate; the thickness is not stated) (D-10). The 2DEG mobility of ~3000 cm²/Vs (D-11) therefore comes from a fit that does not describe the sample, and n2DEG varies 3-5-fold and non-monotonically with temperature (D-12).

**M3. The hole-like channel's interfacial location is assumed, not measured (D-07).** The fit sets s2DEG = +1 for the interface (p. 10). No measurement localizes the hole-like contribution; the source of the model chose this assignment because bulk STO is electron-like and expected electrons transferred into STO [C-002].

**M4. Comparisons with prior work overstate the results (C-16, C-18, D-13).** Fig. 5(d) places STA/STO below LaAlO3/STO, AlOx/KTO, EuO/KTO and CaZrO3/STO; LAO/STO α spans ~1-5×10⁻¹² eV m [C-003]; oxide interfaces span 10⁻¹²-10⁻¹¹ eV m [C-005]. The prior STA study reported 8.8×10⁻¹³-1.7×10⁻¹² eV m [C-001], so the value does not exceed "other metallic oxide thin films". The 2DEG mobility is not "an order of magnitude higher" than LAO/STO, for which 1.8×10⁴ cm²/Vs at 4 K is reported in low-pO2 samples [C-004]. Much of the transport phenomenology (RRR ~10⁴, ~10⁻⁸ Ω cm, large MR, hole-like three-carrier Hall with mobilities of several thousand) was already reported for STA/STO in [37] [C-002].

## 4. Minor and cosmetic points

- c(Td) direction reversed in the text relative to Fig. S4(b) and its caption (A-08, Cosmetic).
- "Five-order" (text) vs "four-order" (caption); ≈4.7 orders at 2 K, ≈2.4 at 300 K (B-01, Cosmetic).
- The 3×10⁻⁴ Torr film shows a weak upturn below ~10 K; no ρ(T) for 3×10⁻³ Torr (B-02).
- Fermi-liquid analysis: A and B have different units; Table S1 shows the T³ term dominating above ~18 K; three Table S1 rows do not reproduce Fig. S7; main-text ρ0/A/B match no Table S1 row (B-09, B-10, B-11).
- MR enhancement is 3.5-7×, not tenfold, and non-monotonic in thickness (C-02); MR above 50 K and a Kohler test are not shown (C-04).
- BSO rises 4-8× near 10 K for two thicknesses (C-14); lφ, lso, BSO/Bφ interpretations are blocked by C1 (C-09 to C-13).
- XPS survey cannot show stoichiometry; ~89-94 % Ta5+ in nominal SrTaO3 is not discussed (A-11); c-trend interpretation (A-09); carrier-density control by pO2 not measured (A-14).
- Critical thickness "~80 nm [30]" not in [30] (A-05); [30] cited as a SrNbO3 source (C-17); [29] reports 430 cm²/Vs, not ~3000 (D-14); [28] and [37] are duplicates.
- Carrier density 2×10²¹ cm⁻³ is 7.8× below one electron per cell, and the 32.5-nm film gives 0.7×10²¹ (D-02, D-03).
- Thickness labels inconsistent (8.3/8.6 nm, 56.2/56.8 nm, 41.2/44.6 nm).
- No uncertainties on any fitted quantity; one film per condition (Topic 7).

## 5. Concerns raised at intake

None (standard review).

## 6. References

- [28]/[37] Zhang et al. 2021 (full text): supports the charge-transfer picture and nominal resistivity; does not support reading the RRR as film quality, and already reports most of the transport phenomenology (supports in part) [C-002].
- [30] Okuma et al. 2024 (full text): supports E-03; does not report an ~80 nm critical thickness or LAO/STO mobility; is an STA (not SrNbO3) source; its STA αR range contradicts C-18 (supports in part) [C-001].
- [59] Okuma et al. 2024 (full text): supports the SrNbO3 comparison (supports) [C-005].
- [56] Caviglia et al. 2010 (full text): valid LAO/STO benchmark, with α up to ~5×10⁻¹² eV m (supports in part) [C-003].
- [29] Zhang et al. 2023 (abstract): does not support the mobility comparison (430 cm²/Vs); oxygen-pressure statement could not be checked [C-006].
- [43] Zhang et al. 2021 (abstract): large MR in SrNbO3/STO, not STA (supports in part) [C-007].
- [31] Ohtomo and Hwang 2004: record only; could not access; carries an erratum (not read) [C-008].
- Not cited by the paper: Herranz et al. 2007 (full text), on substrate conduction after low-pO2 growth on STO [C-004].

## 7. Methods

- Topic 1, film/interface/substrate separation: gap; the central methodological problem.
- Topic 2, conversion to resistivity: gap; all resistivities are nominal.
- Topic 3, WAL and αR: gap; prefactor 10⁶, unstated mass, no mechanism test.
- Topic 4, multi-carrier Hall fit: gap; fixed parameters contradict own data; inconsistent with ρxx. The qualitative sign inference is sound.
- Topic 5, growth and structure: sound, with in-plane strain shown for one film.
- Topic 6, XPS: partly sound (constrained, shown fits); quantification and surface sensitivity not addressed.
- Topic 7, uncertainties and consistency: gap; no uncertainties, several internal inconsistencies.
- Topic 8, data availability: on request only.

## 8. What would settle the open questions

1. **(Resolves C1, C2, M1.)** The same STA growth on an insulating substrate (LSAT or GdScO3), and a bare STO substrate taken through the identical deposition cycle, each measured for ρ(T), MR and Hall.
2. **(Resolves C1.)** A WAL analysis with the prefactor at its physical value after subtracting classical multi-carrier MR; field-angle dependence; τso against τ across thickness; the mass and lso used for αR, with uncertainties.
3. **(Resolves M2, M3.)** Joint, unconstrained fits (or mobility-spectrum analysis) of ρxx(B) and ρxy(B) with uncertainties and the substrate thickness; gating or thickness dependence of the hole-like component.
4. Corrected comparisons including [30]'s STA αR and the LAO/STO sample type meant; corrected Table S1, text values, and thickness labels.
5. Deposited raw transport data and fit scripts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: films coherently strained | established |
| B-03: optimum growth gives lowest ρ and RRR ≈ 3897 | established (as a nominal stack value) |
| C-01: MR ≈ 1200 % at 2 K, 9 T | established |
| C-06: pronounced weak antilocalization | not established |
| C-15: interfacial Rashba αR ≈ 1.2×10⁻¹² eV m | not established |
| C-16: αR among the highest for oxide interfaces | contradicted |
| D-06: non-linear Hall shows hole- and electron-like carriers | established |
| D-07: hole-like channel is an interfacial 2DEG | not established |
| D-11: µ2DEG ≈ 3000 cm²/Vs | not established |
| D-13: an order of magnitude above LAO/STO | contradicted |
| E-01: giant Rashba splitting and ultra-high mobility in STA films | not established |
| E-02: STA/STO a high-mobility, strong-SOC platform | not established |

Verdict counts over all 62 claims: 19 Supported, 15 Partially Supported, 17 Unsupported, 10 Contradicted, 1 Cannot Evaluate.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Nominal compressive strain | 1 | Supported | none | High |
| A-02 | Phase-pure, c-axis oriented | 1 | Supported | none | High |
| A-03 | Coherent strain from the RSM | 1 | Supported | none | High |
| A-04 | Fully strained across the thickness series | 1 | Partially Supported | Minor | Medium |
| A-05 | Critical thickness ~80 nm from [30] | 1 | Unsupported | Minor | High |
| A-06 | Rocking-curve FWHM 0.08° | 1 | Supported | none | Medium |
| A-07 | c decreases with increasing pO2 | 1 | Supported | none | High |
| A-08 | Direction of the c(Td) trend | 1 | Contradicted | Cosmetic | High |
| A-09 | c trends reflect improved crystallinity and stoichiometry | 1 | Unsupported | Minor | Medium |
| A-10 | Sub-nm roughness | 1 | Supported | none | High |
| A-11 | XPS survey confirms stoichiometric Sr, Ta, O | 1 | Unsupported | Minor | High |
| A-12 | Ta4+ fraction 10.7 % at the optimum | 1 | Supported | none | Medium |
| A-13 | Ta4+ fraction falls with pO2 | 1 | Supported | none | Medium |
| A-14 | pO2 controls carrier density | 2 | Partially Supported | Minor | High |
| B-01 | Five orders of magnitude with pO2 | 1 | Partially Supported | Cosmetic | High |
| B-02 | All films metallic to 2 K, no upturns | 1 | Partially Supported | Minor | Medium |
| B-03 | Lowest resistivity and RRR ≈ 3897 at the optimum | 2 | Supported | none | High |
| B-04 | RRR as a metric of the film's defect concentration | 2 | Unsupported | Major | High |
| B-05 | RRR comparable to high-quality STA films [37] | 1 | Partially Supported | Minor | High |
| B-06 | Nominal 2 K resistivity ~10⁻⁸ Ω cm, matching [37] | 1 | Supported | none | High |
| B-07 | Resistivity falls as thickness falls | 1 | Partially Supported | Minor | High |
| B-08 | Parallel channels must be included | 2 | Supported | none | High |
| B-09 | Dominant T² dependence | 1 | Contradicted | Minor | High |
| B-10 | Low-temperature transport governed by e-e interactions | 2 | Unsupported | Minor | High |
| B-11 | Quoted ρ0, A and B | 1 | Contradicted | Minor | High |
| C-01 | MR ≈ 1200 % at 2 K, 9 T | 2 | Supported | none | High |
| C-02 | Tenfold enhancement over thicker films | 1 | Partially Supported | Minor | High |
| C-03 | MR consistent with STA and SrNbO3 reports [43] | 1 | Partially Supported | Minor | Medium |
| C-04 | Parabolic MR above 50 K, Kohler | 1 | Partially Supported | Minor | High |
| C-05 | Low-field cusp | 1 | Supported | none | High |
| C-06 | The cusp is weak antilocalization | 2 | Unsupported | Critical | High |
| C-07 | α ≈ 10⁶ is normal for multi-channel 3D conductors | 2 | Unsupported | Critical | High |
| C-08 | HLN expression fits all curves below 50 K | 1 | Supported | none | Medium |
| C-09 | BSO and Bφ comparable to LAO/STO | 1 | Unsupported | Minor | Medium |
| C-10 | Spin-orbit scattering dominates below 50 K | 1 | Unsupported | Minor | Medium |
| C-11 | lφ ≈ 35 nm at 10 K, ≈ 10 nm at 50 K | 1 | Unsupported | Minor | Medium |
| C-12 | lφ > thickness shows exceptional quality | 1 | Unsupported | Minor | Medium |
| C-13 | lφ ∝ T^−1/2 implies e-e dephasing | 1 | Unsupported | Minor | Medium |
| C-14 | BSO roughly temperature-independent | 1 | Partially Supported | Minor | High |
| C-15 | Interfacial Rashba αR ≈ 1.2×10⁻¹² eV m | 3 | Unsupported | Critical | High |
| C-16 | Among the highest αR for oxide heterointerfaces | 2 | Contradicted | Critical | High |
| C-17 | Comparable to SrNbO3 αR [30, 59] | 1 | Partially Supported | Cosmetic | High |
| C-18 | αR exceeds other metallic oxide films | 2 | Contradicted | Major | High |
| D-01 | Linear, negative Hall at 100-300 K | 1 | Supported | none | High |
| D-02 | n ≈ 2×10²¹ cm⁻³, temperature-independent | 1 | Partially Supported | Minor | High |
| D-03 | n consistent with STA/STO reports and n_theory | 1 | Partially Supported | Minor | Medium |
| D-04 | High-temperature conduction dominated by bulk STA | 2 | Contradicted | Major | Medium |
| D-05 | µ ≈ 25 cm²/Vs at 300 K, rising on cooling | 1 | Supported | none | High |
| D-06 | Non-linear Hall shows coexisting hole- and electron-like carriers | 2 | Supported | none | Medium |
| D-07 | The hole-like channel is an interfacial 2DEG | 2 | Unsupported | Critical | High |
| D-08 | Fixing nSTA, µSTA at room-temperature values | 2 | Contradicted | Major | Medium |
| D-09 | Eq. 3 reproduces the Hall data | 1 | Partially Supported | Minor | Medium |
| D-10 | nSTO ≈ 10¹⁶ cm⁻³ | 2 | Contradicted | Major | Medium |
| D-11 | µ2DEG ≈ 3000 cm²/Vs at 2 K | 2 | Unsupported | Critical | Medium |
| D-12 | n2DEG nearly temperature-independent | 1 | Contradicted | Minor | High |
| D-13 | An order of magnitude above LAO/STO | 2 | Contradicted | Critical | Medium |
| D-14 | Consistent with STA reports [29, 65] | 1 | Partially Supported | Cosmetic | Medium |
| E-01 | Observation of giant Rashba splitting and ultra-high mobility | 3 | Unsupported | Critical | High |
| E-02 | STA/STO established as a high-mobility, strong-SOC platform | 3 | Unsupported | Critical | High |
| E-03 | Few studies have quantified STA Rashba SOC [30] | 1 | Supported | none | High |
| E-04 | STA on STO forms a high-mobility interfacial 2DEG by charge transfer [28] | 2 | Supported | none | High |
| E-05 | Oxygen-rich growth gives high-resistivity STA [29] | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Okuma, Y. Katayama, F. Kadowaki, Y. Tokumoto, K. Ueno, Large Rashba spin-orbit coupling in metallic SrTaO3 thin films, Appl. Phys. Express 17, 093001 (2024) | full_text | confirmed |
| C-002 | J. Zhang et al., Design and realization of ohmic and Schottky interfaces for oxide electronics, Small Science 2, 2100087 (2021) | full_text | confirmed |
| C-003 | A. D. Caviglia, M. Gabay, S. Gariglio, N. Reyren, C. Cancellieri, J.-M. Triscone, Tunable Rashba spin-orbit interaction at oxide interfaces, Phys. Rev. Lett. 104, 126803 (2010) | full_text | confirmed |
| C-004 | G. Herranz et al., High mobility in LaAlO3/SrTiO3 heterostructures: origin, dimensionality, and perspectives, Phys. Rev. Lett. 98, 216803 (2007) | full_text | confirmed |
| C-005 | H. Okuma, Y. Katayama, K. Ueno, Large Rashba parameter for 4d strongly correlated perovskite oxide SrNbO3 ultrathin films, Phys. Rev. Materials 8, 015001 (2024) | full_text | confirmed |
| C-006 | X. Zhang et al., Quasi-two-dimensional electron gas and weak antilocalization at the interface of SrTaO3/KTaO3 heterostructures, Phys. Rev. B 108, 235114 (2023) | abstract | confirmed |
| C-007 | J. Zhang et al., Extremely large magnetoresistance in high-mobility SrNbO3/SrTiO3 heterostructures, Phys. Rev. B 104, L161404 (2021) | abstract | confirmed |
| C-008 | A. Ohtomo and H. Y. Hwang, A high-mobility electron gas at the LaAlO3/SrTiO3 heterointerface, Nature 427, 423 (2004) | metadata | unverified |
| C-009 | S. Hikami, A. I. Larkin, Y. Nagaoka, Spin-orbit interaction and magnetoresistance in the two dimensional random system, Prog. Theor. Phys. 63, 707 (1980) | metadata | unverified |
| C-010 | P. A. Lee and T. V. Ramakrishnan, Disordered electronic systems, Rev. Mod. Phys. 57, 287 (1985) | metadata | unverified |

## Appendix C: Limits of this review

- Run in a single agent (no sub-agent tool was available); Phase 7 verification was therefore not done in a fresh context.
- [31] Ohtomo and Hwang (Nature 2004) reached only as a bibliographic record; its 2006 corrigendum was not read. [45] HLN and [58] Lee and Ramakrishnan reached only as records. [29] and [43] read as abstracts only. [55], [57], [62], [64], [65] and the Fig. 5(d) sources [46]-[54] were not read beyond record checks; the LAO/STO BSO/Bφ ranges on p. 8 were not verified.
- The publisher pages of nature.com, PubMed and OSTI were not reachable from this session.
- No raw data were available; all recomputations use values read from the paper's plots and tables, with plot-reading accuracy of roughly ±10-20 %. The substrate thickness, needed to convert nSTO to a sheet density, is not stated; a 0.5-mm substrate was assumed where noted, and the mobility bound in M2 does not depend on it.
- Supplementary material S1-S7 was included in the PDF and read; no ancillary files exist.
