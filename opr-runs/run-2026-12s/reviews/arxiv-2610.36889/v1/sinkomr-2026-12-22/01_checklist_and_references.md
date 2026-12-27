# Checklist and reference triage

## Part A: Checklist
Techniques: THz emission spectroscopy (ad hoc items), magnetron sputtering and XRR (ad hoc item).

| Item | Source | Question | Applies to |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are data, analysis and SI available? | whole paper |
| P-2 | C-UNCERTAINTY | Do amplitudes and ratios carry defined uncertainties? | Figs 1–4 |
| P-3 | C-CONTROLS | Are controls present for each headline interpretation? | Fig 4 |
| P-4 | C-PROCESSING | Is the processing from trace to ΔV, spectrum and delay described? | Figs 1–3 |
| P-5 | C-EVIDENCE | Is each conclusion no stronger than its result? | abstract, conclusion |
| P-6 | C-CONSISTENCY | Do sample labels and values agree across figures, captions and text? | Figs 1–4 |
| P-7 | C-CONSISTENCY | Do separate panels show separate data? | waveforms |
| P-8 | C-STATISTICS | Are sample numbers and replication stated? | all |
| P-9 | ad hoc (Seifert et al. 2016) | Is emitted amplitude normalised by absorbed pump fraction and THz impedance before inferring a change of spin current? | A, E |
| P-10 | ad hoc (Seifert et al. 2016) | Is the magnetic (odd-in-M) spin-to-charge signal separated from non-magnetic terms? | B |
| P-11 | ad hoc (Nenno et al. 2019) | Is a change of film structure or interface quality excluded as the cause of an amplitude change? | D |
| P-12 | ad hoc (unverified judgement) | Is a control with the interface present but no Pt shown? | D, E |

## Part B: Reference triage
Record check by scripts/verify_citations.py (12 records, all match). No correction or retraction was reported for them.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [25] Li 2018, Co/ZnO/Pt | ZnO properties; Cu absorption/shunting | p3, p7 | matches | high |
| [22] Zhou 2024, VO2/Ni/Pt | oxide/FM precedent | p3 | matches | medium |
| [17] Mishra 2024, Ni/Pt | ISHE/IOHE channel | p4 | matches | medium |
| [34] Nenno 2019 | mechanism (defects) | p9 | matches | medium |
| [35] Xu 2025, Ni/CuOx | mechanism (interface orbital Rashba) | p9 | matches | medium |
| [26] Zhao 2024 | ZnO properties | p3 | matches | low |
| [6], [23], [24], [31], [36] | background or one of several | various | matches (checked in the same run; [6] listed as id 3 in the script input) | low |

Other references: background, low priority, not checked.

Incomplete citations: none seen. Several journal page fields look like article-number fragments (e.g. [12], [18], [19], [25], [36]).

Relevant uncited work: none is named; a search found no earlier report of ZnO beneath Ni in an FM/Pt emitter (a negative search, not proof of absence).
