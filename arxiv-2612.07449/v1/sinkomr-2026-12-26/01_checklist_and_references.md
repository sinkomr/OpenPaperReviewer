# Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Ad hoc items cover the four techniques behind the headline: gate-driven EDSR (Rabi), Ramsey/echo/T1, randomized benchmarking (RB) and gate-set tomography (GST). Ad hoc items were written for EDSR, RB and GST.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code behind the headline available? | C-AVAILABILITY | p. 8–9 |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | Methods |
| P-3 | Do headline quantities carry uncertainties and say how they were obtained? | C-UNCERTAINTY | Rabi, fidelities |
| P-4 | Are derived quantities and calibrations (drive power, line loss) carried through? | C-UNCERTAINTY | p. 4 |
| P-5 | Is there a control in which the claimed effect is absent? | C-CONTROLS | drive mechanism |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | leakage, antenna E-field |
| P-7 | Were analysis choices protected from expectation (best-occupancy selection)? | C-CONTROLS / C-STATISTICS | Fig. 4b |
| P-8 | Is every processing step described (rescaling, fits)? | C-PROCESSING | Fig. 4a |
| P-9 | Do features survive other processing choices and is raw data shown? | C-PROCESSING | Fig. 4a |
| P-10 | Is the evidence in proportion to each headline claim, with independent lines? | C-EVIDENCE | abstract |
| P-11 | Do conclusions match results in scope? | C-EVIDENCE | pp. 6–7 |
| P-12 | Do any values or comparisons clash with published limits or benchmarks? | C-EVIDENCE | p. 4, Fig. 4c,d |
| P-13 | Same values in abstract, text, figures, captions, conclusions? | C-CONSISTENCY | all |
| P-14 | Can quoted ratios and fidelities be recomputed? | C-CONSISTENCY | Table I, pp. 4, 6 |
| P-15 | Do figures show what the text says, with readable labels? | C-CONSISTENCY | Figs 3, 4 |
| P-16 | Do separate panels show separate data? | C-CONSISTENCY | Figs 2–4 |
| P-17 | Number of devices, sequences, repetitions stated? | C-STATISTICS | Methods |
| P-18 | Are differences judged with their uncertainties? | C-STATISTICS | T2*, RB, GST |
| P-19 | Is the scatter in keeping with the stated shot numbers? | C-STATISTICS | Figs 3, 4a |
| P-20 | Is Rabi frequency shown linear in drive amplitude before power-rescaling across lines? | ad hoc EDSR (benchmark: Yoneda, C-001) | p. 4 |
| P-21 | Is addressability or crosstalk measured, not inferred from frequency spacing? | ad hoc EDSR (unverified judgement) | p. 7 |
| P-22 | Is RB reported with sequence count, uncertainties and raw contrast? | ad hoc RB (unverified judgement) | Fig. 4a |
| P-23 | Is GST model violation (goodness of fit) reported? | ad hoc GST (benchmark: Nielsen, C-005) | p. 6 |
| P-24 | Is the quoted GST fidelity defined with its gauge choice, and is the estimate physical? | ad hoc GST (C-004, C-005) | Fig. 4 |

## Part B: Reference triage

Records were looked up in Phase 7 style with `verify_citations.py` for references that print an identifier or that the review leans on.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] | Rabi-speed benchmark | p. 4 | matches | none | high |
| [30] | Rabi-speed benchmark | p. 4 | matches | none | high |
| [43] | Rabi-speed benchmark; mechanism | pp. 2, 4 | matches | none | high |
| [16] | platform 2Q fidelity; T2* comparison | pp. 5, 7 | matches | none | medium |
| [28] | T2* comparison | p. 5 | matches | none | medium |
| [36] | intrinsic SOC, field angle | pp. 1–5 | matches | none | medium |
| [37] | field angle and noise sensitivity | pp. 2, 3, 5 | matches | none | medium |
| [47] | occupancy and Rabi | pp. 1–2 | matches | none | medium |
| [44] | occupancy; core screening | pp. 2, 4 | matches | none | medium |
| [70] | mechanism (valley/orbital mixing) | p. 4 | matches | two corrections (doi:10.1038/s41467-022-28794-8, doi:10.1038/s41467-022-30596-x); content not read | low |

Background, low priority: all other references. Looked up and matching: [6], [12], [17], [31], [41], [51], [71]; no notice. References [2–5, 7–11, 13–15, 18–27, 29, 32–35, 38–40, 42, 45, 46, 48–50, 52–69, 72–80] not checked.

Incomplete citations: none found. Relevant uncited work: none named.
