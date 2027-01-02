# Review of "Multiple Topological States in LaAgAs2, a Failed Square-Net Semimetal"

| | |
|---|---|
| Paper | arXiv:2603.24513v1 |
| Notices on the paper | none found (arXiv listing, publisher page and Crossref record of doi:10.1038/s41535-026-00879-3) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports crystal structure, transport, quantum oscillations, ARPES and DFT for LaAgAs2, and concludes that it is a topological material with a Z2 surface state and a bulk Dirac state near the Fermi level. The structural, oscillation and ARPES results largely stand: a cis-trans distorted As layer, two small light quasi-2D orbits (94 and 158 T), concentric hole pockets and an elliptical electron pocket, and a calculation showing how the distortion removes most square-net states. The topological conclusion does not stand as written. The main reason is that the paper's own Fig. 7(b) shows a gap of about 11 meV where the bulk Dirac cone is marked, and the two-fold axes through that point in this orthorhombic crystal give no protection for such a crossing. The surface state is a drawn sketch resting on a parity table this review could not obtain. Two further quantitative statements are wrong: the agreement between ARPES and Hall carrier densities (units mixed), and the La-As "interatomic distance" (it is a layer height).

**In plain language.** The measurements of how electrons move in this crystal look largely solid. The statement that the material has special "topological" electron states is not demonstrated, and one of the two states claimed appears to be absent in the paper's own calculation. A couple of numbers used to support the argument are mistaken.

## 2. What the paper establishes

- Structure (A-01, A-02): orthorhombic Pbcm with As cis-trans chains, refined at three temperatures with twinning; bond lengths recompute from Table I.
- Transport (B-01 to B-04): metallic, anisotropy about 70, positive Hall response, apparent density 1.57e21 cm^-3 at 300 K.
- Quantum oscillations (C-01 to C-04): 94 T and 158 T seen in both magnetization and resistance, 1/cos(theta) angle dependence to 49 degrees, masses 0.094 and 0.21 m_e.
- ARPES (D-01 to D-04, D-11): a Fermi surface unlike that of square-net compounds, nearly linear hole bands without visible k_z dispersion, a strongly anisotropic electron ellipse, and twin domains resolved spatially. The photon-energy scan and the twin-resolved spots are well-chosen tests.
- Calculation (E-01 to E-04): As(2,3) and La weight at E_F, qualitative agreement with ARPES, and a controlled comparison with a hypothetical square net showing what the distortion does.

## 3. Main problems

### 3.1 Critical

#### I-1: The bulk Dirac state is not in the calculation shown (E-07, F-02, E-08, E-09)

Page 13 says two valence bands cross near E_F to form a 3D Dirac cone. In Fig. 7(b) the labelled point holds a band minimum near +14 meV and a separate maximum near +3 meV. On a two-fold axis through Γ an inversion- and time-reversal-symmetric crystal cannot protect such a crossing; for rotation axes C3, C4 or C6 is needed [C-001], and the iron-based analogue relies on C4 [C-002] (F-02). The text also calls the Dirac states "well above the Fermi level" while the figure puts the labelled point at E_F (E-08), and the assignment of the 94 T oscillation to this cone (E-09) has no area, mass or Berry-phase support. Irreducible representations and a fine k-path through the point would settle it.

#### I-2: "Multiple topological states" is not established (F-01)

With the bulk Dirac state failing (I-1), at most one topological state remains: a Z2 surface state inferred from a parity table that this review could not obtain (I-5). No measurement probes either state. A non-trivial index may still be correct, but it would not give the "multiple" states of the title and conclusion.

#### I-3: The [LaAs] motif and design guideline (F-04, F-03)

The argument quotes 0.95 A for the As-La "interatomic distance" and 1.85 A for As-Ag. Table I gives 3.06-3.11 A and 2.76 A; the quoted numbers are height differences along b (F-03). La therefore is not the closer neighbour. The motif also inherits the unestablished topological states. Buffer-layer As and La states do reach E_F.

### 3.2 Major

#### I-4: ARPES and Hall carrier densities do not agree (D-07)

The quoted 0.34 holes and 0.18 electrons are counts per a x c cell of height b, which contains 8 formula units. The ARPES net is 1.7-2.7e20 cm^-3; the Hall value is 1.2e21 cm^-3 at 2 K and 1.57e21 cm^-3 at 300 K. A two-carrier Hall effect could reconcile them (mobility ratio near 0.7), but the stated agreement is numerical coincidence between different units.

#### I-5: The Z2 index and the surface state cannot be checked (E-05, E-06)

The parity values are in Supplementary Table S1, not obtained, and the text does not say that a continuous direct gap exists, which the index needs in a metal [C-003]. The surface state in Fig. 7(b) is a sketch, as the caption says, and page 13 says the surface calculation proved difficult. A SOC-driven inversion cannot be read off Fig. 7(a,b). The claims may be correct; they are rated Cannot Evaluate.

## 4. Minor and cosmetic points

- E-08: page 13 calls both states "well above the Fermi level", but Fig. 7(b) marks the Dirac point at E_F; the abstract's "near the Fermi level" is what the other passages use.
- D-08: the electron Fermi velocities are about half of what the plotted parabola and quoted masses give.
- D-06: no calculated areas or uncertainties support "excellent agreement" on k_z warping.
- C-05, C-06: the F_beta area matches at 70 eV only; the 0.5-1 nm^-2 ARPES pocket that brackets F_alpha is not considered on p. 13.
- D-09: the inner electron pocket is only faint weight at E_F.
- D-10: "very high hole mobilities" is not borne out by the paper's own transport (a few hundred cm^2/Vs).
- E-10: the topological-quantum-chemistry cross-check reports no result.
- F-05: a 1 % strain is unlikely to undo a chain distortion of several tenths of an angstrom.
- D-05, D-12: evidence only in the supplement.
- B-01: the resistivity sentence names LaAgSb2 for LaAgAs2; the arXiv listing abstract and the PDF name different compounds in the comparison sentence; reference 75 prints garbled author names and reference 19 a different year from its record.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[21] and [30] support their use. [36] supports the existence of both states in iron-based compounds, but not the analogy, whose Dirac mechanism needs C4 symmetry. [56] gives the parity formula, which needs a continuous direct gap the paper does not state. [14], [15] and [38] could not be read. Yang and Nagaosa (2014) [C-001], not cited by the paper, bears directly on the Dirac claim.

## 7. Methods

Structure determination is sound. Transport is sound but analysed with one band where two are present. Oscillation frequencies and masses are sound; orbit assignment lacks calculated areas and phase analysis. ARPES topology and hole dispersion are sound; uncertainties are absent and electron velocities inconsistent. The square-net comparison in DFT is a good test; the topological analysis lacks representations, a gap check in the main text and a surface calculation. Data are available only on request.

## 8. What would settle the open questions

The first two form the smallest set that resolves the Critical findings on the topological states.

1. Irreducible representations and a dense k-path with SOC at the claimed Dirac point (E-07).
2. The parity table, the direct gap between bands 256 and 257 over the zone, and a (010) slab spectrum (E-05, E-06).
3. True interatomic distances with a bonding analysis and a calculation isolating the [LaAs] layer (F-03, F-04).
4. Carrier densities in cm^-3 with a two-band transport fit (D-07).
5. DFT extremal areas and masses for all pockets, and a Landau-fan analysis (C-05, E-09).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: cis-trans distortion | established |
| C-01: two frequencies | established |
| C-02: quasi-2D pockets | established |
| C-03: small effective masses | established |
| D-01: unlike square-net semimetals | established |
| D-02: quasi-2D Fermi surface | established |
| D-03: quasi-1D elliptical electron pocket | established |
| E-03: distortion removes square-net bands | established |
| E-05: Z2 index | not established |
| E-06: SOC band inversion and surface state | cannot be evaluated |
| E-07: bulk 3D Dirac cone | contradicted |
| F-01: topological material with multiple states | not established |
| F-04: new structural motif and guideline | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | cis-trans distortion | 1 | Supported | none | High |
| A-02 | phase purity | 1 | Supported | none | Medium |
| B-01 | metallic anisotropic resistivity | 1 | Supported | none | High |
| B-02 | 2D anisotropy | 1 | Supported | none | High |
| B-03 | hole-dominated Hall response | 1 | Supported | none | Medium |
| B-04 | carrier density | 1 | Supported | none | High |
| C-01 | two frequencies | 1 | Supported | none | High |
| C-02 | quasi-2D pockets | 2 | Supported | none | High |
| C-03 | small effective masses | 1 | Supported | none | High |
| C-04 | mass implies linear bands | 1 | Supported | none | Medium |
| C-05 | F_beta assigned to inner hole pocket | 2 | Partially Supported | Minor | Medium |
| C-06 | no pocket for F_alpha | 1 | Partially Supported | Minor | Medium |
| D-01 | unlike square-net semimetals | 2 | Supported | none | Medium |
| D-02 | quasi-2D Fermi surface | 2 | Supported | none | Medium |
| D-03 | quasi-1D elliptical electron pocket | 2 | Supported | none | High |
| D-04 | twinning and domain size | 1 | Supported | none | Medium |
| D-05 | fourfold MR from twinning | 1 | Cannot Evaluate | Minor | High |
| D-06 | hole-pocket areas and warping | 2 | Unsupported | Minor | Medium |
| D-07 | carrier counts and Hall agreement | 2 | Contradicted | Major | High |
| D-08 | electron velocities and masses | 1 | Contradicted | Minor | High |
| D-09 | extra small electron pocket | 2 | Unsupported | Minor | Medium |
| D-10 | high hole mobility | 2 | Unsupported | Minor | Medium |
| D-11 | ARPES-resolved doublet | 1 | Supported | none | High |
| D-12 | cleavage terminations | 1 | Cannot Evaluate | Minor | High |
| E-01 | states at E_F | 1 | Supported | none | Medium |
| E-02 | calculation vs ARPES | 1 | Supported | none | Medium |
| E-03 | distortion removes square-net bands | 2 | Supported | none | Medium |
| E-04 | tiny gap without SOC | 1 | Supported | none | Medium |
| E-05 | Z2 index | 2 | Cannot Evaluate | Major | High |
| E-06 | SOC band inversion and surface state | 2 | Cannot Evaluate | Major | Medium |
| E-07 | bulk 3D Dirac cone | 3 | Contradicted | Critical | High |
| E-08 | unoccupied TDS and TSS | 1 | Contradicted | Minor | High |
| E-09 | F_alpha from the Dirac cone | 2 | Unsupported | Major | High |
| E-10 | topological quantum chemistry cross-check | 1 | Unsupported | Minor | High |
| F-01 | topological material with multiple states | 3 | Unsupported | Critical | Medium |
| F-02 | analogy with iron-based superconductors | 2 | Contradicted | Major | High |
| F-03 | [LaAs] bond distances | 1 | Contradicted | Major | High |
| F-04 | new structural motif and guideline | 2 | Unsupported | Critical | Medium |
| F-05 | strain tunability | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | B.-J. Yang and N. Nagaosa (doi:10.1038/ncomms5898) | full_text | confirmed |
| C-002 | P. Zhang et al. (doi:10.1038/s41567-018-0280-z) | full_text | confirmed |
| C-003 | L. Fu and C. L. Kane (doi:10.1103/PhysRevB.76.045302) | full_text | confirmed |
| C-004 | X. Wu et al. (doi:10.1103/PhysRevB.108.245156) | full_text | confirmed |
| C-005 | K. Wang and C. Petrovic (doi:10.1103/PhysRevB.86.155213) | full_text | confirmed |
| C-006 | D. Rutzinger et al. (doi:10.1016/j.jssc.2009.12.021) | metadata | unverified |
| C-007 | W. Tremel and R. Hoffmann (doi:10.1021/ja00235a021) | metadata | unverified |
| C-008 | R. Hoffmann and C. Zheng (doi:10.1021/j100266a007) | metadata | unverified |

## Appendix C: Limits of this review

- The supplement (Figs. S1-S8, Table S1) was not obtained: its host is blocked by this session's network settings. D-05, D-12, E-05 and E-06 are Cannot Evaluate for that reason.
- [14], [15] and [38] were not read (no open copy found).
- [36], [21], [30] and Yang and Nagaosa were read as arXiv preprints; published versions were not opened.
- The statement that the mmm double group has only two-dimensional representations is textbook knowledge not checked against an opened source.
- Values read from figures carry the reading uncertainties given; no raw data or calculation files were available.
- The published journal version was consulted only for notices and the supplement link.
