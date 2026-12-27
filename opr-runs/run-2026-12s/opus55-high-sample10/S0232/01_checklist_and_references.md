# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the headline rests on: (1) multi-projection SANS with tomographic reconstruction regularized by a micromagnetic free energy (the method of [21, 51]); (2) computation of topological charge and emergent charge density on a voxel grid; (3) Monte Carlo simulation of a disordered chiral magnet. Ad hoc items were written for all three. Field-rotation ordering and SQUID susceptibility are used only as inputs and got no ad hoc items.

No user concerns (standard review).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the SANS data and the reconstructed volumes available, with an identifier? | C-AVAILABILITY 1 | all figures |
| P-2 | Is the reconstruction code available, or described well enough to reimplement (cost function, weights, seed, iterations)? | C-AVAILABILITY 2 | Supp. pp. 11–13 |
| P-3 | Does each reported Q value and ⟨mz⟩ carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | Table I, Supp. Table I, Fig. 2 |
| P-4 | Are uncertainties carried from the SANS data through the reconstruction to the derived Q and energy densities? | C-UNCERTAINTY 2 | Fig. 2c, Tables |
| P-5 | Is the q calibration (wavelength, distances) stated consistently and does it set the real-space scale correctly? | C-UNCERTAINTY 3 | pp. 3, 11 |
| P-6 | Is there a control in which the claimed structures should be absent (e.g., a reconstruction of a phantom without skyrmioniums), and are they shown absent? | C-CONTROLS 1 | Figs. 2–3 |
| P-7 | Were regions for Table I and the structures shown chosen by a rule fixed before looking, or is the selection disclosed? | C-CONTROLS 2; C-STATISTICS 3 | Fig. 5, Tables |
| P-8 | Is each ordinary alternative to the headline interpretations (regularizer artefact, non-unique solution, geometric necessity of in-plane vortices) tested by an analysis? | C-CONTROLS 3 | Figs. 2–5 |
| P-9 | Is each processing step from raw SANS to reconstruction described with its parameters? | C-PROCESSING 1 | Supp. pp. 11–13 |
| P-10 | Are measured and reconstructed SANS patterns (and residuals) shown side by side? | C-PROCESSING 2 | none shown |
| P-11 | Do the features survive changes in regularization weight, Zeeman weight h and initial state? | C-PROCESSING 3 | Figs. 2–5 |
| P-12 | Is the evidence for the tier-3 claims (first visualization, mediation of topology) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | C-01, F-02 |
| P-13 | Is there a second, independent technique supporting the headline structures? | C-EVIDENCE 2 | all |
| P-14 | Does each abstract and concluding statement trace to a result of the same scope? | C-EVIDENCE 3 | Abstract, Discussion |
| P-15 | Does any value lie beyond established limits (e.g., features finer than the resolution the data allow)? | C-EVIDENCE 4 | Fig. 2 (72 nm height) |
| P-16 | Are the sample, fields, wavelengths and values the same everywhere? | C-CONSISTENCY 1 | pp. 3, 11, 13 |
| P-17 | Can derived numbers (dx, volume, 140 nm, Q totals) be recomputed from the inputs given? | C-CONSISTENCY 2 | p. 13, p. 3 |
| P-18 | Do figures carry scale bars, units and labels that match the text? | C-CONSISTENCY 3 | Figs. 2–5 |
| P-19 | Where panels are presented as different states, are they different data? | C-CONSISTENCY 4 | Fig. 5b vs Supp. Fig. 3c |
| P-20 | Is the number of independent units stated (reconstructions, objects, regions) for each comparison? | C-STATISTICS 1 | Table I; Figs. 2–3 |
| P-21 | Are comparisons made on effect sizes with uncertainties? | C-STATISTICS 2 | Table I |
| P-22 | Is the scatter in Table I consistent with what region choice and noise allow? | C-STATISTICS 4 | Table I |
| P-23 | Is the depth (z) and lateral resolution of the reconstruction stated and shown to resolve the features claimed? | ad hoc; benchmark [21] (C-001), [51] (C-009) | Figs. 2–3 |
| P-24 | Is non-uniqueness addressed: several reconstructions from different seeds, with the frequency of each structure reported (the method source states that many reconstructions fit equally)? | ad hoc; benchmark [21] (C-001) | Figs. 2–3, Supp. Fig. 2 |
| P-25 | Was the algorithm validated on digital phantoms containing the structure claimed (skyrmioniums, bimerons), as [21] did for defects? | ad hoc; benchmark [21] (C-001) | Figs. 2–3 |
| P-26 | Is the goodness of fit (χ²) of each reconstruction to the measured SANS given? | ad hoc; benchmark [21] (C-001) | all reconstructions |
| P-27 | Is the lattice discretization of Q stated and are regional Q values defined over stated boundaries (finite-region Q is not quantized)? | ad hoc; benchmark [33] (C-011, abstract read in Phase 7) | Table I, Fig. 2 |
| P-28 | Does the topological bookkeeping close: does ΔQ between slices equal the net emergent charge between them? | ad hoc; benchmark: Gauss law for the emergent field, [17, 27] (C-012, C-013, abstracts read in Phase 7; the bookkeeping itself is the reviewer's derivation) | Fig. 3, Supp. Fig. 2 |
| P-29 | Are the Monte Carlo parameters matched to the material, and are system size, temperature, disorder amplitude and number of runs stated? | ad hoc; benchmark: standard simulation reporting (unverified judgement) | Fig. 4, Supp. Fig. 1 |

No core-card item was dropped; C-CONTROLS 2 (blinding) applies only in the weak form of region selection (P-7).

## Part B: Reference triage

Record checks: all 70 references were looked up by DOI (found through Crossref bibliographic search) or arXiv id with `verify_citations.py`; all 70 records match. One background reference, [39] (Tang et al., Nature Nanotechnology 16, 1086 (2021)), carries a correction notice (doi:10.1038/s41565-021-00985-2); no claim of this paper leans on it beyond background. Form errors noted: [21] is printed "Nature Physics , 1 (2023)" (the record is 19, 1617–1623); [20] "Nature Review Materials" (Nature Reviews Materials); [28] and [64] have no page or article number.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [21] Henderson et al., Nat. Phys. 19, 1617 (2023) | Basis of the method; prior reconstructions of the same material | pp. 2, 3, 11 | matches (doi:10.1038/s41567-023-02175-4) | none | high |
| [51] Heacock et al., IUCrJ 7, 893 (2020) | Basis of the method | pp. 2, 11 | matches | none | high |
| [55] Henderson et al., Materials 14, 4689 (2021) | Source of phase window, 310 K, ⟨mz⟩ and Ms inputs | pp. 3, 13 | matches | none | high |
| [43] Leonov, Magnetism 3, 297 (2023) | Comparison: simulated skyrmioniums from horizontal/vertical tubes in bulk | p. 6 | matches | none | high (bears on novelty claim G-02) |
| [65] Rybakov & Kiselev, PRB 99, 064437 (2019) | Comparison: bulk-DMI skyrmionium solutions | p. 5 | matches | none | medium |
| [66] Zheng et al., Nat. Phys. 18, 863 (2022) | Comparison: skyrmionium instability in tilted fields | pp. 5, 6 | matches | none | medium |
| [67] Zhang et al., Nat. Commun. 15, 3828 (2024) | Support: disorder generates skyrmioniums "in systems with bulk DMI" | p. 5 | matches | none | medium |
| [57] Yu et al., Adv. Mater. 36, 2306441 (2024) | Definition of bimerons; meron-mediated transitions (bears on "unprecedented") | pp. 4, 5 | matches | none | medium |
| [5] Zheng et al., Nature 623, 718 (2023) | Prior 3D Q = 0 objects (hopfions) in a cubic chiral magnet; bears on priority | pp. 1, 2 | matches | none | medium |
| [54], [56] | Ordering procedure; disorder in Co8Zn8Mn4 | pp. 3, 5 | match | none | low |
| [68] Karube et al., PRB 102, 064408 (2020) | Site disorder in β-Mn-type magnets | p. 5 | matches | none | low |
| [30], [69], [70] | Comparison: horizontal tubes, meron lattices in simulations | p. 6 | match | none | low |
| [58] | Meron–monopole coupling in QCD context | p. 5 | matches | none | low |

Background, low priority: [1]–[4], [6]–[20], [22]–[29], [31]–[42], [44]–[50], [52], [53], [59]–[64]. All records match; [39] carries the correction notice noted above.

### Incomplete or placeholder citations

None in the text. [21] lacks volume and pages (form only).

### Relevant work not cited

None identified with a specific source I could open. The point in Phase 3 that in-plane vortex/antivortex singularities are required in any periodic skyrmion texture is a derivation (index theorem on a torus) made in this review, not a citation.
