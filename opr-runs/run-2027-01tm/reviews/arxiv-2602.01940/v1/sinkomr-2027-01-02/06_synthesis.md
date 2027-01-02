# Review of "Fe-DCA Metal-Organic Frameworks on the Bi2Se3(0001) Topological Insulator Surface"

| | |
|---|---|
| Paper | arXiv:2602.01940v1 |
| Notices on the paper | none found on the arXiv abstract page. A journal version (doi:10.1021/acsomega.6c01621) exists and was not reviewed [C-015] |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that co-depositing iron and dicyanoanthracene (DCA) on Bi2Se3(0001) at room temperature gives two ordered two-dimensional phases, A (cell 18.1 Å) and B (19.0 Å). Phase A is assigned to a hydrogen-bonded Fe1DCA3 lattice; phase B is said to match nothing known or calculated and not to be the mixed honeycomb-kagome (MHK) network. The two ordered lattices are well shown by diffraction, and threefold motifs are imaged. The structural assignments are weaker than written. No measurement shows that Fe is in the ordered units. The paper's own twisted MHK model, 18.96 Å, matches the phase-B cell and is rejected only by eye. The recipe for phase A and the stability ordering of the phases are stated without data. The single most important gap is the missing chemical and image-simulation evidence that would tell the candidate structures apart.

**In plain language.** The authors grew very thin ordered films of an organic molecule and iron on a special material and measured their repeating patterns well. The pictures are consistent with their proposed building blocks, but do not prove what the blocks are made of. One of the structures they set aside still fits their size measurement.

## 2. What the paper establishes

- Co-deposition produces two distinct ordered superstructures (A-02), with long-range order (A-03), cells of about 18.1 and 19.0 Å (A-05) at 23.4 and 10.9 degrees to the substrate axes (A-06). My own estimate from the published patterns, a ratio of 1.04 ± 0.02, agrees with the 5 % size difference.
- Real-space imaging shows a hexagonal array of three-lobed units (B-01), also in small islands after cooling (B-03). The STM period I read from Fig. 3a is 1.81-1.85 nm.
- Within the stated DFT setup, adsorption favours the A-sized cell (C-03), a twisted Fe2DCA3 arrangement with an 18.96 Å cell results on Bi2Se3 (C-06, C-07), and the authors report that they found no mechanism that stabilises their preferred phase-B model.
- The substrate work is a useful control: LEIS and LEEM-IV support a Se-terminated surface with Bi clusters (F-01, F-03).
- Several literature statements check out (D-01, D-10, D-11), and the Fe dose estimate is consistent (A-12).

## 3. Main problems

### 3.1 Critical

None. Each headline claim stands in a narrower form.

### 3.2 Major

#### I-1: Iron coordination and the phase-A structure are not observed (A-01, B-02, B-06, C-13)

The assignment of three-lobed features to Fe(DCA)3 rests on their shape and on a DFT cell size (18.1 Å measured, 17.95 Å calculated). There is no spectroscopy of the film, no DCA-only deposition and no simulated image. A metal-free layer is not the likeliest reading: the paper reports that DCA sticks poorly to Bi2Se3 (p. 16), and on NbSe2 pure DCA packs unlike the trigonal metal-coordinated lattice [C-003]. Neither point is a control on this surface, so a metal-free or differently coordinated layer still has to be excluded by measurement. The only STM image that might show phase A (Fig. 4b) is stated by the authors to be either two A domains or an A-B boundary. Resolve with N 1s and Fe core-level spectroscopy, a DCA-only control and STM of a phase-A-majority film.

#### I-2: Phase B and the MHK rejection (C-09, C-11, C-12, D-02)

The planar MHK network (20.6 Å calculated) is excluded by size. The twisted one is not. Page 13 says the measured 19.0 Å "matches the calculated twisted MHK unit cell (18.96 Å)", which conflicts with the abstract's "no match to either known or DFT-calculated systems" as far as the cell goes. The rejection rests on the images looking symmetric, on a "majority" of images lacking an interwoven structure, and on comparisons with planar networks. No STM image is simulated for the twisted model, whose appearance at 1-1.8 V is therefore unknown; STM follows the local density of states, not atom positions [C-014]. The size comparison with literature MHK lattices (D-02) leaves out this model. The suggested alternative, Fe1DCA3 in the larger cell (C-10, minor), is one that the paper's own DFT disfavours, as the authors say. "More complex bonding" (C-12) is inferred from the failure to assign, not measured. Resolve with simulated STM for each model, an Fe:N ratio for a phase-B-only film, and energies on a common footing.

#### I-3: The stability ordering of the phases has no data (A-09)

The statement that B is more stable than A rests on an annealing run with no figure, no temperature for A and no repetition, while DFT prefers the A cell. A weaker minority phase could simply fade from view first. Resolve with LEED intensity against temperature for both spot sets.

## 4. Minor and cosmetic points

- A-08: no deposition rate is given for phase A, and the whole tested DCA range is the one called low.
- C-08: the adsorption-site mechanism has no site energies; it concerns the twisted model, which the paper does not assign to either phase.
- C-10: phase B as Fe1DCA3 is only suggested, without composition data.
- C-02: the 300 meV gas-phase difference has its sign the wrong way round relative to its stated cause and conclusion.
- F-02: Table S1, 16 min: 0.77 × 80/133 = 0.46, not 0.53.
- D-09: reference 60 is a van der Waals functional paper, not PBE; state which functional was used.
- D-05, D-06: reference 43 studied the molecule BDA, not DCA (abstract read).
- D-07: the Fe-Se source concerns FeSe growth with heating.
- D-04: 2.03 nm is 20.3 Å, not 20.03 Å. D-08: the molecule is tetrathianaphthacene, not TTF. D-13: the introduction describes metal-dependent behaviour of phthalocyanines but no adsorption sites.
- E-02: the magnetic coupling seen on NbSe2 is antiferromagnetic, for Ni. E-01: no electronic or magnetic property is reported. E-03, E-04: mechanism statements without energies or rate data.
- A-04, B-04, B-05: no uncertainties on lattice fit or domain angles. A-07, A-10, A-11: growth and annealing statements without data.
- B-07, B-08, B-09, C-01, C-04: visual or indirect arguments that need the qualification given in their blocks. C-05: trials not shown. D-03, D-12: not checkable from the text reached.
- Presentation: unlabelled panel (c) in Fig. 4, SI figure cross-references and typos (methods topic 6).

## 6. References

Records of the references with a DOI match, with no notices found. Supports: [44], [15]. Supports in part: [43], [56], [57]. Does not support: [60] (as the source of PBE), [39] (as a TTF study; it is TTN). Could not access for the point cited: [49] (cell sizes). See 04_references.

## 7. Methods

- Growth: careful in-situ preparation and DCA calibration; conditions per phase and preparation counts missing.
- LEED: two lattices cleanly separated; no fit uncertainty, substrate reference or distortion statement.
- STM: ordered arrays and tip dependence are shown; no simulated images, calibration or angle errors.
- Composition: no chemical probe or metal-free control.
- DFT: setup stated, slab thickness checked, failure for phase B reported; energies incomplete.
- Data: on request only.

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve the main structural findings.

1. Simulated STM images (planar, twisted MHK, close-packed in both cells) against drift-corrected data.
2. Core-level spectroscopy and Fe:N ratio of a phase-B-only and a phase-A-majority film, with a DCA-only control.
3. Table of total and adsorption energies, including Fe adsorption sites.
4. Preparation table with rates, coverage and resulting phases.
5. LEED intensity against temperature for both phases.
6. Deposit raw data and structure files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Fe and DCA self-assemble into 2D MOFs | established in part |
| A-02: two competing phases form | established |
| C-13: phase A is close-packed Fe1DCA3 | established in part |
| C-11: phase B matches no known or calculated system | established in part |
| C-12: phase B has more complex bonding | established in part |
| C-09: Fe-DCA does not assemble into the MHK lattice | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fe and DCA form a 2D MOF at room temperature | 2 | Partially Supported | Major | Medium |
| A-02 | Two phases form | 1 | Supported | - | High |
| A-03 | Long-range order | 1 | Supported | - | High |
| A-04 | Commensurate superstructures | 1 | Partially Supported | Minor | Medium |
| A-05 | Unit-cell sizes | 1 | Supported | - | Medium |
| A-06 | Rotation angles | 1 | Supported | - | Medium |
| A-07 | Phase B alone at low rate | 2 | Unsupported | Minor | Medium |
| A-08 | Phase A needs high deposition rates | 2 | Unsupported | Minor | High |
| A-09 | Phase B is more stable | 2 | Unsupported | Major | Medium |
| A-10 | Loss of order by decomposition | 1 | Unsupported | Minor | Medium |
| A-11 | Phase A is a compressed phase | 1 | Partially Supported | Minor | Medium |
| A-12 | Fe flux and amount needed | 1 | Supported | - | Medium |
| B-01 | Hexagonal array of clover motifs | 1 | Supported | - | High |
| B-02 | Motif assigned to Fe(DCA)3 | 2 | Partially Supported | Major | Medium |
| B-03 | Sub-monolayer islands resolved at low temperature | 1 | Supported | - | Medium |
| B-04 | 38 degree domains are phase B | 2 | Partially Supported | Minor | Medium |
| B-05 | 10 degree pair is A-A or A-B | 1 | Partially Supported | Minor | Medium |
| B-06 | Both phases share the Fe(DCA)3 motif | 2 | Partially Supported | Major | Medium |
| B-07 | Phase B looks symmetric in all images | 2 | Partially Supported | Minor | Medium |
| B-08 | No interwoven structure in most images | 2 | Partially Supported | Minor | Medium |
| B-09 | Motif orientations differ from Au(111) MHK | 2 | Partially Supported | Minor | Medium |
| C-01 | DFT close-packed cell matches phase A | 1 | Partially Supported | Minor | Medium |
| C-02 | 300 meV gas-phase energy difference | 1 | Contradicted | Minor | High |
| C-03 | Adsorption favours the A cell | 1 | Supported | - | Medium |
| C-04 | Clover phase unstable in B cell | 2 | Partially Supported | Minor | Medium |
| C-05 | Adatom trials | 1 | Cannot Evaluate | Minor | Medium |
| C-06 | Twisted MHK has an 18.96 Å cell | 1 | Supported | - | Medium |
| C-07 | Planar MHK not favoured on Bi2Se3 | 1 | Supported | - | Medium |
| C-08 | Metal adsorption site defines the MOF | 2 | Unsupported | Minor | Medium |
| C-09 | Fe-DCA does not form the MHK lattice | 2 | Partially Supported | Major | Medium |
| C-10 | Phase B is Fe1DCA3 with a larger cell | 2 | Unsupported | Minor | Medium |
| C-11 | Phase B matches no known or calculated system | 2 | Partially Supported | Major | Medium |
| C-12 | Phase B has more complex bonding | 2 | Partially Supported | Major | Medium |
| C-13 | Phase A is close-packed Fe1DCA3 | 2 | Partially Supported | Major | Medium |
| D-01 | Reported MHK cell sizes | 1 | Supported | - | Medium |
| D-02 | Phase B too small for MHK | 2 | Partially Supported | Major | Medium |
| D-03 | Cu1DCA3 cell on Cu(111) | 1 | Cannot Evaluate | Minor | Low |
| D-04 | Ni-DCA cell on NbSe2 | 1 | Contradicted | Cosmetic | High |
| D-05 | Bi2Se3 interacts very weakly | 1 | Partially Supported | Minor | Medium |
| D-06 | Weak DCA interaction explains STM difficulty | 1 | Partially Supported | Minor | Medium |
| D-07 | Fe affinity for Se | 1 | Partially Supported | Minor | High |
| D-08 | TTF among studied molecules | 1 | Contradicted | Cosmetic | High |
| D-09 | Functional attributed to ref. 60 | 1 | Contradicted | Minor | High |
| D-10 | Fe2DCA3 on Au(111) is ferromagnetic | 1 | Supported | - | High |
| D-11 | Predicted exchange gap | 1 | Supported | - | Medium |
| D-12 | FePc and CuPc do not order on Bi2Se3 | 1 | Cannot Evaluate | Minor | Low |
| D-13 | Introduction said to discuss adsorption sites | 1 | Partially Supported | Cosmetic | Medium |
| E-01 | Implications for tailored properties | 1 | Partially Supported | Minor | High |
| E-02 | Close-packed phase may couple magnetically | 2 | Partially Supported | Minor | High |
| E-03 | Kinetic and substrate effects decide the structure | 2 | Partially Supported | Minor | Medium |
| E-04 | Favourable sites imply stable MOFs | 1 | Partially Supported | Minor | Medium |
| F-01 | Surface is Se-terminated | 1 | Supported | - | Medium |
| F-02 | Se/Bi ratios in Table S1 | 1 | Contradicted | Minor | High |
| F-03 | Exfoliation clusters are Bi | 1 | Supported | - | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Čechal et al.: doi:10.1016/j.apsadv.2025.100927 | abstract | confirmed |
| C-002 | Lobo-Checa et al.: doi:10.1038/s41467-024-46115-z | full_text | confirmed |
| C-003 | Vaňo et al.: doi:10.1103/PhysRevLett.133.236203 | full_text | confirmed |
| C-004 | Klimeš: doi:10.1088/0953-8984/22/2/022201 | full_text | confirmed |
| C-005 | Kitazawa et al.: doi:10.1002/admi.202000524 | abstract | confirmed |
| C-006 | Otrokov: doi:10.1103/PhysRevB.92.165309 | abstract | confirmed |
| C-007 | Fikáček et al.: doi:10.1088/1367-2630/ab9b59 | full_text | confirmed |
| C-008 | Lowe et al.: doi:10.1038/s41467-024-47766-8 | full_text | confirmed |
| C-009 | Pawin et al.: doi:10.1002/anie.200802543 | abstract | confirmed |
| C-010 | Sk et al.: doi:10.1021/acs.jpcc.4c04238 | abstract | confirmed |
| C-011 | Sk: doi:10.1021/acs.jpcc.8b06584 | abstract | confirmed |
| C-012 | Bathon et al.: doi:10.1021/nl5048434 | full_text | confirmed |
| C-013 | Perdew: doi:10.1103/PhysRevLett.77.3865 | abstract | confirmed |
| C-014 | Tersoff: doi:10.1103/PhysRevB.31.805 | abstract | confirmed |
| C-015 | Fe-DCA Metal-Organic Frameworks on the Bi2Se3(0001) Topological Insulator Surface: doi:10.1021/acsomega.6c01621 | abstract | confirmed |

## Appendix C: Limits of this review

- [43], [39], [15], [49], [32], [34], PBE and Tersoff-Hamann were read as abstracts only; [44], [56], [57], [60], [26] and [55] as arXiv versions. D-05 and D-06 rest on the abstract of [43].
- Theses [45], [47] and most background references were not opened; their records were checked where a DOI exists.
- The journal version and its deposited data were deliberately not read, so some gaps listed here may be filled there.
- My length estimates come from published raster figures and carry a few percent uncertainty. No raw data were available.
- No independent DFT was run.
