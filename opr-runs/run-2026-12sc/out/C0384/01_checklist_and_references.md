# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: laser and synchrotron ARPES (gap, momentum-integrated weight), thermodynamic quantities derived from ARPES, epitaxial-film transport, DFT. Ad hoc items were written for the first two.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | p. 12 |
| P-2 | Is each processing step between spectra and plotted numbers described? | C-PROCESSING 1 | Figs. 1-4 |
| P-3 | Are unprocessed spectra shown for headline results? | C-PROCESSING 2 | Figs. 1-3 |
| P-4 | Do features survive reasonable analysis choices? | C-PROCESSING 3 | Figs. 2-4 |
| P-5 | Do headline quantities carry uncertainties, propagated into derived ones? | C-UNCERTAINTY 1, 2 | Figs. 2, 3 |
| P-6 | Is calibration (EF, resolution, detector) described? | C-UNCERTAINTY 3 | p. 10 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Figs. 2, 3 |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | all headline claims |
| P-9 | Does tier-3 evidence exclude ordinary explanations? | C-EVIDENCE 1 | pseudogap, specific heat, symmetry |
| P-10 | Is each headline claim supported by independent measurements? | C-EVIDENCE 2 | Figs. 2, 3 |
| P-11 | Do abstract and conclusions match the results in scope? | C-EVIDENCE 3 | abstract, p. 5 |
| P-12 | Same samples and values everywhere; derived numbers recomputable; figures show what text says? | C-CONSISTENCY 1-3 | throughout |
| P-13 | Do separate panels show different data, or is reuse stated? | C-CONSISTENCY 4 | Figs. 1c/4a, 1d/4d |
| P-14 | Are numbers of films and replicates stated? | C-STATISTICS 1 | Methods |
| P-15 | Is the scatter compatible with the error bars and curves? | C-STATISTICS 4 | Figs. 2c, 3 |
| P-16 | Is the gap measured at enough momenta, on each Fermi surface, to speak of nodes? | ad hoc (ARPES gap symmetry); benchmark: Shen et al., arXiv:2502.17831 [C-002] | Fig. 1 |
| P-17 | Is the absence of a gap above TC tested by spectral-weight as well as peak-position analysis, against a high-temperature reference? | ad hoc (ARPES pseudogap); benchmark: [C-002] | Figs. 2, 3 |
| P-18 | Is the ARPES entropy summed over all Fermi-surface sheets and momenta, with background and detector-linearity corrections, and compared with calorimetry? | ad hoc (ARPES thermodynamics); benchmark: Chen et al., Nature 2022 [C-001] | Fig. 3 |
| P-19 | Was the ARPES film's superconductivity (TC) verified after transfer, or tied to the transport film? | ad hoc (UHV film ARPES); benchmark: unverified judgement | Figs. 1, 2 |

Core-card items dropped: C-CONTROLS 2 (randomization and blinding) and C-STATISTICS 2 and 3 (significance thresholds, stopping rules), which do not apply to this kind of spectroscopy; C-EVIDENCE 4 is folded into P-12 (no value beyond an established limit was seen, apart from the large 2Δ/kBTC noted in claim B-01).

## Part B: Reference triage

Record checks by `verify_citations.py` (DOIs and arXiv ids for DOIs supplied by the review; all 20 checked matched).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [2] Chen 2022 | method basis for γs from ARPES; support for "same result as bulk" | p. 4 | matches | none | high |
| [23] Shen 2026 | prior gap and pseudogap; transfer method | p. 2, 4, 5 | matches | none | high |
| [24] Wang 2026 | film growth, superconductivity of the films | p. 2, 5, 10 | matches | none | high |
| [25] Yang 2024 | bulk comparison (γ below EF, hole doping) | p. 2, 5, Fig. 4 | matches | none | medium |
| [28], [29] | "without any possible competing order" | p. 3 | match | none | medium |
| [30] Norman 2000 | with [2], support for the specific-heat procedure | p. 4 | matches | none | medium |
| [32] Li 2025, [34] Wang 2026, [35] Sun 2026 | γ-pocket debate | p. 4 | match | [34] record carries a "correction" update pointing to its own DOI; content not examined | medium |
| [41] Norman 1998 | gap fit model | Figs. 1g, 2d | matches | none | low (standard model) |
| [50] BCS | density of states | Methods | matches | none | low |

Background, low priority: [1], [3]-[22], [26], [27], [31], [33], [36]-[40], [42]-[49]. Records checked where an identifier was supplied ([3], [4], [6], [11], [12], [33], [38], [40] match; [11] carries a published correction, doi:10.1038/s41586-026-10335-8, on which no claim here leans); the rest not checked.

Incomplete or placeholder citations: none seen. Refs [42]-[49] are listed only in Methods.

Relevant work not cited: none that a claim depends on was identified. Later work (posted after this paper) is noted where used.
