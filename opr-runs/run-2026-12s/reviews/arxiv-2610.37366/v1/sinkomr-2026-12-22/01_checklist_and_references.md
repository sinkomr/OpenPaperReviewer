# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: magnetron-sputter epitaxy, XRD (θ–2θ, φ), XRR, AFM, resistivity, STEM imaging with structure-type identification. Ad hoc items written for XRD/growth, XRR, transport superconductivity and STEM identification. AFM has none (no headline rests on it). C-STATISTICS item 2 (effect sizes and thresholds) and C-CONTROLS item 2 (blinding) are dropped: no statistical tests or group allocation.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (fits, image interpretation) reproducible from the text? | C-AVAILABILITY 2 | Figs. 1d, 2, 3 |
| P-3 | Do samples and values agree everywhere? | C-CONSISTENCY 1 | whole paper |
| P-4 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | Figs. 1b, 1d, 1f |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–3 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 2b, 3b, 3c |
| P-7 | Is there a control comparison? | C-CONTROLS 1 | superconductivity, STEM |
| P-8 | Is every ordinary alternative tested by measurement? | C-CONTROLS 3 | origin of superconductivity; Cmmm contrast |
| P-9 | Are processing steps described? | C-PROCESSING 1 | STEM, XRR fit |
| P-10 | Are unprocessed data shown? | C-PROCESSING 2 | Fig. 3c |
| P-11 | Do features survive processing choices? | C-PROCESSING 3 | STEM |
| P-12 | Is evidence in proportion to each claim? | C-EVIDENCE 1 | headline claims |
| P-13 | Independent lines of evidence? | C-EVIDENCE 2 | headline claims |
| P-14 | Conclusions no stronger than results? | C-EVIDENCE 3 | abstract, summary |
| P-15 | Values beyond established limits? | C-EVIDENCE 4 | XRR roughness |
| P-16 | Sample count and unit of replication stated? | C-STATISTICS 1 | all |
| P-17 | Are choices of images and areas disclosed? | C-STATISTICS 3 | STEM |
| P-18 | Does scatter fit the measurement? | C-STATISTICS 4 | Figs. 1b–f |
| P-19 | Uncertainties stated? | C-UNCERTAINTY 1 | Tc, ΔTc, thickness, roughness, FWHM |
| P-20 | Uncertainties carried through? | C-UNCERTAINTY 2 | derived values |
| P-21 | Calibration described (image scale, thermometry)? | C-UNCERTAINTY 3 | STEM, ρ(T) |
| P-22 | Is the film composition measured (EDS, WDS, RBS or ICP)? Benchmark: Badger et al. determine the structure and phase purity of their LaNiGa2 by single-crystal and powder diffraction, reporting impurity phases [C-005]; a sputtered film needs a composition measurement to the same end. | ad hoc (growth) | p. 3 |
| P-23 | Is the XRR fit model stated, and are its parameters consistent with the visible fringes (Parratt recursion with Névot–Croce roughness)? Benchmarks [C-014], [C-015] | ad hoc (XRR) | Fig. 1d |
| P-24 | Is bulk, phase-specific superconductivity shown (field dependence, susceptibility or heat capacity)? Benchmark: Badger et al. show Meissner response and heat capacity [C-005]; α-Ga has Tc ≈ 1.08 K [C-013] | ad hoc (transport) | Fig. 1f |
| P-25 | Is the structure assignment from STEM supported by image simulation or quantitative position/intensity analysis? Benchmark [C-016] | ad hoc (STEM) | Fig. 3 |
| P-26 | Is overlap of variants along the beam direction considered? Unverified judgement (projection imaging). | ad hoc (STEM) | Fig. 3 |

## Part B: Reference triage

Record check by `scripts/verify_citations.py` (DOI lookup): all 12 records match; no notice reported for any. Zeng–Lee (not on arXiv) and Quan et al. (closed) were not read in full.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [1] Hillier 2012 | TRSB | p. 2 | low |
| [2] Weng 2016 | two-gap, INT, bulk Tc | pp. 2, 4 | medium |
| [3] Sundar 2024 | two-gap, penetration depth | pp. 2, 7 | low |
| [4] Ghosh 2020 | INT theory | p. 2 | low |
| [5] Badger 2022 | basis: Cmcm structure, lattice parameters, degeneracies | pp. 2–7 | high |
| [6] Quan 2022 | degeneracies; 12.7 meV/atom energy | pp. 2, 6, 7 | high |
| [7] Staab 2024 | ARPES support | p. 2 | low |
| [8] Li 2025 | dHvA; reflection sequence | pp. 2, 3 | low |
| [9] Li 2026 | lattice parameters | p. 3 | medium |
| [10] Zeng 2002 | lattice parameters, Cmmm | p. 3 | medium |
| [11] Ghimire 2024 | bulk transition widths; disorder robustness | p. 7 | high |
| [12] Sherpa 2026 | NQR Hebel–Slichter | p. 7 | medium |

Incomplete or placeholder citations: none. Reference [12] is listed without a URL (cosmetic).

Relevant work not cited: none that a claim depends on.
