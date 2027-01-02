# Review of "Negative magnetoresistance in strained α-Sn and α-SnGe films in an in-plane magnetic field"

| | |
|---|---|
| Paper | arXiv:2604.26168v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports low-temperature magnetoresistance (MR) of one α-Sn film (compressively strained, a Dirac semimetal by band theory) and two Sn0.98Ge0.02 films (opposite strain, topological insulator by band theory) on CdTe. The central observation holds: all three films show negative MR with the field in the film plane, both along and across the current. That shows some mechanism other than the textbook chiral anomaly produces negative MR here. The stronger statements, that the results are inconsistent with the anomaly and that the insulator-phase control excludes it, hold only in narrower form (I-1). The longitudinal and transverse signals separate strongly at high field, the SnGe films are metals whose Fermi level is probably far above the strain-induced splitting (the α-Sn density was not measured), and no angle dependence or alignment check is reported. The only α-Sn film was cracked and measured through side probes (I-2). The supporting HgTe and spin-orbit arguments are weaker than presented, but the abstract and conclusion do not depend on the transfer to α-Sn or on the proposed mechanism.

**In plain language.** Some materials are predicted to conduct better in a magnetic field because of an effect borrowed from particle physics. The authors find better conduction in a field both where that effect could occur and where they argue it could not. This shows something else is also at work, but does not show that the particle-physics effect is absent. One of the key samples was damaged and wired in an unusual way.

## 2. What the paper establishes

- Films are coherently strained, with opposite in-plane strain signs for α-Sn and Sn0.98Ge0.02, from XRD and reciprocal space maps (A-02, A-03), which places them in the predicted Dirac-semimetal and topological-insulator phases (A-04).
- The CdTe substrate does not shunt the measurement (A-05), and no β-Sn was seen right after growth (A-07).
- Negative in-plane MR in all three films, for B along and across the current (C-01, C-05, C-08); a very small positive region at low field in α-Sn (C-04, C-12).
- The SnGe films are n-type with carrier densities of order 10¹⁷ cm⁻³ (D-01, D-02).
- A non-anomaly mechanism contributes, since negative MR appears with B perpendicular to I, where the anomaly term vanishes (E-02, E-04).
- Several literature descriptions check out (F-02 to F-05, F-07), and extrinsic factors are a reasonable hypothesis for the conflicting reports (G-03).

Using an insulating substrate and reversing the strain sign by alloying are sound design choices.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The data do not exclude the chiral anomaly (E-01, E-03)

The B⊥ negative MR shows another mechanism exists, not that it is the only one. At 7.5 T the α-Sn film gives −32 % with B along the current and +18 % across it (Fig. 3a, c), and the SnGe films also keep falling for B∥ while B⊥ recovers. An extra longitudinal term is what an anomaly would add.

The insulator-phase control is also weaker than it looks. Both SnGe films are metals with about 3×10¹⁷ cm⁻³ electrons. An estimate in this review (parabolic band, m* = 0.024–0.05 m0) puts the Fermi level at 30–75 meV, against a strain splitting of order 10 meV. If α-Sn is similar (its density is not reported), its Fermi surface is not split into Weyl pockets, so the experiment does not probe the regime where the anomaly is predicted [C-001]. A magnetic field can create Weyl points at a gapless band crossing [C-007]; whether it can across the roughly 10 meV gap of SnGe is an open question raised by this review, which neither that source nor the paper computes.

The authors could reply that, on the same estimate, no anomaly is expected in these films at all. That argument differs from the paper's, depends on an unmeasured α-Sn density, and would not extend to films with the Fermi level near the nodes. What survives: the anomaly cannot be the sole cause of the in-plane negative MR, and comparable negative MR occurs without strain-induced Dirac points. Resolving it needs angle sweeps and several Fermi levels.

#### I-2: The α-Sn film was not measured as a Hall bar (B-01)

After a crack disabled one end contact, current ran between two side probes and voltage was read on the opposite edge (Sec. II C, Fig. 1b). The paper states this but claims its Hall bars remove geometry errors and treats S1 like the others. An ideal-strip calculation made for this review gives a voltage 0.62 times that of a Hall bar, and mixes the transverse resistivity change into the longitudinal with weight −0.26 (longitudinal weight 1.26). Under that model the α-Sn values at 7.5 T would be about −25 % and +8 % instead of −32 % and +18 %. The signs and the anisotropy survive; the magnitudes, the sheet resistance and the comparison with SnGe are not established. The model ignores probe width, channel ends and the crack.

## 4. Minor and cosmetic points

- A-01: the alloying statement rests on a source read only as an abstract.
- A-06: 'solely intrinsic' is not shown; doping, geometry, alignment and later-formed β-Sn are not excluded.
- E-05: HgTe supports the statement for that experiment; nothing shows the same mechanism acts in degenerate n-type α-Sn films.
- E-06: 'no crossing in a wide range of fields' holds below the stress-dependent crossing field; the abstract of [17] reports a crossing there [C-010]. [24], which the sentence cites, was not read.
- E-07: the proposed spin-orbit mechanism has no predicted size or field curve; at 1.5 T, near the top of the range the paper quotes, the longitudinal MR is only −2.0 to −3.5 %, about a tenth of the 7.5 T values.
- C-02, C-03 (wording): data stop near 7.5 T, not 8 T; S1's normal-field resistance ratio is about 5.5.
- C-06: the B⊥ sign change reads 5.2 T, not 5.5 T.
- C-07: S2 returns to zero (about +0.3 %) at 7.5 T under B⊥.
- C-09, C-11: the Ge trend rests on one film per case; S1 behaves differently under B⊥.
- C-10: the normal-field MR is not parabolic at high field.
- B-02: Fig. 1b shows Vxx on B2–B3, the text says B1–B2.
- F-01: [13] is listed as attributing negative MR to the anomaly; its manuscript reports only positive MR [C-012].
- F-06, F-08: could not be checked (full texts unavailable).
- G-01, G-02: the criticism of films on hybrid substrates is not established; [11] and [13] differ in thickness (50–200 nm against 15 nm) [C-003, C-012].
- G-04: substrate confounds were avoided, others were not.
- Table II mobilities differ by about 3 % from a recomputation (D-02). The page-1 DOI field is a placeholder.
- Oscillatory structure in Fig. 3a, c is not discussed.

## 6. References

[3], [10], [11] (longitudinal MR description), [12] support their use. [13] supports the positive-MR description but not the anomaly attribution. [17] supports the large negative MR; its abstract allows the no-crossing statement only below the crossing field. [14] could be checked only by abstract; [24], [25] and [26] were not read. Work that bears directly on the argument and is not cited: field-created Weyl nodes [C-007], negative MR without anomaly in topological insulators [C-008] and conventional conductors [C-009], and current-jetting and misalignment artefacts [C-006].

## 7. Methods

Growth and structural characterization are sound, without stated uncertainties. The Hall-bar design is sound for S2 and S3, not as used for S1. Field alignment, excitation current, linearity and symmetrization are not stated. Hall analysis is single-band and absent for S1. One film per condition, and no data statement.

## 8. What would settle the open questions

No Critical findings. In order of decisiveness for the Major ones:

1. Longitudinal MR against tilt angle (both planes), on an uncracked α-Sn Hall bar and the SnGe bars.
2. Carrier density or oscillation frequency for α-Sn, and films with the Fermi level brought near the node.
3. Probe-pair (squeeze-type) comparison to exclude inhomogeneous current.
4. Temperature dependence, to separate candidate mechanisms, including weak localization.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Strain signs place the films in DSM and TI phases | established |
| C-01: Negative in-plane MR in both states | established |
| E-01: The results are inconsistent with the chiral anomaly | established in part |
| E-02: Other mechanisms may contribute | established |
| E-03: The TI control excludes the anomaly | established in part |
| G-03: Extrinsic factors may explain conflicting reports | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dilute Ge leaves the topology unchanged | 1 | Cannot Evaluate | Minor | Low |
| A-02 | Films are coherently strained | 1 | Supported | none | High |
| A-03 | Opposite strain signs in Sn and SnGe | 1 | Supported | none | High |
| A-04 | Strain signs place the films in DSM and TI phases | 2 | Supported | none | Medium |
| A-05 | CdTe substrate does not shunt | 1 | Supported | none | High |
| A-06 | Transport is solely intrinsic | 2 | Unsupported | Minor | Medium |
| A-07 | No β-Sn seen after growth | 1 | Supported | none | Medium |
| B-01 | Hall bars eliminate geometry errors | 2 | Partially Supported | Major | Medium |
| B-02 | Which probes carried Vxx | 1 | Contradicted | Cosmetic | High |
| B-03 | Contacts stable over cool-downs | 1 | Supported | none | Medium |
| C-01 | Negative in-plane MR in both states | 2 | Supported | none | High |
| C-02 | Size of out-of-plane MR | 1 | Partially Supported | Cosmetic | High |
| C-03 | S1 longitudinal MR value | 2 | Partially Supported | Cosmetic | High |
| C-04 | Small low-field positive MR in S1 | 1 | Supported | none | High |
| C-05 | Faster transverse drop in S1 | 1 | Supported | none | High |
| C-06 | Field of sign change for S1 under B⊥ | 1 | Partially Supported | Cosmetic | High |
| C-07 | SnGe transverse MR stays negative | 1 | Partially Supported | Minor | Medium |
| C-08 | SnGe longitudinal MR negative | 2 | Supported | none | High |
| C-09 | Ge reduces the field effect | 2 | Partially Supported | Minor | High |
| C-10 | Parabolic normal-field MR | 1 | Contradicted | Minor | High |
| C-11 | Same in-plane behaviour in all samples | 1 | Partially Supported | Minor | High |
| C-12 | Essentially no positive MR | 1 | Supported | none | High |
| D-01 | SnGe films are electron-dominated | 1 | Supported | none | High |
| D-02 | Carrier density and mobility of SnGe | 1 | Supported | none | Medium |
| E-01 | The results are inconsistent with the chiral anomaly | 2 | Partially Supported | Major | Medium |
| E-02 | Other mechanisms may contribute | 2 | Supported | none | High |
| E-03 | The TI control excludes the anomaly | 2 | Partially Supported | Major | Medium |
| E-04 | No anomaly term for B⊥I | 1 | Supported | none | High |
| E-05 | HgTe shows the negative MR is not anomaly-related | 2 | Partially Supported | Minor | Medium |
| E-06 | No Landau-level crossing in compressed HgTe | 2 | Partially Supported | Minor | Medium |
| E-07 | Spin-orbit coupling of charge and spin currents explains the MR | 2 | Unsupported | Minor | Medium |
| F-01 | [11–14] attribute negative MR to the anomaly | 1 | Partially Supported | Minor | High |
| F-02 | Negative MR in bulk α-Sn | 1 | Supported | none | Medium |
| F-03 | Polaczyński et al. longitudinal MR | 1 | Supported | none | High |
| F-04 | Alam et al. tilt dependence | 1 | Supported | none | High |
| F-05 | Basnet et al. found positive MR | 1 | Supported | none | High |
| F-06 | Li et al. MR stays positive | 1 | Cannot Evaluate | Minor | Low |
| F-07 | Large negative longitudinal MR in compressed HgTe | 1 | Supported | none | Medium |
| F-08 | Negative MR in unstrained HgTe | 1 | Cannot Evaluate | Minor | Low |
| G-01 | [11]'s films are likely defective | 2 | Unsupported | Minor | Medium |
| G-02 | Disagreement of [11] and [13] indicts hybrid substrates | 2 | Unsupported | Minor | High |
| G-03 | Extrinsic factors may explain conflicting reports | 1 | Supported | none | Medium |
| G-04 | Confounding factors were avoided | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Huang, F. Liu, Tensile strained gray tin: Dirac semimetal for observing negative magnetoresistance with Shubnikov-de Haas oscillations, Phys. Rev. B 95, 201101 (2017) | full_text | confirmed |
| C-002 | C.-Z. Xu et al., Elemental topological Dirac semimetal: α-Sn on InSb(111), Phys. Rev. Lett. 118, 146402 (2017) | full_text | confirmed |
| C-003 | J. Polaczyński et al., 3D topological semimetal phases of strained α-Sn on insulating substrate, Materials Today 75, 135 (2024) | full_text | confirmed |
| C-004 | M. S. Alam et al., Quantum transport properties of the topological Dirac semimetal α-Sn, Phys. Rev. B 109, 245135 (2024) | full_text | confirmed |
| C-005 | D. T. Son, B. Z. Spivak, Chiral anomaly and classical negative magnetoresistance of Weyl metals, Phys. Rev. B 88, 104412 (2013) | full_text | confirmed |
| C-006 | R. D. dos Reis et al., On the search for the chiral anomaly in Weyl semimetals: the negative longitudinal magnetoresistance, New J. Phys. 18, 085006 (2016) | full_text | confirmed |
| C-007 | J. Cano et al., Chiral anomaly factory: Creating Weyl fermions with a magnetic field, Phys. Rev. B 95, 161306 (2017) | full_text | confirmed |
| C-008 | X. Dai, Z. Z. Du, H.-Z. Lu, Negative magnetoresistance without chiral anomaly in topological insulators, Phys. Rev. Lett. 119, 166601 (2017) | full_text | confirmed |
| C-009 | A. V. Andreev, B. Z. Spivak, Longitudinal negative magnetoresistance and magnetotransport phenomena in conventional and topological conductors, Phys. Rev. Lett. 120, 026601 (2018) | full_text | confirmed |
| C-010 | K. Takita, K. Onabe, S. Tanaka, Anomalous magnetoresistance and band crossing in uniaxially compressed HgTe, Phys. Status Solidi B 92, 297 (1979) | abstract | confirmed |
| C-011 | M. I. Dyakonov, A. V. Khaetskii, Spin Hall Effect, in Spin Physics in Semiconductors (Springer, 2017) | metadata | unverified |
| C-012 | R. Basnet et al., Magneto-transport study on Sn-rich Sn1−xGex thin films enabled by CdTe buffer layer, J. Vac. Sci. Technol. B 42, 042210 (2024) | full_text | confirmed |
| C-013 | M. P. Polak, P. Scharoch, R. Kudrawiec, The electronic band structure of Ge1−xSnx in the full composition range, J. Phys. D 50, 195103 (2017) | abstract | unverified |
| C-014 | R. Yoshizaki, S. Tanaka, Magnetic sub-band structure of HgTe under axial stress, Solid State Commun. 20, 909 (1976) | none | unverified |
| C-015 | B. Li et al., Chiral anomaly in doped α-Sn films by Fermi level tuning, Appl. Phys. Lett. 126, 093101 (2025) | abstract | confirmed |
| C-016 | O. N. Tufte, A. W. Ewald, Magnetoresistance of oriented Gray Tin single crystals, Phys. Rev. 122, 1431 (1961) | abstract | confirmed |
| C-017 | E. D. Hinkley, A. W. Ewald, Oscillatory magnetoresistance in Gray Tin, Phys. Rev. 134, A1261 (1964) | abstract | confirmed |
| C-018 | A. V. Khaetskii, Influence of the spin-orbit interaction on the magnetoresistance and Hall effect in semiconductors, Sov. Phys. Semicond. 18, 1091 (1984) | none | unverified |

## Appendix C: Limits of this review

- Most journal sources were read as preprints or repository manuscripts: [3], [10], [11], [12], [13].
- [17], [14], [15], [16], [18] abstract only; [26] record only; [24], [25] not reached. A-01 (cited to [18]), E-06 (cited to [24]) and E-07 (mechanism of [25, 26]) rest partly on these unread sources. The HgTe points (E-05, E-06) rest on the abstract of [17].
- No raw data; values were read from figures (about ±1 % MR, ±0.1 T).
- The Fermi-level, strip-geometry and spin-current estimates are this review's own and rest on the stated simplifications.
