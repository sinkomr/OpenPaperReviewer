# Phase 1: Checklist and reference triage

Run in a single agent (no sub-agent tool was available in this session); the cards were read directly.

## Part A: Checklist

### Cards selected

- Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): R, w and γ are obtained by fitting an analytical profile to simulated line scans, and headline claims rest on the fitted γ(z).
- `references/checklists/physics/methods/machine-learning-analysis.md` (T-MACHINE-LEARNING-ANALYSIS): an autoencoder plus Gaussian mixture classifies the 2500 relaxed states (Fig. 6).
- `references/checklists/physics/condensed-matter/magnetic-imaging.md` (T-MAGNETIC-IMAGING): the paper bases claims about which imaging method can distinguish spin textures on simulated XMCD X-ray microscopy, LTEM and MFM images. Only the items on electron phase images and X-ray dichroic contrast apply.

Considered and not selected: `physics/methods/monte-carlo-inference.md` (the paper infers no parameters by simulation-based inference; its one comparison with experiment is a visual range comparison, covered by ad hoc item P-21), `physics/methods/first-principles-evidence.md` (no DFT), `physics/condensed-matter/x-ray-absorption.md` and `scanning-probe-microscopy.md` (no measured spectra or MFM data).

Techniques used in the paper with no card: **micromagnetic simulation** (energy minimisation with OOMMF/MuMax3), which carries every headline claim. Ad hoc items P-19 to P-23 cover it.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (relaxed magnetization fields, energies, fits) available, with an identifier? | C-AVAILABILITY 1 | Data availability statement, p. 11 |
| P-2 | Is the simulation and analysis code available, or described well enough to rerun? | C-AVAILABILITY 2 | Sec. II; Data availability |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Central layer z (Figs. 1, 4); w(z) text vs Fig. 4(e); D range (Sec. II E vs Fig. 5); Keff range of isolated skyrmions (Fig. 6 vs Sec. III E) |
| P-4 | Can derived numbers (Keff, ℓex, energy differences) be recomputed from the values given? | C-CONSISTENCY 2 | Eq. (3), Sec. II B, Table II |
| P-5 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 2, 4, 5, 7, 8 |
| P-6 | Is there a comparison in which the claimed effect should be absent, shown to be absent? | C-CONTROLS 1 | Helicity twist at D = 0 (e.g. single-layer model shows no twist); imaging distinction (normal incidence as null) |
| P-7 | For each headline interpretation, is every ordinary alternative tested, not only argued? | C-CONTROLS 3 | Q suppression in type 2 (Bloch points, discretization); helicity twist (mesh); imaging distinction (orientation dependence) |
| P-8 | Does each conclusion in the abstract and conclusions correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, Sec. IV, title ("in ferrimagnetic DyCo3") |
| P-9 | Does more than one independent line of evidence support each headline claim? | C-EVIDENCE 2 | Topology (in-plane maps, Q, line scans); imaging |
| P-10 | Is each processing step between simulated field and reported number described well enough to repeat? | C-PROCESSING 1 | Profile fits, Q evaluation, image simulation, classification |
| P-11 | Do the features a claim rests on survive reasonable changes to processing choices (fit line, blur, tilt angle, cluster number)? | C-PROCESSING 3 | Figs. 4, 7, 8, 6 |
| P-12 | Are representative states, chosen parameter points and seeds disclosed as choices? | C-STATISTICS 3 | One initial seed per state; single representative imaging case |
| P-13 | Does each reported quantity carry an uncertainty and say how it was obtained? | C-UNCERTAINTY 1 | Fitted R, w, γ; energies |
| P-14 | Are uncertainties of model assumptions (parameters A, Ku, Ms) carried into conclusions? | C-UNCERTAINTY 2 | Sec. III F comparison; headline parameter set |
| P-15 | Is the fit model justified and are its free parameters resolvable? | T-MODEL-FITTING 1 | Eqs. (5)–(7); constant-helicity ansatz on a twisted wall |
| P-16 | Are residuals shown and fit quality judged beyond a single number? | T-MODEL-FITTING 4 | Fig. 4(a)–(c) only, one layer |
| P-17 | How were the fitted uncertainties obtained? | T-MODEL-FITTING 7 | Figs. 4, 5, 7 |
| P-18 | For the ML classification: how were training/validation sets formed, how were labels assigned, and is the result compared with a simple baseline (e.g. the fitted γ)? | T-MACHINE-LEARNING-ANALYSIS 1, 2, 4 | Sec. II F, Fig. 6 |
| P-19 | Is the mesh fine enough and has convergence been checked (in-plane and through-thickness cell size against the exchange length and wall width; lateral system size)? Benchmark: Vansteenkiste et al., MuMax3, AIP Adv. 4, 107133 (2014) [C-008]. | ad hoc | Sec. II B; all depth-resolved claims |
| P-20 | Are minimiser and convergence criteria stated, and are the relaxed states shown to be local minima (e.g. stable under perturbation or under a second solver)? Benchmark: as P-19 [C-008]. | ad hoc | Sec. II C, Table II |
| P-21 | Are material parameters sourced from measurement of the system named in the title, and is sensitivity to them tested? Benchmark: Chen et al. [26] [C-001] and Luo et al. [27] [C-002], which give the experimental values used for this film. | ad hoc | Table I |
| P-22 | Where the layer-resolved topological charge changes between layers, are the associated Bloch points (point singularities) identified and is their treatment on a discrete mesh discussed? Benchmark: Birch et al., arXiv:2012.14813 [C-009]. | ad hoc | Fig. 2 (type 2) |
| P-23 | Are thickness-dependent (hybrid) wall twists compared with established analytical theory and simulation? Benchmark: Lemesh and Beach [32] [C-004]; Legrand et al. [31] [C-005]. | ad hoc | Sec. III B, Fig. 4(f) |
| P-24 | For simulated LTEM: how is the phase computed (projection, Tikhonov filter, no electrostatic phase) and are the assumptions stated? | T-MAGNETIC-IMAGING 4 | Sec. II G, Fig. 8(e,f) |
| P-25 | For simulated XMCD imaging: beam direction, how the dichroic contrast is formed, which depth/element it represents? | T-MAGNETIC-IMAGING 6 | Sec. II G, Fig. 8(a–d) |

Dropped as not applicable: C-CONSISTENCY 4 (no separate measurements presented as separate data sets), C-CONTROLS 2 (no data collection to blind), C-EVIDENCE 1 (no tier-3 claim), C-EVIDENCE 4 (no value near an established limit), C-PROCESSING 2 (no raw measured data), C-STATISTICS 1, 2, 4 (deterministic simulations, no sample statistics), C-UNCERTAINTY 3 (no instrument calibration), T-MODEL-FITTING 2, 3, 5, 6, 8 (no noise model, no model comparison, no instrument response; 2 folded into P-15), T-MACHINE-LEARNING 3, 5–8 (no transfer to real data, no performance claim, no learned reconstruction), T-MAGNETIC-IMAGING 1–3, 5, 7 (no NV/SQUID/Kerr; no measured images).

No user concerns (standard review).

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on 52 references with DOIs (identifiers resolved by Crossref bibliographic search). All 52 records match the reference text (Refs. [25] and [26] carry markup in their Crossref titles and were compared by hand: they match). Errata are attached to [11] (doi:10.1038/nnano.2017.165) and [35] (doi:10.1016/j.jmmm.2020.167526); neither carries any claim of this paper beyond background. No retraction or expression of concern was found.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [26] Chen et al., Nanoscale 12, 18137 (2020), doi:10.1039/D0NR02947E | Source of numbers (Ms at 90 K, field −0.110 T, experimental radius 35–42 nm ± 5 nm); motivation | Intro p. 1; Sec. II A; Sec. III F | matches | none found | high |
| [27] Luo et al., Commun. Phys. 6, 218 (2023), doi:10.1038/s42005-023-01341-7 | Sole support for "Néel-type in projection" in DyCo3 | Intro p. 1 | matches (the DOI suffix is -01341-7) | none found | high |
| [32] Lemesh and Beach, PRB 98, 104402 (2018) | Theoretical basis: twisted walls through thickness | Intro p. 1 | matches | none found | high |
| [31] Legrand et al., Sci. Adv. 4, eaat0415 (2018) | One of several supports: hybrid walls | Intro p. 1 | matches | none found | medium |
| [58] Komineas et al., NJP 25, 023013 (2023) | Support for "stray field introduces a radial Néel component" | Sec. III B | matches | none found | medium |
| [20] Büttner et al., Sci. Rep. 8, 4464 (2018) | Comparison: R and w trends with D | Sec. III C | matches | none found | high (supports a stated agreement used in a headline-related claim) |
| [52] Wang et al., Commun. Phys. 1, 31 (2018) | Comparison: R and w trends with D; profile Eq. (6) | Sec. II D, III C | matches | none found | high |
| [43] Holt et al., npj Comput. Mater. 11, 201 (2025) | Basis of method: mag2exp imaging simulation | Sec. I, II G, III G | matches | none found | medium |
| [53] Pathak et al., AIP Adv. 14, 025004 (2024) | Basis of classification method | Sec. II F | matches | none found | low |
| [46] OOMMF guide (NIST IR 6376), [47] MuMax3, [48]–[50] Ubermag | Basis of method (solvers) | Sec. II B | [47]–[50] match; [46] not checked (no DOI) | none found | low |
| [37] Heigl et al., Nat. Commun. 12, 2611 (2021) | One of several supports: type 1/type 2 coexistence, Q = 0 for type 2 | Intro p. 2 | matches | none found | medium |
| [34] Malozemoff and Slonczewski (1979), [40] Hubert and Schäfer (1998), [41] Schäfer (2021), [44] Aharoni (2001) | Textbooks: bubble terminology, Bloch lines, Keff | Intro, Sec. II A | not checked (books, no DOI given) | — | low |
| [54]–[56] | Precedent for tilted XMCD imaging of walls | Sec. II G | match | none found | low |

Background, low priority: [1]–[19], [21]–[25], [28]–[30], [33], [35], [36], [38], [39], [42], [45], [51], [57] (footnote). All records match; errata on [11] and [35] noted above.

### Incomplete or placeholder citations

None found. Reference [57] is an explanatory footnote, not a citation.

### Relevant work not cited

- The present paper does not mention Bloch points, although the type 2 layer-Q profile (Fig. 2) changes by about one between adjacent layers near each surface. Work on Bloch-point-mediated changes of skyrmion-tube topology, e.g. Birch et al., arXiv:2012.14813 [C-009], would be expected in a discussion of layer-resolved Q.

### Reading list for Phase 4 (provisional; fixed in Phase 2)

[26], [27], [32], [20], [52].
