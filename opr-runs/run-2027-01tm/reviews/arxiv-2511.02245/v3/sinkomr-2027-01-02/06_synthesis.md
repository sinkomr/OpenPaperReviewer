# Review of "Role of on-site Coulomb energy and negative-charge transfer in a Dirac semi-metal NiTe2"

| | |
|---|---|
| Paper | arXiv:2511.02245, v3 |
| Notices on the paper | none found on the arXiv abstract page (https://arxiv.org/abs/2511.02245v3) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports core-level, absorption and Ni 2p–3d resonant photoemission data on NiTe2, estimates the Ni 3d on-site Coulomb energy (Udd = 3.7 eV), fits a Ni-centred cluster model (∆ = −2.8 eV) and concludes that a finite Udd is required for NiTe2 to be a correlated Dirac semimetal. The spectra, the two-hole satellite and the negative sign of ∆ within the model stand. The necessity claim is not established: nothing in the paper computes the bands or their topology with Udd varied, and published calculations without an added on-site U already give the Dirac point and the Te p band inversions (D-03). The numerical values of Udd and ∆ are less firmly fixed than written.

**In plain language.** The measurements of how electrons behave around the nickel atoms look sound, and they indicate that electrons move from tellurium onto nickel. The paper then says that repulsion between nickel electrons is what gives the material its unusual "Dirac" electronic structure. That step is not shown, and other calculations obtain the structure without that extra ingredient.

## 2. What the paper establishes

- Clean, consistent core-level spectra at two photon energies, with plasmon losses and the Ni 2p1/2 / Te 3p1/2 overlap correctly handled (A-01 to A-05), and Te p weight dominant at EF in the hard X-ray spectrum (A-06).
- A Ni 2p–3d resonance and a satellite near 7.9 eV that crosses over from Raman to Auger behaviour: a two-hole final state on Ni (B-01, B-02). This is the paper's clearest new observation.
- Within the cluster model, a negative ∆ (C-01), a ground state dominated by ligand-hole configurations and a d count near 9 (C-08, C-09, C-11, D-05).
- NiO as a positive-∆ correlated insulator, consistent with established knowledge (C-06).

## 3. Main problems

### 3.1 Critical

#### I-1: A finite Udd is not shown to be required for the Dirac semimetal (D-03)

The support is the inequality Udd (3.7 eV) > |∆| (2.8 eV) and a schematic (Fig. 13). A single-site cluster has no momentum dependence and cannot create or remove a band inversion. DFT calculations without an added U obtain the type-II Dirac point close to EF [C-003, C-004, C-005], and the Dirac cones and inversions in this family come from the chalcogen p manifold under a trigonal crystal field [C-002, C-003]; hybridization with Ni d states affects where the Dirac point lies [C-004]. Ref. 44, cited by the paper, finds the bulk bands well described without U, and U = 5 eV moves the Dirac point to about 200 meV [C-001]. These calculations do not disprove the sentence: DFT already contains Coulomb repulsion at mean-field level, and none of them removes it. The authors could answer that "finite Udd" is therefore satisfied in them too; in that reading the statement distinguishes nothing, and it still is not demonstrated by this paper's analysis. The verdict is Unsupported, and Critical because no narrower form of the necessity claim is established. Resolving it needs bands computed with U scanned from zero. What survives: the states at EF are mainly Te p, compatible with p–p excitations (D-05).

### 3.2 Major

#### I-2: The counterfactual used for the argument is not supported (D-04)

"If Udd was <<|∆|" NiTe2 is said to become a Mott–Hubbard metal with d–d excitations. The paper's own Fig. 13c draws that regime for Udd << ∆ with a d^n ground state, that is, positive ∆. At ∆ = −2.8 eV, lowering Udd raises the d count (Fig. 10, green curves, computed down to 3.0 eV), towards a filled d shell with no d–d excitation.

#### I-3: Udd = 3.7 eV is an estimate, and it is not tested (B-04, C-05)

The satellite-minus-self-convolution difference read from Fig. 5 is 3.85 ± 0.15 eV. The simple Cini–Sawatzky construction is for filled bands, with only partial success for partly filled ones [C-007, C-008], while the model gives a d shell of about 9 electrons. Te 5p weight is not removed from the "Ni 3d PDOS", one satellite photon energy is used, and the ±0.5 eV in the figure has no derivation. The paper then says the cluster calculation checks Udd independently, but Udd is held at 3.7 eV in every comparison with spectra. A constrained-RPA value of 2.17 eV for NiTe2 exists in ref. 44 [C-001]; it is a different definition and is not discussed.

#### I-4: The fitted ∆ is not shown to be optimal (C-02)

∆ is varied one parameter at a time and judged by eye; curves from −3.5 to −2.5 eV look alike (Fig. 8). The core-hole potential is not stated. The sign of ∆ for NiTe2 survives (Fig. 8a); the quoted precision does not.

#### I-5: "Moderately correlated" and the exclusion of hybridization go further than the data (D-01, D-02)

"Moderately" has no stated criterion, and the model ground state carries 0.96 µB although the paper describes NiTe2 as a Pauli paramagnet (a single cluster cannot quench a moment itinerantly, so this is a limitation, not a contradiction). A smaller fitted Teg does not exclude covalent screening: ligand-to-Ni transfer is far larger in NiTe2 than in NiO (d10L2 23.1% against 0.4%).

## 4. Minor and cosmetic points

- C-03: the calculated 2p satellite is a doublet where the data show one broad peak; the L3 high-energy side is missing.
- C-04: text says Fk and Gk were varied together; Fig. 7b labels keep Fk = 1.0. No Slater reduction is unusual (0.5 in the companion CoTe2 study).
- C-07: for NiO the Udd = 4–8 eV and ∆ = 3–7 eV curves are nearly indistinguishable (Fig. 9), so "confirm" is too strong; Udd = 7.0 eV is taken from earlier work (p. 7).
- E-04: the paper says Ni 3d correlation has not been discussed to date. Ref. 44, cited in the same paragraph, applies DFT+U to Ni 3d, computes a screened U by constrained RPA and concludes the bulk is weakly correlated [C-001]. The sentence needs correcting; what is new here is the resonant-PES satellite and the cluster analysis.
- C-10: NiO dn is given as 9.1 on p. 9; Table III gives 8.14.
- Numbers: dn for NiTe2 is 9.04 from the quoted weights, not 9.1; Teg 1.2 eV (p. 8) against 1.8; NiO Teg 2.5 against 2.4; ∆ = 1.5 for −1.5 eV; "0.4.2%"; HAXPES captions 20 K against 25 K in Methods.
- B-03: the linear-background test is not shown. B-05, B-06: the 50% reduction compares unlike quantities; polarizability is one unisolated cause.
- E-01 to E-03, E-05, E-07: introduction statements are broader than their sources (Dirac point 76 meV in ref. 40; coexistence, not topological superconductivity, in ref. 28; no discrete Te dimers in P-3m1).
- E-08, E-09: could not be checked.
- No data or code availability statement.

## 6. References

Refs. 38, 43, 47 support their use. Refs. 39–41 support the Dirac-point and p-orbital statements in part; no statement excluding correlations was found in the text read. Ref. 44 supports the introduction's description only in part and contradicts the novelty claim. Ref. 28 supports a weaker statement. The method of refs. 58–60 was read through an open review; the originals, and refs. 66–68, could not be accessed.

## 7. Methods

Core-level work is sound. The resonant data are well presented. The gaps are in the Udd extraction (filling, Te 5p, uncertainty), the cluster fit (no residual, Udc missing, Udd never varied), the step from a cluster to band topology, small numerical inconsistencies, and no deposited data or input files.

## 8. What would settle the open questions

1. Smallest set for the Critical finding: band structure of NiTe2 with Ni U scanned from zero (DFT+U or DFT+DMFT), tracking the Dirac point and parity inversions, compared with ARPES.
2. A Cini line-shape calculation for the partly filled Ni 3d shell, with Te 5p, background and photon-energy variations and an uncertainty budget.
3. Residual maps over Udd, ∆ and Teg with the core-hole potential stated, including Udd scans against both spectra.
4. The same resonant-PES construction on NiO.
5. Deposit the spectra and QUANTY input.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: Udd = 3.7 eV | established in part |
| C-01: NiTe2 has negative ∆ | established |
| C-02: ∆ = −2.8 eV | established in part |
| C-06: NiO is a positive-∆ correlated insulator | established |
| C-11: d count raised by nearly one electron | established |
| D-01: moderately correlated negative-∆ metal | established in part |
| D-02: Teg is not why Udd is reduced | established in part |
| D-03: finite Udd required for the Dirac semimetal | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal structure | 1 | Supported | none | Medium |
| A-02 | No oxidation | 1 | Supported | none | High |
| A-03 | Plasmon satellites | 1 | Supported | none | Medium |
| A-04 | Ni 2p1/2 and Te 3p1/2 overlap | 1 | Supported | none | High |
| A-05 | Bulk and surface core levels agree | 1 | Supported | none | High |
| A-06 | EF states are mainly Te p | 2 | Supported | none | Medium |
| B-01 | Resonance of the 1.90 eV feature | 1 | Supported | none | Medium |
| B-02 | Resonant Raman to Auger satellite | 2 | Supported | none | High |
| B-03 | Linear background check | 1 | Cannot Evaluate | Minor | Medium |
| B-04 | Udd = 3.7 eV | 2 | Partially Supported | Major | Medium |
| B-05 | Udd halved relative to NiO | 2 | Partially Supported | Minor | Medium |
| B-06 | Cause of the Udd reduction | 2 | Unsupported | Minor | Medium |
| C-01 | Negative ∆ | 2 | Supported | none | Medium |
| C-02 | ∆ = −2.8 eV | 2 | Partially Supported | Major | Medium |
| C-03 | Calculations match the spectra | 1 | Partially Supported | Minor | High |
| C-04 | No Slater reduction | 2 | Partially Supported | Minor | Medium |
| C-05 | Independent check of Udd | 2 | Unsupported | Major | High |
| C-06 | NiO as positive-∆ insulator | 1 | Supported | none | Medium |
| C-07 | NiO parameters optimal | 2 | Unsupported | Minor | Medium |
| C-08 | NiTe2 ground-state weights | 2 | Supported | none | Medium |
| C-09 | Effective negative-∆ threshold | 1 | Supported | none | Medium |
| C-10 | NiO d count in the text | 1 | Contradicted | Minor | High |
| C-11 | d count raised by nearly one | 2 | Supported | none | Medium |
| D-01 | Moderately correlated negative-∆ metal | 2 | Partially Supported | Major | Medium |
| D-02 | Hybridization not the cause | 2 | Partially Supported | Major | Medium |
| D-03 | Finite Udd required for the Dirac semimetal | 3 | Unsupported | Critical | Medium |
| D-04 | Counterfactual Mott-Hubbard metal | 2 | Contradicted | Major | Medium |
| D-05 | p→p excitations | 2 | Supported | none | Medium |
| E-01 | Reported Dirac point energies | 1 | Partially Supported | Minor | High |
| E-02 | Earlier work ruled out correlations | 1 | Partially Supported | Minor | Medium |
| E-03 | Recent studies on Te 5p correlation | 1 | Partially Supported | Minor | High |
| E-04 | No prior discussion of Ni 3d correlation | 2 | Contradicted | Minor | High |
| E-05 | Ni divalent because Te dimerized | 1 | Unsupported | Minor | Medium |
| E-06 | dHvA band shifts | 1 | Supported | none | High |
| E-07 | Topological superconductor | 1 | Partially Supported | Minor | High |
| E-08 | Earlier NiO ground state | 1 | Cannot Evaluate | Minor | Medium |
| E-09 | XAS matches earlier report | 1 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. Bhatt et al., doi:10.1103/qklp-cn3m | full_text | confirmed |
| C-002 | M. S. Bahramy et al., doi:10.1038/nmat5031 | full_text | confirmed |
| C-003 | B. Ghosh et al., doi:10.1103/PhysRevB.100.195134 | full_text | confirmed |
| C-004 | S. Mukherjee et al., doi:10.1038/s41598-020-69926-8 | full_text | confirmed |
| C-005 | C. Xu et al., doi:10.1021/acs.chemmater.8b02132 | full_text | confirmed |
| C-006 | J. A. Hlevyack et al., doi:10.1038/s41699-021-00218-z | full_text | confirmed |
| C-007 | C. Verdozzi, arXiv:cond-mat/0011300 | full_text | confirmed |
| C-008 | Prabhakar, arXiv:2111.10781 | full_text | confirmed |
| C-009 | W. Zheng et al., doi:10.1103/PhysRevB.102.125103 | full_text | confirmed |
| C-010 | F. Fischer et al., doi:10.1103/PhysRevB.110.165146 | full_text | confirmed |
| C-011 | C. He et al., arXiv:2503.01337 | full_text | confirmed |
| C-012 | A. R. Shelke et al., arXiv:2511.03299 | full_text | confirmed |
| C-013 | M. Cini, doi:10.1016/0038-1098(76)91070-X | metadata | unverified |
| C-014 | A. Fujimori, doi:10.1103/PhysRevB.30.957 | metadata | unverified |
| C-015 | M. A. van Veenendaal, doi:10.1103/PhysRevB.51.13966 | metadata | unverified |
| C-016 | D. Alders et al., doi:10.1103/PhysRevB.57.11623 | metadata | unverified |
| C-017 | S. Nappini et al., doi:10.1002/adfm.202000915 | metadata | unverified |
| C-018 | M. Cini, doi:10.1016/0038-1098(77)90390-8 | metadata | unverified |
| C-019 | G. A. Sawatzky, doi:10.1103/PhysRevLett.39.504 | metadata | unverified |
| C-020 | Ref. 45 of the paper: S. Jobic | none | unverified |
| C-021 | Ref. 46 of the paper: W. Bensch et al. | none | unverified |
| C-022 | Ref. 48 of the paper: J. Zaanen, G. A. Sawatzky, J. W. Allen, ZSA scheme | none | unverified |
| C-023 | Ref. 57 of the paper: Photoionization cross-section tables | none | unverified |
| C-024 | Ref. 69 of the paper: M. A. van Veenendaal | none | unverified |
| C-025 | Ref. 70 of the paper: M. Ghiasi et al. | none | unverified |
| C-026 | Ref. 71 of the paper: J. Zaanen | none | unverified |
| C-027 | Ref. 72 of the paper: A. E. Bocquet et al. | none | unverified |
| C-028 | Ref. 73 of the paper: A. Fujimori et al. | none | unverified |
| C-029 | Ref. 74 of the paper: A. Fujimori | none | unverified |

## Appendix C: Limits of this review

- No supplementary material exists for this version.
- Cini (1976, 1977), Sawatzky (1977), Fujimori and Minami (1984), van Veenendaal et al. (1995), Alders et al. (1998) and Nappini et al. were not read.
- Most sources were read as arXiv versions, and only the relevant sections.
- Refs. 45, 46, 48, 57 and 69–74 are named but were not opened; no finding rests on them.
- The Zaanen–Sawatzky–Allen paper (ref. 48) and the cross-section tables (ref. 57) were not opened; I-2 rests on the paper's own figures.
- The arXiv listing abstract was not compared word for word.
- No spectra or model inputs are available, so no fit was repeated.
