# Review of "Direct Observation of the Zigzag Edge States of a Supramolecular Diatomic Kagome Lattice"

| | |
|---|---|
| Paper | arXiv:2609.02567v1 (published in Nano Letters 26, 12146, doi:10.1021/acs.nanolett.6c03195) |
| Notices on the paper | none found (arXiv abstract page and Crossref record) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supporting Information was not available. Two of the five outside sources (C-001, C-003) were read as abstracts only.

## 1. Summary

The paper reports that a triptycene derivative forms an ordered star (diatomic Kagome) lattice on Pb(111), with zigzag boundaries, and that STM shows the graphene-type topological edge state there. The structure is well shown. Enhanced dI/dV along a zigzag edge at 1.42 V is observed and is compatible with the calculated state ES5 (D-02, C-03). The assignment is weaker than "direct evidence" (D-04): the main text shows no off-peak maps, set point, normalised spectra or control edge, and the bulk peak lies only 30 mV away, well within the widths. The statement that the Zak phase "dictates" the states holds for the ideal model only (C-07).

**In plain language.** The molecules clearly line up into the intended pattern. Something extra is seen along the island's edge at one voltage, as the model predicts. The measurements shown do not yet rule out ordinary reasons for an edge to look brighter. The theoretical "protection" of the edge state is less firm than the wording suggests.

## 2. What the paper establishes

- An ordered star lattice of Trip-Phz on Pb(111), with lattice constant about 1.92 nm and a consistent commensurate cell; mirror domains; molecule-intact zigzag edges in the areas shown (A-01, A-03, A-04, A-05, A-06).
- Unoccupied molecular features at about 1.0-1.5 V that are absent on bare Pb, with no occupied states down to -2 V (B-01, B-02).
- Edge spectra peaking at 1.42 V and a bright boundary band in the map at that bias (D-01, D-02).
- The tight-binding bands, Dirac points and ES5 reproduce in an independent calculation, and the Zak-phase sum matches the ES5 momentum range (C-01 to C-04, C-06).
- The novelty statement, as worded for graphene-type states, stood against a limited search (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The edge signal is not yet tied specifically to the edge state (D-04, D-05)

The spectra carry no stabilisation condition or normalisation, no control edge is shown, and maps at other biases are only in the unavailable supplement (D-03). Constant-current conditions can change peak positions, line shapes and map patterns [C-003]. The absolute edge-minus-bulk signal is largest near 1.42 V, but the first-row/bulk ratio is about 0.9 at 1.31 V, 1.4 at 1.42 V and 1.6 at 1.585 V (about ±1.5 pS reading error per trace). The edge feature is wider than 0.3 V, against a calculated gap of 0.06 eV. In an independent nearest-neighbour calculation the outermost-column/bulk ratio at the ES5 energy is 1.9, 1.2 and 1.1 for half-widths of 15, 40 and 75 meV. Map and Fig. 4(b) are both confined to the edge molecules, but the agreement is visual. What would resolve it: constant-height or normalised line spectra and multi-bias maps on several zigzag edges and one other edge, compared with a broadened simulation.

#### I-2: "Dictated by" the Zak phase is stronger than the model supports (C-07)

The lattice has no chiral symmetry, as the paper itself says. The calculation gives every site the same energy, though the outer arm of each edge molecule has no partner. Shifting only that site by ±0.10 eV removes the isolated in-gap state at ky = π while the bulk, and so the Zak phase, is unchanged; at ±0.05 eV it survives. What would resolve it: the edge on-site energy from DFT on Pb(111).

#### I-3: The flat-band signature is not shown (D-11)

The introduction and the Fig. 3 caption state that Dirac and flat band signatures are confirmed. The results text says only two of four lower-manifold features are visible, and no feature is identified as a flat band. Stating the Dirac-manifold match only, or resolving a flat-band feature, would settle this.

#### I-4: "Ideal platform" (E-02)

The paper argues from the upright moieties and the simple orbital structure (p. 12). Yet spectral features 0.1-0.3 V wide are comparable to or larger than the band and gap scales, so ideality is not shown; an ordered and usable platform is.

## 4. Minor and cosmetic points

- A-02: the 100 × 80 nm² island is not visible in Fig. 2(a), which spans about 50 nm.
- A-07: "predominantly zigzag" has no statistics.
- A-08: ref. 32 does not report that armchair edges predominate in graphene [C-002].
- B-04, B-05: the substrate argument cites work on Ag(111), not Pb(111) [C-001].
- B-06: the 1.48 V feature is near the noise of the differentiated trace; processing is not described.
- C-05: "preclude such states" conflicts with ref. 22, which finds corner states in this parameter regime [C-004].
- C-02 (a note, verdict Supported): Fig. 4 needs H = -Σ t c†c with negative t; state the convention.
- D-06, D-07: right-handed edge states rest on one map; the disorder explanation is not tested.
- B-03, D-03, D-08, D-09: the decisive evidence is only in the supplement.
- D-10: "largely explained" holds for the upper bands (to 0.03 V); the assignment of the two lower shoulders to four calculated features is loose and not unique.
- Fig. 4(d) is labelled Z(ky) though it plots band phases, and its right axis end reads -π. No data or code statement.

## 6. References

Ref. 43 supports the Zak-phase method, not robustness to an edge potential. Ref. 22 supports the existence of prior boundary-state observations and contradicts one side statement. Ref. 36 supports the substrate argument only for Ag(111) (abstract read). Ref. 32 does not support the edge-abundance statement. Ref. 35 and most background references were not read.

## 7. Methods

Structural imaging and the tight-binding band calculation are sound. The gaps are in edge spectroscopy (set point, normalisation, off-peak maps, controls), numerical differentiation, an edge-parameter test of the model, a quantitative theory-experiment comparison, and counts of edges.

## 8. What would settle the open questions

1. Constant-height or normalised dI/dV across several zigzag edges, 1.1-1.6 V, with maps at off-peak biases (most decisive; settles I-1).
2. A non-zigzag or defective edge as control.
3. DFT with Pb(111) including edge molecules, giving the edge on-site energy (I-2).
4. Broadened LDOS(x, V) simulation and a fitted energy table (I-1, I-3).
5. The Supporting Information (Figs. S1-S4, Movie S1).

There are no Critical findings; items 1 and 3 address the two most consequential Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: ordered star lattice with zigzag edges on Pb(111) | established |
| A-06: the imaged edge is zigzag | established |
| D-04: direct evidence for graphene-type edge states | established in part |
| C-07: topological states dictated by the Zak phase | established in part |
| D-11: Dirac and flat band signatures confirmed | established in part |
| E-01: such states not observed before | established |
| E-02: ideal platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Lattice formed | 2 | Supported |  | High |
| A-02 | Island size | 1 | Cannot Evaluate | Minor | High |
| A-03 | Lattice parameter | 1 | Supported |  | Medium |
| A-04 | Superstructure | 1 | Supported |  | High |
| A-05 | Both chiralities | 1 | Supported |  | Medium |
| A-06 | Edge type shown | 1 | Supported |  | High |
| A-07 | Zigzag dominance | 2 | Partially Supported | Minor | High |
| A-08 | Contrast with graphene | 1 | Unsupported | Minor | High |
| B-01 | Unoccupied molecular bands | 1 | Supported |  | Medium |
| B-02 | No occupied states | 1 | Supported |  | High |
| B-03 | Spots are LUMOs | 1 | Cannot Evaluate | Minor | Medium |
| B-04 | Weak substrate overlap | 2 | Partially Supported | Minor | Medium |
| B-05 | Substrate minor in bands | 2 | Partially Supported | Minor | Medium |
| B-06 | Four bulk features | 2 | Partially Supported | Minor | Medium |
| C-01 | Transfer integrals | 1 | Supported |  | Medium |
| C-02 | Band structure and ordering | 1 | Supported |  | High |
| C-03 | Edge states in gaps | 1 | Supported |  | High |
| C-04 | Edge-state extent | 1 | Supported |  | Medium |
| C-05 | Hu states precluded | 2 | Contradicted | Minor | Medium |
| C-06 | Zak phase arithmetic | 1 | Supported |  | Medium |
| C-07 | Topologically dictated | 2 | Partially Supported | Major | Medium |
| D-01 | Edge spectra peak | 1 | Supported |  | High |
| D-02 | Maps bright at edge | 2 | Supported |  | Medium |
| D-03 | Only near 1.42 V | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | Direct evidence for edge states | 3 | Partially Supported | Major | Medium |
| D-05 | Assignment to ES5 | 2 | Partially Supported | Major | Medium |
| D-06 | Right-handed edge states | 2 | Partially Supported | Minor | Medium |
| D-07 | Disorder explains weakness | 1 | Unsupported | Minor | Medium |
| D-08 | Wider-area confirmation | 2 | Cannot Evaluate | Minor | High |
| D-09 | Lower-bias edge states | 2 | Cannot Evaluate | Minor | Medium |
| D-10 | TB explains data | 2 | Partially Supported | Minor | Medium |
| D-11 | Flat bands observed | 2 | Partially Supported | Major | Medium |
| E-01 | Not observed before | 2 | Supported |  | Low |
| E-02 | Ideal platform | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nemoto et al., ACS Nano 2024 | abstract | confirmed |
| C-002 | Kobayashi et al., PRB 2005 | full_text | confirmed |
| C-003 | Ziegler et al., PRB 2009 | abstract | confirmed |
| C-004 | Hu et al., Nat. Commun. 2023 | full_text | confirmed |
| C-005 | Delplace et al., PRB 2011 | full_text | confirmed |

## Appendix C: Limits of this review

- Supporting Information, including Methods, Figs. S1-S5 and the movie, was not obtained (publisher returned HTTP 403).
- Ref. 36 (C-001) and Ziegler et al. (C-003) were read as abstracts only; ref. 35 and background references were not read.
- Values from Fig. 3(d) were digitised from the rendered figure.
- The recalculation is a nearest-neighbour model with equal tunneling weights; it is not a simulation of the STM measurement.
- The search for prior observations was brief.
