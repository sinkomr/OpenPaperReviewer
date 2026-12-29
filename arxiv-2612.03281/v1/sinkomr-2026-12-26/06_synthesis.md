# Review of "Spin Excitons Modulated by Magnetic Orders in a Magnetic Weyl Semimetal NdAlSi"

| | |
|---|---|
| Paper | arXiv:2612.03281v1 (listing names a published version, Phys. Rev. Lett. 137, 226502, not opened) |
| Notices on the paper | none found (arXiv listing; Crossref record of the published DOI) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all (several sources read as abstract or preprint only) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports inelastic neutron scattering on NdAlSi showing crystal-field excitations that disperse above the ordering temperature, harden and broaden at 5 K, and split at 0.4 K, and it models this with a CEF–exchange RPA calculation. The observations stand and agree with earlier work, and the model reproduces the spectra reasonably. Three things need changing. An earlier preprint, cited here only for its exchange constants, had already reported this evolution in NdAlSi (I-1). The conclusion that the CEF parameters themselves change with magnetic order, and that itinerant electrons cause the change, is not established by what is shown (I-2). And several printed details do not match the figures, including the Schottky analysis and the quoted dispersion end points (section 4). The most important reason for caution is that the decisive comparison, a single-CEF-parameter fit that fails, is not shown, while the earlier study fitted paramagnetic and lowest-temperature data with one parameter set.

**In plain language.** Neutrons were used to watch how energy packets move between neodymium atoms in a metal as it becomes magnetic, and the measured changes look real. A very similar measurement had been reported before. The paper's explanation that the atoms' local electric environment is altered by the conduction electrons is a reasonable idea, but it has not been demonstrated.

## 2. What the paper establishes

- A clear set of spectra at 15, 5 and 0.4 K: a mode near 4.2 meV that disperses periodically by about 0.2–0.3 meV above ordering (B-02, B-04); hardening and broadening at 5 K (B-05, B-06); resolved branches and new modes near 0.8 and 2.3 meV at 0.4 K (B-09).
- The specific heat and entropy (A-01, A-02, A-04), consistent with independent measurements.
- A paramagnetic level scheme that reproduces the cut (C-01); a check made for this review shows it also reproduces the heat-capacity maximum to within about 10 %.
- Splitting explained by the two exchange fields of the up-down-down order (C-09, C-10), and an RPA model that reproduces peak energies well (C-02, C-03), with the dispersion somewhat underestimated.
- The observation itself and the usefulness of NdAlSi for such studies (D-02, D-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The evolution across the three phases had already been reported for NdAlSi (D-01)

The introduction says earlier studies focused mainly on insulators, leaving the evolution in itinerant systems "largely unexplored". Lygouras et al. (arXiv:2412.20743, December 2024), which is ref. 49 of this paper, report in NdAlSi dispersive crystal-field excitons, hardening and broadening in the incommensurate phase, splitting with 0.8 and 2.3 meV modes in the commensurate phase, and a CEF–exchange RPA model of the paramagnetic and commensurate data [C-001]. Yang et al. (ref. 47) report the powder temperature evolution [C-002]. The paper cites ref. 49 only for exchange interactions. Several of the works cited for the "insulating magnets" statement are on metals [C-005, C-006, C-007, C-008]. What is new here (an independent data set and a phase-dependent CEF parametrization) should be stated against that work. The sentence is hedged ('mainly', 'largely') and is about itinerant systems in general, so it is judged too broad rather than false. Confidence: medium (the preprint's text was read; the metals were checked from abstracts).

#### I-2: A change of the CEF parameters, and its itinerant-electron origin, are not established (C-04, C-05, C-06, D-03)

*What is shown.* Changing B20, B22, B40 and B42 between the paramagnetic and ordered phases gives spectra that match the data.

*What is missing.* The statement that a fixed-CEF model cannot work (C-04) has no figure or number in the main text. It matters because exchange fields alone raise transitions out of the ground state: splitting a ground doublet by Δ0 lowers its lower member by about Δ0/2. With the paper's Δ0 = 0.87 and 2.31 meV (Fig. 2g) that is 0.4 and 1.2 meV, comparable to the observed hardening of roughly 0.4–0.8 meV. This first-order estimate ignores excited-state splitting and mixing and does not decide the question; it shows that the answer needs a quantitative comparison. Ref. 49 fitted 10 K and 0.2 K data with one CEF set [C-001] (a joint fit, not a paramagnetic-only set; the 5 K phase was not fitted). Nine CEF terms are not fixed by about three resolved paramagnetic features [C-001], so failure of one paramagnetic parameter set would not exclude others.

*The itinerant origin* (C-06, D-03) then rests on excluding magnetoelasticity (C-07, itself unsupported) and on the known reconstruction of bands by magnetic order [C-004]. No estimate of the effect on the CEF parameters is given.

*What would resolve it.* One joint fit of all three temperatures with a single CEF set, shown with χ² next to the two-set fit; parameter uncertainties; a DFT or point-charge estimate of the parameter change. Confidence: medium (the Supplemental Material was not available and may contain part of this).

## 4. Minor and cosmetic points

- A-03: the printed Schottky expression lacks the degeneracy factor; as printed its maximum is 0.439 R = 3.65 J/mol K, against about 9.3 measured. A ratio of 4 (as drawn in the Fig. 1d inset) gives 10.4 at 15.5 K.
- A-05: integrating the stated expression saturates at R ln 2 (printed) or R ln 5 (with degeneracy), so the red curve from 0 to about 18.6 J/mol K is not that integral. State what was plotted.
- B-03: the figures give about 4.0 meV at (1/2,1/2,0) and 4.2–4.3 at (1,1/2,0), not 3.8 and 4.4. Also, (1,1/2,0) is not an N point of the body-centred tetragonal zone.
- B-01: the third paramagnetic feature is a weak shoulder near 6.5–6.8 meV (6.78 in Fig. 2g), not 6.3.
- B-07: hardening is not confined to the incommensurate phase; the 0.4 K lines are hardened too.
- C-07: absence of a structural transition does not exclude magnetostrictive changes of the CEF.
- C-08, C-11: the minimal parametrization and the unresolved 5 K magnon cannot be checked without the supplement.
- D-05: ref. 12 (rare-earth mononitrides) does not belong among the tritelluride CDW citations [C-009].
- C-03 (note, verdict Supported): the calculated dispersion is 0.15 versus about 0.2–0.3 meV at 15 K and 0.30 versus about 0.45 meV at 5 K (reading uncertainty ± 0.07 meV); the calculated 15 K peak at (1,1/2,0) differs between Fig. 2(d) (4.30) and Fig. 3(a) (about 4.14 meV).
- Fig. 2(d–f) list Ei = 7.7 meV, which the text does not otherwise mention.

## 6. References

Refs. 47 and 39 support the sentences they are attached to; ref. 31 supports the magnetic statements, and its preprint does not show the structural point. Ref. 49 supports the exchange statement and overlaps the paper's main results. Refs. 20, 23, 24 and 25 concern metals although cited around a statement about insulators. Ref. 12 does not support its use. Refs. 28 and 30 appear to be CEF rather than magnon studies (abstracts only). The record lookup of the 48 identified references found no discrepancy beyond extraction artefacts.

## 7. Methods

INS data are clear and internally consistent across temperatures, but resolution, sample mass and integration ranges are not in the main text and one momentum direction is shown. Specific heat agrees with independent work; the two-level analysis is faulty as printed. Parameter values, uncertainties and the rejected fixed-CEF fit are not in the main text. No data or code statement.

## 8. What would settle the open questions

1. Joint single-CEF fit of all three temperatures against the phase-dependent fit, with χ² and parameter counts (smallest set for I-2).
2. A paragraph comparing with refs. 47 and 49 and stating what is new (I-1).
3. Parameter tables with uncertainties; data along (00l).
4. DFT or point-charge estimate of the CEF change; thermal expansion through both transitions.
5. Corrected Schottky expression and red curve; fitted peak positions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: dominant PM mode disperses | established |
| B-04: it is a spin exciton | established |
| B-05: hardening and broadening at 5 K | established |
| B-09: splitting and new modes at 0.4 K | established |
| D-02: observation of dispersive spin excitons | established |
| C-03: model accounts for dispersions and splitting | established |
| C-05: effective CEF renormalization | established in part |
| C-06: itinerant reconstruction as its origin | established in part |
| D-03: interplay of 4f states, itinerant electrons, order | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Specific-heat anomalies | 1 | Supported | — | High |
| A-02 | Entropy reaches R ln 10 | 1 | Supported | — | High |
| A-03 | Printed Schottky expression | 1 | Contradicted | Minor | High |
| A-04 | Effective gap of about 4 meV | 1 | Supported | — | High |
| A-05 | Entropy curve from the two-level model | 1 | Contradicted | Minor | High |
| B-01 | PM excitation energies | 1 | Partially Supported | Minor | Medium |
| B-02 | PM mode disperses | 2 | Supported | — | High |
| B-03 | Quoted dispersion end points | 1 | Contradicted | Minor | High |
| B-04 | Identification as spin exciton | 2 | Supported | — | High |
| B-05 | Hardening and broadening at 5 K | 2 | Supported | — | High |
| B-06 | Lower-mode shift and width | 1 | Supported | — | Medium |
| B-07 | Hardening only in the AFM phase | 1 | Contradicted | Minor | High |
| B-08 | Temperature dependence from ref. 47 | 1 | Supported | — | Medium |
| B-09 | Splitting and low-energy modes at 0.4 K | 2 | Supported | — | High |
| C-01 | PM level scheme and cut | 2 | Supported | — | High |
| C-02 | 5 K cut agreement | 1 | Supported | — | Medium |
| C-03 | Model reproduces dispersions and splitting | 2 | Supported | — | Medium |
| C-04 | Failure of the fixed-CEF model | 2 | Cannot Evaluate | Major | Medium |
| C-05 | CEF parameters must change | 2 | Partially Supported | Major | Medium |
| C-06 | Itinerant reconstruction as origin | 3 | Partially Supported | Major | Medium |
| C-07 | Magnetoelastic origin excluded | 2 | Unsupported | Minor | Medium |
| C-08 | Minimal four-parameter variation | 2 | Cannot Evaluate | Minor | Medium |
| C-09 | Two site types explain the splitting | 2 | Supported | — | High |
| C-10 | Origin of the 0.8 and 2.3 meV modes | 1 | Supported | — | High |
| C-11 | Unresolved 5 K magnon response | 1 | Cannot Evaluate | Minor | Low |
| D-01 | Gap statement and prior work | 2 | Partially Supported | Major | Medium |
| D-02 | Observation of dispersive spin excitons | 2 | Supported | — | High |
| D-03 | Interplay including itinerant electrons | 2 | Partially Supported | Major | Medium |
| D-04 | Platform statement | 1 | Supported | — | Medium |
| D-05 | Tritelluride background citations | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. J. Lygouras et al., Magnetic excitations and interactions in the Weyl ferrimagnet NdAlSi, arXiv:2412.20743 (2024) | full_text | confirmed |
| C-002 | L. Yang et al., Crystalline electric field excitations in the Weyl semimetals RAlSi (R = Ce, Pr, Nd), Phys. Rev. B 112, 054439 (2025) | full_text | confirmed |
| C-003 | J. Gaudet et al., Weyl-mediated helical magnetism in NdAlSi, Nat. Mater. 20, 1650 (2021) | full_text | confirmed |
| C-004 | C. Li et al., Emergence of Weyl fermions by ferrimagnetism in a noncentrosymmetric magnetic Weyl semimetal, Nat. Commun. 14, 7185 (2023) | full_text | confirmed |
| C-005 | V. Zimmermann et al., Coherent propagation of spin-orbit excitons in a correlated metal, npj Quantum Mater. 8, 53 (2023) | abstract | confirmed |
| C-006 | R. J. Birgeneau, J. Als-Nielsen and E. Bucher, Magnetic excitons in singlet-ground-state ferromagnets, Phys. Rev. Lett. 27, 1530 (1971) | abstract | confirmed |
| C-007 | J. G. Houmann et al., Magnetic excitations and magnetic ordering in praseodymium, Phys. Rev. Lett. 34, 587 (1975) | abstract | confirmed |
| C-008 | J. A. Blanco, R. M. Nicklow and D. Schmitt, Paramagnetic excitations in singlet ground state PrNi2Si2, Phys. Rev. B 56, 11666 (1997) | abstract | confirmed |
| C-009 | F. Natali, B. J. Ruck, N. O. V. Plank, H. J. Trodahl et al., Rare-earth mononitrides, Prog. Mater. Sci. 58, 1316 (2013) | full_text | confirmed |
| C-010 | Y. Xiao et al., Inelastic neutron scattering study of crystal field excitations of Nd3+ in NdFeAsO, Phys. Rev. B 88, 214419 (2013) | abstract | confirmed |
| C-011 | A. V. Tarasov et al., Crystal electric field and properties of 4f magnetic moments at the surface of the rare-earth compound TbRh2Si2, Phys. Rev. B 106, 155136 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

- The published Physical Review Letters version and its Supplemental Material were not obtained (HTTP 403). The published text may differ from v1 and the supplement may answer parts of I-2 and C-08, C-11.
- Refs. 47, 31, 39, 12, 28 read as preprints; refs. 20, 23, 24, 25, 30 as abstracts.
- Ref. 26 (book) and the remaining background references were checked for record only.
- Values from figures were read from rendered pages and colour scales, with about ± 0.07 meV in energy; no raw data were available.
