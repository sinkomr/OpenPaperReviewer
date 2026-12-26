# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques given ad hoc items: SNSPD timing-jitter measurement and time-walk correction; SNSPD efficiency/count-rate characterisation; multi-nanowire crosstalk. Other techniques (g2 dead-time, device fabrication) have none. Dropped: blinding/randomization (C-CONTROLS 2) and duplicate-panel check (no repeated image-like panels presented as separate samples; covered by P-13).

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | Disclosures |
| P-2 | Is analysis (subtraction, time walk) described enough to repeat? | C-AVAILABILITY | Secs. 2.3, App. C |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Abstract |
| P-4 | Are instrument-width and calibration uncertainties propagated? | C-UNCERTAINTY | Figs. 3, 4; SDE |
| P-5 | Are instruments calibrated (power, laser width, TDC)? | C-UNCERTAINTY | Sec. 2 |
| P-6 | Is there a control without MCR? | C-CONTROLS | Secs. 2.1, 3 |
| P-7 | Are alternatives to the headline interpretation tested? | C-CONTROLS | Secs. 2, 3 |
| P-8 | Is every processing step described? | C-PROCESSING | Figs. 3, 4 |
| P-9 | Are raw results shown and robust to choices? | C-PROCESSING | Fig. 4 |
| P-10 | Do conclusions match results in scope and strength? | C-EVIDENCE | Abstract, Sec. 3 |
| P-11 | Are values and samples the same everywhere? | C-CONSISTENCY | all |
| P-12 | Do derived numbers recompute? | C-CONSISTENCY | all |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | all |
| P-14 | Are replication and sample size stated? | C-STATISTICS | all |
| P-15 | Are exclusions and choices disclosed? | C-STATISTICS | Ch25, Ch7 |
| P-16 | Is jitter given with the instrument contribution justified and tail metrics shown? | ad hoc; benchmark PEACOQ (arXiv:2210.11644) | Figs. 3, 4 |
| P-17 | Is high-rate jitter measured with all channels live, and estimates marked as such? | ad hoc; benchmark PEACOQ | Figs. 3–5 |
| P-18 | Is SDE defined at the input port, with uncertainty, at the operating bias? | ad hoc; benchmark PEACOQ | Fig. 2 |
| P-19 | Is crosstalk measured at the operating bias? | ad hoc; benchmark Resta 2023 (arXiv:2303.17401) | App. A |
| P-20 | Is time-walk calibration applied to data other than those that built it? | ad hoc; benchmark PEACOQ | Fig. 4 |

## Part B: Reference triage
Record checks by scripts/verify_citations.py (run in this phase). The identifiers for [12] and [36] were first read with a hyphen lost at a line break by the text extraction; with the hyphen both match.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [39] MCR preprint | basis of method | Secs. 1, 2.1, 2.2 | matches | none | high |
| [32] Craiciu 2023 | comparison benchmark; DC readout | Secs. 1, 2.3, 3 | matches | none | high |
| [8] Wollman 2024 | benchmark; DC readout | Secs. 1, 3 | matches | none | high |
| [5] Grünenfelder 2023 | benchmark numbers | Secs. 1, 3 | matches | none | high |
| [42] Stasi 2025 | benchmark | Sec. 3 | matches | none | medium |
| [33] Tan 2025 | benchmark | Sec. 3 | matches | none | medium |
| [23] Xiao | 10 Gcps statement | Sec. 1 | matches | none | medium |
| [24] Resta 2023 | co-source of QKD detector figures | Secs. 1, 3 | matches | none | medium |
| [34] Kerman 2013 | AC-readout memory | Sec. 1 | matches | none | medium |
| [36] Wang 2026 | baseline fluctuations | Sec. 1 | matches | none | medium |
| [37] Mueller 2023 | time-walk method | Secs. 1, 2.3 | matches | none | medium |
| [38] Wang 2026 | time-walk method | Secs. 1, 2.3 | matches | none | medium |
| [25] Hu 2020 | stack basis | Sec. 2.1 | matches | none | medium |
| [40] Xiao 2026 | bias interconnect | Sec. 2.1 | matches | none | low |

Background, low: [1]–[4], [6], [7], [9]–[22], [26]–[31], [35], [41]. [35] is flagged "mismatch" on first author only because of the surname form "Esmaeil Zadeh" against "I. E. Zadeh"; same work. [12] carries a published correction (doi:10.1038/s41566-026-01927-x); it is cited only as background. [10], [21], [41] have no DOI or arXiv identifier: not checked.

Incomplete citations: none with a missing list entry. [21] is printed with given and family names interchanged in form; [41] has a garbled page string.

Uncited work: none that the argument requires.
