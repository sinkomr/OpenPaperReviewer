# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply; none dropped. Techniques: gate-defined superlattice transport, activation analysis, low-field Hall, continuum band modelling, COMSOL electrostatics. Ad hoc items cover the first, second and fourth.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do derived quantities carry uncertainties including fit-window systematics? | C-UNCERTAINTY | Fig. 3c,d; S9, S10 |
| P-3 | Is there a control where the superlattice effect is absent? | C-CONTROLS | Fig. 2a,b |
| P-4 | Is each ordinary alternative (two-region inhomogeneity) tested by measurement? | C-CONTROLS | IS2, IS3 |
| P-5 | Are processing and fitting steps described and robust? | C-PROCESSING | maps, fits |
| P-6 | Does each conclusion match a result, no stronger? | C-EVIDENCE | abstract, summary |
| P-7 | Is there more than one independent line of evidence for minibands? | C-EVIDENCE | headline |
| P-8 | Are samples, values and units consistent everywhere? | C-CONSISTENCY | whole paper |
| P-9 | How many devices support each result? | C-STATISTICS | D1-D4 |
| P-10 | Do secondary resistance peaks sit at densities fixed by the unit-cell area (multiples of 4/A), whatever the gate-voltage amplitude? | ad hoc; benchmark C-001, C-002, C-003 | Figs. 2, S5, S6 |
| P-11 | Are Landau fans used to read off the filling of the secondary features? | ad hoc; benchmark C-002 | Figs. S19, S20 |
| P-12 | Is the activation fit made over a range where the fitted gap no longer depends on the window? | ad hoc; benchmark C-006, C-008 | Figs. S8-S10 |
| P-13 | Is the chemical potential in calculated transport fixed by counting states of the calculated bands? | ad hoc; benchmark C-004 (degeneracy) and band counting | Figs. 2g,i; S29, S30 |

## Part B: Reference triage

Record check by `verify_citations.py` on 24 references (identifiers supplied by the reviewer): all 24 match on first author and year. Only notice found: a correction on [37] (doi:10.1038/s41563-021-00997-2); [37] is cited as background for Hall sign changes, and the correction was not read.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [16] Forsythe 2018 | dielectric superlattices; comparison | intro, Fig. 4 text | high (benchmark) |
| [18] Sun 2024 | basis of the continuum model; closest prior BLG device | model, intro | high |
| [19] Huber 2020 | patterned-gate precedent | intro, Table S2 | medium |
| [25] Ghorashi 2023 | proposed three-gate architecture | intro, conclusion | medium |
| [33] Taychatanapat 2010 | hopping transport at low T | gap analysis | medium |
| [35] Icking 2022 | gap vs D; graphite-gate disorder | gap analysis | high |
| [40] McCann 2013 | BLG model | model | high |
| [41] Zou 2010 | activation analysis caveat | SI I.B | medium |

Background, low priority, record matches: [1], [4], [5], [12], [15], [17], [20], [21], [22], [30], [31], [34], [36], [42]; [37] matches with the correction above. Other references ([2], [3], [6]-[11], [13], [14], [23], [24], [26]-[29], [32], [38], [39]): background, not checked.

Incomplete or missing citations: none with placeholders; the text cites a non-existent "Supplemental Material Section III A".

Relevant work not cited: D. Barcons Ruiz et al., Nat. Commun. 13, 6926 (2022) (C-003), patterned-graphite superlattices with satellite peaks at multiples of the fourfold filling.
