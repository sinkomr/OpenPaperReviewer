# Review of "Ambient-Pressure Organic Dirac Electron State in α-(BETS)2AuCl2"

| | |
|---|---|
| Paper | arXiv:2602.21398v1 |
| Notices on the paper | none found on arXiv or Crossref; the publisher's page could not be opened |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The letter reports transport measurements on α-(BETS)2AuCl2 and band calculations, and concludes that the salt realises a Dirac electron state at ambient pressure. The measurements stand: a large positive in-plane magnetoresistance, a negative interlayer magnetoresistance with a low-temperature upturn, and an anisotropy about 20 times smaller than reported for related salts. The calculation gives a massive Dirac semimetal with small pockets. The word "demonstrated" does not stand: the transport resembles a known Dirac system in shape but includes no test specific to a Dirac dispersion, and no computed quantity is compared with a measured one. The salt is a good candidate.

**In plain language.** A new organic crystal conducts electricity in ways that look like materials whose electrons behave as if they had almost no mass. Computer calculations agree that it could be one. The measurements do not yet rule out other explanations.

## 2. What the paper establishes

- **Structure** (A-02, A-03, A-04): a layered salt with layers 4.5% closer than in the iodine analogue and nearly the same in-plane area. The cell arithmetic reproduces.
- **Transport** (B-01, B-02, B-03, B-04, B-07): the anisotropy, the zero-field temperature dependence and both magnetoresistance effects are visible in Fig. 2.
- **Resemblance** (B-05, B-06, B-09): the curve shapes resemble published pressurised α-(ET)2I3 behaviour, and the magnetoresistance suggests reasonably mobile carriers.
- **Calculation** (C-01, C-02, C-04, C-05, C-06, C-07, C-08, C-09): spin–orbit coupling of the expected size opens a gap of a few meV, interlayer dispersion leaves small pockets, and the iodine analogue is more two-dimensional.
- **Background** (D-04, E-02, E-03, E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A Dirac state is indicated, not demonstrated (D-01, D-02, D-07)

The case has two parts that are not tied together quantitatively. The transport data are temperature sweeps at four fields, one data set per direction. There are no field sweeps, angle dependence, Hall data, quantum oscillations or spectroscopy. The identification of the α-(ET)2I3 Dirac state that the paper compares with used field sweeps, angle dependence and a functional form for the interlayer resistivity (Tajima et al., https://arxiv.org/abs/0812.0857). A B^1.5 law for in-plane magnetoresistance is reported for other organic Dirac salts under pressure (Kobara et al., https://arxiv.org/abs/2010.09160). Where its stated range overlaps this paper's data (25 and 50 kOe, 20–30 K), points digitised from Fig. 2 give exponents of about 0.8–1.1. Two points under different conditions show an untested comparison, not a disproof. The interlayer negative magnetoresistance is the most suggestive observation and is consistent with a zero-mode Landau level. The calculation uses a single-particle treatment of the 150 K structure, and the paper itself says correlations are not negligible. The platform statement in the abstract depends on the same point.

**What would resolve it:** field and angle sweeps with a fit to the zero-mode form, Hall measurements, and a low-temperature structure.

#### I-2: The role of the anion alignment is not isolated (D-06)

Closer layers, larger calculated interlayer velocity and smaller anisotropy are supported. The summary attributes them to the alignment of AuCl2. AuCl2 is also a shorter anion than I3 (from typical bond lengths recalled by this review, not checked), which by itself could bring the layers closer. No calculation separates length from orientation. The I3 calculation is at 30 K and the AuCl2 one at 150 K; that mismatch does not favour the paper's direction.

**What would resolve it:** calculations that vary anion length and orientation separately at one temperature.

## 4. Minor and cosmetic points

- **A-01:** the main text calls the salt new. BETS2AuCl2, with structure and band calculation, was reported in 2025 (abstract only read); the SM mentions an independent "isostructural" study.
- **A-05:** "without significantly altering the intralayer interactions": Table S1 shows changes of up to 15% (ta2) and 34% (tb4).
- **A-06:** both crystal sizes in the SM are labelled as the interlayer direction.
- **B-08:** "cannot be explained by standard semiconductor models" does not exclude current-path or scattering effects.
- **C-03:** the interlayer integral 2.28 meV is not tabulated; the repository could not be reached.
- **D-03:** the zero-mode mechanism is stated as what "will occur" without a calculation for the gapped case.
- **D-05:** "naturally accounts for" rests on a qualitative argument; no ρ(T) is computed.
- **E-01:** α-(BETS)2I3 is not the only organic conductor tested at ambient pressure; α-STF2I3 has published transport, susceptibility and optics (https://doi.org/10.3390/cryst10040270, abstract).
- **Data (Topic 2):** zero-field ρ∥ has an unexplained step of about 13% near 58 K, and the 90 kOe ρ⊥ trace is noisy with two sets of points.
- **Citations:** refs. 16 and 17 treat α-(BETS)2I3 but are cited, with ref. 18, for the role of correlation in α-(ET)2I3 (abstracts read: https://doi.org/10.1103/PhysRevB.102.235116, https://doi.org/10.1103/PhysRevB.105.205123; no claim verdict rests on it). Ref. 22 lacks a page.

## 6. References

The deep-dives (refs. 8, 9, 19, 22, 33, 35, 37, 38, 39, 40) found each source supporting the statement it is cited for, within the access reached. Refs. 19, 22 and 39 were read as abstracts only; most others as arXiv versions. Ref. 18 carries a Crossref correction entry (2023) whose content was not obtained; no verdict rests on it.

## 7. Methods

Structure determination and the calculation setup are described well enough to follow, and Wannier bands are shown against DFT. Gaps: crystal count, current and contacts are not given; no field sweeps or Hall data; interlayer integrals are not tabulated; structures at different temperatures are compared.

## 8. What would settle the open questions

1. Field and angle sweeps of ρ⊥ at fixed temperatures, fitted to the zero-mode form (smallest set for I-1, with item 2).
2. Hall effect for carrier density and mobility.
3. A second crystal per geometry, with contacts documented and the 58 K step examined.
4. Quantum oscillations or a spectroscopic probe of the dispersion.
5. Low-temperature structure, a computed ρ(T), and calculations separating anion length and orientation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: positive in-plane magnetoresistance | established |
| B-07: negative interlayer magnetoresistance | established |
| B-09: resemblance to pressurised α-(ET)2I3 | established |
| C-06: calculated massive Dirac semimetal | established |
| D-01: transport strongly indicates a Dirac-like state | established in part |
| D-02: Dirac electron state demonstrated | established in part |
| D-06: anion alignment enhances coupling | established in part |
| D-07: platform for bulk Dirac fermions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | new salt | 1 | Partially Supported | Minor | Medium |
| A-02 | layered structure | 1 | Supported | none | Medium |
| A-03 | anion position and orientation | 1 | Supported | none | Medium |
| A-04 | interlayer contraction | 1 | Supported | none | High |
| A-05 | stronger 3D, intralayer unchanged | 2 | Partially Supported | Minor | Medium |
| A-06 | crystal dimensions | 1 | Partially Supported | Minor | High |
| B-01 | resistivity anisotropy | 2 | Supported | none | Medium |
| B-02 | zero-field temperature dependence | 1 | Supported | none | High |
| B-03 | distinct from BETS I3, like pressurised ET I3 | 1 | Supported | none | Medium |
| B-04 | positive in-plane MR | 2 | Supported | none | High |
| B-05 | high mobility | 2 | Supported | none | Low |
| B-06 | two-step increase | 2 | Supported | none | Medium |
| B-07 | negative interlayer MR | 2 | Supported | none | High |
| B-08 | not explained by standard semiconductor models | 2 | Partially Supported | Minor | Medium |
| B-09 | resemblance to pressurised α-(ET)2I3 | 2 | Supported | none | Medium |
| C-01 | spin-mixing elements | 1 | Supported | none | High |
| C-02 | comparable to earlier SOC estimate | 1 | Supported | none | High |
| C-03 | interlayer transfer integral | 2 | Cannot Evaluate | Minor | Medium |
| C-04 | SOC gap | 2 | Supported | none | High |
| C-05 | Fermi pockets | 2 | Supported | none | Medium |
| C-06 | calculated massive Dirac semimetal | 2 | Supported | none | Medium |
| C-07 | crossings without SOC | 1 | Supported | none | High |
| C-08 | I3 salt more 2D | 1 | Supported | none | High |
| C-09 | correlation non-negligible | 1 | Supported | none | Medium |
| D-01 | transport strongly indicates Dirac state | 3 | Partially Supported | Major | Medium |
| D-02 | DE state demonstrated at ambient pressure | 3 | Partially Supported | Major | Medium |
| D-03 | zero-mode mechanism | 2 | Partially Supported | Minor | Medium |
| D-04 | low-temperature positive MR may differ | 1 | Supported | none | Low |
| D-05 | band structure accounts for transport | 2 | Partially Supported | Minor | Medium |
| D-06 | anion alignment causes the coupling | 2 | Partially Supported | Major | Medium |
| D-07 | platform for bulk Dirac fermions | 2 | Partially Supported | Major | Medium |
| E-01 | only organic conductor studied at ambient pressure | 1 | Contradicted | Minor | Medium |
| E-02 | α-(ET)2I3 Dirac state above 1.5 GPa | 1 | Supported | none | High |
| E-03 | α-(BETS)2I3 Dirac-like with small gap | 1 | Supported | none | High |
| E-04 | [Pt(dmdt)2] claim | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Yamamoto and T. Naito (doi:10.1107/S2053229625008204) | abstract | confirmed |
| C-002 | T. Sato (doi:10.1103/PhysRevLett.125.146601) | full_text | confirmed |
| C-003 | T. Nomoto (doi:10.1038/s41467-023-37293-3) | full_text | confirmed |
| C-004 | D. Liu (doi:10.1103/PhysRevLett.116.226401) | full_text | confirmed |
| C-005 | R. Kobara et al. (doi:10.7566/JPSJ.89.113703) | full_text | confirmed |
| C-006 | N. Tajima (doi:10.1103/PhysRevLett.102.176403) | full_text | confirmed |
| C-007 | S. Sugawara et al. (doi:10.1143/JPSJ.79.113704) | abstract | confirmed |
| C-008 | S. M. Winter (doi:10.1103/PhysRevB.95.060404) | full_text | confirmed |
| C-009 | S. Kitou et al. (doi:10.1103/PhysRevB.103.035135) | full_text | confirmed |
| C-010 | T. Naito and R. Doi (doi:10.3390/cryst10040270) | abstract | confirmed |
| C-011 | B. Zhou et al. (doi:10.1039/C9CC00218A) | abstract | confirmed |
| C-012 | M. Inokuchi et al. (doi:10.1246/bcsj.68.547) | abstract | confirmed |
| C-013 | R. D. dos Reis et al. (arXiv:1606.03389) | abstract | confirmed |
| C-015 | N. Tajima (doi:10.1143/JPSJ.69.543) | abstract | confirmed |
| C-016 | N. Tajima (doi:10.1143/JPSJ.75.051010) | abstract | confirmed |
| C-017 | D. Ohki et al. (doi:10.1103/PhysRevB.102.235116) | abstract | confirmed |
| C-018 | D. Ohki et al. (doi:10.1103/PhysRevB.105.205123) | abstract | confirmed |
| C-019 | D. Ohki et al. (doi:10.1103/PhysRevB.107.L041108) | abstract | confirmed |

## Appendix C: Limits of this review

- The published J. Phys. Soc. Jpn. version was not opened (HTTP 403).
- The authors' data repository was not reachable; the CCDC file was not opened.
- Refs. 19, 22, 39, the Naito and Doi paper and several background sources were read as abstracts only; other sources mostly as arXiv versions.
- The publisher's full text of Naito and Doi could not be fetched (network refusal); the E-01 verdict rests on its abstract.
- Values from Fig. 2 were digitised from a 400 dpi render (about ±3%); exponents use two or three fields.
- Anion lengths and the remark on PBE meV accuracy are recollection, not checked; no verdict of Contradicted rests on them.
