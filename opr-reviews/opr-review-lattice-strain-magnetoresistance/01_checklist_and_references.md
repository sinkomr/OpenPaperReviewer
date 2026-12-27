# Phase 1: Checklist and reference triage

Phase 1 was done in the main agent (no sub-agent tool was available in this session).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): angle-dependent longitudinal and transverse resistivity.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): MBE films; claims rest on thickness and strain.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): strain from HRXRD peak positions; epitaxy from φ-scans.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): ρ1, ρ2, ρ3 fitted; residual attributed to an added component.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one device per thickness; thickness series.

Techniques with no card: phenomenological symmetry (tensor-expansion) theory of galvanomagnetic effects, and the microscopic decoherence transport theory. Ad hoc items are written for these below. SQUID magnetometry (T-MAGNETOMETRY) is mentioned but no data or claim rests on it, so it was not selected. RHEED is covered by T-THIN-FILM-GROWTH item 3.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | Figs. 2, 3, 5 |
| P-2 | Is the analysis described well enough to repeat (fits, subtraction)? | C-AVAILABILITY 2 | Eqs. (1)–(9), ρε extraction |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | ρε, ρD, ratios, strain sign |
| P-4 | Can derived numbers be recomputed from values given? | C-CONSISTENCY 2 | ρε/ρD, σxx^dia, σxx^off |
| P-5 | Do figures show what the text says, with readable axes? | C-CONSISTENCY 3 | Fig. 3 dual axes; Fig. 2 |
| P-6 | Do separate panels show different data? | C-CONSISTENCY 4 | Fig. 2(d)–(g), Fig. 5 |
| P-7 | Is there a comparison where the effect should be absent, and is it absent? | C-CONTROLS 1 | in-plane rotation; relaxed Fe50Co50 |
| P-8 | Were steps taken against expectation bias? | C-CONTROLS 2 | analysis choices |
| P-9 | Is every ordinary alternative tested by measurement? | C-CONTROLS 3 | interface field, size effect, ordinary MR, tetragonal AMR |
| P-10 | Is evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | C-05, E-01, F-01 |
| P-11 | Does more than one independent kind of measurement support each headline? | C-EVIDENCE 2 | strain attribution, mechanism |
| P-12 | Does each abstract conclusion match a result, no stronger? | C-EVIDENCE 3 | Abs-3 to Abs-6 |
| P-13 | Any value beyond established limits? | C-EVIDENCE 4 | ρD of 400–640 μΩ·cm |
| P-14 | Is every processing step described (background subtraction, normalization)? | C-PROCESSING 1 | Fig. 2 caption; Fig. 5 factor 1.15 |
| P-15 | Is unprocessed data shown? | C-PROCESSING 2 | Figs. 2, 5 (background subtracted) |
| P-16 | Do features survive reasonable processing changes? | C-PROCESSING 3 | residual extraction |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | thickness series |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | ρε, ε |
| P-19 | Are analysis choices disclosed (representative data)? | C-STATISTICS 3 | "representative MR data" |
| P-20 | Is scatter consistent with the measurement? | C-STATISTICS 4 | Fig. 3 |
| P-21 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | all quantities |
| P-22 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY 2 | strain, ρε/ρD |
| P-23 | Is calibration described? | C-UNCERTAINTY 3 | HRXRD angle scale, thickness |
| P-24 | Terminal configuration and ohmic contacts stated? | T-TRANSPORT 1 | Appendix A, S1 |
| P-25 | How was resistance converted to resistivity (thickness, geometry)? | T-TRANSPORT 2 | ρ values in μΩ·cm; ρD |
| P-26 | How was the Hall/planar Hall signal separated from offsets? | T-TRANSPORT 3 | Fig. 5 |
| P-27 | Does current flow uniformly; are results independent of contact pairs? | T-TRANSPORT 5 | Fig. 5 factor 1.15 |
| P-28 | Excitation level and heating stated? | T-TRANSPORT 6 | Appendix A |
| P-29 | Are growth conditions given in full? | T-THIN-FILM-GROWTH 1 | Appendix A |
| P-30 | How was thickness determined? | T-THIN-FILM-GROWTH 2 | Appendix A |
| P-31 | Is RHEED support for epitaxy confirmed ex situ? | T-THIN-FILM-GROWTH 3 | Fig. 4 |
| P-32 | Was film composition measured? | T-THIN-FILM-GROWTH 4 | Fe85Mn15, Fe50Co50 |
| P-33 | Is strain measured with in- and out-of-plane lattice parameters? | T-THIN-FILM-GROWTH 5 | Fig. 3, S4 |
| P-34 | Interface abruptness and intermixing measured? | T-THIN-FILM-GROWTH 6 | MgO and Al interfaces, 3-nm films |
| P-35 | Is the signal shown to come from the film, not substrate or cap? | T-THIN-FILM-GROWTH 7 | Al cap shunting |
| P-36 | Is every observed XRD peak assigned to the claimed phase? | T-XRD 1 | Fig. 4(b) |
| P-37 | Peak positions: angular scale calibrated, displacement corrected? | T-XRD 4 | strain values |
| P-38 | Thin film epitaxy supported by more than symmetric scan? | T-XRD 8 | Fig. 4(c) |
| P-39 | Is the model's form justified and the number of free parameters matched to data? | T-MODEL-FITTING 1 | Eqs. (1)–(9) |
| P-40 | Are residuals shown and fit quality judged? | T-MODEL-FITTING 4 | Fig. 2(c)–(g) |
| P-41 | When a component is claimed present, what test was used? | T-MODEL-FITTING 5 | ρ9 term |
| P-42 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | ρ1–ρ3, ρε |
| P-43 | How many samples made/measured; best or typical? | T-REPRODUCIBILITY 1 | thickness series |
| P-44 | Replicates from independent growths? | T-REPRODUCIBILITY 2 | all |
| P-45 | Is variation related to measured sample properties? | T-REPRODUCIBILITY 3 | strain vs thickness vs interface |
| P-46 | Does the phenomenological expansion respect Onsager reciprocity, ρxx(m) = ρxx(−m), with coefficients of the right parity in m? Benchmark: [C-002] (Wang et al. 2023, parity rules for coefficients). | ad hoc | Eqs. (5)–(6) |
| P-47 | Does the strain term in the model correspond to an established tetragonal-distortion expansion of the resistivity tensor, and is prior work on strain-dependent AMR acknowledged? Benchmark: [C-001] (Limmer et al. 2008). | ad hoc | Eqs. (4)–(9); novelty claims |
| P-48 | Is a z-directed uniaxial vector from strain distinguishable from an interfacial field with the same symmetry? Benchmark: [C-002], [C-003]. | ad hoc | D-03, C-05 |
| P-49 | Does the proposed Rashba SOC have a stated source of inversion-symmetry breaking? Benchmark: [C-010] (Manchon et al. 2015), unverified judgement where only the abstract was reached. | ad hoc | E-01, E-08 |
| P-50 | Is the microscopic theory's distinctive prediction tested (e.g. σxx^off ∝ impurity density, against resistivity or temperature)? Benchmark: [C-007] (the cited decoherence preprint states the linear-in-ni scaling). | ad hoc | E-01 |

Dropped card items that plainly do not apply: T-TRANSPORT 4 (no carrier density or mobility), T-THIN-FILM-GROWTH 8 (no ALD), T-XRD 2, 3, 5, 6, 7 (no phase-purity, intensity, size, refinement or phase-fraction claims), T-MODEL-FITTING 2, 3, 6, 8 (parameters are few and well separated by symmetry; no instrument response), T-REPRODUCIBILITY 4–7 (no ageing, interlaboratory or round-robin claims).

## Part B: Reference triage

All 40 references with a DOI or arXiv identifier were checked with `scripts/verify_citations.py` (output kept outside the repository). All 40 records match; no correction, expression of concern or retraction was reported. [34] (Sakurai and Tuan, textbook) and [29] (Supplemental Material placeholder) have no identifier.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [22] Miao et al., PRL 132, 206701 (2024) | basis of method: cubic order-vector theory, Eqs. (1)–(3) | p.2, p.4 | matches | none found | high |
| [25] Wang, Wang, Wang, Sci. Rep. 13, 309 (2023) | theoretical basis: two-vector framework; "unexplored regime" | p.3, p.4 | matches | none found | high |
| [32] Jing, Cao, Zhang, PRB 68, 224407 (2003) | source of a number: bulk lattice constant for strain | p.3 | matches | none found | high |
| [35] Zhang et al., arXiv:2604.17672 (2026) | theoretical basis: decoherence-induced σxx^off | p.5 | matches | none found | high |
| [37] Zhang et al., arXiv:2603.29690 (2026) | theoretical basis: decoherence theory | p.5 | matches | none found | high |
| [36] Zhang et al., arXiv:2604.26698 (2026) | one of several supports, decoherence | p.5 | matches | none found | medium |
| [26] Chen and Marsocci, JAP 43, 1554 (1972) | one of several supports: sign of geometric size effect | p.3 | matches | none found | medium |
| [27] Zou et al., PRB 93, 075309 (2016) | one of several supports: geometric size effect | p.3 | matches | none found | medium |
| [28] Mai et al., PRL 136, 116704 (2026) | one of several supports: geometric size effect | p.3 | matches | none found | medium |
| [30] Hsu et al., JMMM 272–276, 1769 (2004); [31] Baldrati et al., PRB 98, 024422 (2018) | supports for exclusion of ordinary MR | p.3 | matches | none found | medium |
| [21] Wang et al., PRB 107, 094418 (2023) | basis of method: Fe50Co50 film growth | p.2 | matches | none found | medium |
| [23] Miao et al., JAP 133, 103902 (2023) | basis of method: parameter-free out-of-plane prediction | p.2 | matches | none found | medium |
| [24] Zhu, Liu, Wang, Natl. Sci. Rev. 12, nwaf240 (2025) | comparison: spin/orbital-related symmetry | p.2 | matches | none found | medium |
| [39], [40] | strain relaxation in epitaxial films | Appendix A | matches | none found | low |
| [41], [42] | electrode-size normalization | Appendix B | matches | none found | low |

Background, low priority: [1]–[20], [33], [34], [38]. All records match. One mismatch of title wording: [33] is cited as "New galvanomagnetic effects of polycrystalline magnetic films"; the DOI record (doi:10.1209/0295-5075/113/47003) is titled "Extraordinary galvanomagnetic effects in polycrystalline magnetic films" (authors, venue, year agree). [11] lists "and et al." after eight names.

### Incomplete or placeholder citations

- [29] "See Supplemental Material at [URL will be inserted by the publisher]": the Supplemental Material is cited throughout (Notes S1–S7, Fig. S8) but not supplied.
- The text cites "Supplementary Fig. S8" while all other items are "Supplemental Note"; minor.

### Relevant work not cited

- Limmer et al., "Advanced resistivity model for arbitrary magnetization orientation applied to a series of compressive- to tensile-strained (Ga,Mn)As layers", PRB 77, 205210 (2008), arXiv:0802.2635 [C-001]. It extends the phenomenological resistivity-tensor expansion of a cubic ferromagnet to tetragonal distortion along [001], with expansion parameters linear in the vertical strain εzz, and measures how the AMR parameters, including those for out-of-plane magnetization, vary with strain. A reader would expect it in a paper that claims a strain-induced magnetoresistance term in a cubic ferromagnet is "previously unexplored".
