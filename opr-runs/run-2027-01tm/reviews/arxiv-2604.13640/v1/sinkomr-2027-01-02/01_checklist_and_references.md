# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Dropped: protection against expectation (C-CONTROLS 2), not applicable to this design.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are the same samples and values given everywhere? | C-CONSISTENCY | abstract, pp. 4-17, SI |
| P-3 | Can derived numbers (T0, ratios) be recomputed? | C-CONSISTENCY | pp. 10-11, 14 |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4, 5, S9, S16 |
| P-5 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, 3, S5, S8 |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS | CGT without WTe2; unannealed interface |
| P-7 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | interface reaction, degradation, shunting |
| P-8 | Is tier-3 evidence strong enough? | C-EVIDENCE | TC increase, strain mechanism |
| P-9 | Is each headline claim supported by independent lines of evidence? | C-EVIDENCE | TC, strain, interface |
| P-10 | Do abstract and conclusions match specific results? | C-EVIDENCE | abstract, p. 16-17 |
| P-11 | Are quoted values within established limits and benchmarks? | C-EVIDENCE | TC, Hc, Hall angle |
| P-12 | Is every processing step described and robust? | C-PROCESSING | OHE subtraction, TC, Hc, normalization |
| P-13 | Are unprocessed data shown? | C-PROCESSING | Rxy loops |
| P-14 | Is the number of independent samples stated? | C-STATISTICS | five devices, one STEM strain image |
| P-15 | Do uncertainties accompany values, with their origin? | C-UNCERTAINTY | Table 1, strain, DFT |
| P-16 | Are instruments and analyses calibrated? | C-UNCERTAINTY | STEM strain, micromagnetometer |
| P-17 | AHE: is TC extracted by a stated criterion (onset of remanence, Arrott plot or fit) applied identically to all devices? | ad hoc (unverified judgement) | Table 1 |
| P-18 | AHE: is saturation established within the swept field before Delta R and Hc are read? | ad hoc (unverified judgement) | Fig. 3, S10 |
| P-19 | STEM strain: are scan drift and distortion corrected, and an unstrained internal reference used? | ad hoc (unverified judgement) | Fig. S9 |
| P-20 | DFT heterostructure: are supercell, lattice mismatch and twist stated, and is induced strain separated from commensurability strain? | ad hoc (unverified judgement) | SI pp. 5, 17 |
| P-21 | DFT doping series: same carrier sign as the interface, and zero-doping values equal to the pristine ones? | ad hoc (logic) | Figs. 5, S16 |

Techniques given ad hoc items: anomalous Hall magnetometry, STEM strain mapping, DFT and atomistic spin modelling.

## Part B: Reference triage

Record checks: scripts/verify_citations.py on the 42 entries that the text parser separated (38 match; [3] year differs by online/issue year; [12]/[13] entry was a parsing merge; [30], [33] not checked automatically because their DOI is split across lines). No retraction or correction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [20] Gong 2017 | number source (TC, Hc of pristine CGT) | pp. 3, 7, 10, Table 1 | matches | high |
| [22] Verzhbitskiy 2020 | theoretical basis (doping turns anisotropy in-plane) | pp. 3, 12, 14 | matches | high |
| [28] Li 2022 | cited for "not demonstrated" | p. 4 | matches | high (same material pair) |
| [29] Kao 2025 | cited for "not demonstrated" | p. 4 | matches | high (same material pair) |
| [35] Mogi 2019, [37] Yao 2019 | Hall-angle comparison | p. 11 | match | medium |
| [36] Nagata 2021 | Hall-angle comparison | p. 11 | matches | low (no open copy) |
| [38] Mogi 2018 | TC comparison | p. 11 | matches | medium |
| [39] Lohmann, [40] Gupta, [41] Ostwal | TC comparison | p. 11 | match | medium |
| [42] Zhu 2022 | closest prior large TC increase | p. 11 | matches | high |
| [21] Wang 2018 | doping behaviour of CGT | pp. 3, 7, 10, 11 | matches | medium |
| [26], [27] Dong | strain/SOC theory | p. 3 | match | medium |
| [34] Gaunt 1986 | thermal activation | p. 10 | matches | medium (abstract only) |
| [43] Kim 2019 | micromagnetometry method | p. 11 | matches | low |

Background, low priority: [1]-[19], [23]-[25], [30]-[33].

Incomplete or placeholder citations: none.

Relevant work not cited: none is asserted. The gap is that [28] and [29] are cited without discussing that they report no TC increase in CGT/WTe2.
