# Phase 1: Checklist and reference triage

## A. Checklist

Core cards: all seven apply. Dropped: C-CONTROLS 2 (blinding and randomization) does not apply to a single-crystal irradiation experiment.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | WH, TXM normalization, models |
| P-3 | Do the same samples and values appear everywhere? | C-CONSISTENCY 1 | spot, thickness, exposure, geometry |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | fluence, widths, resolution |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2-8 |
| P-6 | Do separate panels show different data? | C-CONSISTENCY 4 | Figs. 4b/c, 5 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | XRD and TXM without damage |
| P-8 | Are alternatives tested by measurement? | C-CONTROLS 3 | mechanisms |
| P-9 | Is each processing step described? | C-PROCESSING 1 | TXM, XRD |
| P-10 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | XRD |
| P-11 | Do features survive processing choices? | C-PROCESSING 3 | WH |
| P-12 | Is evidence strong enough for tier-3 claims? | C-EVIDENCE 1 | feedback claim |
| P-13 | More than one independent line per headline claim? | C-EVIDENCE 2 | headline claims |
| P-14 | Do conclusions match results? | C-EVIDENCE 3 | abstract, Sec. 5 |
| P-15 | Any value beyond established limits? | C-EVIDENCE 4 | grain size, resolution |
| P-16 | How many independent samples or spots? | C-STATISTICS 1 | all |
| P-17 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | grain size, removal |
| P-18 | Are exclusions and choices disclosed? | C-STATISTICS 3 | WH fits |
| P-19 | Does the scatter fit the measurement? | C-STATISTICS 4 | Figs. 3, 4a |
| P-20 | Are uncertainties stated? | C-UNCERTAINTY 1 | grain size, fluence |
| P-21 | Are uncertainties propagated? | C-UNCERTAINTY 2 | WH, models |
| P-22 | Is each calibration described? | C-UNCERTAINTY 3 | qbpm, CeO2, TXM scale |

Ad hoc items, written for Williamson-Hall/XRD line profiles, XFEL transmission imaging, and thermal modelling. No benchmark source was opened for them, so they are unverified judgement.

| Item | Question | Where |
|---|---|---|
| P-23 | Are sample peak widths clearly larger than the instrumental width, and is the WH plot shown? | WH |
| P-24 | Is the derived crystallite size consistent with raw widths and with ring continuity? | Figs. 4, 5 |
| P-25 | Is the beam profile and on-sample fluence measured and used consistently? | spot, models |
| P-26 | Is the damage model compared with data on the same axes? | Figs. 3, 8 |
| P-27 | Does the thermal model's energy budget include all phase and dissociation energies, with sourced properties? | COMSOL |

## B. Reference triage

Record checks from `verify_citations.py` on the listed DOIs, with Crossref title searches for the failures.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [18] Katagiri 2025 | closest prior work; method lineage | p. 3, 6 | matches | none | high |
| [35] Sacksteder 2015 | surface-state regeneration; transport trend | p. 2, 6 | matches | none | high |
| [7] Chiatti 2016 | grain-boundary transport trend | p. 2, 6 | matches | none | high |
| [36] Sahu 2018 | nanocrystalline transport numbers | p. 2 | matches | none | high |
| [31] Park 2015 | prior synchrotron ablation | p. 3 | matches | none | medium |
| [20] Lee 2011 | X-ray ablation behaviour of Bi2Se3 | p. 2 | matches | none | medium |
| [29] Oksengendler 2024 | Coulomb explosion prediction | p. 2 | matches | none | medium |
| [12] Hasan 2020, [28] Mishra 1997 | co-cited for transport trend | p. 6 | matches | none | medium (titles are electronic-structure theory) |
| [2], [9], [21], [23], [44] | applications of Bi2Se3 | p. 1 | mismatch: the DOI resolves to a different work; no work with the listed title and authors was found by Crossref title search and web search | none seen | medium |
| [3] Batool | applications | p. 1 | mismatch: DOI is another work; the title exists as J. Mater. Sci.: Mater. Electron. (2022), doi:10.1007/s10854-022-08598-8, not the venue and year listed | none seen | low |

Background, low priority: [1], [4]-[6], [10], [11], [13]-[17], [19], [22], [24]-[27], [30], [32]-[34], [37]-[43], [45]. Of these: [15] DOI not found (the title is at doi:10.1063/5.0164950); [17] DOI not found (the title is at doi:10.1038/s41566-017-0029-8); [25] carries a correction (doi:10.1007/s00340-019-7182-3); [39] year listed 2024, record 2025. [8] is a book without identifier, not checked.

Incomplete citations: none marked as placeholders. The statement that grain boundaries "increase electron-phonon coupling and accelerate lattice heating" (p. 6) carries no reference of its own. Reference-list entries are printed out of numerical order.

Uncited work a reader would expect: none beyond what [18] already provides.
