# Checklist and reference triage

## Part A: Checklist

Techniques: DC transport of a proximity-coupled island array (ad hoc items), molecular-vortex simulation (ad hoc items), nanofabrication (none).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data for main results available in a stated place? | C-AVAILABILITY | all |
| P-2 | Code, or analysis described well enough to rewrite? | C-AVAILABILITY | simulations, derivatives |
| P-3 | Uncertainties on quoted quantities? | C-UNCERTAINTY | Rff, f, currents |
| P-4 | Uncertainty carried into derived quantities? | C-UNCERTAINTY | f, transition currents |
| P-5 | Calibration of field and current described? | C-UNCERTAINTY | f axis |
| P-6 | Control where two-step should be absent? | C-CONTROLS | commensurate fillings |
| P-7 | Alternatives to the interpretation tested by measurement? | C-CONTROLS | domain walls |
| P-8 | Processing steps described; unprocessed data shown? | C-PROCESSING | dV/dI, d²V/dI² |
| P-9 | Features robust to processing choices? | C-PROCESSING | second peak |
| P-10 | Evidence proportional to claim; independent lines? | C-EVIDENCE | domain walls, glass |
| P-11 | Conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-12 | Same samples and values everywhere? | C-CONSISTENCY | main text, supplement |
| P-13 | Derived numbers recomputable? | C-CONSISTENCY | f, well counts |
| P-14 | Figures show what text says? | C-CONSISTENCY | Figs. 2, 4 |
| P-15 | Separate measurements show separate data? | C-CONSISTENCY | Fig. 1a vs [29] |
| P-16 | Number of independent devices stated? | C-STATISTICS | all |
| P-17 | Analysis choices disclosed (which fillings shown)? | C-STATISTICS | Figs. 1d, 3 |
| P-18 | Flux-flow and depinning behaviour consistent with the device's earlier characterization? | ad hoc; benchmark Durkin et al. 2016 (doi:10.1103/PhysRevB.94.024510) | Figs. 1, 2 |
| P-19 | f defined per stated plaquette and consistent with geometry? | ad hoc; same benchmark | f axis |
| P-20 | Moving-structure claims backed by structural or order-parameter analysis of the simulation? | ad hoc; benchmark McDermott et al., Phys. Rev. E 88, 062301 (2013) and Soft Matter 9, 4607 (2013) (Voronoi analysis) | Fig. 4b |
| P-21 | Simulation shows the dependence on each disorder parameter claimed? | ad hoc; benchmark Reichhardt et al., Phys. Rev. Lett. 78, 2648 (1997) | Figs. 3, S2 |

Scatter against noise (C-STATISTICS 4) is covered by P-9. No core card was dropped.

## Part B: Reference triage

The paper prints no identifiers. Records were found by DOI (identifiers chosen by the reviewer, then corrected by Crossref search). All records checked exist and match the first author and year; none was not found after correction.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [29] | basis of model; source of critical currents; device behaviour | pp.2,3,5 | matches | none | high |
| [16] | support for peak reversals | pp.2,4 | matches | none | high |
| [30] | theory basis for domain walls | pp.2,7 | matches | none | high |
| [31] | theory basis for domain walls | pp.2,7 | matches | none | high |
| [27] | prior prediction of domain walls | p.7 | matches | none | high |
| [28] | simulation of periodic pinning | pp.2,5 | matches | none | high |
| [40] | sole support for field-history independence | p.4 | matches | none | high |
| [20] | prior imaging of vortices | p.4 | matches | correction notice listed on record (Crossref self-referencing entry) | medium |
| [6], [25], [26] | ordered lattices, peak reversal | pp.2,4 | match | none | medium |
| [42] | Ti suppression | p.2 | matches (title: Lateral Inverse Proximity Effect in Ti/Au TES) | none | medium |
| [24] | molecular vortex model | p.5 | matches | none | medium |
| [35], [36] | coherence length, BKT | p.2 | match | none | low |

Background, low priority: [1]–[5], [7]–[15], [17]–[19], [21]–[23], [32]–[34], [37]–[39]. [9] has no identifier and was not checked. [7] carries a published correction (doi:10.1073/pnas.1000842107); no claim leans on it.

Incomplete citations: [41] is a placeholder for the supplement URL.

Relevant uncited work: T. Bohlein, J. Mikhael, C. Bechinger, Nature Mater. 11, 126 (2012), kinks and antikinks in driven colloidal monolayers (cited as an experiment by McDermott et al., ref. [30]); K. Harada et al., Science 274, 1167 (1996), direct observation of vortex motion with periodic pinning.
