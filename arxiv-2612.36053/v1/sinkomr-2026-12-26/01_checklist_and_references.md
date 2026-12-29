# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: THz-pump / optical Kerr-probe (items P-12 to P-15); TDGL modelling with a heating estimate (P-16 to P-18). Magnetometry and XRD are not headline techniques and got no items. No core card was dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code or enough detail available? | C-AVAILABILITY | SM simulation |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY | Figs. 3, S2, 4, S7 |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | Table I, F0, model |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 3, S2 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | all traces |
| P-7 | Controls where the effect should be absent? | C-CONTROLS | field reversal, above Tc |
| P-8 | Ordinary alternatives tested by measurement? | C-CONTROLS | fast component |
| P-9 | Uncertainties stated and propagated; calibration described? | C-UNCERTAINTY | rise times, amplitudes, field |
| P-10 | Processing steps described and robust? | C-PROCESSING | windows, fit start times |
| P-11 | Sample size, repeats, scatter, disclosed choices? | C-STATISTICS | all |
| P-12 | Is the pump-induced signal separated into parts odd and even in magnetization? | ad hoc (benchmark C-001) | Figs. 2, 3 |
| P-13 | Are rotation and ellipticity compared over every time range that is interpreted as magnetization? | ad hoc (benchmark C-001) | Fig. S1 |
| P-14 | Is a pump-field-squared, non-magnetic polarization change (THz Kerr effect) excluded, for example by pump-polarization dependence? | ad hoc (benchmark C-002) | Fig. 2 |
| P-15 | Is the amplitude given relative to the static Kerr signal? | ad hoc (unverified judgement) | Figs. 2, 3 |
| P-16 | Is one set of model parameters used for all comparisons? | ad hoc (unverified judgement) | Figs. 4, S7 |
| P-17 | Are model inputs (temperature rise, specific heat, base temperature) checked for sensitivity? | ad hoc (unverified judgement) | Figs. 4, S5 |
| P-18 | Is average laser heating and the local temperature stated? | ad hoc (unverified judgement) | Methods |

C-AVAILABILITY, C-EVIDENCE (strength, independent lines, matched conclusions, limits) apply through P-1, P-2, P-8 and the per-claim checks. P-19: Is the evidence proportional to each conclusion, with independent support? (C-EVIDENCE, abstract and conclusion.)

## Part B: Reference triage

Record lookup: `verify_citations.py` on 40 of the paper's references with a DOI written by the reviewer from the printed citation (the paper prints none). 36 matched. Ref. [8] carries a registry notice labelled correction (the notice DOI given is the article's own; content not seen). Ref. [10] has a correction (doi:10.1038/s41467-018-06643-x; not opened). Refs. [9], [25], [52], [53] were not checked: the DOI the reviewer constructed did not resolve or resolved to another work, which says nothing about the paper's citation.

| Ref. | Role | Cited for | Priority |
|---|---|---|---|
| [16] Lu 2024 | comparison | NIR results, half-metal attribution, 140 K peak, enhancement | high |
| [27] Chekhov 2021 | basis of method | coefficient changes; Joule heating | high |
| [38] Howlader 2020 | number | SOC depolarization, 20-50% | high |
| [23] Shen 2022 | method | 0.1 T aligns domains | medium |
| [36] Zhang 2023 | contrast | THz demagnetization in Co2MnSi | medium |
| [31] Müller 2009 | theory support | slow demagnetization in half-metals | medium |
| [39] Rathod 2022 | support | thermal minority states | medium |
| [40] Sun 2021 | comparison | slowing in reflectivity | medium |
| [52], [53] | number | literature beta | low |

Background, low priority (records match unless named above): [1]-[15], [17]-[22], [24]-[26], [28]-[30], [32]-[35], [37], [41]-[51], [54], [55].

Placeholders: none seen.

Relevant work not cited: M. C. Hoffmann et al., "Terahertz Kerr effect" (C-002), the standard example of a pump-field-squared, non-magnetic polarization change under intense THz pulses; a reader would expect the fast signal to be tested against it.
