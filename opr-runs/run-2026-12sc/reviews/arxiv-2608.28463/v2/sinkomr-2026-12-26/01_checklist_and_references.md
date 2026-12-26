# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) flip-chip resonator loss sensing with participation analysis, (ii) temperature-dependent resonator loss with a Mattis-Bardeen quasiparticle model, (iii) STEM-EELS, XPS and transport (no ad hoc items; they carry no headline number except Tc).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the results available, with the analysis? | C-AVAILABILITY 1-2 | p. 8, Zenodo |
| P-2 | Do reported quantities carry uncertainties, and are they carried through (participation, height, permittivity)? | C-UNCERTAINTY 1-2 | Sec. III, App. E-G |
| P-3 | Is the sensor calibrated against a reference target? | C-UNCERTAINTY 3 | Fig. 9, NbN |
| P-4 | Is there a control in which the claimed loss is absent? | C-CONTROLS 1 | vacuum, Nb/Si |
| P-5 | Are ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS 3 | Sec. III |
| P-6 | Is each processing step described, including choice of central value and exclusions? | C-PROCESSING 1 | Figs. 2, 4 |
| P-7 | Do features survive reasonable changes of processing choices (mean or median)? | C-PROCESSING 3 | Figs. 2, 4 |
| P-8 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | on-chip check |
| P-9 | Are conclusions stated no more strongly than the results? | C-EVIDENCE 3 | abstract, Sec. IV |
| P-10 | Are values consistent between text, figures, appendices and data? | C-CONSISTENCY 1-3 | all |
| P-11 | Is the number of independent resonators, chips and cooldowns stated and adequate? | C-STATISTICS 1 | Figs. 2, 4 |
| P-12 | Are analysis choices disclosed? | C-STATISTICS 3 | resonator selection |
| P-13 | Are loss values drawn from several resonators, given that one resonator can be far from typical? | ad hoc, resonator loss; benchmark McRae et al. 2020 [19] (C-007) | B-05, D-04 |
| P-14 | In a temperature-sweep fit, are Tc and the quasiparticle amplitude separately determined? | ad hoc, resonator thermometry; benchmark Crowley et al. 2023 [34] (C-001) | E-01 |
| P-15 | Is the quasiparticle amplitude physically allowed for the kinetic-inductance fraction? | ad hoc, Mattis-Bardeen limit; benchmark Crowley et al. 2023 [34], Eqs. (13)-(15) (C-001) | E-01 |

Dropped: C-CONTROLS 2 (blinding/randomization; not meaningful here), C-CONSISTENCY 4 (no repeated panels presented as separate data were seen), C-EVIDENCE 1 (no tier-3 claim), C-STATISTICS 4 (scatter is as large as expected).

## Part B: Reference triage

Record checks by identifier lookup (scripts/verify_citations.py) gave no mismatch for [7], [9], [12], [14], [18], [26], [34], [36], [42], [44], [53], [58], [68]. [17] has no identifier in the list; an arXiv preprint by the same eight authors exists under a different title (arXiv:2512.20238). No notices were reported for the records looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [34] Crowley 2023 | model for the temperature fit | Sec. III C | matches | high |
| [36] Acharya 2026 | number for bulk Si comparison | Sec. III A | matches | medium |
| [17] Ruggiero 2026 | loss on Ge-substrate heterostructure | intro, Sec. IV, Table III | preprint found, published not opened | high |
| [26] Read 2023 | prior fabrication-free method | intro | matches | medium |
| [12] Valentini 2024 | forward-graded comparison | Sec. IV | matches | medium |
| [14] Tosato 2023 | PtSiGe Tc | Sec. III B | matches | medium |
| [19] McRae 2020 | fitting method; review benchmark here | App. D | matches (read as arXiv:2006.04718) | medium |

Background, low priority, not checked beyond the list above: [1]-[6], [8], [10], [11], [13], [15], [16], [20]-[25], [27]-[33], [35], [37]-[41], [43], [45]-[57], [59]-[67], [69]-[71] (records not looked up unless listed above).

- Incomplete or placeholder citations: none seen.
- Uncited relevant work: none that can be named with confidence; two web searches found no earlier fabrication-free loss measurement of thin films by flip-chip.
