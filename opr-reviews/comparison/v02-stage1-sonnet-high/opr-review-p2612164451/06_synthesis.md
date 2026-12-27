# Review of "Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3/SrTiO3 heterointerface"

| | |
|---|---|
| Paper | arXiv:2612.16445v1 (cond-mat.mes-hall, submitted 10 Dec 2026), main text and bound-in Supplementary S1-S7 |
| Notices on the paper | none found (arXiv abstract page and record checked 2026-12-16; no ancillary files) |
| Review | standard; 2026-12-16 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 4498b87, unmodified) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports epitaxial SrTaO3 (STA) films grown on SrTiO3 (STO), metallic with very large residual resistance ratios and a large, non-saturating magnetoresistance. From a non-linear Hall response it infers a high-mobility (about 3000 cm2/Vs), hole-like two-dimensional electron gas at the interface, and from a weak-antilocalization (WAL) fit it infers a "giant" interfacial Rashba parameter alpha_R of 1.2e-12 eV m, "among the highest" for oxide interfaces. The growth, structure, metallicity and the size of the magnetoresistance are shown well. The two headline interpretations are not: the WAL fit needs a prefactor of about 1e6 and so fits a classical magnetoconductance four to six orders above a quantum correction; the three-carrier Hall fit fixes inputs that the paper's own Fig. S9(b) contradicts, leaves the interface channel with about 0.05% of the measured conductance, and assigns the hole sign in advance; and the paper's own benchmark figure places the alpha_R value below three oxide interfaces. The single most important reason is that neither the "interfacial" 2DEG nor the "interfacial" Rashba parameter is separated from the film and the reduced STO substrate by any control or independent measurement.

**In plain language.** The authors grew thin films of a metal oxide on a common crystal and measured how its electrical resistance changes in a magnetic field. They conclude that a thin, very fast-moving layer of charge forms at the boundary and that its electron spins interact unusually strongly with their motion. The raw measurements are of good quality, but the arithmetic used to extract the "boundary layer" and the "spin interaction strength" does not hold up, and the claim of a record spin interaction is not borne out by the authors' own comparison chart. Experiments on films that have no conducting substrate, and on bare substrates, would settle it.

## 2. What the paper establishes

- **Growth, structure and composition (A-01, A-02 in part, A-03, A-06, A-07 to A-09).** Only (00l) reflections of the film and substrate are seen, with phi scans and a narrow rocking curve; one reciprocal-space map shows the film locked in-plane to the substrate (3.908 against 3.905 A); the c-axis constant is independent of thickness within about 0.015 A; roughness is 0.3-0.9 nm (Figs. 1, S3-S5). XPS shows a Ta4+ fraction of up to 10.7% that rises as the growth oxygen pressure falls, and the Hall density from one film (about 2e21 cm^-3) is within a factor of 1.2 of that fraction times one electron per cell (recomputed in 07_verification.md).
- **Metallic transport (B-01).** All films have a positive dRho/dT over most of the range, with resistivity falling by about 2.5 orders from 300 K to 2 K and a very large residual resistance ratio (Fig. 3).
- **Magnetoresistance (C-01).** The 11.4 nm film shows about 1200% MR at 2 K and 9 T (Fig. 4a). This is a plotted observation, and it stands.
- **High-temperature Hall effect (C-05, C-09).** Hall slopes are linear and negative above about 100 K, consistent with n of about 2e21 cm^-3 (recomputed), and the three-carrier curves overlay the low-temperature Hall data. That the curves overlay the data is shown; what the curves mean is a separate question (Section 3).
- **Low-field cusp.** A sharp, linear low-field magnetoresistance cusp exists at the lowest temperatures (Fig. 4). That a weak-antilocalization correction lies beneath it is not established (D-01).

Methods done well: the XRD, RSM, AFM and XPS characterisation of the films is described with figures; a thickness series and an oxygen-pressure series were run; the supplementary material gives the transport data, the fit tables and the Hall data in the form that allows the checks in this review; and the paper itself states the parallel-conduction argument that the review builds on (p. 5, p. 9).

## 3. Main problems

### 3.1 Critical

**3.1.1 The WAL fit does not isolate a quantum correction (D-01, D-02; consequences in D-03, D-07, D-08, D-09).**
The fitted quantity in Fig. 5(a) (22.3 nm, 2 K, 5 T) is a magnetoconductance of about -5e2 S/um, about half of the zero-field conductivity. The quantum scale e^2/(pi h) per sheet gives 5.5e-4 S/um for this thickness, a ratio of about 9e5, and a three-dimensional estimate is still about 2e4 times smaller. The paper's own prefactor alpha of about 1e6 (p. 8) is this ratio. The paper attributes it to "numerous parallel conduction channels" and gives no source; the benchmark WAL analyses on oxides that were read in full text (C-001, C-006, C-007) use a prefactor of order one on data normalised to e^2/(pi h). The fit range reaches 5 T, far above B_so; sigma_xx is built from rho_xx and rho_yx where the Hall angle at 2 K is large (rho_yx/rho_xx of about 19 at 9 T); and no field-angle test or removal of the classical term is shown. The cusp may be WAL, a classical effect of a multi-band metal, or both; the fit cannot tell.
*Evidence:* paper p. 7-8, Fig. 4, Fig. 5(a), Fig. S8, Eq. (2); recomputations in 07_verification.md; C-001, C-006, C-007 (full text), C-005 (abstract).
*Would resolve it:* magnetoconductance below 0.3 T after removal of the classical term, with tilt-angle or parallel-field data, fitted with a prefactor near one and uncertainties.

**3.1.2 The "high-mobility hole-like interfacial 2DEG" is a product of fixed inputs (C-08, C-11; C-07, C-12, C-14, C-15 below).**
Three of six parameters in Eq. (4) are fixed, including mu_STA, set to the room-temperature value of about 25 cm2/Vs, while Fig. S9(b) in the paper's own supplement shows 740-1060 cm2/Vs at 100 K. The fit reproduces Hall data but not the conductance: for the 11.4 nm film at 2 K the measured sheet conductance is about 32 S, the fitted channels carry about 0.1 S in total, and the 2DEG channel about 0.016 S, that is about 0.05%. The Hall signal is 7.5 ohm at 9 T against a sheet resistance of 0.031 ohm (Hall angle about 240), a regime in which a three-channel Drude fit with free total conductance is very poorly constrained. The sign of the 2DEG is assigned a priori; the authors' own precedent [28] (C-002, full text) says the hole-like band is "chosen to be the 2DEG" and calls the analysis "semi-qualitative", while this paper uses "unique and physically meaningful". n_2DEG changes by 3-4.5 times between 2 and 20 K where the text says "nearly temperature-independent" (C-12). No measurement places this channel at the interface; [28] itself predicts an electron accumulation layer.
*Evidence:* paper p. 9-10, Eqs. (3)-(4), Fig. 6(a), (c), (d), Fig. S9(b), Table S1; C-002.
*Would resolve it:* a joint fit of R_xx(B) and R_xy(B) with free parameters and uncertainties, with mu_STA taken from its own measured temperature dependence; a bare STO control grown and annealed alike; an STA film of the same thickness on an insulating substrate.

**3.1.3 "Among the highest" and "one of the largest" are contradicted by the paper's own benchmark (D-10, D-11; D-12 minor).**
Fig. 5(d) places STA at about 1.2e-3 eV nm (1.2e-12 eV m), below AlOx/KTO, EuO/KTO and CaZrO3/STO by 5-10 times. The cited source for the SrNbO3 comparison, [59] (C-003, full text), says oxide heterointerfaces are "on the order of 10-12 -10-11 eVm", so STA sits at the bottom of that range, and [30] (C-001) reports 8.8e-13 to 1.7e-12 eV m for STA on an insulating substrate. The text's "exceeds values reported in other metallic oxide thin films" is partly right (it exceeds SrIrO3) but equals earlier STA and SrNbO3 values. The Fig. 5(d) point labelled "SrNbO3/STO" is a film on LSAT in [59].
*Evidence:* paper p. 8, Fig. 5(d); C-003, C-001.
*Would resolve it:* a corrected benchmark with labelled substrates, the mass, and the temperature.

**3.1.4 The Rashba parameter is called interfacial without a measurement that places it (D-09; E-01).**
alpha_R = hbar^2/(2 m l_so) takes m from nowhere stated (m = 2.8 m0 reproduces the value from l_so of about 11 nm). The number itself is close to the range that [30] (C-001) obtained on an insulating substrate "to exclude interface conduction", which makes the value as consistent with a bulk film property as with an interface one. D-09 also depends on 3.1.1. E-01 (high-mobility platform with exceptionally strong SOC) combines C-11 and D-09 and is unsupported in the same way.
*Evidence:* paper Abstract, p. 8, p. 10; C-001; C-002.
*Would resolve it:* an STA thickness series on LSAT with identical analysis, and gating or capping to show a change in l_so at the interface.

### 3.2 Major

- **C-07 (Partially Supported).** The Hall response shows more than one carrier channel. That one channel is hole-like and at the interface is assumed (3.1.2).
- **C-14 (Unsupported).** "An order of magnitude higher" than LAO/STO: no LAO/STO value is quoted, the cited [14, 30, 31] are not LAO/STO mobility compilations, and [28] (C-002) says STO 2DEGs exceed 1e5 cm2/Vs.
- **C-15 (Partially Supported).** [28] is cited for the creation of a 2DEG "via interfacial charge transfer"; it predicts an electron layer, with a hole-like fit band chosen by the authors there, not a demonstrated 2DEG with this sign.
- **D-08 (Partially Supported).** alpha_R = 1.2e-12 eV m follows arithmetically from l_so and an unstated mass, within the fit of 3.1.1, and without an uncertainty.

## 4. Minor and cosmetic points

- A-04: the "critical thickness about 80 nm" is attributed to [30]; [30] gives no such figure and reports a single-crystal structure stable only up to about 25 nm on LSAT (C-001).
- A-05: [30] reports rocking-curve widths of about 0.6-1.8 deg, not "comparable" to the 0.08 deg here.
- A-02, A-07, A-08, A-09: the RSM thickness, the XPS uncertainty and the surface sensitivity of XPS are not stated.
- B-02, B-05: the resistivity ratio is "five orders" in the text, four in a caption, and about 4.7 orders at 2 K and 2.5 orders at 300 K from the data.
- B-03, B-06: RRR as a defect measure and the thickness trend as parallel conduction rest on alternatives that were not tested.
- B-04, B-07, B-08: the "maximum Ta4+" claim is not shown for Td; BT^3 exceeds AT^2 above about 17-19 K in three of six films in Table S1; and the pO2 = 3e-4 Torr sample shows an upturn below 4 K that the text denies.
- C-02, C-03, C-04, C-06, C-10, C-13: "tenfold" is 3.5-6.7 times; [43] is on SrNbO3 and reports much larger MR; there are no MR data above 50 K for the parabolic claim; the density is 5-15% of one electron per cell; the n_STO range spans four decades; [29] reports 430 cm2/Vs and the consistent precedent is [28].
- C-12: contradicted at Minor severity (n_2DEG changes 3-4.5 times).
- D-03 to D-07: the fit overlay is not a test; B_so exceeds B_phi to about 30 K, not 50 K; l_phi above the thickness indicates 2D interference, not film quality; and the l_phi exponent is about 0.8, not 0.5.
- Thickness labels are inconsistent (8.3/8.6, 41.2/44.6, 56.8/56.2 nm); Fig. S4(b) is read opposite to the text; main-text A and B are absent from Table S1.
- References [28] and [37] are the same work printed twice.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

- **[30] Okuma et al. (C-001, full text).** Supports the alpha_R relation and value range for STA, but on an insulating substrate; does not give the 80 nm critical thickness or "comparable" rocking curves. The identifier was first mis-entered in this review and was corrected (07_verification.md).
- **[28] Zhang et al. (C-002, full text).** Supports the three-carrier approach as a method, but calls the result semi-qualitative, chooses the hole-like band as the 2DEG, predicts an electron layer, and reports MR and mobilities by the same fit that are above those of this paper.
- **[59] Okuma et al. (C-003, full text).** SrNbO3 on LSAT, not on STO; gives interface values of 1e-12 to 1e-11 eV m.
- **[43] (C-004, abstract) and [45] (C-005, abstract).** [43] concerns SrNbO3/STO, not "high-purity STA". [45] is the 2D HLN theory; full text was not reached.
- **[56], [55] (C-006, C-007, full text).** The standard WAL fits use e^2/(pi h) normalisation and a prefactor near one.
- **[29], [60], [58] (C-008, C-010, C-011, abstract).** [29] is STA on KTO with 430 cm2/Vs; [60] is a mobility-spectrum method; [58] is a general review whose abstract does not address the l_phi exponent.
- **Unverified (record matched only):** [62], [31], [63], [64], [33], [65] (C-009, C-012 to C-016). Statements resting on them are marked "not opened" in the claim blocks (C-10, C-14, A-02, C-13).
- Record checks on all other references with a DOI matched, except for the five identifiers listed in 07_verification.md that were mis-entered by this review and corrected. [61] and [31] carry erratum notices on their records.

## 7. Methods

Ten topics are in 05_methods.md. In brief: the film characterisation (Topic 1) is sound for epitaxy and phase and lacks interface TEM; XPS (Topic 2) is consistent with the Hall density but has no uncertainty; zero-field transport (Topic 3) is reported as film resistivity while the paper itself argues for parallel conduction; Hall and MR data (Topic 4) are consistent at high temperature and not at low temperature; the three-carrier fit (Topic 5) and the WAL fit (Topic 6) are the central gaps; alpha_R extraction (Topic 7) lacks the mass; cross-technique consistency (Topic 8) is mixed; statistics (Topic 9) are absent; data are on request (Topic 10).

## 8. What would settle the open questions

1. (Smallest set for the Critical findings, items 1-3.) Low-field magnetoconductance after removal of the classical term, with tilt-angle data, fitted with a prefactor of order one and uncertainties (3.1.1).
2. A bare STO substrate grown and annealed under the same conditions, and an STA film of the same thickness on an insulating substrate (LSAT), measured in the same way: Hall, MR, WAL (3.1.2, 3.1.4).
3. A joint fit of R_xx(B) and R_xy(B), with mu_STA taken from its own temperature dependence, with parameter uncertainties and with the sign of the 2DEG left free (3.1.2).
4. Gate or capping dependence of l_so and of the Hall response, to place the effect at the interface.
5. The mass used for alpha_R, and a labelled, sourced benchmark table (3.1.3).
6. A table of per-film values (thickness, rho, RRR, n, mu, MR, A, B) with consistent thickness labels, and the raw traces.
7. Cross-sectional TEM or EELS at the interface, and XPS uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: MR of up to 1200% at 2 K, 9 T in the 11.4 nm film | established |
| C-07: non-linear Hall response shows coexisting hole- and electron-like carriers | established in part |
| C-11: a high-mobility hole-like interfacial 2DEG of about 3000 cm2/Vs | not established |
| D-01: a pronounced WAL effect | not established |
| D-09: a giant interfacial Rashba parameter alpha_R of about 1.2e-12 eV m | not established |
| D-10: among the highest reported for oxide heterointerfaces (abstract) | contradicted |
| D-11: one of the largest alpha_R among oxide interfaces (Fig. 5d) | contradicted |
| E-01: STA/STO is a high-mobility platform with exceptionally strong SOC | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial c-axis growth, no impurity phases | 1 | Supported | none | High |
| A-02 | Coherent strain from RSM | 1 | Supported | none | Medium |
| A-03 | c-axis constant across thicknesses | 1 | Supported | none | Medium |
| A-04 | "Critical thickness ~80 nm" attributed to [30] | 1 | Unsupported | Minor | High |
| A-05 | Narrow rocking curve "comparable to best values" in [30] | 1 | Partially Supported | Cosmetic | Medium |
| A-06 | Surface roughness below 1 nm | 1 | Supported | none | High |
| A-07 | Ta4+ fraction of about 10.7% | 1 | Supported | none | Medium |
| A-08 | pO2 governs the Ta4+ fraction | 1 | Supported | none | Medium |
| A-09 | Ta4+ supplies itinerant carriers | 1 | Supported | none | Medium |
| B-01 | Metallic behaviour in all films | 1 | Supported | none | Medium |
| B-02 | "Five-order-of-magnitude" resistivity reduction | 1 | Partially Supported | Cosmetic | High |
| B-03 | RRR as a defect metric | 1 | Partially Supported | Minor | High |
| B-04 | Transport correlates with XPS; the optimal growth condition maximises Ta4+ | 1 | Partially Supported | Minor | High |
| B-05 | Low-temperature resistivity "approximately 10^-8 ohm cm", four orders smaller | 1 | Partially Supported | Cosmetic | High |
| B-06 | Thickness trend implies parallel conduction | 2 | Partially Supported | Minor | Medium |
| B-07 | B much smaller than A, so T^2 dominates | 1 | Partially Supported | Minor | High |
| B-08 | No low-temperature upturns | 1 | Partially Supported | Cosmetic | Medium |
| C-01 (headline) | MR of about 1200% at 2 K, 9 T | 2 | Supported | none | High |
| C-02 | "Tenfold" larger than thicker films | 1 | Partially Supported | Cosmetic | High |
| C-03 | MR consistent with prior STA and SrNbO3 reports [43] | 1 | Partially Supported | Cosmetic | Medium |
| C-04 | Parabolic MR above 50 K | 1 | Unsupported | Minor | High |
| C-05 | High-temperature Hall effect is linear and electron-like | 1 | Supported | none | Medium |
| C-06 | Carrier density "in reasonable agreement" with the theoretical limit | 1 | Partially Supported | Minor | Medium |
| C-07 (headline) | Non-linear Hall response shows coexisting hole- and electron-like carriers | 2 | Partially Supported | Major | Medium |
| C-08 | Fixed inputs make the three-carrier fit unique and physical | 2 | Unsupported | Critical | High |
| C-09 | The fit reproduces the Hall data | 1 | Supported | none | Medium |
| C-10 | Fitted substrate density matches literature | 1 | Partially Supported | Minor | Medium |
| C-11 (headline) | A high-mobility hole-like interfacial 2DEG of about 3000 cm2/Vs | 3 | Unsupported | Critical | Medium |
| C-12 | n_2DEG nearly temperature-independent | 1 | Contradicted | Minor | High |
| C-13 | Mobility consistent with earlier STA reports | 1 | Partially Supported | Minor | Medium |
| C-14 | Order of magnitude above LAO/STO | 2 | Unsupported | Major | Medium |
| C-15 | STA on STO makes a 2DEG by charge transfer [28] | 2 | Partially Supported | Major | Medium |
| D-01 (headline) | A pronounced WAL effect | 2 | Unsupported | Critical | Medium |
| D-02 | A prefactor of about 10^6 is "commonly observed in multi-channel 3D conductors" | 2 | Unsupported | Critical | High |
| D-03 | The HLN expression fits the data below 50 K | 1 | Partially Supported | Minor | Medium |
| D-04 | B_so and B_phi comparable to LAO/STO | 1 | Partially Supported | Minor | Low |
| D-05 | B_so exceeds B_phi below 50 K | 1 | Partially Supported | Cosmetic | Medium |
| D-06 | l_phi greater than thickness confirms exceptional quality | 1 | Unsupported | Minor | High |
| D-07 | l_phi follows T^-1/2 above 10 K | 1 | Partially Supported | Minor | Medium |
| D-08 | alpha_R = 1.2e-12 eV m, comparable to SrNbO3 | 2 | Partially Supported | Major | Medium |
| D-09 (headline) | A giant interfacial Rashba parameter | 3 | Unsupported | Critical | High |
| D-10 (headline) | Among the highest reported for oxide heterointerfaces (abstract) | 3 | Contradicted | Critical | High |
| D-11 (headline) | "One of the largest" alpha_R values among oxide interfaces | 3 | Contradicted | Critical | High |
| D-12 | alpha_R "exceeds values reported in other metallic oxide thin films" | 2 | Partially Supported | Minor | High |
| E-01 (headline) | STA/STO is a high-mobility platform with exceptionally strong SOC | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Okuma et al., Large Rashba spin-orbit coupling in metallic SrTaO3 thin films, Appl. Phys. Express 17, 093001 (2024); doi:10.35848/1882-0786/ad7932 | full_text | corrected |
| C-002 | J. Zhang et al., Design and realization of ohmic and Schottky interfaces for oxide electronics, Small Science 2 (2021) [paper refs 28 and 37, the same work]; doi:10.1002/smsc.202100087 | full_text | confirmed |
| C-003 | H. Okuma et al., Large Rashba parameter for 4d strongly correlated perovskite oxide SrNbO3 ultrathin films, Phys. Rev. Materials 8, 015001 (2024); doi:10.1103/physrevmaterials.8.015001 | full_text | confirmed |
| C-004 | J. Zhang et al., Extremely large magnetoresistance in high-mobility SrNbO3/SrTiO3 heterostructures, Phys. Rev. B 104, L161404 (2021) [paper ref 43]; doi:10.1103/physrevb.104.l161404 | abstract | confirmed |
| C-005 | S. Hikami, A. I. Larkin, Y. Nagaoka, Spin-orbit interaction and magnetoresistance in the two dimensional random system, Prog. Theor. Phys. 63, 707 (1980) [paper ref 45]; doi:10.1143/PTP.63.707 | abstract | confirmed |
| C-006 | A. D. Caviglia et al., Tunable Rashba spin-orbit interaction at oxide interfaces, Phys. Rev. Lett. 104, 126803 (2010) [paper ref 56]; doi:10.1103/physrevlett.104.126803 | full_text | confirmed |
| C-007 | S. Hurand et al., Field-effect control of superconductivity and Rashba spin-orbit coupling in top-gated LaAlO3/SrTiO3 devices, Sci. Rep. 5, 12751 (2015) [paper ref 55]; doi:10.1038/srep12751 | full_text | confirmed |
| C-008 | X. Zhang et al., Quasi-two-dimensional electron gas and weak antilocalization at the interface of SrTaO3/KTaO3 heterostructures, Phys. Rev. B 108, 235114 (2023) [paper ref 29]; doi:10.1103/PhysRevB.108.235114 | abstract | confirmed |
| C-009 | D. W. Reagor and V. Y. Butko, Highly conductive nanolayers on strontium titanate produced by preferential ion-beam etching, Nature Materials 4, 593 (2005) [paper ref 62]; doi:10.1038/nmat1402 | metadata | unverified |
| C-010 | I. Vurgaftman et al., Improved quantitative mobility spectrum analysis for Hall characterization, J. Appl. Phys. 84, 4966 (1998) [paper ref 60]; doi:10.1063/1.368741 | abstract | confirmed |
| C-011 | P. A. Lee and T. V. Ramakrishnan, Disordered electronic systems, Rev. Mod. Phys. 57, 287 (1985) [paper ref 58]; doi:10.1103/RevModPhys.57.287 | abstract | confirmed |
| C-012 | A. Ohtomo and H. Y. Hwang, A high-mobility electron gas at the LaAlO3/SrTiO3 heterointerface, Nature 427, 423 (2004) [paper ref 31]; doi:10.1038/nature02308 | metadata | unverified |
| C-013 | A. Spinelli et al., Electronic transport in doped SrTiO3, Phys. Rev. B 81, 155110 (2010) [paper ref 63]; doi:10.1103/physrevb.81.155110 | metadata | unverified |
| C-014 | A. F. Santander-Syro et al., Two-dimensional electron gas with universal subbands at the surface of SrTiO3, Nature 469, 189 (2011) [paper ref 64]; doi:10.1038/nature09720 | metadata | unverified |
| C-015 | Z. Ali et al., Theoretical studies of the paramagnetic perovskites MTaO3 (M = Ca, Sr and Ba), Mater. Chem. Phys. 162, 308 (2015) [paper ref 33]; doi:10.1016/j.matchemphys.2015.05.072 | metadata | unverified |
| C-016 | J. Fujioka et al., Strong-correlation induced high-mobility electrons in Dirac semimetal of perovskite oxide, Nat. Commun. 10 (2019) [paper ref 65]; doi:10.1038/s41467-018-08149-y | metadata | unverified |

## Appendix C: Limits of this review

- No data files were available; the figure values were read off the plots at the stated accuracy (Phase 0), and the recomputations in 07_verification.md inherit that accuracy.
- Full text was not reached for [43] and [45] (repository and publisher blocked; the abstract was read), and for [29], [60] and [58] only the abstract was read. [62], [31], [63], [64], [33] and [65] were checked by record only; the review does not rely on them for any Critical or Contradicted verdict.
- For [30], [28] and [59] the arXiv preprints were read, not the published versions.
- No further literature search on STA/STO was made beyond the paper's references and the sources named above.
- The review ran in one agent, not in a fresh context for Phase 7 (07_verification.md).
- The paper's supplement is bound into the PDF; no other supplementary files exist.
- The review gives no journal recommendation, because none was requested.
