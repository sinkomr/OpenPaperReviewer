# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline claims: Rydberg-array quench dynamics with single-shot imaging; graph-based classification of snapshots; TDVP/MPS simulation with disorder sampling. Ad hoc items written for the first, second and third.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, or the analysis described well enough to rewrite? | C-AVAILABILITY | whole paper |
| P-2 | Does each quantity carry an uncertainty with its origin stated? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Are calibrations described and carried into results? | C-UNCERTAINTY | Methods |
| P-4 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS | Fig. 3d (7a), Fig. 4, ED 9–10 |
| P-5 | Are ordinary alternatives tested and not only argued? | C-CONTROLS | headline interpretations |
| P-6 | Is every processing and selection step described, and do features survive reasonable changes? | C-PROCESSING | cluster search, exclusion |
| P-7 | Is raw data shown beside processed data? | C-PROCESSING | Figs. 2, 4 |
| P-8 | Does each conclusion match a specific result at the same strength? | C-EVIDENCE | abstract, conclusions |
| P-9 | Is there more than one independent line of evidence? | C-EVIDENCE | headline claims |
| P-10 | Do numbers agree across text, figures and captions, and recompute? | C-CONSISTENCY | whole paper |
| P-11 | Are sample sizes and post-selection counts stated? | C-STATISTICS | Figs. 2–4 |
| P-12 | Does scatter fit the stated number of shots? | C-STATISTICS | Fig. 3 |
| P-13 | Are positional and thermal disorder in simulations derived from measured trap parameters? | ad hoc [C-002, C-006] | TDVP |
| P-14 | Are preparation, detection and dephasing errors quantified? | ad hoc [C-006] | Methods |
| P-15 | Is a selection rule on snapshot clusters tested against a non-interacting null? | ad hoc (unverified judgement) | Fig. 4 |
| P-16 | Is MPS time evolution converged in bond dimension for the reported observable? | ad hoc [C-007] | ED 4 |

Dropped core items: protection against expectation (blinding) does not apply to an automated snapshot analysis beyond P-6.

Benchmarks: [C-002] Marcuzzi et al., PRL 118, 063606 (2017); [C-006] de Léséleuc et al., PRA 97, 053803 (2018); [C-007] Paeckel et al., Ann. Phys. 411, 167998 (2019).

## Part B: Reference triage

Record checks were run with `verify_citations.py` on refs with a DOI or arXiv identifier (supplied by this review where the paper gives none).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [31] Xu & Zhang | theory of kagome strings, junctions, unidirectionality | pp. 2, 3, 4, 19 | matches (arXiv:2410.21135v3, found by title) | high |
| [34] Marcuzzi et al. | disorder mechanism for damping | pp. 6, 10 | matches | high |
| [27] González-Cuadra et al. | string tension, 2D Rydberg strings | pp. 2, 3 | matches | high |
| [12] Surace et al. | Rydberg LGT mapping | pp. 2, 1 | matches | medium |
| [24] Arute et al. | spin-charge separation | p. 2 | matches | medium |
| [23] Vijayan et al. | spin-charge separation | p. 2 | matches | low |
| [26], [28], [29], [35], [40], [41], [47] | background | pp. 2, 3, 8, 10 | match ([40]: preprint year 2017, published 2018) | low |
| [25] De et al. | 1D string breaking | p. 2 | not checked | low |

Other references: background, low priority, not checked (no identifier given in the paper).

Incomplete citations: none found. The SI passage cited for the speed lines of Fig. 2e was not found.

Uncited work: none named.
