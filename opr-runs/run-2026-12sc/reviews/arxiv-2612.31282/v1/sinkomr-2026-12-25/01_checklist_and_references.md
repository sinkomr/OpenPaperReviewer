# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | p. 19 |
| P-2 | Is the analysis described or coded well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY | Figs. 2, 5, S2, S8, Table S1 |
| P-4 | Are uncertainties carried into derived values and calibrations described? | C-UNCERTAINTY | EDS, TLS fits |
| P-5 | Is there a control in which the effect should be absent? | C-CONTROLS | control film |
| P-6 | Are blinding, randomization or a pre-set analysis stated? | C-CONTROLS | resonators |
| P-7 | Are alternatives to each headline interpretation tested by measurement? | C-CONTROLS | p. 12–13 |
| P-8 | Is every processing step described? | C-PROCESSING | EDS, FFT, resonator fits |
| P-9 | Are unprocessed data shown? | C-PROCESSING | Figs. S9, S1 |
| P-10 | Do features survive other processing choices? | C-PROCESSING | TLS fits |
| P-11 | Is the evidence proportionate to each claim? | C-EVIDENCE | headline claims |
| P-12 | Do independent methods support each headline claim? | C-EVIDENCE | all |
| P-13 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-14 | Do values exceed established limits without comment? | C-EVIDENCE | QPI, EDS |
| P-15 | Are samples and values the same everywhere? | C-CONSISTENCY | all |
| P-16 | Do quoted numbers recompute? | C-CONSISTENCY | p. 7, 11–12 |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, S1, S7 |
| P-18 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 1, S2, 5, S10 |
| P-19 | Is the unit of replication and n stated? | C-STATISTICS | Fig. 5 |
| P-20 | Do conclusions rest on effect sizes, not thresholds? | C-STATISTICS | p. 11–13 |
| P-21 | Are exclusions and comparisons disclosed? | C-STATISTICS | Fig. 5 |
| P-22 | Is the scatter consistent with the measurement? | C-STATISTICS | Fig. 5, S9 |

Techniques: STEM/EDS, diffraction (XRD, GIXRD, FFT), CPW resonator loss, ToF-SIMS, AFM, transport Tc. Ad hoc items were written for the first three.

| Item | Question | Source | Benchmark | Where |
|---|---|---|---|---|
| P-23 | Is EDS composition quantified with stated standards or factors and absorption treatment? | ad hoc | C-010 (Watanabe and Williams, abstract) | Figs. 2, S2 |
| P-24 | Is phase identification consistent in structure and composition? | ad hoc | C-008 (Tanaka et al., abstract) for the C40 disilicide structures | Figs. 3, S4 |
| P-25 | Is the interface participation ratio given, to turn a loss null into a bound on the layer? | ad hoc | C-004 (Woods et al.), C-001 (Kopas et al.) | p. 11 |
| P-26 | Is loss separated into TLS and power-independent parts with the fit constrained over the measured power range? | ad hoc | C-005 (McRae et al.) | p. 11, 18, Fig. S9 |
| P-27 | Is temporal and chip-to-chip variation of TLS loss accounted for? | ad hoc | C-006 (Vallières et al.) | Fig. 5 |

## Part B: Reference triage

All 40 references were checked by identifier with scripts/verify_citations.py (DOIs found through Crossref). All 40 records match. Notes: [6] is cited with the title "Universal Scaling of Microwave Dissipation…" while the arXiv record now reads "Universal bound on microwave dissipation…"; [40] carries a correction notice (a method reference, no claim leans on its numbers).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [26] Lu et al. 2022 | comparison: control interface thickness and composition | p. 5, 7 | matches | none found | high |
| [27] Oh et al. 2022 | prior amorphous silicide and growth on heating | p. 3 | matches | none found | high |
| [31] Tanaka et al. 2000 | structure used to index NbSi2 | p. 9, 16 | matches | none found | high |
| [34] McRae et al. 2020 | TLS model and resonator method | p. 11, 18 | matches | none found | high |
| [35] Kopas et al. 2022 | basis of MS-interface sensitivity of the design | p. 11 | matches | none found | high |
| [38] Vallières et al. 2025 | measurement procedure | p. 18 | matches | none found | high |
| [33] Torres-Castanedo et al. 2024 | strain of control film; participation | p. 10, 11 | matches | none found | medium |
| [32] Berti et al. 2023 | AFM morphology of similar films | p. 9 | matches | none found | medium |

Background, low priority (records match): [1]–[25] except as above, [28]–[30], [36], [37], [39], [40].

Incomplete citations: none found. No further uncited work is listed.
