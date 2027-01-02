# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Techniques: low-temperature transport spectroscopy of an SET (ad hoc), charge-trap spectroscopy in a magnetic field (ad hoc), charge sensing (ad hoc), master-equation simulation (ad hoc).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the results available and identified? | C-AVAILABILITY | p. 6 |
| P-2 | Is the analysis code available or described? | C-AVAILABILITY | Zenodo |
| P-3 | Do extracted quantities carry uncertainties? | C-UNCERTAINTY | Sec. II |
| P-4 | Are uncertainties carried into derived values? | C-UNCERTAINTY | Eq. 1, 2 |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | Figs. 1, 2 |
| P-6 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS | Secs. II, III |
| P-7 | Is every processing step described? | C-PROCESSING | Methods, notebooks |
| P-8 | Do features survive without the processing? | C-PROCESSING | Fig. 1b, 2 |
| P-9 | Does the evidence match the size of each claim? | C-EVIDENCE | abstract, summary |
| P-10 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, summary |
| P-11 | Are sample names, numbers and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-12 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY | Secs. II A-C, III, SI |
| P-13 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1, 2, S2, S3 |
| P-14 | How many devices, and how many were tried? | C-STATISTICS | pp. 2-3, SI |
| P-15 | Is charging energy consistent with diamond height and capacitances? | ad hoc: SET spectroscopy, Beenakker-type model [C-001] | Sec. II A, Table S1 |
| P-16 | Is the trap lever arm, or g, fixed independently of the field slope? | ad hoc: trap spectroscopy [C-001] | Eq. 1 |
| P-17 | Is the Zeeman sign consistent with the assumed trap occupation? | ad hoc: trap spectroscopy [C-001] | Sec. II B |
| P-18 | Is a charge sensitivity (noise figure) or detection of an external charge shown? | ad hoc: SET electrometry [C-007] | abstract, summary |
| P-19 | Which simulation parameters are fixed by independent data and which tuned? | ad hoc: master-equation modelling [C-001] | SI S5 |

No core-card item was dropped. Blinding and randomization (card C-CONTROLS) do not apply to this kind of device measurement and were left out.

## Part B: Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [23] Hofheinz 2006 | theoretical basis and method for trap spectroscopy, Eq. 1 | Sec. II B, C | matches | none found | high |
| [29] Borgwardt 2016 | source of ε ≈ 200; puddles | Sec. III | matches | none found | high |
| [30] Knispel 2017 | source of 40-50 nm puddle size | Sec. III | matches | none found | high |
| [17] Cho 2012 | prior work; novelty claim | Sec. I | matches | none found | medium |
| [18] Jing 2019 | prior work; novelty claim | Sec. I | matches | none found | medium |
| [22] Wunnicke 2006 | geometric capacitance formula | Sec. II A | matches | none found | low |

Background, low priority, records checked: [1]-[11], [14]-[16], [19]-[21], [24]-[28], [31] match. [15] carries a published erratum (doi:10.1038/nphys1779); no claim here depends on its corrected content as far as checked (not opened). [12] and [13] are arXiv preprints: [13] is cited with year 2025 against a 2024 arXiv record; [12] is cited under the title "Robust gap closing and reopening…", while its arXiv v1 listing reads "Protected gap closing and reopening…" and the current record "Tunneling spectroscopy of…".

- Incomplete or placeholder citations: none.
- Relevant work not cited: none identified that a claim depends on (one web search for earlier TI-based SETs or dots studied in a field found no further work to name).
