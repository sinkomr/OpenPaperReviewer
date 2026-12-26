# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: interlayer (b-axis) magnetotransport; dc-bias differential resistance; activation-gap fitting; background subtraction and quantum-oscillation amplitude analysis; pulsed-field transport. Ad hoc items are written for all five.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY 1 | p. 10 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Figs. 2–4 |
| P-3 | Do headline quantities carry uncertainties with a stated origin? | C-UNCERTAINTY 1 | Figs. 2e, 4 |
| P-4 | Are fit-window, background and convention uncertainties carried into gaps? | C-UNCERTAINTY 2 | Figs. 2d, 4b |
| P-5 | Are thermometry, excitation and geometry described? | C-UNCERTAINTY 3 | p. 10 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | Figs. 1e, 3c |
| P-7 | Were analysis choices fixed against expectation? | C-CONTROLS 2 | Figs. 3, 4 |
| P-8 | Are heating, freeze-out and single-particle alternatives tested? | C-CONTROLS 3 | pp. 4–8 |
| P-9 | Is every processing step described? | C-PROCESSING 1 | Fig. 3 |
| P-10 | Are raw data shown beside processed ones? | C-PROCESSING 2 | Fig. 3a, b, d |
| P-11 | Do features survive other processing choices? | C-PROCESSING 3 | Figs. 3e, 4a |
| P-12 | Is the evidence strong enough for the tier-3 claims? | C-EVIDENCE 1 | H2–H6 |
| P-13 | Is there a second independent line of evidence? | C-EVIDENCE 2 | H2, H5 |
| P-14 | Do the conclusions match the results? | C-EVIDENCE 3 | p. 8 |
| P-15 | Is any value beyond established limits? | C-EVIDENCE 4 | p. 5 |
| P-16 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | all |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | pp. 5–7 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–4 |
| P-19 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 3a–e |
| P-20 | Is the number of independent samples stated? | C-STATISTICS 1 | p. 6 |
| P-21 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | Fig. 4b |
| P-22 | Are exclusions and representative choices disclosed? | C-STATISTICS 3 | Figs. 3, 4 |
| P-23 | Does the scatter fit the measurement? | C-STATISTICS 4 | Figs. 3, 4 |
| P-24 | Is dc-bias nonlinearity separated from self-heating (pulsed I–V or thermometry)? | ad hoc; benchmark: Zhang et al., HfTe5 nonlinear transport (C-004), which compares against heating; unverified judgement on pulsed I–V | Fig. 2 |
| P-25 | Is magnetic freeze-out excluded (Hall, carrier density) before an interaction gap is claimed? | ad hoc; benchmark: Gourgout et al. (C-002) | pp. 4–5 |
| P-26 | Are oscillation extrema indexed and tested for periodicity? | ad hoc; benchmark: Kaufmann Ribeiro et al. (C-006) | Fig. 3e |
| P-27 | Is a density-wave or excitonic gap supported by more than transport? | ad hoc; benchmark: Galeski et al. (C-008) | H2 |
| P-28 | Is the amplitude formula used inside its derived range? | ad hoc; benchmark: Zhang, Song and Wang (C-001) | Fig. 4a |

No core card was dropped.

## Part B: Reference triage

Record checks by `verify_citations.py` (DOI/arXiv lookup) on 2026-12-26.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 4 | support for density-wave/nonlinear precedent; also freeze-out | p. 3 | found as arXiv:2311.11517 | not checked | high |
| 6 | contrast with HfTe5 excitonic insulator | pp. 3, 6 | found as arXiv:2501.12572 | not checked | high |
| 7 | reentrant LBs; ε_r; crystal growth | pp. 3, 5, 9 | DOI as tried not found; arXiv:2311.13346 matches the cited title | not checked | high |
| 15 | reentrant LBs | p. 5 | found as arXiv:2511.16806 | not checked | high |
| 17 | parabolic kz dispersion | p. 5 | matches | correction on record (not opened) | medium |
| 20 | hydrogen model in a field | p. 5 | not checked (no DOI given; no open copy found) | not checked | high |
| 21 | ε_r; also reports freeze-out in ZrTe5 | p. 5 | matches | none found | high |
| 31 | theory of QOs in insulators | p. 7 | matches | none found | medium |
| 32 | source of the modified formula | p. 7 | matches | none found | high |
| 37 | theory of QOs in excitonic insulators | p. 7 | matches | none found | high |

Background, low priority, records match: refs 1, 2, 3, 5, 8–14, 16, 18, 19, 22–25, 29, 30, 33–36. Ref 26 (matches) carries a published correction (doi:10.1038/s41586-021-03296-7); no claim leans on it. Refs 27, 28: no identifier, not checked.

Incomplete or placeholder citations: none. The entry for ref 15 gives no volume or article number.

Relevant work not cited: S. Galeski et al., Nat. Commun. 12, 3197 (2021), doi:10.1038/s41467-021-23435-y: thermodynamic and spectroscopic measurements on ZrTe5 in the quantum limit find no Fermi-surface instability; a reader would expect it where field-induced instabilities are introduced (p. 3).
