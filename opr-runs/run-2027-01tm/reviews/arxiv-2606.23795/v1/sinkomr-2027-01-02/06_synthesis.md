# Review of "Visualizing Symmetry Broken Chern Insulators and their Quantum Melting"

| | |
|---|---|
| Paper | arXiv:2606.23795v1 |
| Notices on the paper | none found (arXiv page; Crossref record of the published version, Science 394, 440) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplementary material was not available, and the published version was not opened. This review is of arXiv v1.

## 1. Summary

The paper uses scanning tunneling microscopy on bilayer graphene aligned with hBN in fields near 14 T to image Hofstadter Chern insulators. The imaging of broken translation symmetry stands: states with fractional band index s show doubled, tripled and quadrupled periodicities, while two integer-s states do not (B-01, B-05, B-06, B-07). Coexistence of two patterns across the transition out of the (-4,1) state also stands (D-01). The weakest part is the account of how the stripe state melts. The number of marked phase singularities rises away from the gap centre, but no transition point is identified, no compressible phase is imaged for this state, and a defect count does not indicate a Kosterlitz-Thouless transition (C-04, C-05, C-06).

**In plain language.** The microscope pictures convincingly show electrons arranging themselves in patterns larger than the underlying lattice. The paper also argues that one pattern breaks up through a particular kind of defect. The pictures show more irregularities as the electron density is changed, but they do not follow the pattern until it disappears, so that explanation is not yet shown.

## 2. What the paper establishes

- Moiré period and flux ratios are self-consistent (A-01), with Chern-insulator states tied to the moiré-facing layer (A-02) and indexed on a Wannier diagram (A-04, A-06).
- States with fractional s have enlarged periodicity: stripes at (-1,1/2), a √3 × √3 cell at (2,1/3), a 2 × 2 cell at (1,1/2); (-2,1) and (-4,1) keep the moiré period (B-01, B-02, B-03, B-05, B-06, B-07). This is a direct real-space observation of what earlier capacitance and transport work inferred.
- No earlier real-space imaging of these states was found in the searches made here (B-12); they carry nonzero Chern number (B-13); the indices and periodicities are paired state by state (E-01).
- The stripe state forms domains of three orientations (C-01).
- The (-4,1) Kagome pattern and a second pattern coexist and one replaces the other with gate voltage (D-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The melting transition is not observed (C-05)

Fig. 3G keeps a zero-bias suppression over the whole plotted gate range, about -0.21 to -0.13 V, and all defect maps lie between -0.176 and -0.148 V. A tunneling threshold alone can leave such a suppression, and the gap edges do draw in away from about -0.17 V, mostly on the electron side; but the paper extracts no gap value for this state and names no transition voltage, and stripes remain clear in every map of Fig. 3H. Nothing in the main text shows the stripe peak vanishing or the state becoming compressible. What survives is that marked defects multiply away from the gap centre. Following maps and spectra through the density where the order and gap disappear would settle it.

### 3.2 Major

#### I-2: The defects and their count are not shown to be robust (C-02, C-04)

The q1 amplitude in Fig. 3E vanishes along a whole line through both marked points, and the phase steps by about π across it; the line continues beyond both points to the map edges. A period-two order locked to the moiré lattice has only two locked phase values, so an antiphase domain wall is the ordinary expectation (calculation from symmetry); ±2π points on such a line can depend on filtering. The counts of Fig. 3I (15, 12, 5, 5, 6, 6, 9, 11) have no uncertainty, filter width, counting rule or repeat, and Fig. 3H shows 4 markers where 3I plots 5 at -0.168 V. Filter-width sweeps and the raw maps would settle it.

#### I-3: Kosterlitz-Thouless is not supported (C-06)

The cited class is a thermal unbinding of vortex pairs in an XY system [C-004]. Here temperature is fixed at 210 mK, density is tuned, the commensurate order is discrete, and no pair binding or scaling is analysed.

## 4. Minor and cosmetic points

- The set of "Chern insulators" crossing half flux at -2 contains none in Fig. 1C (A-05).
- The Fig. 1 caption says Landau levels form from the subband minimum; text, panel and sign say maximum (A-07).
- Evidence for the 6 T onset, subband spectra and stripe rotation is only in the supplement (A-03, A-08, B-10), as is most of "all" fractional-s states (B-09).
- Intra-cell structure does not by itself show Coulomb interaction; the paper elsewhere allows single-particle harmonics (B-04).
- "One electron charge over three cells" holds for the lattice-bound part s only; at φ/φ0 = 0.588 the (2,1/3) state has 1.51 electrons per moiré cell (B-08, calculation).
- "Never experimentally established" should read "never imaged": symmetry breaking was inferred before [C-001][C-003] (B-11).
- Defect positions move with gate voltage, but absence of pinning to topography is not shown (C-03).
- The petal phase has no quantum numbers (D-02); "atomically sharp" is shown to about 1 nm (D-03); a one-point spectrum does not identify an edge mode (D-04); first order is suggestive only (D-05); the Fig. 4 sequence is a transition between phases before any melting (D-06).
- The cited defect theory concerns topological nematic states with C > 1, and no fractional-charge statement was found in it (E-02).

## 6. References

Refs. 14, 22, 19, 31, 12, 35 and 38 support their use [C-003][C-002][C-007][C-008][C-009][C-004][C-010]. Refs. 21, 32 and 39 support it in part [C-001][C-006][C-005]. All were read as arXiv versions. Ref. 33 [C-011] (record only), refs. 36 and 37 and the background references were not opened.

## 7. Methods

Periodicities from structure factors are a sound, contrast-insensitive measurement. Gaps: no fit uncertainties on (C,s); map settings incomplete in the main text; the filtering analysis behind the melting claim is not specified or tested; tip gating is not discussed (an upper, parallel-plate estimate gives a bias effect comparable to or larger than the gate steps used); the number of devices and fields of view is not stated.

## 8. What would settle the open questions

1. Maps and spectra of (-1,1/2) through the density where the gap and the half-wavevector peak vanish (smallest set for I-1, together with item 2).
2. Defect positions and counts against filter width and amplitude threshold, on repeated maps, with raw data (I-2).
3. A correlation-length or pair-binding analysis against density and temperature, with the order-parameter symmetry stated (I-3).
4. Boundary position and defect count against sample bias at fixed gate voltage.
5. (C,s) of the petal phase and spectroscopy across a static boundary.
6. The supplementary figures S3, S8, S13-S16, S18-S20.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: direct imaging of symmetry-broken Chern insulators | established |
| B-03: intra-cell Kagome-like structure | established |
| B-05: doubled cell | established |
| B-06: tripled cell | established |
| B-07: quadrupled cell | established |
| C-04: defect number rises away from gap centre | established in part |
| C-05: defect proliferation mediates the transition | not established |
| D-01: phase coexistence at the (-4,1) transition | established |
| E-01: indices related to spatial structure | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | moiré period | 1 | Supported | none | High |
| A-02 | moiré effect and layer | 1 | Supported | none | Medium |
| A-03 | 6 T onset | 1 | Cannot Evaluate | Minor | High |
| A-04 | Wannier indexing | 2 | Supported | none | Medium |
| A-05 | four sets of Chern insulators | 2 | Partially Supported | Minor | High |
| A-06 | twofold degeneracy at half flux | 1 | Supported | none | High |
| A-07 | caption: Landau levels from the minimum | 1 | Contradicted | Cosmetic | High |
| A-08 | dispersive subband spectra | 1 | Cannot Evaluate | Minor | High |
| B-01 | direct imaging of SBCIs | 2 | Supported | none | High |
| B-02 | (-2,1) keeps moiré symmetry | 1 | Supported | none | High |
| B-03 | Kagome-like pattern at (-4,1) | 1 | Supported | none | High |
| B-04 | importance of intra-cell Coulomb interaction | 2 | Unsupported | Minor | High |
| B-05 | (-1,1/2) doubles the cell | 2 | Supported | none | High |
| B-06 | (2,1/3) triples the cell | 2 | Supported | none | High |
| B-07 | (1,1/2) quadruples the cell | 2 | Supported | none | Medium |
| B-08 | charge per moiré cell | 1 | Partially Supported | Minor | High |
| B-09 | all fractional-s states | 2 | Cannot Evaluate | Minor | High |
| B-10 | stripe rotates on doping | 2 | Cannot Evaluate | Minor | High |
| B-11 | never experimentally established | 2 | Partially Supported | Minor | High |
| B-12 | no earlier microscopic study | 2 | Supported | none | Medium |
| B-13 | distinct from generalized Wigner crystals | 1 | Supported | none | Medium |
| C-01 | three stripe directions | 1 | Supported | none | Medium |
| C-02 | dislocation pair causes the boundary | 2 | Partially Supported | Major | Medium |
| C-03 | defects not pinned | 2 | Partially Supported | Minor | Medium |
| C-04 | defect count grows away from the gap centre | 2 | Partially Supported | Major | Medium |
| C-05 | proliferation mediates the transition to a compressible phase | 3 | Unsupported | Critical | Medium |
| C-06 | Kosterlitz-Thouless consistency | 3 | Unsupported | Major | High |
| D-01 | coexistence and replacement | 2 | Supported | none | Medium |
| D-02 | petal phase is incompressible | 2 | Partially Supported | Minor | Medium |
| D-03 | atomically sharp boundary | 1 | Partially Supported | Cosmetic | High |
| D-04 | gapless mode at the boundary | 2 | Partially Supported | Minor | Medium |
| D-05 | first-order transition | 2 | Partially Supported | Minor | Medium |
| D-06 | quantum melting of a Chern insulator | 2 | Partially Supported | Minor | High |
| E-01 | relationship between indices and structure | 2 | Supported | none | Medium |
| E-02 | citation on defect statistics | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Polshyn et al., Nat. Phys. 18, 42 (2022) | full_text | confirmed |
| C-002 | He et al., Nano Lett. 23, 11066 (2023) | full_text | confirmed |
| C-003 | Spanton et al., Science 360, 62 (2018) | full_text | confirmed |
| C-004 | Aishwarya et al., Nat. Phys. 20, 964 (2024) | full_text | confirmed |
| C-005 | Barkeshli and Qi, Phys. Rev. X 2, 031013 (2012) | full_text | confirmed |
| C-006 | Reddy et al., Phys. Rev. Lett. 131, 246501 (2023) | full_text | confirmed |
| C-007 | Kumar et al., Phys. Rev. B 90, 245106 (2014) | full_text | confirmed |
| C-008 | Wang and Vafek, Phys. Rev. B 106, L121111 (2022) | full_text | confirmed |
| C-009 | Nuckolls et al., Nature 639, 60 (2025) | full_text | confirmed |
| C-010 | Yu et al., Nature 648, 585 (2025) | full_text | confirmed |
| C-011 | Li et al., Nature 597, 650 (2021) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material: the arXiv v1 has none, and the publisher page of the published version refused access. Methods details (sections S5, S9, S12) may answer some gaps raised here.
- The published version was not opened; it may differ from v1.
- The figshare data deposit was outside this session's network.
- Sources were read as arXiv versions, mostly by targeted passages. Refs. 33, 36 and 37 were not opened; B-13 rests partly on recall.
- The novelty searches were brief.
- Values read from figures carry the reading uncertainty of rendered panels.
