# Phase 1: Checklist and reference triage

Techniques: circuit-QED two-tone multiphoton spectroscopy; inverse fitting of a Josephson potential to transition frequencies; perturbation theory; finite-length scattering model. Ad hoc items are written for the first two.

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | supp. pp. 7-10 |
| P-3 | Do derived quantities carry uncertainties, propagated from data and global parameters? | C-UNCERTAINTY | Figs. 2-4, S5 |
| P-4 | Are calibrations and fixed inputs (EC, Δ) sourced? | C-UNCERTAINTY | p. 2 |
| P-5 | Is there a control or test where the claimed structure should not appear (synthetic data with known channels)? | C-CONTROLS | Fig. 1e, S1 |
| P-6 | Are alternative channel distributions tested, not only argued against? | C-CONTROLS | Figs. 2c, 3 |
| P-7 | Is every processing step stated, including power windows and excluded data? | C-PROCESSING | p. 2, supp. p. 7 |
| P-8 | Do results survive reasonable changes of processing and model choices (threshold, N, EC, Δ)? | C-PROCESSING | supp. pp. 8-10 |
| P-9 | Do the data carry as many independent constraints as there are fitted parameters? | C-STATISTICS | p. 3 |
| P-10 | Are residuals consistent with the measurement uncertainty? | C-STATISTICS | Figs. S2-S4 |
| P-11 | Do numbers, sample lists and figures agree across the paper? | C-CONSISTENCY | whole paper |
| P-12 | Can quoted derived numbers be recomputed? | C-CONSISTENCY | pp. 3-5 |
| P-13 | Does any plotted value violate an established bound (0 ≤ τ ≤ 1, moment inequalities)? | C-EVIDENCE | Figs. 3, S5 |
| P-14 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, conclusions |
| P-15 | Is identifiability of the fitted transmissions shown (sensitivity matrix, multiple solutions, profile likelihood)? Benchmark: the determinant of anharmonicity in terms of transmission moments [C-001] | ad hoc (inverse fitting) | pp. 2-3 |
| P-16 | Is offset-charge dispersion negligible for every level used, or modelled? Benchmark [C-005] | ad hoc (spectroscopy) | low regime |
| P-17 | Are peak positions shown independent of drive or photon-number shifts? Benchmark: measured ac Stark shifts in cQED [C-007] | ad hoc (spectroscopy) | p. 2 |

No core card was dropped. Randomization and blinding do not apply.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 4 Kringhøj | theoretical basis: expansion of the potential, anharmonicity and transmission | pp. 1, 3, 4 | matches | none found | high |
| 10 Feldstein-Bofill | device characterization | pp. 1, 12 (supp.) | matches (read on arXiv) | none found | high |
| 35 Fatemi | basis of the finite-length model | p. 4-5, supp. p. 9 | matches | none found | high |
| 36 Abay | comparison value for vF | p. 5 | matches | none found | medium |
| 37 Jünger | comparison (low-density velocities) | p. 5 | matches | none found | medium |
| 3 Koch | transmon theory | p. 1 | matches | none found | low |
| 33 Beenakker | short-junction energy-phase relation | p. 1 | matches | none found | low (standard result, rechecked by expansion) |
| 39 Akhmerov | related approach, not applied | p. 5 | matches (read on arXiv) | none found | low |

Background, low priority: refs 1, 2, 5-9, 11-32, 34, 38. Most print no identifier and were not checked. Ref 1 matches. Ref 6 matches and carries a publisher correction (doi:10.1038/s41567-024-02491-3); no claim of this paper leans on the corrected item as far as this review can tell [C-008].

Incomplete citations: ref 7 prints no volume or article number ("Nature Physics , 1 (2026)"). Ref 13 is dated 2027 in the list.

Relevant uncited work: none named.
