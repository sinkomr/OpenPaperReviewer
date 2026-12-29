# Checklist and references

## Part A: checklist
Techniques: low-temperature dc and differential transport; RSJ network simulation; Ic(B) interference analysis; Ic(T) regime assignment. Ad hoc items written for the last three and for hysteresis/heating.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data or code available, or the analysis repeatable? | C-AVAILABILITY | whole paper |
| P-2 | Do derived values (Ic, Egap, areas, matrix) carry uncertainties and stated procedures? | C-UNCERTAINTY | pp. 3–5 |
| P-3 | Are control devices and null configurations shown? | C-CONTROLS | p. 4 |
| P-4 | Are fitting and extraction steps described? | C-PROCESSING | Figs 3, 4e |
| P-5 | Does each conclusion match a shown result? | C-EVIDENCE | abstract, Sec. III |
| P-6 | Do text, figures and model agree on values and switching order? | C-CONSISTENCY | Figs 1, 3, 4 |
| P-7 | How many devices and sweeps support each result? | C-STATISTICS | pp. 3–4 |
| P-8 | Is a network model tested against simpler networks and against all measured voltages, including heating where dissipative and supercurrents coexist? Benchmark: Kedves et al., arXiv:2402.07831 [C-012] | ad hoc | Fig. 3 |
| P-9 | Is an Ic(B) decomposition identifiable, with its functional forms stated? Benchmark: Chiodi et al. [C-003] | ad hoc | Fig. 4 |
| P-10 | Is Ic(T) compared with an explicit formula with stated gap and length? Benchmark: Borzenets et al. [C-004] | ad hoc | Fig. 2f |
| P-11 | Is absence of hysteresis shown by up and down sweeps? Benchmark: Courtois et al. [C-007] | ad hoc | p. 2 |

No core card was dropped.

## Part B: reference triage
Record check run with `verify_citations.py` on the 58 references with an identifier (DOIs taken from the PDF's own links).

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] Draelos 2019 | background; phase dragging | pp. 1 | matches | none found | medium |
| [29] Borzenets 2016 | supports supercurrent in large devices | p. 1–2 | matches | none found | medium |
| [30] Calado 2015 | same | p. 1–2 | matches | none found | medium |
| [31] Jang 2024 | p–n barriers | p. 2 | matches | none found | medium |
| [32] Courtois 2008 | hysteresis and thermal origin | p. 2 | matches | none found | high |
| [33] Shcherbakova 2015 | same | p. 2 | matches | none found | medium |
| [34] Beenakker 2005 | minigap formula | p. 3 | year 2004 (arXiv) vs 2005 (series): not an error | none found | high |
| [35] Bobkov 2026 | multiterminal Ic(T) | p. 3 | matches | none found | medium |
| [36] Polevoy 2026 | same | p. 3 | matches | none found | medium |
| [37] Pedersen 2014 | alternative NDR mechanism | p. 3 | matches | none found | medium |
| [38] Chiodi 2012 | Gaussian Ic(B) | p. 5 | matches | none found | high |

Background, low priority, records match: [1], [2], [4]–[24], [26]–[28], [39]–[45], [47]–[59]. [25] DOI not found by the lookup (old Physica B identifier; not checked further). [46] Tinkham book, no identifier, not checked. Notices: [12] and [57] carry corrections on their records; no claim of this paper leans on the corrected content as far as the records show.

Incomplete citations: none.

Relevant work not cited: Kedves et al., "Self-heating effects and switching dynamics in graphene multiterminal Josephson junctions", arXiv:2402.07831 [C-012]: a graphene multiterminal junction modelled as a junction network, where self-heating strongly changes the switching behaviour.
