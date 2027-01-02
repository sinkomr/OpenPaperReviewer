# Phase 1: Checklist and reference triage

## A. Checklist

Techniques behind the headline: cyclic voltammetry, open-circuit potentiometry against an RHE, Henderson junction-potential calculation, EIS conductivity, SEM/EDS. Ad hoc items were written for all five.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | whole |
| P-2 | Do headline quantities carry uncertainties, propagated into derived values? | C-UNCERTAINTY | p11, p13, Table S3 |
| P-3 | Are instruments and cells calibrated, and is that described? | C-UNCERTAINTY | p4-5, p23 |
| P-4 | Is there a control or side-by-side comparison for each main result? | C-CONTROLS | p9, p13 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | p9, p13 |
| P-6 | Is processing (peak picking, drift extrapolation) described and robust? | C-PROCESSING | Table S3 |
| P-7 | Does the evidence match the breadth of each conclusion? | C-EVIDENCE | abstract, conclusion |
| P-8 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | p10-13 |
| P-9 | Are the same electrodes, values and units used throughout? | C-CONSISTENCY | whole |
| P-10 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY | p10-11, Tables S2-S5 |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 5, S1 |
| P-12 | How many independent electrodes and runs? | C-STATISTICS | p4-5 |
| P-13 | Is the scatter what the measurement should give? | C-STATISTICS | Table S3 |
| P-14 | Is the reference potential measured against an independent standard at each operating temperature (isothermal or with known thermal terms)? | ad hoc (potentiometry); benchmark: unverified judgement | p10-13 |
| P-15 | Is CV peak separation compared with the reversible value about 2.2 RT/F, with iR treatment stated? | ad hoc (CV); benchmark: textbook theory [C-013], unverified | Table S3 |
| P-16 | Is the junction-potential model adequate for concentrated solutions, and are both solutions liquid at the temperatures modelled? | ad hoc (LJP); benchmark: [C-001] | p10-12 |
| P-17 | Can the EDS setup detect the elements used in the argument, and are all peaks assigned? | ad hoc (EDS); benchmark: [C-005] | Fig. S1 |
| P-18 | Is the conductivity cell calibrated with a standard? | ad hoc (EIS); benchmark: unverified judgement | p23 |

Core-card items on randomization and blinding, and on significance thresholds, do not apply and are dropped.

## B. Reference triage

| Ref | Role | Cited at | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [23] Inzelt et al., Handbook of reference electrodes | sole support: LiCl depresses freezing point most | p5 | not checked (no DOI given) | not checked | medium |
| [27] Yin et al. 2012 | prior antifreeze Ag/AgCl with ethylene glycol | p4 | matches | none seen | medium |
| [28] Monnin et al. 2002 | LiCl antifreeze properties | p5 | matches | none seen | medium |
| [30] Pingarrón et al. 2020 | sole support: ferri/ferro as IUPAC standard couple | p6 | matches | none seen | medium |
| [32] Rock 1966 | source of +361 mV | p6 | matches | none seen | high |
| [33] Murray and Rock 1968 | source of +361 mV | p6 | matches | none seen | high |
| [40] Marino et al. 2014 | basis of the choice of Henderson over Nernst-Planck | p10 | matches as arXiv:1403.3640; the book DOI printed with it is not that of this preprint | none seen | high |
| [21], [38], [39] | basis of Henderson method | p10 | not checked (books) / not checked | not checked | low |
| [41], [42] | temperature correction of λ0 | p11-12 | not checked (no identifier) | not checked | medium |

Other references, background, low priority. Records looked up for [2], [4], [8], [10], [14]-[20], [22], [24], [26], [31], [34], [35]: they match except [4] (year 2020 cited, 2021 recorded) and [20] (compound surname of first author). [34] is a 1935 paper printed as 2002. Not checked: [1], [3], [5]-[7], [9], [11]-[13], [25], [29], [36], [37].

Incomplete citations: [42] gives the author as "Electrolyte, D."; [40] pairs an arXiv number with a book DOI.

Work not cited: a 2024 report of a low-temperature LiCl electrolyte used for an Ag/AgCl reference electrode at −50 °C [C-004], which a reader would expect beside a claim of a new LiCl-based low-temperature reference.
