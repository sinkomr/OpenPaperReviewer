# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: photon and dark count rates against bias; system-efficiency estimate; output-pulse decay analysis and inductance estimate; time-correlated jitter measurement. Ad hoc items were written for all four.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and the supplement available in a form a reader can use? | C-AVAILABILITY | Data Availability; supplement |
| P-2 | Does each headline quantity carry an uncertainty, propagated from calibration and assumptions? | C-UNCERTAINTY | SDE, DCR, τ, jitter, pulse width |
| P-3 | Are power meter, pulse width and photodiode response calibrated or measured in the setup? | C-UNCERTAINTY | pp. 3, 5 |
| P-4 | Is there a control showing that counts arrive through the waveguide? | C-CONTROLS | Fig. 2 |
| P-5 | Is each ordinary alternative for a headline interpretation tested by a measurement? | C-CONTROLS | SDE, reset time, jitter |
| P-6 | Are selection, exclusion, fit windows and trigger levels disclosed and shown not to matter? | C-PROCESSING | pp. 4–5 |
| P-7 | Is the evidence proportionate, with independent lines for headline interpretations? | C-EVIDENCE | p. 4 |
| P-8 | Do abstract and summary state no more than the body shows? | C-EVIDENCE | Abstract, p. 5 |
| P-9 | Do values agree between text and figures, and can derived numbers be recomputed? | C-CONSISTENCY | throughout |
| P-10 | How many devices and cool-downs, and does scatter fit counting statistics? | C-STATISTICS | Figs. 2–4 |
| P-11 | Is single-photon operation shown (count rate linear in power) for the count-rate data? | ad hoc (counting; Schuck et al. [33], C-008) | Fig. 2 |
| P-12 | Are source type (CW or pulsed) and counting threshold stated? | ad hoc (counting; C-008) | p. 3 |
| P-13 | Is coupling loss separated from on-chip efficiency with a reference port or calibration structure? | ad hoc (efficiency; C-008) | p. 3 |
| P-14 | Is pulse decay distinguished from recovery of detection efficiency? | ad hoc (reset; Kerman et al. [23], C-006) | p. 4 |
| P-15 | Is the inductance attributed to the right conductor length (leads included)? | ad hoc (inductance; Kerman C-006, Annunziata C-007) | p. 4 |
| P-16 | Is the jitter instrument response measured and deconvolved with a justified line shape? | ad hoc (jitter; Korzh et al. [28], C-010) | pp. 5, 15 |

No core card was dropped. Blinding and randomization (part of C-CONTROLS) do not apply to these bias sweeps.

## Part B: Reference triage

Record checks were made with `verify_citations.py` against Crossref or arXiv records.

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [7] Wolff 2021 | comparison for the headline "one-fifth" | pp. 2, 4 | matches | correction (Publisher's Note, doi:10.1063/5.0054881) | high |
| [23] Kerman 2006 | theoretical basis τ = L/R_L | pp. 2, 4 | matches | none found | high |
| [43] Annunziata 2010 | formula for L_k | p. 4 | matches | none found | high |
| [44] Li 2025 | source of photodiode jitter (14 ps) | p. 5 | matches | none found | high |
| [37] Martinelli 2026 | comparison, 1.7 ns | pp. 2, 4 | read as arXiv:2506.07029 | none found | high |
| [32] Wolff 2020 | comparison, 0.87 ns | pp. 2, 4 | matches | none found | high |
| [33] Schuck 2013 | platform; visible absorption | p. 2 | matches | none found | medium |
| [40] Kozorezov 2017 | sigmoid model | p. 3 | matches | none found | medium |
| [28] Korzh 2020 | jitter against bias and energy | p. 5 | matches | none found | medium |
| [19] Mendelson 2019 | design wavelength | p. 2 | matches | none found | medium |
| [25], [36] | NbTiN jitter and saturation | p. 2 | matches | none found | medium |

Background, low priority, record matching: [1], [2], [4]–[6], [8]–[10], [12]–[18], [21], [22], [24], [27], [29]–[31], [35], [42], [46]–[49]. Not checked (lookup limit, timeout, or no DOI): [3], [11], [20], [26], [34], [38], [39], [41] (read as arXiv:2408.15959), [45].

- **Placeholder or incomplete citations:** none found. [45] is a vendor web page.
- **Uncited work a reader would expect:** none named.
