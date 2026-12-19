# Review of "Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3/SrTiO3 heterointerface"

| | |
|---|---|
| Paper | arXiv:2612.16445v1 (Arafath, Mohan, Santhosh, Muduli; submitted 10 Dec 2026), main text and Supplementary Material read |
| Notices on the paper | none found (arXiv landing page: no journal reference, correction or withdrawal) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0-6); Phase 7 by a separate agent, Sonnet 5.5, effort high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial: 7 of 11 outside sources opened and confirmed or corrected (4 in full text, 3 as abstracts); 4 checked by bibliographic record only and marked unverified (Appendix B) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows metallic SrTaO3 (STA) films of 8-57 nm on SrTiO3 (STO) by pulsed-laser deposition and reports a very high residual resistivity ratio, a magnetoresistance of about 1200% at 2 K and 9 T, a Rashba parameter αR ≈ 1.2×10^-12 eV m from a weak-antilocalization fit, and a hole-like interfacial two-dimensional electron gas with mobility ∼ 3000 cm²/Vs from a three-carrier Hall fit. The growth, structure, large resistivity ratio, large magnetoresistance and high-temperature Hall results are described credibly. The headline results are not established. The antilocalization fit has an amplitude prefactor of ∼ 10^6, which means it reproduces the classical magnetoresistance and not quantum interference; the Rashba value, the "giant" splitting and the assignment to the interface rest on that fit. The three-carrier Hall fit holds the film mobility at its 300 K value at 2 K, against the paper's own data, and imposes the hole-like sign. The single most important reason is the first: the quantity that carries both the "giant Rashba" title and the abstract is the output of a fit that does not measure what it is named for.

**In plain language.** The authors made a thin metallic film on a common oxide crystal and measured how its resistance changes with temperature and magnetic field. They say the results show an unusually strong spin-orbit effect at the interface and an unusually fast-moving layer of electrons there. But the film itself carries almost all the current, and the analysis used to find the spin-orbit strength fits a large ordinary effect with a number that is a million times too big for the quantum effect it is meant to describe. The mobility comes from a fit whose input values contradict the authors' own data. The films are interesting and the measurements are worth having; the conclusions are not yet supported.

## 2. What the paper establishes

- **Growth and structure.** The films are epitaxial with a nearly constant c-axis over 8.3-56.8 nm, sub-nanometre roughness and a narrow rocking curve; one reciprocal-space map shows an in-plane match to STO (A-01, A-04). The strain of about −2.5% is computed correctly from the stated lattice parameters, although the bulk value is calculated (A-03, A-04).
- **Chemistry.** XPS shows a Ta4+ fraction that rises as growth pressure falls, to 10.7% (A-09, A-10); with the bulk electron density 1.55×10^22 cm^-3, 10.7% gives a number close to the Hall density of the thinnest film.
- **Resistivity.** The 2 K resistivity of the best film is about 3.6 orders below its 300 K value (RRR ≈ 3900, B-02), and 4.7 orders below that of the film grown at 3×10^-4 torr (B-01). The paper's own numbers imply an electronic mean free path of 6-23 µm in an 11 nm film, which shows the measured resistivity is that of parallel conduction in film and substrate and not of the film alone (B-04).
- **Magnetoresistance.** MR ≈ 1200% at 2 K and 9 T in the 11.4 nm film is read consistently from Fig. 4a (C-01).
- **Hall effect.** The Hall response is linear and electron-like at 100-300 K, with n ≈ 10^21 cm^-3, mobility rising from ≈ 25 cm²/Vs at 300 K, and the film is inferred to dominate conduction (E-01, E-04, E-05). The low-temperature Hall curves are nonlinear, with a slope that grows with field, which in a multi-carrier model indicates carriers of both signs; that they are separate parallel channels is not shown (E-06, in part).
- **Fits and context.** The curves in the fit figures follow the data (D-02, E-08), which is not by itself a test. The comparison value for SrNbO3 is of the right order (D-09). The introduction's statements about [28] and [30] and the expectation of Rashba splitting are fair (F-01 to F-04).

## 3. Main problems

### 3.1 Critical

**1. The weak-antilocalization fit is a fit of classical magnetoresistance (C-05, D-01).** The prefactor α ∼ 10^6 multiplies e²/πh ≈ 1.2×10^-5 S, so the fitted amplitude is about 12 S per square: the measured field-induced change of conductance of the 22.3 nm film at 5 T is about 5×10^2 S/µm, i.e. 47% of σ, about 3×10^5 e²/h per layer. A quantum correction from one or two coherent layers is of order e²/h. The paper explains the size by "numerous parallel conduction channels", but no mechanism makes a three-dimensional film into 10^6 coherent layers and the fits in the closest published work fix the prefactor [C-002, C-003]. The cusp at low field cannot be assigned to weak antilocalization from this analysis. Evidence: Eq. 2, Fig. 4, Fig. 5a, Fig. S8. What would resolve it: films on an insulating substrate, fixed-prefactor ILP analysis of the sheet magnetoconductance after removing the classical term, and a gate or angle series.

**2. The Rashba parameter, the "giant spin splitting" and the "interfacial" assignment are not established (D-08, D-12, D-13, F-05).** Everything in the title and abstract follows from the fit in the first finding. In addition: the effective mass is not stated (the quoted value needs m ≈ 2.6-3.2 m0; with m0 it would be 3-4×10^-12); the paper's own lSO of 4-12 nm gives αR from 1.1 to 3.4×10^-12 eV m, a factor of three, with no uncertainty; no spin splitting is computed or measured; HLN was used for a Rashba system without testing the mechanism; no control separates the interface from the film or the substrate. The conclusion "establish STA/STO as a high-mobility platform with exceptionally strong spin-orbit coupling" (F-05) inherits all of this. What would resolve it: the measurements in the first finding plus a measured or calculated splitting 2kFαR with kF and mass.

### 3.2 Major

**3. The three-carrier Hall analysis does not support the 2DEG mobility or its assignment to the interface (E-06, E-07, E-11, E-12, E-13).** The film mobility is fixed at its 300 K value of 25 cm²/Vs for the 2-20 K fits, although the paper itself says it rises on cooling (730-1060 cm²/Vs by 100 K, Fig. S9b); the three fitted channels together carry at most about 0.1 S per square, at least 300 times less than the measured 32-38 S per square at 2 K, so they are not the channels that carry the current; the 2DEG sign is imposed in the fit (s2DEG = +1), although the curvature of Fig. 6a does point to an opposite-sign contribution, and its location at the interface is assumed; n2DEG varies by a factor of 3-4.5 with temperature although the text says it is nearly constant (E-10); no uncertainty is given. The source of the method calls such fits semi-qualitative with large errors [C-001]. The nonlinear Hall effect itself is real and its curvature indicates carriers of both signs, but a negative-curvature part of the film's own band structure would give the same curvature [C-001]. The comparison "an order of magnitude higher than conventional oxide 2DEGs" ignores STO 2DEGs of more than 10^5 cm²/Vs reported in [28] and cannot be checked against [31]. What would resolve it: a joint Hall and magnetoresistance fit with the film parameters free, an all-electron alternative, a gated or depth-resolved measurement.

**4. "Among the highest" Rashba values is not supported by the paper's own figure (D-10).** In Fig. 5d, AlOx/KTO, EuO/KTO and CaZrO3/STO sit 6-10 times above STA/STO, and LaAlO3/STO is higher; the STA value is within the range of [30] (STA on LSAT), which called its value comparable to LAO/STO [C-002]. The figure also labels SrNbO3 as on STO while [59] concerns LSAT (D-09).

## 4. Minor and cosmetic points

- Rocking curve compared with the literature without values; the same plot appears as Fig. 1f and S4c (A-02). Bulk lattice parameter is a calculated value (A-03). "Critical thickness ∼80 nm" is not in [30], whose films degrade above ≈ 25 nm (A-05). Text and Fig. S4b disagree on the direction of c against Td (A-06). SEM and elemental maps are mentioned but not shown (A-07); stoichiometry is not quantified (A-08). Resistivity change is not proportional to the Ta4+ change (A-11); "resolve the microscopic link" is too strong (A-12).
- "Five orders" and "four orders" of resistivity reduction in text and caption (B-01); "10^-8 Ω cm" is a rounded value (B-03). Table S1 does not contain A and B as quoted, three B values are 100 times off Fig. S7 and one ρ0 is duplicated (B-05). T³ exceeds T² above ≈ 17-19 K, so "dominant T²" holds below that only (B-06). The 3×10^-4 torr sample shows an upturn below 4 K (B-07). Pt comparison (B-08).
- "Tenfold" MR enhancement is 3.5-6.7 times (C-02); the literature comparison for MR is selective (C-03); the field dependence statement is loose (C-04).
- lφ falls as T^-0.7 to -0.9, not T^-1/2 (D-05), which also weakens the electron-electron assignment (D-06); lφ above the thickness does not mean quality (D-07), and the 41.2 nm film has lφ below its thickness; Bso is not far above Bφ at 50 K (D-04); LAO/STO comparison ranges could not be checked (D-03); αR does not exceed STA on LSAT or SrNbO3 (D-11).
- n differs between the two films by a factor of 3 and is 8-22 times below the d1 limit (E-02, E-03); the STA/KTO mobility cited is 7 times lower than 3000 cm²/Vs (E-14).

## 5. Concerns raised at intake

Not applicable (standard review; none given).

## 6. References

- [28] = [37] (Zhang et al.) supports the report of an interfacial 2DEG at STA/STO but calls its own Hall analysis semi-qualitative, reports MR up to ≈ 40,000% and an STO 2DEG range above 10^5 cm²/Vs, and treats low-temperature resistivity as that of parallel channels, none of which the paper carries over (F-01, E-13, B-04) [C-001].
- [30] (Okuma et al., STA on LSAT) supports the scarcity of Rashba studies (F-02) and gives an αR range that overlaps the present value (preprint 0.9-1.7×10^-12 eV m; published abstract, up to 0.99×10^-12 eV m); it does not give the ∼80 nm critical thickness (A-05) [C-002]. [59] supports the SrNbO3 comparison value and shows the ILP, fixed-prefactor method the paper does not follow [C-003].
- [55] (Hurand et al.) shows Bφ linear in T for LAO/STO, in conflict with the steeper present dependence [C-010]. [43] and [29] could be read as abstracts only and report mobility and MR values lower or higher than claimed as stated in C-03 and E-14 [C-006, C-007]. [33] is a theoretical study [C-008]. [45] is the standard theory and was only checked by record [C-004]. [31] could not be read [C-011]. Not cited but expected: Knap et al. 1996 for ILP fitting [C-009].
- All 57 records with a DOI matched the paper's reference text after DOIs not printed in the paper were looked up; [28] and [37] are the same work.

## 7. Methods

Seven topics were examined in `05_methods.md`. Sound: substrate preparation, thickness calibration against XRR, structural series, XPS peak model, the large RRR, the MR measurement and the high-temperature Hall measurement. Gaps: the prefactor and the missing mass and mechanism test in the WAL fit; fixed 300 K film parameters and an assumed sign in the Hall fit; no insulating-substrate control and no gate or angle series; no uncertainties on any fitted headline quantity, no sample counts and an unexplained film selection; data "upon reasonable request". Of the 35 checklist items, 33 depart from the standard and two could not be judged.

## 8. What would settle the open questions

Smallest set for the Critical findings (marked *):

1. * STA films of the same thickness on an insulating substrate and a bare annealed STO substrate, measured identically (resolves the film, substrate and interface question).
2. * ILP fit with fixed prefactor to the low-field sheet magnetoconductance, with mass, kF, fit window and uncertainties, and a τSO against τp test.
3. * A gate-voltage or angle-dependent WAL series, or a spin-resolved measurement, to show a Rashba splitting and tie it to the interface.
4. Joint Hall and MR fit with free film parameters, an all-electron alternative, and uncertainties on n2DEG and μ2DEG.
5. A table of the oxide-interface αR values with a common mass convention; corrected Table S1; raw unsymmetrized data; the 8.3 and 56.8 nm film results; experimental bulk lattice parameter.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: coherent strain from the RSM | established |
| C-01: MR ≈ 1200% at 2 K and 9 T | established |
| C-05: low-field cusp is weak antilocalization | not established |
| D-08: αR ≈ 1.2×10^-12 eV m | not established |
| D-10: among the highest for oxide interfaces | established in part |
| D-12: observation of giant Rashba spin splitting | not established |
| D-13: Rashba parameter belongs to the interface | not established |
| E-06: nonlinear Hall as evidence of hole- and electron-like carriers | established in part |
| E-11: mobility ∼ 3000 cm²/Vs | established in part |
| E-12: emergent hole-like 2DEG at the interface | established in part |
| F-05: high-mobility platform with exceptionally strong SOC | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Coherent strain from the reciprocal space map | 1 | Supported | none | Medium |
| A-02 | Rocking curve compared with the literature | 1 | Partially Supported | Minor | Low |
| A-03 | Bulk lattice parameter taken from [33] | 1 | Partially Supported | Minor | Medium |
| A-04 | Epitaxial strain of about −2.5% | 1 | Supported | none | High |
| A-05 | "Critical thickness ∼80 nm as demonstrated in earlier studies [30]" | 2 | Partially Supported | Minor | High |
| A-06 | Lattice parameter against growth conditions | 1 | Partially Supported | Minor | High |
| A-07 | Smooth, defect-free films with homogeneous composition | 1 | Partially Supported | Minor | High |
| A-08 | XPS survey and "stoichiometric" Sr, Ta, O | 1 | Partially Supported | Minor | High |
| A-09 | Ta4+ fraction of about 10.7% | 1 | Supported | none | Medium |
| A-10 | pO2 governs oxygen stoichiometry and valence | 2 | Supported | none | Medium |
| A-11 | Transport "correlates directly" with XPS | 2 | Partially Supported | Minor | Medium |
| A-12 | "Resolve the microscopic link between oxygen vacancy formation and metallic transport" | 2 | Partially Supported | Minor | High |
| B-01 | Size of the resistivity drop with pO2 | 1 | Partially Supported | Cosmetic | High |
| B-02 | RRR from 31 to 3897 | 1 | Supported | none | High |
| B-03 | Low-temperature resistivity "approximately 10^-8 Ω cm" | 1 | Partially Supported | Minor | High |
| B-04 | Transport cannot come from the STA layer alone | 2 | Supported | none | High |
| B-05 | Fermi-liquid parameters | 1 | Unsupported | Minor | High |
| B-06 | Dominant T² dependence and electron-electron scattering | 2 | Unsupported | Minor | Medium |
| B-07 | No low-temperature upturn | 1 | Partially Supported | Minor | Medium |
| B-08 | Room-temperature resistivity comparable to Pt | 1 | Partially Supported | Cosmetic | Low |
| C-01 | MR of about 1200% at 2 K and 9 T | 2 | Supported | none | High |
| C-02 | "Tenfold increase compared to thicker films" | 1 | Partially Supported | Minor | High |
| C-03 | MR "consistent with values previously reported" for STA and SrNbO3 [43] | 1 | Partially Supported | Minor | Medium |
| C-04 | Field dependence of the MR | 1 | Partially Supported | Minor | Medium |
| C-05 | The low-field cusp is weak antilocalization | 2 | Unsupported | Critical | High |
| D-01 | The prefactor α ∼ 10^6 | 2 | Contradicted | Critical | High |
| D-02 | The model fits the data accurately | 2 | Supported | none | Medium |
| D-03 | Bso and Bφ comparable with LAO/STO | 1 | Cannot Evaluate | Minor | Low |
| D-04 | Bso exceeds Bφ below 50 K | 1 | Partially Supported | Minor | High |
| D-05 | Exponent p = 1/2 | 1 | Contradicted | Minor | High |
| D-06 | Electron-electron dephasing | 1 | Partially Supported | Minor | Medium |
| D-07 | lφ greater than the thickness "confirms the exceptional quality" | 2 | Unsupported | Minor | Medium |
| D-08 | Rashba parameter αR ≈ 1.2×10^-12 eV m | 3 | Unsupported | Critical | High |
| D-09 | SrNbO3 value of 1.0×10^-12 eV m | 1 | Supported | none | Medium |
| D-10 | "Ranking among the highest reported for oxide heterointerfaces" | 2 | Partially Supported | Major | High |
| D-11 | αR exceeds other metallic oxide thin films | 2 | Partially Supported | Minor | High |
| D-12 | "Observation of giant Rashba spin splitting" | 3 | Unsupported | Critical | High |
| D-13 | The Rashba parameter belongs to the interface | 3 | Unsupported | Critical | High |
| E-01 | Linear Hall response with negative slope at high temperature | 1 | Supported | none | High |
| E-02 | n ≈ 2×10^21 cm^-3, temperature independent | 1 | Partially Supported | Minor | Medium |
| E-03 | Agreement with ntheory ≈ 1.55×10^22 cm^-3 | 1 | Partially Supported | Minor | Medium |
| E-04 | Room-temperature mobility ≈ 25 cm²/Vs, rising on cooling | 1 | Supported | none | High |
| E-05 | Conduction dominated by the STA layer at 100-300 K | 1 | Supported | none | Medium |
| E-06 | Nonlinear Hall as evidence for hole- and electron-like carriers | 2 | Partially Supported | Major | Medium |
| E-07 | Fixing parameters ensures a unique, physically meaningful fit | 2 | Contradicted | Major | Medium |
| E-08 | Eq. 3 reproduces the Hall data with high accuracy | 2 | Supported | none | Medium |
| E-09 | nSTO ≈ 10^16 cm^-3 matches oxygen-deficient STO | 1 | Supported | none | Medium |
| E-10 | n2DEG nearly temperature independent | 1 | Contradicted | Minor | High |
| E-11 | "Exceptionally high" mobility ∼ 3000 cm²/Vs | 2 | Partially Supported | Major | Medium |
| E-12 | An emergent hole-like 2DEG at the interface | 2 | Partially Supported | Major | Medium |
| E-13 | Mobility an order of magnitude above oxide 2DEGs | 2 | Unsupported | Major | Medium |
| E-14 | Consistent with other STA films and 5d oxides [29, 65] | 1 | Partially Supported | Minor | Low |
| F-01 | STA on STO generates a high-mobility 2DEG [28] | 2 | Supported | none | Medium |
| F-02 | Few experimental Rashba quantifications [30] | 1 | Supported | none | High |
| F-03 | STA/STO couples a metallic overlayer to the 2DEG | 1 | Supported | none | Medium |
| F-04 | Broken inversion symmetry is expected to give Rashba splitting | 1 | Supported | none | High |
| F-05 | STA/STO as a high-mobility platform with exceptionally strong SOC | 3 | Unsupported | Critical | High |

Totals: 57 claims; 18 Supported, 25 Partially Supported, 9 Unsupported, 4 Contradicted, 1 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [28] = [37] Zhang et al., Small Science 2 (2021), doi:10.1002/smsc.202100087 | full text of the arXiv preprint (2110.12032) | confirmed; preprint may differ from the published version |
| C-002 | [30] Okuma et al., Appl. Phys. Express 17, 093001 (2024), doi:10.35848/1882-0786/ad7932 | full text of the arXiv preprint (2403.12612); abstract of the published version (OpenAlex); publisher page blocked | corrected (one attribution reworded in Phase 7, A-03); preprint |
| C-003 | [59] Okuma et al., Phys. Rev. Materials 8, 015001 (2024), doi:10.1103/physrevmaterials.8.015001 | full text of the arXiv preprint (2209.09730v1) | confirmed; preprint |
| C-004 | [45] Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 63, 707 (1980), doi:10.1143/PTP.63.707 | record only | unverified: record matches; not opened |
| C-005 | [60] Vurgaftman et al., J. Appl. Phys. 84, 4966 (1998), doi:10.1063/1.368741 | abstract (Crossref) | confirmed (abstract) |
| C-006 | [43] Zhang et al., Phys. Rev. B 104, L161404 (2021), doi:10.1103/PhysRevB.104.L161404 | abstract (OpenAlex) | confirmed (abstract) |
| C-007 | [29] X. Zhang et al., Phys. Rev. B 108, 235114 (2023), doi:10.1103/PhysRevB.108.235114 | abstract (OpenAlex) | confirmed (abstract) |
| C-008 | [33] Ali et al., Mater. Chem. Phys. 162, 308 (2015), doi:10.1016/j.matchemphys.2015.05.072 | record only | unverified: title and record only |
| C-009 | Knap et al., Phys. Rev. B 53, 3912 (1996), doi:10.1103/PhysRevB.53.3912 (not cited by the paper) | record only | unverified: record confirmed; content not read |
| C-010 | [55] Hurand et al., Sci. Rep. 5, 12751 (2015), doi:10.1038/srep12751 | full text of the arXiv version (1503.00967) | confirmed; preprint |
| C-011 | [31] Ohtomo and Hwang, Nature 427, 423 (2004), doi:10.1038/nature02308 | record only | unverified: not read; erratum on record |

## Appendix C: Limits of this review

- References [43], [29] and [60] were read as abstracts only, [33], [45], [31] and the uncited Knap paper by record only; the LAO/STO values attributed to [31], [56], [57] and the Bso and Bφ ranges could not be checked (D-03, E-13).
- [28], [30], [59] and [55] were read as arXiv preprints, not the published versions.
- Values read from figures (Figs. 3-6, S7, S9) carry reading errors of 10-30% as noted in the claim blocks; recomputations were done in Python in the work folder. The fitted parameters could not be re-derived because the paper gives no data.
- No source data or code was available ("upon reasonable request"). The paper's raw data were not seen.
- Phase 7 (verification of this review's own citations) was done by a separate agent; see `07_verification.md`. Statements that rest on the four unverified sources are marked in the claim blocks.
- No integrity or image-duplication screening beyond ordinary reading of the figures was done.
