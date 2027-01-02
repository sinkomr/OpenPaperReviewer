# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: Bayesian-optimised gate tuning, neural-network reading of charge stability diagrams, rf-reflectometry charge sensing with Pauli-spin-blockade readout, EDSR Rabi control, particle swarm optimisation. Ad hoc items were written for autonomous-tuning demonstrations, qubit-control performance and network benchmarking.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available now? | C-AVAILABILITY | p. 17 |
| P-2 | Do tuned quantities (frequencies, Rabi times, visibility) carry uncertainties and calibration? | C-UNCERTAINTY | Fig. 3, 4 |
| P-3 | Does each headline interpretation have a control (off-resonance, mirrored pulse, reference)? | C-CONTROLS | Fig. 3c, 4b |
| P-4 | Are processing steps (signal to probability, fits, score) described? | C-PROCESSING | Methods, Fig. 3, 4 |
| P-5 | Is each conclusion traceable to a result of the same scope? | C-EVIDENCE | abstract, p. 10 |
| P-6 | Do text, figures, tables and supplement agree (times, frequencies, fields, ranges)? | C-CONSISTENCY | whole paper |
| P-7 | Are panels presented as before/after taken under the same conditions? | C-CONSISTENCY | Fig. 4d, S7a |
| P-8 | Is the number of independent runs, tiles and devices stated? | C-STATISTICS | p. 3, p. 10 |
| P-9 | Is an autonomous-tuning demonstration backed by repeated runs with a success rate, as in prior work [C-001]? | ad hoc | p. 10 |
| P-10 | Is every manual input to the "autonomous" run listed (voltages, readout calibration, launches)? | ad hoc; unverified judgement | p. 3, p. 9, S3 |
| P-11 | Are before/after qubit metrics (decay time, quality factor, fidelity) given as numbers, as collected in the field [C-007]? | ad hoc | Fig. 4d |
| P-12 | Are network benchmarks made on data independent of any threshold calibration, with the data's origin stated? | ad hoc; unverified judgement | S2, S6 |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

Record check: the 71 references with a DOI or arXiv identifier were looked up with `verify_citations.py` (68 match). [71] has a URL only and was not checked.

- [6]: the registry lists "Members of the HRL Quantum Team and Collaborators" as first author; the paper prints "Abraham, M. et al."
- [54]: year 2021 as printed, 2020 in the record.
- [40]: DOI 10.1103/1s7h-x8x6 has no registry record, and doi.org returned 404 on 2026-12-26. The preprint arXiv:2506.10834 exists under the same title.
- Correction notices on the records of [20], [21], [24], [46], [52], [57]; none of the claims below turns on the corrected content as far as the paper uses them (the notices were not opened). No retractions found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [41] Schuff, fully autonomous tuning | comparison; closest prior work | p. 2 | matches | high |
| [40] Carlsson, all-rf tuning | basis of PSB and virtualisation method | p. 8, 13-14 | DOI not found | high |
| [49] Tosato, QARPET | basis of device and motivation | p. 2, 10 | matches | high |
| [69] Poggiali, sweet spots | support for a claim on the PSO module | p. 10 | matches | high (sole support) |
| [68] Kelly, readout errors | method choice (adiabatic preparation) | p. 8 | matches | medium |
| [67] Jirovec, hole S-T0 | sole support for g-factor-difference interpretation | p. 8 | matches | medium |
| [18] Marchand, TRACS; [34] Hickie; [37] Katiraee-Far | basis of methods, comparison | p. 6-10 | match | medium-low |

All other references: background, low priority; no record problem beyond those listed.

Incomplete or placeholder citations: none seen. Uncited work a reader would expect: none named.
