# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: capacitive dilatometry (TE, MS); H–T phase-diagram construction; volume strain from linear strains; identification of a skyrmion phase; mean-field (McPhase) exchange-striction simulation. Ad hoc items were written for each. AC susceptibility is secondary and has none.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with location and form? | C-AVAILABILITY | p. 9 |
| P-2 | Is the analysis and simulation detailed enough to repeat (inputs, code, interpolation, derivative)? | C-AVAILABILITY | §2, §4, S1–S3 |
| P-3 | Do headline quantities (field limits, strains, ΔV) carry uncertainties? | C-UNCERTAINTY | Figs. 4, 5 |
| P-4 | Are uncertainties carried into ΔV/V and into transition lines? | C-UNCERTAINTY | Eq. 2, Fig. 5 |
| P-5 | Is the dilatometer calibration and cell-background correction described? | C-UNCERTAINTY | §2 |
| P-6 | Is there a comparison where the volume effect is absent (paramagnet, in-plane field)? | C-CONTROLS | Fig. 5, A2 |
| P-7 | Are ordinary alternatives (TC/other phase, misalignment, domains, separate mountings) tested for the SkL reading? | C-CONTROLS | §3.3, §3.4 |
| P-8 | Is every processing step (shifts, interpolation, offsets, derivatives) described? | C-PROCESSING | Figs. 3–5 |
| P-9 | Do the features survive processing choices and up/down sweeps? | C-PROCESSING | Figs. 3–5 |
| P-10 | Does evidence match the size of each claim, with conclusions matched to results? | C-EVIDENCE | Abstract, §5 |
| P-11 | Is there more than one independent line of evidence for each headline claim? | C-EVIDENCE | Abstract, §5 |
| P-12 | Do samples, values, temperatures and fields agree across the paper? | C-CONSISTENCY | all |
| P-13 | Can derived numbers be recomputed from the figures? | C-CONSISTENCY | pp. 4–8 |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | all figures |
| P-15 | Is the number of specimens and repeat runs stated? | C-STATISTICS | §2 |
| P-16 | Is the dilatometer's cell effect or background handled, as in published miniature-cell practice (benchmark: Küchler et al., Rev. Sci. Instrum. 83, 095102 (2012), doi:10.1063/1.4748864, which describes cell calibration)? | ad hoc (dilatometry) | §2 |
| P-17 | Are phase fields corrected for demagnetization, as in Hirschberger et al. (arXiv:1812.02553)? | ad hoc (phase diagram) | Fig. 4 |
| P-18 | Do strains and simulated strains obey the hexagonal symmetry (a = a* for H∥c and in the saturated state under isotropic exchange)? | ad hoc (volume/strain; logic from the paper's Eq. S6, unverified judgement) | Figs. 3, 6 |
| P-19 | Is a skyrmion phase told apart from neighbouring phases by a probe sensitive to topology or spin structure (Hall effect, imaging, diffraction), as in arXiv:1812.02553? | ad hoc (skyrmion identification) | §3.3, §5 |
| P-20 | Does the simulation state its magnetic cell, starting states, free energies and anisotropy terms, compared with the published models (arXiv:2403.05082, arXiv:2512.24071)? | ad hoc (simulation) | §4, S2 |

No core card was dropped. Randomization and blinding (part of C-CONTROLS) do not apply to a single-crystal measurement.

## Part B: Reference triage

Numbers are the paper's. Record checks were made with `verify_citations.py` (Crossref/arXiv); no notice was reported on any record checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [2] | source of growth method and exchange values; TC–SkL line; triple-q | §2, §3.3, §4 | matches (a review; see [34]) | medium |
| [3] | support for model and magnetoelastic statements | §1, §4 | matches | medium |
| [4], [5] | support for Gd3Ru4Al12 properties, GdRu2Si2, ultrasound | §1, §4 | match (both are SrFeO3 papers) | medium |
| [8], [12] | comparison: skyrmion magnetostriction | §3.4, §4 | match | medium |
| [23] | zero-field helix, transition temperatures, q = 0.27 | §1, §3.4 | matches | high |
| [24] | fan-like F phase; saturation field | §1, §3.3 | matches | medium |
| [25] | SkL field range, commensurate q = 0.25, locking | §1, §3.3–§4 | matches | high |
| [26] | tilt angle; fragile phase balance | §1, §3.4, §4 | matches | high |
| [29] (= S3) | other model of the compound | S2 | matches | medium |
| [34] (= S2) | exchange values of the model (supplement); never cited in the main text | S2 | matches | high |
| [36] | minimum field, condensation analogy (FeGe) | §3.3, §3.4 | matches (10.1063/5.0227382) | medium |

Background, low priority, record matching: [1], [6], [7], [9], [10], [11], [14], [15], [17], [22], [27], [28], [30], [31], [33], [35], [38]. Not checked (no DOI resolved in this run): [13] resolved as 10.1103/1nhc-ds19 and opened as abstract; [16], [18]–[21], [32], [37], S1, S4.

**Incomplete or misnumbered citations.** No placeholder. [13], [29] and [34] have no citation in the main text (S3 and S2 correspond to [29] and [34]). The places where [2], [3], [5] stand fit [34], [29], [13] better, which suggests a numbering shift (an inference from the content of each work).

**Relevant work not cited.** None named: the key sources are in the list.
