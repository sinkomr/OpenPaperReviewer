# Phase 1: Checklist and reference triage

## A. Checklist
| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available in a repository? | C-AVAILABILITY 1-2 | p.32 |
| P-2 | Do reported quantities carry uncertainties with a stated basis? | C-UNCERTAINTY 1-2 | Figs. 4, 9, 13, Table I |
| P-3 | Are IR camera, EPMA and EBSD calibrations described? | C-UNCERTAINTY 3 | §2 |
| P-4 | Is there a control that isolates the effect of external cooling at equal power? | C-CONTROLS 1, 3 | §4.3 |
| P-5 | Were analysis choices protected from expectation? | C-CONTROLS 2 | §3-6 |
| P-6 | Is each processing step between raw data and figures described? | C-PROCESSING 1 | Figs. 2, 4, 8, 9 |
| P-7 | Are unprocessed maps shown, and do results survive other processing choices? | C-PROCESSING 2-3 | Figs. 2e, 8 |
| P-8 | Is the number of independent builds stated? | C-STATISTICS 1, 3 | all |
| P-9 | Are conclusions based on effect sizes larger than the scatter? | C-STATISTICS 2, 4 | Figs. 9, 13 |
| P-10 | Is evidence proportional, with independent lines per headline claim? | C-EVIDENCE 1-2 | abstract |
| P-11 | Do abstract and conclusions match specific results? | C-EVIDENCE 3 | §7 |
| P-12 | Does any value lie beyond established limits or nominal values? | C-EVIDENCE 4 | Table I, Figs. 12, 16 |
| P-13 | Are samples and values consistent throughout, and derived numbers recomputable? | C-CONSISTENCY 1-2 | all |
| P-14 | Do figures show what the text says, with keys and scales? | C-CONSISTENCY 3 | Figs. 2, 4, 6, 8, 9 |
| P-15 | Do separate panels show different data? | C-CONSISTENCY 4 | Figs. 4, 9 (the uncooled trace is deliberately repeated) |
| P-16 | EBSD: is single-crystallinity shown with the full orientation (two directions or pole figures) and a misorientation criterion? | ad hoc (geometry: unverified judgement; grain-boundary misorientation practice in CMSX-4, doi:10.3390/ma14185194) | Figs. 2e, 8 |
| P-17 | IR thermography: emissivity treatment and calibration stated; subsurface quantities justified? | ad hoc (doi:10.3390/ma19010089 on emissivity limits) | Figs. 4, 9 |
| P-18 | EPMA: do values agree with each other and with nominal composition? | ad hoc (nominal composition, doi:10.1007/s11661-023-07099-5) | Table I, Figs. 12, 16 |
| P-19 | Process model: domain, calibration of h, validation against measurement? | ad hoc (unverified judgement) | §4 |
| P-20 | Heat treatment: minimum time bracketed and incipient melting checked? | ad hoc (homogenisation and incipient melting, doi:10.7449/2000/Superalloys_2000_263_272, abstract) | §6 |

Techniques given ad hoc items: EBSD, IR thermography, EPMA, process simulation, heat treatment. No core card dropped.

## B. Reference triage
Records checked with `verify_citations.py` in one batch; notices reported by it are noted.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [26] Bhure, Superalloys 2024 | baseline process, prior result | §1, §3 | matches (chapter DOI) | none | high |
| [27] Bhure, Acta Mater. 2025 | basis of the simulation, h = 270, PDAS relation | §4 | matches | none | high |
| [31] Nalajala, Materialia 2026 | solidification-velocity method | §4.2 | matches | none | high |
| [25] Buchbender, Procedia CIRP 2020 | remelting; SX height | §1 | matches | none | medium |
| [46] Ramsperger 2015 | shorter homogenization for AM; aged microstructure | §6 | matches | none | high |
| [50] Ramsperger and Koerner 2016 | shorter homogenization | §6 | mismatch: DOI given is that of [46], whose title differs | none | high |
| [6] Ramsperger 2016 | SEBM length scale | §6 | matches | none | medium |
| [49] Karunaratne 2000 | slow Re, W homogenization | §6 | matches | none | medium |
| [43] Matache 2016 | standard heat-treatment reference | §6 | matches | none | medium |
| [45] Wilson 2003 | standard cycle, incipient melting | §6 | matches | none | medium |
| [44] Rzyankina 2016 | standard cycle | §6 | not checked (no identifier; venue missing) | - | medium |
| [40], [41] | substrate cooling suits only small parts | §3.1 | matches | none | medium |
| [2] | background | §1 | mismatch: authors printed as "Duhl, M.G.D., Giamei, A."; record lists Gell and two others; title missing | none | low |

Background, low priority, record matches: [1], [3]-[5], [7]-[21], [23], [24], [28]-[30], [32]-[39], [42], [47], [48], [51]-[53]. [22] matches and carries an erratum (doi:10.1007/s11663-014-0226-5); no claim leans on it.

Placeholder citations: none. Reference entries print no titles. No uncited work is proposed.
