# Phase 1: checklist and reference triage

## Part A: checklist

Techniques behind the headline: (i) cantilever force measurement and quasi-static work integration, (ii) optical tracking of crumple tips, (iii) reduced bifurcation model. Ad hoc items were written for (i) and (iii); tracking is covered by the core cards.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available where the paper says? | C-AVAILABILITY 1 | p.9 |
| P-2 | Is code or an analysis recipe complete enough to repeat? | C-AVAILABILITY 2 | App. B |
| P-3 | Do energies and derived values carry uncertainties? | C-UNCERTAINTY 1–2 | Fig. 4 |
| P-4 | Is the force and displacement calibration described and usable? | C-UNCERTAINTY 3 | App. B |
| P-5 | Is there a null loop (no pair, or a single crumple) to define the background? | C-CONTROLS 1 | Figs. 3–4 |
| P-6 | Are analysis choices fixed in advance or all disclosed? | C-CONTROLS 2, C-STATISTICS 3 | App. B |
| P-7 | Are ordinary alternatives (background choice, rotation, finite size, alignment) tested? | C-CONTROLS 3 | p.6–9 |
| P-8 | Are the processing steps described and robust to reasonable changes? | C-PROCESSING 1, 3 | Figs. 20–29 |
| P-9 | Are raw data shown or available? | C-PROCESSING 2 | Fig. 28–29 |
| P-10 | Is evidence in proportion to the claim, and independent? | C-EVIDENCE 1–2 | abstract |
| P-11 | Does each conclusion match a result, no more strongly? | C-EVIDENCE 3 | abstract, p.7 |
| P-12 | Do numbers recompute and agree across figures? | C-CONSISTENCY 1–3 | Figs. 4, 20, 28 |
| P-13 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 3–16 |
| P-14 | Number of independent sheets and selection rule? | C-STATISTICS 1 | captions |
| P-15 | Is scatter consistent with stated noise? | C-STATISTICS 4 | Figs. 3–16 |
| P-16 | Is the potential obtained by integrating a force along its own conjugate coordinate, at fixed control parameter? | ad hoc; benchmark Xu and Virgin 2019 [C-006] (abstract only) | p.5–7 |
| P-17 | Does the loop work integral agree with the plotted energies and jumps? | ad hoc; benchmark: energy conservation, checked in this review against the deposited data [C-001] | Fig. 4 |
| P-18 | Is a reduced bistable model's stability analysis consistent with the control mode? | ad hoc; benchmark Hunt, Groh and Dodwell 2020 [C-005] | p.5–6 |

No core card was dropped; C-EVIDENCE 4 (values beyond limits) does not apply.

## Part B: reference triage

Record checks by `verify_citations.py`: all 17 references with a DOI looked up ([1]–[4], [8], [10], [14]–[19], [28], [30], [31], [37], [40]) match; no notice reported.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [14] Hamm, Roman, Melo 2004 | source of an inferred non-monotonicity; prior pair study | pp.1, 4, 7 | matches | none found | high |
| [10] Hunt et al. 2020 | basis of the model | p.5, App. B | matches | none found | high |
| [17] Hutton et al. 2024 | motifs; prior observation | pp.1–3, 9 | matches | none found | medium |
| [40] Gimeno et al. 2026 | Fig. 19; further information | pp.8, 26 | matches | none found | medium |
| [18] Boudaoud et al. 2000 | prior pair-motion measurement | p.1 | matches | none found | medium |
| [19] Walsh et al. 2011 | prior pair measurement (annihilation) | pp.1, 9 | matches | none found | medium |
| [31] Xu and Virgin 2019 | additional degrees of freedom | p.4 | matches | none found | low |

Background, low priority: [1]–[9], [11]–[13], [15], [16], [20]–[30], [32]–[39]. Books and items without a DOI ([9], [33]–[36]) were not checked.

Incomplete or placeholder citations: none found. Uncited work: none that a reader would clearly expect was identified by one web search.
