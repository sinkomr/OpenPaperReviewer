# Phase 1: checklist and reference triage

## Part A: checklist
Techniques: neutron irradiation in a shielded capsule; isothermal TGA; XPS with sputter cleaning; powder-reference XRD phase identification; SEM; photography. Ad hoc items written for irradiation, TGA, XPS, XRD.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Does each rate and Ea carry an uncertainty; are balance calibration and baseline stated? | C-UNCERTAINTY | Figs. 1, 2 |
| P-3 | Are controls present that separate irradiation, Re, contamination and test history? | C-CONTROLS | Figs. 2–4 |
| P-4 | Are fit windows and processing described; are raw data shown? | C-PROCESSING | Figs. 1, 2, 8 |
| P-5 | Is evidence proportional to each claim, with independent lines for headline ones? | C-EVIDENCE | abstract, conclusions |
| P-6 | Same samples and values everywhere; numbers recomputable; figures show what text says? | C-CONSISTENCY | all |
| P-7 | How many independent specimens; is scatter consistent with the differences discussed? | C-STATISTICS | Figs. 2, 3 |
| P-8 | Are rates area-normalized, and is linearity tested by a fit over a stated window, with parabolic/paralinear alternatives? | ad hoc (TGA; benchmark C-001) | Figs. 1, 2 |
| P-9 | Is the sputter-induced reduction of oxides excluded or allowed for? | ad hoc (XPS; benchmark C-004) | Fig. 7 |
| P-10 | Are phases assigned by the diagnostic lines of each candidate, with unassigned peaks stated? | ad hoc (XRD; unverified judgement) | Fig. 8 |
| P-11 | Are transmutation products in the irradiated specimens measured, or the estimate's spectrum dependence addressed? | ad hoc (irradiation; benchmark C-002) | Sec. 2.2, 4 |

No user concerns. No core card dropped (duplication check of C-CONSISTENCY applied to Figs. 5, 6, 8: no repeats seen).

## Part B: reference triage
Records checked with verify_citations.py (DOIs found by the reviewer).

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| [14] Otsuka 2020 | Re volatilization; W–Re behaviour | p. 3, 6, 8 | matches; no notice | high |
| [22] Nagy 2022 | Ea ≈ 120 kJ/mol | p. 6 | matches | high |
| [23] Li 2025 | Ea ≈ 120 kJ/mol | p. 6 | matches | high |
| [21] Nobuta 2022 | source of 0.26 at% Re | p. 4 | matches | high |
| [31] Weil & Schubert | oxide colours | p. 8 | not checked (no DOI) | high |
| [30] Zhou 2024 | colours; PBR | p. 8 | matches | medium |
| [6] Abernethy 2017 | PBR, colours, transmutation, phase stability | p. 2, 8 | matches | medium |
| [15] Pang 2025 | Re modifies oxide growth | p. 3 | not checked (no DOI given) | low |
| [17] Garrison 2019 | capsule description | p. 4 | matches | medium |
| [7] Koyanagi 2017 | Re effects on microstructure | p. 3 | matches | low |

Other references, background, low priority: [1]–[5], [8]–[13], [16], [18]–[20], [24]–[29], [32], [33]. Records of [1], [2], [4], [5], [8], [16], [33] match; the rest not checked. No mismatch, notice or missing record found.

No placeholder citations. No uncited work is proposed.
