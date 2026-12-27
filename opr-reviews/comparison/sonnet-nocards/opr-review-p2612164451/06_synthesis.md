# Review of "Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3 /SrTiO3 heterointerface"

| | |
|---|---|
| Paper | arXiv:2612.16445v1 (10 Dec 2026) |
| Notices on the paper | none found (arXiv landing page opened 2026-12-14; single version, no journal reference) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified: technique cards removed for an ablation test |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It is a draft for a qualified person to check.

## 1. Summary

The paper grows SrTaO3 (STA) films, 8-57 nm thick, on SrTiO3 (STO) by pulsed laser deposition at low oxygen pressure and reports very low nominal resistivity, a positive magnetoresistance of up to about 1200% (11.4 nm, 2 K, 9 T), a low-field cusp fitted with weak antilocalization theory to give a Rashba parameter of 1.2e-12 eV m, and a non-linear Hall effect fitted with a hole-like interface electron gas of about 3000 cm2/Vs. The structural and chemical characterization is sound, and the large MR and the metallic transport are real observations of the sample. The headline conclusions are not established. The Rashba analysis uses an amplitude of about 1e6 against a theoretical order of one (C-05, D-01, D-07), the Hall decomposition fixes parameters that contradict the paper's own data and cannot reproduce the measured conductance (E-05, E-06), and there is no control that separates the STA film from the conducting reduced-STO substrate that an earlier study of the same system found to carry the current (B-03, B-04, D-08). The single most important reason is that the quantities are fitted to the whole STA/STO stack and then assigned to the interface without any control.

**In plain language.** A thin metallic film sits on a crystal that itself becomes conducting when heated in low oxygen, so the electrical signals the authors measure may come largely from that crystal rather than from the film or its interface. The authors read a feature in the magnetic-field data as a sign of strong spin-orbit coupling, but the size of the feature is about a million times larger than that effect can be, so it is probably ordinary magnetoresistance. They also split the Hall signal into three channels and report a fast-moving interface layer, but the fit holds three numbers fixed in a way their own data contradict. The sample's large magnetoresistance and metallic behaviour stand; the claims of a giant Rashba effect and an exceptional interface gas do not yet.

## 2. What the paper establishes

- Growth and structure: the films are epitaxial, c-axis oriented, coherently strained over the thickness range grown, with rocking-curve width of 0.08 degrees and roughness of 0.3-0.5 nm (A-01; A-02 in its narrower form). XPS shows a Ta4+ component that grows as growth pressure falls, reaching about 10.7% (A-03, A-04); that fraction matches the Hall density of about 2e21 cm-3, which the paper does not remark on.
- The measured samples are metallic, with RRR up to about 3900 and nominal resistivity of 3e-8 to 1e-7 ohm cm at 2 K (B-01, B-03 in part), and the thickness trend shows that the film alone does not set the transport (B-05).
- The sample shows a positive MR of about 1200% at 2 K and 9 T for the 11.4 nm film (C-01), and the HLN-type expression with a free amplitude follows the low-temperature magnetoconductance data (D-02, D-06).
- At 100-300 K the Hall effect is electron-like and linear (E-01 in part), and at low temperature it is non-linear, so more than one channel conducts (E-04 in part).
- Methods done well: symmetrization and antisymmetrization of MR and Hall data are stated; a thickness series, two growth-parameter series and a supplement with fits for other thicknesses are supplied; the paper itself notes the parallel-conduction implication of its thickness trend.

## 3. Main problems

### 3.1 Critical

**No control separates the STA film from the substrate (B-03, B-04, B-07, D-08, E-05, E-06).** Every transport quantity is measured on the whole stack, grown in the condition that also reduces STO. The paper's own Fig. 3d shows rho300K rising from 1.05e-4 ohm cm (11.4 nm) to 3.7e-4 ohm cm (56.8 nm), and it concludes that bulk STA cannot account for transport (B-05). The earlier study the paper builds on (C-001) shows that the same STA on STO has a nominal resistivity of about 8e-9 ohm cm and RRR near 1e4, whereas on insulating GdScO3 it has rho of about 1e-4 ohm cm independent of temperature, and states that the single-slab reading is invalid. The present paper nevertheless treats RRR as a film-defect metric, fits rho(T) as a Fermi liquid (B-07) and fixes STA parameters in the Hall fit. A bare STO substrate or STA on a non-STO insulator, grown and measured identically, would resolve this.

**The weak antilocalization amplitude is six orders of magnitude from theory (C-05, D-01, D-07).** The text defines alpha = -1 per channel, then reports alpha of about 1e6. For the 22.3 nm film, e2/(pi h)/t is 5.5e-4 S/um, so alpha of 1e6 reproduces the plotted Delta sigma of about -5e2 S/um (Fig. 5a), a 40-50% change in conductivity. A quantum correction would be of order 5e-7 of the sheet conductance. The fit extends to 5-6 T, beyond any diffusive-regime field, with a Hall-mobility mean free path (about 200 nm at 100 K) far above l_so and l_phi. Studies of STA and SNO (C-002, C-003) use an amplitude of e2/(pi h), 2D fits, a diffusive check and, for SNO, a test of the spin-relaxation mechanism. Without these, the cusp is not shown to be quantum interference, B_so and l_so are not shown to mean spin-orbit scattering, and alpha_R = 1.2e-12 eV m (mass unstated; about 2.8 m0 reproduces it) is not established. A fit restricted to low field with alpha of order one, plus parallel-field MR, would test it.

**The Rashba coupling is not shown to be interfacial (D-08, F-03).** l_so is 9-12 nm at 2 K for all four thicknesses (Fig. 5f), and C-002 finds the same alpha_R (8.8e-13 to 1.7e-12 eV m) for STA on insulating LSAT, where there is no STO interface. No spin splitting is observed (F-03). A same-analysis comparison on STA/LSAT, STA/GdScO3 and bare reduced STO would settle where the coupling resides.

**The three-carrier Hall fit is inconsistent with the paper's own data (E-05, E-06, F-01).** mu_STA is fixed at its 300 K value (about 25-30 cm2/Vs) for 2-20 K, whereas Fig. S9b shows 730 cm2/Vs already at 100 K and Fig. 3a gives RRR of 3897. The fitted channels sum to about 0.1 S of sheet conductance (taking STO as an assumed 0.5 mm layer) against 38 S measured at 2 K for the 11.4 nm film (11.4 nm divided by 3e-8 ohm cm), and the quoted 2DEG carries about 4e-4 of the total. The hole sign is imposed (E-04), the fit covers two films and has no uncertainties, and the model and its assumptions are those of C-001, so it does not independently confirm that work. A joint fit of Rxx, Rxy and MR with free mu_STA(T) and an all-electron alternative would test it.

**The ranking among oxide interfaces is contradicted by the paper's own figure (D-09).** Fig. 5d places STA/STO (about 1.2e-3 eV nm) below AlOx/KTaO3, EuO/KTaO3, CaZrO3/STO and LaAlO3/STO, against the abstract's "ranking among the highest reported for oxide heterointerfaces". Replotting with ranges, or rewording to "comparable to other metallic oxide films", would fix it.

**The conclusion built on these (F-01, F-03).** "High-mobility platform with exceptionally strong spin-orbit coupling" depends on D-07 and E-06.

### 3.2 Major

- **E-04.** More than one channel is shown; the hole-like sign is assumed, as it was in C-001.
- **E-08.** n_2DEG changes by a factor of 3-5 over 2-20 K in Fig. 6d, not "nearly temperature-independent".
- **E-09.** The cited LAO/STO source (C-004, abstract) reports mobility above 10,000 cm2/Vs, above 3000; an order-of-magnitude advantage is not supported.

## 4. Minor and cosmetic points

- A-02: a rocking-curve width does not give dislocation density; A-05: "stoichiometric" is not quantified; A-06: the 80 nm critical thickness is not in [30] (C-002).
- B-02: five orders (text), four orders (caption), 2.4-4.6 orders (Fig. 3a); B-03: 2 K values are 3e-8 to 1e-7, not 1e-8; B-06: 8.3 nm film breaks the stated thickness trend; B-07: text and Table S1 give different A and B and the T^3 term is as large as the T^2 term at 20 K; Table S1 repeats rho0 = 8.98e-2 for 22.3 and 32.5 nm; thickness 41.2 nm (main text) versus 44.6 nm (S3, S7, Table S1).
- C-02: the ratio to thicker films is 3.5-6.7, not ten; C-03: earlier SNO and STA/STO MR values are 30-120 times larger; C-04: no data above 50 K and no Kohler plot.
- D-04: l_phi larger than the thickness shows 2D coherence, not quality; D-05: T^-1/2 with no exponent uncertainty; D-11: C-002 reports up to 1.7e-12 eV m for STA.
- E-01, E-02, E-03, E-07: single-species Hall inference, "reasonable agreement" of n with the 5d1 limit (6-20 times lower), high-temperature bulk dominance (not shown at 100-200 K) and n_STO volume versus sheet units.
- The text says c decreases with decreasing Td while the Fig. S4 caption says the opposite; "reduced oxygen pressures" is described as improved stoichiometry; reference [28] and [37] are the same article; the title says "spin splitting" but no splitting is given.
- F-02: no spin-charge conversion is measured.

## 5. Concerns raised at intake

None; this was a standard review.

## 6. References

Six references were read (Phase 4). [28]=[37] (full text): supports in part; the 2DEG, ohmic interface and three-carrier method are there, but it states the single-slab reading of resistivity and RRR is invalid and reports MR of about 40,000%. [30] (full text): supports in part; no 80 nm critical thickness; same alpha_R on LSAT without STO. [59] (full text): supports; shows the DP test and the diffusive check. [31] (abstract): contradicts the "order of magnitude above LAO/STO" use (mobility above 10,000). [43] (abstract): supports in part (SNO, 150,000%, not STA). [29] (abstract): could not be read beyond the abstract for the oxygen-dependence statement; its mobility (430 cm2/Vs) is far below 3000. Not read: [45], [55]-[58] and the Fig. 5d benchmark sources other than the record check.

## 7. Methods

The structural and chemical methods are sound for what they claim. The transport methods lack the substrate control (Topic 1), the WAL analysis lacks an amplitude, diffusive and mechanism check (Topic 4), and the Hall fit lacks joint constraints (Topic 5). Single samples, no uncertainties, data on request (Topics 7-8). See 05_methods.md.

## 8. What would settle the open questions

Smallest set resolving the Critical findings (marked *): 
1. * Bare STO substrate treated at 750 C and 3e-5 Torr, and STA on LSAT and GdScO3, each with rho(T), MR and Hall.
2. * WAL refit with alpha of order one, fit range below the transport field, parallel-field MR and a mean-free-path check.
3. * Joint fit of Rxx, Rxy and MR with free mu_STA(T) and all-electron alternative, with uncertainties.
4. Stated effective mass, DP test (tau_so versus tau_p) and uncertainties on alpha_R.
5. An independent probe of mobility and spin splitting (Shubnikov-de Haas, ARPES) or a spin-charge conversion measurement.
6. Corrected Table S1, a consistent thickness list, and a revised Fig. 5d with ranges.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: coherently strained, smooth films | established |
| C-01: positive MR of about 1200% at 2 K, 9 T | established (as a property of the sample; earlier STA/STO and SNO/STO values were larger) |
| C-05: low-field cusp is weak antilocalization | not established |
| D-07: alpha_R = 1.2e-12 eV m | not established |
| D-08: interfacial Rashba coupling | not established |
| D-09: among the highest for oxide heterointerfaces | contradicted |
| E-04: multi-channel Hall response, hole-like | established in part |
| E-06: hole-like interfacial 2DEG at about 3000 cm2/Vs | not established |
| F-03: observation of giant Rashba spin splitting | not established |
| F-01: high-mobility platform with exceptionally strong SOC | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Coherent strain and smooth surfaces | 1 | Supported | none | Medium |
| A-02 | Narrow rocking curves and dislocation density | 1 | Partially Supported | Minor | Medium |
| A-03 | Ta4+ fraction rises as pO2 falls | 1 | Supported | none | Medium |
| A-04 | Ta4+ maximum of 10.7% | 1 | Supported | none | Medium |
| A-05 | Stoichiometric, no secondary phases | 1 | Partially Supported | Minor | High |
| A-06 | Fully strained below a critical thickness of about 80 nm | 1 | Partially Supported | Minor | High |
| B-01 | Metallic temperature dependence | 1 | Supported | none | High |
| B-02 | Orders of magnitude from pO2 | 1 | Partially Supported | Minor | High |
| B-03 | Nominal 2 K resistivity of 1e-8 ohm cm | 2 | Partially Supported | Minor | High |
| B-04 | RRR as a metric of crystalline defects | 2 | Partially Supported | Minor | High |
| B-05 | Transport cannot be bulk STA alone | 2 | Supported | none | High |
| B-06 | Resistivity falls as thickness is reduced to 8.3 nm | 1 | Partially Supported | Minor | High |
| B-07 | Fermi-liquid T^2 dominates | 2 | Contradicted | Minor | High |
| C-01 | Giant MR of about 1200% at 2 K, 9 T | 2 | Supported | none | High |
| C-02 | Tenfold increase over thicker films | 1 | Contradicted | Minor | High |
| C-03 | MR consistent with earlier STA and SNO values | 1 | Partially Supported | Minor | Medium |
| C-04 | Classical Kohler-type MR above 50 K | 1 | Unsupported | Minor | High |
| C-05 | Low-field cusp is weak antilocalization | 3 | Unsupported | Critical | Medium |
| D-01 | Fitted amplitude alpha of about 10^6 | 3 | Contradicted | Critical | High |
| D-02 | The HLN-plus-B^2 expression fits the data | 1 | Supported | none | High |
| D-03 | B_so and B_phi comparable to LAO/STO | 1 | Supported | none | Medium |
| D-04 | l_phi larger than the film thickness proves quality | 1 | Unsupported | Minor | High |
| D-05 | e-e dephasing from l_phi ~ T^-1/2 | 1 | Partially Supported | Minor | Medium |
| D-06 | l_so shorter than l_phi | 1 | Supported | none | High |
| D-07 | alpha_R = 1.2e-12 eV m | 3 | Unsupported | Critical | High |
| D-08 | The Rashba coupling is interfacial | 3 | Unsupported | Critical | High |
| D-09 | Among the highest for oxide interfaces | 2 | Contradicted | Critical | High |
| D-10 | Comparable to SrNbO3 at 1.0e-12 eV m | 1 | Supported | none | Medium |
| D-11 | Exceeds other metallic oxide thin films | 1 | Partially Supported | Minor | High |
| E-01 | Linear Hall at high T shows a single species | 1 | Partially Supported | Minor | High |
| E-02 | n of 2e21 cm-3 in agreement with the 5d1 limit | 1 | Partially Supported | Minor | High |
| E-03 | High-temperature conduction is bulk STA | 2 | Partially Supported | Minor | Medium |
| E-04 | Non-linear Hall shows holes and electrons coexisting | 2 | Partially Supported | Major | Medium |
| E-05 | Fixing n_STA and mu_STA at room-temperature values | 2 | Contradicted | Critical | High |
| E-06 | High-mobility hole-like interfacial 2DEG at 3000 cm2/Vs | 3 | Unsupported | Critical | Medium |
| E-07 | n_STO of 1e16 cm-3 matches the literature | 1 | Partially Supported | Minor | Medium |
| E-08 | n_2DEG nearly temperature independent | 1 | Contradicted | Major | High |
| E-09 | Mobility an order of magnitude above LAO/STO | 2 | Contradicted | Major | Medium |
| F-01 | Establishes a high-mobility, strong-SOC platform | 3 | Unsupported | Critical | High |
| F-02 | Promising for spin-charge interconversion | 1 | Unsupported | Minor | High |
| F-03 | Observation of giant Rashba spin splitting | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., Design and realization of ohmic and Schottky interfaces for oxide electronics, Small Science 2 (2021) [28]=[37] | full_text | confirmed |
| C-002 | Okuma et al., Large Rashba spin-orbit coupling in metallic SrTaO3 thin films, Appl. Phys. Express 17, 093001 (2024) [30] | full_text | confirmed |
| C-003 | Okuma, Katayama, Ueno, Large Rashba parameter for 4d strongly correlated perovskite oxide SrNbO3 ultrathin films, Phys. Rev. Mater. 8, 015001 (2024) [59] | full_text | confirmed |
| C-004 | Ohtomo and Hwang, A high-mobility electron gas at the LaAlO3/SrTiO3 heterointerface, Nature 427, 423 (2004) [31] | abstract | confirmed |
| C-005 | Zhang et al., Extremely large magnetoresistance in high-mobility SrNbO3/SrTiO3 heterostructures, Phys. Rev. B 104, L161404 (2021) [43] | abstract | confirmed |
| C-006 | Zhang et al., Quasi-two-dimensional electron gas and weak antilocalization at the interface of SrTaO3/KTaO3, Phys. Rev. B 108, 235114 (2023) [29] | abstract | confirmed |
| C-007 | Caviglia et al., Tunable Rashba spin-orbit interaction at oxide interfaces, Phys. Rev. Lett. 104, 126803 (2010) [56] | abstract | confirmed |
| C-008 | Erratum to Dill et al., J. Appl. Phys. 137, 025702 (2025), doi:10.1063/5.0329983 (notice on [61]) | metadata | unverified |
| C-009 | Hurand et al., Field-effect control of superconductivity and Rashba spin-orbit coupling in top-gated LaAlO3/SrTiO3 devices, Sci. Rep. 5 (2015) [55] | metadata | unverified |
| C-010 | Lin et al., Interface-based tuning of Rashba spin-orbit interaction in asymmetric oxide heterostructures with 3d electrons, Nat. Commun. 10 (2019) [57] | metadata | unverified |

## Appendix C: Limits of this review

- References [45], [55], [57], [58], the Fig. 5d benchmark sources and most of the paper's other citations were checked at record level only (no outside source relied on beyond C-001 to C-007 except C-008 to C-010, which are unverified). C-004, C-005, C-006 and C-007 were read at abstract level only; the full text of [43] could not be reached.
- The supporting information of C-001 and the supplement of C-003 were not read.
- Values read from figures (resistivities, MR, n_2DEG, alpha_R in Fig. 5d, mobility in Fig. S9) are read at 100-220 dpi and are approximate; derived numbers are in 07_verification.md.
- No raw data were available (data on request); the fits could not be repeated. No spin-charge conversion or spectroscopy data exist in the paper.
- The conclusion that substrate conduction dominates rests on the paper's own thickness trend and on C-001; it was not measured here.
- Phases 3 and 7 were run by one agent, with no separate fresh-context checker (no sub-agent tool was available).
