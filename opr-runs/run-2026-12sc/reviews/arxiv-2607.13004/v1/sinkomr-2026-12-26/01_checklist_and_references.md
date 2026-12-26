# Checklist and reference triage

## Part A: Checklist

Core cards applied: availability, uncertainty, controls, processing, evidence, consistency, statistics. Dropped items: blinding/randomization (not applicable to a bench engineering test), separate-panels duplication (only one spectrum panel).

Techniques: TDM row switching and flux-locked loop; open-loop noise spectroscopy; timing of firmware tasks; power budgeting. Ad hoc items written for all four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, firmware and schematics available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties and a measurement method? | C-UNCERTAINTY | Sec. 4 |
| P-3 | Is there a control comparison for "no excess noise" (another warm readout, or electronics alone)? | C-CONTROLS | Sec. 4.2 |
| P-4 | Are processing steps (filtering, glitch removal, spectral estimation) described? | C-PROCESSING | Fig. 4 |
| P-5 | Do abstract and conclusion statements each trace to a result? | C-EVIDENCE | abstract, Sec. 5 |
| P-6 | Can quoted numbers be recomputed from the paper's inputs? | C-CONSISTENCY | Secs. 2, 4 |
| P-7 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4 |
| P-8 | Is the number of units tested stated (columns, rows, chips)? | C-STATISTICS | Sec. 4 |
| P-9 | Is multiplexed operation shown, with settling or crosstalk against row dwell? | ad hoc; benchmark C-005 (Cantrall et al., arXiv:2608.25013) | Secs. 4.1, 4.2 |
| P-10 | Is the multiplexed noise, including the aliasing penalty, measured or derived with stated inputs? | ad hoc; benchmark C-001 (CMB-S4 Technology Book) | Sec. 4.2 |
| P-11 | Is the power comparison made per column over the same functions? | ad hoc; benchmark C-001 | Sec. 4.1 |
| P-12 | Are firmware task timings measured, with worst case, and shown to fit the dwell? | ad hoc; unverified judgement | Fig. 3 |

## Part B: Reference triage

| Ref | Role | Cited | Record check | Priority |
|---|---|---|---|---|
| [1] May 2024 (Taurus) | need for low power; deployment | Secs. 1, 4.1 | matches | medium |
| [2] CMB-S4 Technology Book | background; also an independent MCE power figure | Sec. 1 | matches | medium |
| [3] Durkin 2023 | TDM development; row addressing | Secs. 1, 2 | not checked by identifier script (no identifier in list); title and authors matched on OpenAlex | medium |
| [5] Battistelli 2008 | FPGA-based TDM readout | Sec. 1 | matches | medium |
| [6] BICEP2 II | revisit rate and multiplexing factor requirement | Sec. 2 | matches | high |
| [7] Sakai 2022 | row-select multiplexer precedent | Sec. 4 | matches | medium |
| [8] MCE power calculator | sole source of the 500 mW FPGA figure | Sec. 4.1 | not checked (web page) | high |
| [9] Henderson 2016 | SQUID tuning | Sec. 4.2 | matches | medium |
| [10] Reintsema 2019 | SQUID tuning | Sec. 4.2 | matches | low |
| [11] Sakai 2026 | 1/f mitigation by modulation | Sec. 4.2 | title matched on OpenAlex | medium |

Background, low priority: [4] Barron 2022 (arXiv:2208.02284), record matches.

No notices were found on any record. Citations without an entry: "similar tests at elevated temperature performed at NIST" (Sec. 4.2) has no reference. Relevant source brought in by the review: Cantrall et al., arXiv:2608.25013 (later than the paper; used only as a benchmark for how row dwell is demonstrated).
