# Checklist and reference triage

## Part A: Checklist

Techniques: J-V of p-n diodes (items written), multi-frequency C-V and high-low Dit (items written), STEM-EDS (items written), Raman (items written).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties and a stated extraction procedure? | C-UNCERTAINTY | Table 1, Table S1 |
| P-3 | Is there a control that isolates each process change? | C-CONTROLS | pp. 4, 13-15 |
| P-4 | Are processing steps (Ron, Von, Dit, n, EDS display) described? | C-PROCESSING | pp. 9-13 |
| P-5 | Does the evidence match the size of each claim, and do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values agree across text, figures, tables, supplement and cited work, and can they be recomputed? | C-CONSISTENCY | whole paper |
| P-7 | Are device numbers, yield, selection rule and spread stated? | C-STATISTICS | S5, S8, Table S1 |
| P-8 | Is the ideality factor taken where the current is above the instrument floor, over a range where ln J is linear? | ad hoc (unverified judgement) | S6 |
| P-9 | Is high-low Dit applied to a capacitor-like structure, with series resistance and leakage checked? | ad hoc (benchmark: Lee et al. 2021, C-002) | S9, supplement |
| P-10 | Are EDS comparisons made under the same acquisition and display conditions, with quantified profiles for both samples? | ad hoc (unverified judgement) | S13 |
| P-11 | Are Raman lines assigned to the right layer and substrate? | ad hoc (benchmarks: C-008, C-009) | Fig. 1b, S4 |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

Record check by identifier lookup (scripts/verify_citations.py): refs 6, 8, 34-37, 39-47 match; no notices reported. Refs 38 has no confirmed record (the lookup returned a supplement file): not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [35] previous work | source of every comparison number | pp. 4, 9, 11, 13-15 | matches | high |
| [46] O in diamond | key number (2.6 eV) in mechanism | p. 14 | matches | high |
| [39] ion-cut membranes | cited as basis of C-V method | p. 11 | matches | medium |
| [40], [41] high-low method | basis of method | p. 11 | matches | medium |
| [42], [43] passivation by SiNx, Al2O3 | support for passivation roles | p. 12 | matches | medium |
| [44], [45] SiOxNy barrier | support for diffusion blocking | p. 14 | matches | medium |
| [36] Al2O3/GaN traps | motivation | p. 4 | matches | medium |
| [37] Ti/Au contact | support for contact | p. 7 | matches | low |
| [47] N in diamond | number in mechanism | p. 14 | matches | low |

Background (low, not checked unless noted): [1]-[34], [38], [48].

Incomplete citations: none found. Uncited work: none named.
