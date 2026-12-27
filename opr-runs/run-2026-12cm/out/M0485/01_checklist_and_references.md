# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: SARPES, circular-dichroic SARPES, ARPES, XAS/XMCD, DFT/Wannier Berry curvature. Ad hoc items are written for SARPES and circular-dichroic SARPES, which carry the headline.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties and calibration (Sherman function, momentum scale)? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | Is there a control where each effect should vanish (above TC, reversed magnetization)? | C-CONTROLS | Figs. 3, 4 |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Figs. 3, 4 |
| P-5 | Are processing steps from counts to polarization described? | C-PROCESSING | Figs. 3, 4, S4 |
| P-6 | Is evidence proportionate to the tier of each claim? | C-EVIDENCE | abstract |
| P-7 | Do text, figures and Supporting Information agree? | C-CONSISTENCY | whole paper |
| P-8 | Are number of samples, repeats and counts stated? | C-STATISTICS | Figs. 3, 4 |
| P-9 | Is the sample's magnetization state at measurement established? | ad hoc (benchmark C-001: hysteresis, coercivity; C-005: remanent samples) | Figs. 3, 4 |
| P-10 | Is the spin-polarimeter asymmetry removed and the Sherman function stated? | ad hoc (benchmark C-009) | Figs. 3, 4 |
| P-11 | Are photoemission-induced spin polarizations (matrix element, Fano) separated from initial-state spin? | ad hoc (benchmarks C-005, C-006, C-007) | Figs. 3, 4 |
| P-12 | Is a spin-dependent dichroism tied to a calculated spin Berry curvature of the measured band? | ad hoc (benchmarks C-002, C-003) | Fig. 4 |
| P-13 | Is the circular-dichroism geometry's symmetry argument valid for the sample's magnetic state? | ad hoc (benchmark C-004) | Fig. 4 |

No core card was dropped. User concerns: none.

## Part B: Reference triage
Record check by script (`verify_citations.py`, DOI lookup): all 25 references match on first author, year and title (title compared by hand where the script could not, refs. 11 and 14). Notice: ref. [16] carries a publisher correction (doi:10.1038/s41567-023-02106-3); its text could not be retrieved in this run (publisher returned an error page).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [14] Maksimovic 2022 | source of TC, moments, SC, DFT, ARPES comparison, synthesis | pp. 3-8, 10 | matches | high |
| [16] Di Sante 2023 | basis of the spin-resolved dichroism method and of the spin-Berry-curvature inference | pp. 4, 11-12 | matches; correction | high |
| [15] Schüler 2020 | theoretical basis of the method | pp. 4, 11 | matches | high |
| [17] Cho 2021 | justification of the measurement geometry | pp. 4, 11 | matches | medium |
| [18]-[21] | background on polarization-resolved photoemission | p. 4 | match | low |
| [1]-[13], [22]-[25] | background and computational methods | pp. 2-3, 5 | all match | low |

No placeholder citations. Relevant work a reader would expect: the literature on photoelectron spin polarization produced by the photoemission process with circularly polarized light (C-005, C-006, C-007), and hidden spin polarization in centrosymmetric layered dichalcogenides (C-008).
