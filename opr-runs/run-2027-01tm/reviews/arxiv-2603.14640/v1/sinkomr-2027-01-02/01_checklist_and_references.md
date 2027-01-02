# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: spin-ARPES (items written), peak fitting of spin EDCs (items written), VUV kz assignment (item written), k·p/Edelstein modelling (item written), DFT (no ad hoc items).

| # | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are raw data and analysis code available? | C-AVAILABILITY 1–2 | whole paper |
| P-2 | Is each processing step described well enough to repeat? | C-PROCESSING 1 | Eqs. 2–5, SI 12 |
| P-3 | Do results survive other analysis choices (background, windows, line shapes)? | C-PROCESSING 3 | Table 1 |
| P-4 | Does each headline number carry a complete uncertainty, propagated? | C-UNCERTAINTY 1–2 | Table 1, Fig. 4 |
| P-5 | Are instrument calibrations (Sherman function, asymmetry, angle, energy) described? | C-UNCERTAINTY 3 | Methods |
| P-6 | Is there a control where the effect must be absent, and is it absent? | C-CONTROLS 1 | Figs. S5, S6, S8; 90° |
| P-7 | Is each ordinary alternative to the interpretation tested by measurement? | C-CONTROLS 3 | final-state, misalignment, kz |
| P-8 | Does the evidence match the size of the claim (tier 3)? | C-EVIDENCE 1 | abstract |
| P-9 | Does each abstract and conclusion statement match a result in the body? | C-EVIDENCE 3 | abstract |
| P-10 | Do values agree between text, captions, tables and SI? | C-CONSISTENCY 1–3 | whole paper |
| P-11 | Is the number of independent measurements stated? | C-STATISTICS 1 | Table 1 |
| P-12 | Are trends judged from effect sizes against uncertainties? | C-STATISTICS 2 | Fig. 4c |
| P-13 | Was photoelectron spin checked against light polarization and photon energy before being called initial-state spin? Benchmark: C-001 (both varied), C-005 (light polarization alone can rotate the measured spin) | ad hoc | Figs. 3, 4, S10 |
| P-14 | Do spin components obey the crystal-symmetry constraints of the momentum measured? Benchmark: C-002 | ad hoc | Figs. S5, S6, S8 |
| P-15 | Are fitted quantities from overlapping peaks shown to be robust and their covariance included? Benchmark: unverified judgement | ad hoc | SI 12 |
| P-16 | Is kz established from a stated inner potential for each photon energy? Benchmark: unverified judgement | ad hoc | p. 8, p. 10 |
| P-17 | Is a response-versus-metric correlation in a model separated from other quantities changed by the same parameter? Benchmark: none needed (logic) | ad hoc | Fig. 1c, SI 2 |

Dropped: C-CONTROLS 2 (blinding; not applicable in a practical form), C-STATISTICS 3–4 are covered by P-3, P-11.

## Part B: Reference triage

Record checks by identifier lookup (`verify_citations.py`).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [9] Krieger 2024 | benchmark and basis of novelty; B20 spin texture | pp. 3–4 | matches | none found | high |
| [34] Ma 2021 | "only one direction" statement | p. 4 | matches (10.1038/s41467-021-24289-0) | none found | high |
| [20] Miki 2025 | definition of electron chirality | p. 3 | matches | none found | high |
| [11] Gosálbez-Martínez 2023 | B20 parallel locking | pp. 3, 4 | matches | none found | medium |
| [35] Tang 2017 | Weyl points, model Hamiltonian | p. 6, SI 2 | matches | none found | medium |
| [38] Seibel 2016, [39] Henk 2018 | initial-state versus final-state argument | p. 13 | matches | none found | medium |

Background or low priority (record matches unless noted): [1]–[8], [10], [12]–[19], [22], [23], [26], [29], [31]–[33], [36], [37], [40], [42]–[50]. Not checked (no DOI or arXiv identifier, or no reliable identifier at hand): [21], [24], [25], [27], [28], [30], [41].

- Duplicate entry: [3] and [40] are the same paper (Pal et al., Nat. Phys. 18, 1228).
- No placeholder citations found.
- Relevant work not cited: Jozwiak et al., Nat. Phys. 9, 293 (2013) [C-005], which a reader would expect beside the argument that photoelectron spin equals initial-state spin.
