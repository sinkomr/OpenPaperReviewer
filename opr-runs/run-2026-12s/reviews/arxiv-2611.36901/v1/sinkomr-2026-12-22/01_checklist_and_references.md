# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: (T1) finite-bias Coulomb-diamond spectroscopy, (T2) transport charge-stability diagrams of single and double dots, (T3) c-AFM lithography. Ad hoc items are written for T1 and T2. T3 has none: its writing parameters are stated and no headline turns on a benchmark for it.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | p. 9 |
| P-2 | Is the analysis (line picking, fits, diamond extraction) reproducible? | C-AVAILABILITY 2 | Figs. 2-4, Table S1 |
| P-3 | Do derived quantities carry uncertainties? | C-UNCERTAINTY 1, 2 | slopes, Table S1 |
| P-4 | Are voltages and gate distances calibrated and consistent? | C-UNCERTAINTY 3 | Figs. 2, 4 |
| P-5 | Is there a control or null for each effect? | C-CONTROLS 1 | gating, (0,0), merger |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | all interpretations |
| P-7 | Is each processing step stated? | C-PROCESSING 1 | derivative maps, fit points |
| P-8 | Are features visible in unprocessed data? | C-PROCESSING 2, 3 | Figs. 3, 4 |
| P-9 | Is evidence in proportion to each tier-3 claim, with a second method? | C-EVIDENCE 1, 2 | (0,0), occupancies |
| P-10 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract, discussion |
| P-11 | Are samples and values the same everywhere? | C-CONSISTENCY 1, 2 | whole paper |
| P-12 | Do figures show what the text says? | C-CONSISTENCY 3, 4 | Figs. 1-4 |
| P-13 | Is the number of devices and cooldowns stated for each result? | C-STATISTICS 1, 3 | p. 5 |
| P-14 | Is the absolute electron number fixed by charge sensing, or by a check that the last transition is not lost to opaque barriers? | ad hoc T2, benchmark Hanson et al. [C-001] | Fig. 4 |
| P-15 | Do series double-dot data show triple points, interdot segments or bias triangles that establish series coupling? | ad hoc T2, benchmark van der Wiel et al. [C-002] | Figs. 3, 4 |
| P-16 | Does the merged-dot regime show the slope expected for the summed capacitances? | ad hoc T2, benchmark [C-002] | Fig. 3 |
| P-17 | Are excitation energies and diamond sizes consistent with the extracted charging energy? | ad hoc T1, benchmark [C-001] | Fig. 1, Table S1 |
| P-18 | Are cotunneling and cotunneling-assisted sequential features identified by their bias and gate dependence? | ad hoc T1, benchmark Schleser et al. [C-005] | Fig. 1 |

No core card was dropped. C-CONTROLS 2 (blinding) is not used as a separate item; selection of fit points is covered by P-2 and P-7. C-STATISTICS 2 and 4 are covered by P-3 and P-8.

## Part B: Reference triage

Record check by identifier lookup with `scripts/verify_citations.py` (DOIs matched by a Crossref bibliographic query). No retraction was reported. Ref. [5] carries a publisher correction (2023) in the Crossref record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [3] | background; review used here as benchmark | p. 2 | matches | low |
| [27] | sole support for long-range gate coupling in STO | p. 2 | matches | high |
| [31] | source of the permittivity value | p. 2 | matches | medium |
| [37] | CZO/KTO(001) superconductivity and Tc | pp. 2, 3 | matches | medium |
| [46] | theory of LAO/STO SWAP | p. 3 | matches | medium |
| [47]-[49] | oxide (ZnO) few-electron multi-dots | p. 3 | matches | medium |
| [52] | basis of the excited-state line interpretation | p. 5 | matches | medium |
| [57] | charge noise limits exchange qubits | p. 8 | matches | medium |
| [58] | low microwave loss of KTO | p. 8 | matches | medium |
| [59] | concurrent oxide double dot | p. 9 | matches | high |
| [12], [24] | pairing gaps in LAO/STO dots | p. 8 | matches | medium |
| [51] | cotunneling | p. 5 | matches | medium |

Background, low priority: [1], [2], [4]-[11], [13]-[23], [25], [26], [28]-[30], [32]-[36], [38]-[45], [50], [53]-[56]. Records match or the lookup was rate-limited (not checked); none reported a retraction.

Incomplete or placeholder citations: none found.

Relevant work not cited: the van der Wiel et al. double-dot transport review [C-002] is the standard reference for reading stability diagrams of series double dots, which Figs. 3 and 4 rely on.
