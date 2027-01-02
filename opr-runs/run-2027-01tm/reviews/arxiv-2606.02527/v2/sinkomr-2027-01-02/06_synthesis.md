# Review of "Symmetry-Protected Weyl Band Crossings in a Triangular Altermagnet"

| | |
|---|---|
| Paper | arXiv:2606.02527, version v2 |
| Notices on the paper | none found on the arXiv abstract page (https://arxiv.org/abs/2606.02527v2) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification: partial | one source (C-001) was not opened |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports neutron, magnetization and structural data on Cr7Se8, fits a coplanar 120° antiferromagnetic order, and calculates the bands of stoichiometric CrSe with that order. The calculation gives odd-parity (f-wave-like) spin splitting and mirror-protected nodal loops in the kz = 0 plane, and these results hold for the model as stated. The statement that spin-orbit coupling turns the system into a Weyl point-nodal semimetal is contradicted by the paper's own magnetic space group: the mirror that protects the loops survives spin-orbit coupling, so surviving crossings in that plane form lines. The claim of a realized Weyl altermagnet in Cr7Se8 is established only in part, because no electronic-structure calculation or measurement refers to the real composition, and the paper says EF there should lie below the nodes. The magnetic structure is a plausible fit that has not been tested against alternatives.

**In plain language.** The authors measured how the magnetic atoms in a chromium selenide point, and then computed how electrons would behave in a simpler, idealized version of the crystal. The computer model has interesting crossing points in its electron energies. One statement about what happens when a relativistic effect is included does not follow from the symmetry the authors themselves describe. Whether the real material has these features has not been measured.

Two small notes on the version: the arXiv listing has a different title ("Nodal Loops" for "Band Crossings") and an abstract that omits the point-nodal sentence which the PDF abstract, introduction and results contain.

## 2. What the paper establishes

- Cr7Se8 has an average NiAs-type structure (A-01), with non-random local vacancy order shown by the pair distribution function (part of A-03).
- A magnetic anomaly near 220 K with in-plane anisotropy (B-02), a further low-temperature splitting (B-03), and new neutron peaks indexed by k = (1/3, 1/3, 0) that grow on cooling (B-06, B-09). The neutron patterns at three temperatures are fitted with Rw near 8 %.
- For ideal NiAs-type CrSe with in-plane 120° order and antiparallel layers: PT and translation-time reversal are broken (C-01); bands split with an f-wave-like Sz pattern (C-02, C-04, D-05), with no in-plane polarization on non-degenerate segments (C-03); near-linear Cr-d bands (C-05, C-07); nodal loops in kz = 0 without SOC, fourfold on Γ-K and twofold elsewhere, at about 0.23 × 2π/a (D-01 to D-04), explained by the horizontal mirror (D-07).
- In the calculation, stretching favours coplanar over collinear c-axis order (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The spin-orbit outcome conflicts with the stated symmetry (D-09, D-10)

P-62′m′ contains −6, that is 3/m, so the horizontal mirror Mz is an exact unitary symmetry with spin-orbit coupling. All momenta with kz = 0 are invariant under it. Bands of opposite Mz eigenvalue therefore cross on lines in that plane. Spin-orbit coupling can shift or reconnect the lines, but it cannot turn them into isolated points. This holds for any common rotation of the in-plane moments. The supplement mentions three vertical mirrors that each contain a moment (p. 15); these are symmetries only together with time reversal (D-10), and the mirror sectors on Γ-M are those of Mz. Fig. S5 computes bands only along Γ-M and Γ-K, so no calculation shows that the surviving crossings are isolated. A published three-dimensional altermagnet model has mirror-protected nodal loops that persist with spin-orbit coupling [C-004]. What stands is narrower: Dirac-like crossings on Γ-K gap, and some twofold crossings survive on Γ-M (D-08). The argument would fail only if the calculated configuration lacked Mz, which would contradict the stated structure. **Resolution:** map the smallest gap over the whole kz = 0 plane with spin-orbit coupling and give mirror eigenvalues.

### 3.2 Major

#### I-2: The realization in Cr7Se8 rests on a calculation for a different composition (F-01, F-02)

Every band structure is for vacancy-free CrSe with an imposed magnetic order. Cr7Se8 lacks one Cr site in eight, has local monoclinic vacancy order (Fig. S10) and, as the paper says on p. 8, should have EF below the nodal points. Symmetry of the average cell carries the spin splitting over; it does not establish the crossings, their energies or their sharpness. For comparison, Weyl nodes in the altermagnet CrSb were observed by photoemission [C-008]. **Resolution:** supercell calculations with vacancies, and photoemission on Cr7Se8; or word the claim as a prediction for idealized CrSe.

#### I-3: The magnetic structure is not tested against alternatives (B-07)

One model is shown. The overall Rw is dominated by nuclear peaks; there is no magnetic R factor, competing model, moment uncertainty or bound on an out-of-plane component. Powder data in hexagonal cells cannot fix some spin-direction parameters (stated for single-spin-axis structures [C-013]). A common in-plane rotation of all moments leaves these intensities unchanged, so the data do not select P-62′m′ over its rotated variants; Mz and the spin splitting do not depend on the angle, but the vertical operations and the permission for a c-axis moment do. The single-crystal anisotropy does support in-plane moments. **Resolution:** a table of all allowed models with magnetic R factors, or single-crystal neutron data.

#### I-4: The explanation for coplanar order is not established (E-02)

Cr7Se8 is slightly contracted relative to CrSe (a by 0.4 %, c by 0.9 %), while the calculated trend is for stretching. The authors argue from dilution of the Cr sublattice, but nearest-neighbour distances do not grow. The coplanar state is already 110 meV/Cr below the collinear one at zero strain, and the umbrella state reported for CrSe was not computed. **Resolution:** total energies including the umbrella state for the measured lattices, with vacancies.

## 4. Minor and cosmetic points

- f = 63.57/220 = 0.29, not 0.37 (B-04).
- Ref. [13] concerns Cr3±xSe4 with x ≤ 0.2 and so not Cr7Se8; the 147 K description matches ref. [21] [C-003], and ref. [22] reports 162 K [C-002] (A-02).
- The 50 K feature is called an AFM transition and later not a bulk transition (B-01); its defect origin is not shown (B-10).
- "Exclusively in the coplanar state" holds for mirror-protected loops, by symmetry, but not for linearly dispersing bands, which Fig. S8 also shows in the other states (D-06).
- In Fig. S9b the observed structure sits in the "3rd (AFM)" region; raising J2/J1 from there leads to ferromagnetism, not to A-type order, so the proposed route to the 50 K anomaly does not follow (E-04).
- Fig. 2d,e colour degenerate states strongly; the caption should say these projections are basis dependent (C-03). The vertical mirrors of SI D should be written as antiunitary (D-10).
- The Curie-Weiss moment is poorly constrained and the three data sets differ at 300 K (B-11); competing exchange is asserted (B-05).
- Symmetry permits a c-axis moment with SOC, and no M(H) data bound it (B-08); no bound on canting relative to CrSe (B-12).
- The column model is the best of four tried (A-03).
- The larger Cr-Cr separation is a density average; bonds contract (E-03).
- Persistence with SOC is shown on Γ-M only (D-08).
- Transport statements have no calculation (C-06, F-05); novelty of a "new class" is not argued against earlier work [C-004], [C-005], [C-006] (F-04); the isoelectronic-doping proposal has no calculation (F-03).
- Cr2+ is 3d4, not 4s23d4 (C-08, cosmetic).
- Other slips: Fig. S1 caption says 3 K, figure and methods say 10 K; Table S2 labels Se2 and Table S3 Se1; no data or code statement; CSD code "TBD".

## 6. References

Refs. [9] and [15] support their use. Ref. [11] supports the umbrella order in CrSe. Refs. [21] and [22] bear directly on the comparison phase. Ref. [13] could not be read, and its title excludes Cr7Se8. The abstract of ref. [17] does not give the CrSe lattice values. Related earlier work on splitting from 120° order without SOC [C-006] is not cited.

## 7. Methods

- **Neutron refinement:** sound for k; the spin arrangement needs model comparison.
- **Magnetometry:** clear anisotropy at 220 K; Curie-Weiss analysis weakly constrained.
- **Samples:** SXRD composition is a good check; powder and crystals differ (TN 200 and 220 K).
- **DFT:** cutoff and mesh are stated; the SOC procedure, moment size, U test and exact structure are not.
- **Symmetry:** the PT argument and the choice of Mz are sound; the point-node statement with SOC is not, and the vertical mirrors are not written as antiunitary.
- **Availability:** no data or code statement.

## 8. What would settle the open questions

1. (Resolves the Critical finding.) A kz = 0 gap map with SOC and Mz eigenvalues.
2. Cr7Se8 supercell bands, then photoemission.
3. Magnetic model comparison or single-crystal neutrons.
4. Umbrella and coplanar total energies; exchange constants with vacancies.
5. M(H) loops, heat capacity and ac susceptibility.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: Weyl altermagnet realized in Cr7Se8 | established in part |
| B-07: In-plane 120° structure | established in part |
| C-01: PT and τT broken, mirror kept | established |
| C-04: f-wave texture | established |
| D-01: Nodal loops in kz = 0 | established |
| D-02: Fourfold crossings on Γ-K | established |
| D-03: Twofold crossings elsewhere | established |
| D-09: Point-nodal semimetal with SOC | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Average NiAs structure, random vacancies | 1 | Supported | none | Medium |
| A-02 | Literature monoclinic phase, TN 147 K | 1 | Partially Supported | Minor | Medium |
| A-03 | Local vacancy columns | 2 | Partially Supported | Minor | Medium |
| B-01 | Two AFM transitions | 1 | Partially Supported | Minor | High |
| B-02 | Néel vector in plane | 1 | Supported | none | Medium |
| B-03 | Low-T bifurcation | 1 | Supported | none | High |
| B-04 | f ≈ 0.37 | 1 | Contradicted | Minor | High |
| B-05 | Strong cancelling exchange | 2 | Unsupported | Minor | Medium |
| B-06 | k = (1/3,1/3,0) | 1 | Supported | none | High |
| B-07 | In-plane 120° structure | 2 | Partially Supported | Major | Medium |
| B-08 | Full compensation | 2 | Partially Supported | Minor | Medium |
| B-09 | Moments 1.93 and 2.37 μB | 1 | Supported | none | Medium |
| B-10 | Low-T anomaly from defects | 2 | Partially Supported | Minor | Medium |
| B-11 | Ordered below Curie-Weiss moment | 2 | Partially Supported | Minor | Medium |
| B-12 | No out-of-plane moment, unlike CrSe | 2 | Partially Supported | Minor | Medium |
| C-01 | PT and τT broken, mirror kept | 2 | Supported | none | High |
| C-02 | Large spin splitting | 2 | Supported | none | Medium |
| C-03 | Sx, Sy suppressed | 2 | Supported | none | Medium |
| C-04 | f-wave texture | 2 | Supported | none | Medium |
| C-05 | 1 eV linear bands | 1 | Supported | none | High |
| C-06 | AHE route | 2 | Unsupported | Minor | Medium |
| C-07 | Cr d orbital character | 1 | Supported | none | High |
| C-08 | 4s23d4 configuration | 1 | Contradicted | Cosmetic | High |
| D-01 | Nodal loops in kz = 0 | 2 | Supported | none | Medium |
| D-02 | Fourfold crossings on Γ-K | 2 | Supported | none | Medium |
| D-03 | Twofold crossings elsewhere | 2 | Supported | none | Medium |
| D-04 | Loop radius | 1 | Supported | none | Medium |
| D-05 | Spin sign reversal | 2 | Supported | none | Medium |
| D-06 | Loops only in coplanar state | 2 | Partially Supported | Minor | Medium |
| D-07 | Mirror protection | 2 | Supported | none | Medium |
| D-08 | SOC: Γ-K gaps, Γ-M survives | 2 | Partially Supported | Minor | Medium |
| D-09 | Point-nodal semimetal with SOC | 2 | Contradicted | Critical | High |
| D-10 | Vertical mirrors | 2 | Partially Supported | Minor | High |
| E-01 | Strain favours coplanar | 1 | Supported | none | Medium |
| E-02 | Strain explains Cr7Se8 | 2 | Unsupported | Major | High |
| E-03 | Larger Cr-Cr separation | 1 | Partially Supported | Minor | High |
| E-04 | Vacancy route to A-type order | 2 | Contradicted | Minor | Medium |
| F-01 | Weyl altermagnet realized in Cr7Se8 | 3 | Partially Supported | Major | High |
| F-02 | Stoichiometric approximation | 2 | Partially Supported | Major | Medium |
| F-03 | Isoelectronic doping | 2 | Unsupported | Minor | Medium |
| F-04 | New class of materials | 3 | Unsupported | Minor | Medium |
| F-05 | Unconventional transport | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wintenberger, André, Hammann, Composition and temperature dependent magnetic structures of monoclinic chromium selenides Cr3±xSe4, x ≤ 0.2, J. Magn. Magn. Mater. 147, 167 (1995) (doi:10.1016/0304-8853(94)01663-1) | metadata | unverified |
| C-002 | Kaneko, Sugawara, Kamigaki, Abe, Yoshida, A mictomagnetic behavior of Cr7Se8, J. Appl. Phys. 53, 2223 (1982) (doi:10.1063/1.330778) | abstract | confirmed |
| C-003 | Bai, Pan, Lu, Gong, Xu, Xu, Highly sensitive magnetic properties and large linear magnetoresistance in antiferromagnetic CrxSe single crystals, J. Alloys Compd. 968, 172080 (2023) (doi:10.1016/j.jallcom.2023.172080) | full_text | confirmed |
| C-004 | Antonenko, Fernandes, Venderbos, Mirror Chern Bands and Weyl Nodal Loops in Altermagnets, Phys. Rev. Lett. 134, 096703 (2025) (doi:10.1103/PhysRevLett.134.096703) | full_text | confirmed |
| C-005 | Luo, Hu, Hu, Law, Spin Group Symmetry Criteria for Odd-parity Magnets, arXiv:2510.05512 (arXiv:2510.05512) | full_text | confirmed |
| C-006 | Hayami, Yanagi, Kusunose, Spontaneous antisymmetric spin splitting in noncollinear antiferromagnets without spin-orbit coupling, Phys. Rev. B 101, 220403 (2020) (doi:10.1103/PhysRevB.101.220403) | full_text | confirmed |
| C-007 | Corliss, Elliott, Hastings, Sass, Magnetic Structure of Chromium Selenide, Phys. Rev. 122, 1402 (1961) (doi:10.1103/PhysRev.122.1402) | abstract | confirmed |
| C-008 | Li et al., Topological Weyl altermagnetism in CrSb, Commun. Phys. 8, 311 (2025) (doi:10.1038/s42005-025-02232-9) | abstract | confirmed |
| C-009 | Makovetskii, Shakhlevich, Magnetic properties of the CrS1-xSex system, Phys. Status Solidi A 47, 219 (1978) (doi:10.1002/pssa.2210470124) | abstract | confirmed |
| C-010 | Tajima et al., Non-coplanar spin structure in a metallic thin film of triangular lattice antiferromagnet CrSe, arXiv:2403.17408 (arXiv:2403.17408) | full_text | confirmed |
| C-013 | Shirane, A note on the magnetic intensities of powder neutron diffraction, Acta Cryst. 12, 282 (1959) (doi:10.1107/S0365110X59000871) | abstract | confirmed |
| C-014 | Mugiraneza, Hallas, Tutorial: a beginner's guide to interpreting magnetic susceptibility data with the Curie-Weiss law, Commun. Phys. 5, 95 (2022) (doi:10.1038/s42005-022-00853-y) | full_text | confirmed |

## Appendix C: Limits of this review

- C-001 (ref. [13]) was reached only as a bibliographic record; publisher page refused, no open copy listed.
- C-002, C-007, C-008, C-009 and C-013 were read as abstracts only. C-003, C-004 and C-006 were read as preprints.
- Ref. [16] (source of the phase diagram) was not opened; the figure as reproduced was judged.
- No DFT or Rietveld calculation was repeated; no raw data or input files are available. The finding on spin-orbit coupling rests on symmetry reasoning, not on a new calculation.
- That the bands are doubly degenerate on M-K, which the assessment of Fig. 2d,e relies on, is a symmetry argument checked with the reviewer's own model, not with the authors' eigenvalues.
- Values read from figures carry the reading uncertainties given in the extraction.
