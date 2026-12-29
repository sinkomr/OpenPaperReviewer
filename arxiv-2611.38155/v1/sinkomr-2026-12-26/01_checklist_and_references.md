# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: two-point impedance spectroscopy of an active circuit with Q from linewidth; non-Hermitian eigenvalue modelling; disorder simulation; spectrum reconstruction from transfer ratios; Allan deviation. Ad hoc items were written for linewidth extraction, exceptional-point noise and the active-circuit operating point.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p.24 |
| P-2 | Does each Q and derived number carry an uncertainty, carried through? | C-UNCERTAINTY | Fig. 5 |
| P-3 | Is the impedance and frequency calibration described? | C-UNCERTAINTY | pp.20–21 |
| P-4 | Is there a control in which the band-gap effect should be absent, measured? | C-CONTROLS | gapless lattice; dimer |
| P-5 | Are ordinary alternatives for a sharp peak excluded by measurement? | C-CONTROLS | Fig. 5 |
| P-6 | Are all processing and fitting steps described, raw data shown, and robust to choices? | C-PROCESSING | Fig. 5c |
| P-7 | Does the evidence for tier-3 claims exclude ordinary explanations, with independent methods? | C-EVIDENCE | abstract |
| P-8 | Do conclusions match results in strength? | C-EVIDENCE | abstract, discussion |
| P-9 | Are values beyond previous bests accounted for? | C-EVIDENCE | Fig. 5 |
| P-10 | Do numbers, conditions and figures agree across sections and recompute? | C-CONSISTENCY | all |
| P-11 | Are panels offered as separate measurements separate? | C-CONSISTENCY | Fig. 5d,e |
| P-12 | How many independent repeats back each result, and how were shown data chosen? | C-STATISTICS | Fig. 5 |
| P-13 | Is the scatter consistent with the measurement? | C-STATISTICS | Fig. 5c, Ext. Fig. 1 |
| P-14 | Is each linewidth sampled by several points and fitted with a stated lineshape with uncertainty? (benchmark C-010, which tests methods on about 800 points over about four bandwidths) | ad hoc: linewidth extraction | Fig. 5c,d |
| P-15 | Is the noise cost of operating near an EP measured, not only modelled? (benchmarks C-005, C-006) | ad hoc: EP systems | Ext. Fig. 1 |
| P-16 | Are effective gain and loss at the operating point measured rather than inferred from nominal values? (unverified judgement) | ad hoc: active circuits | p.19 |
| P-17 | Is loading by the measurement chain accounted for in the impedance? (unverified judgement) | ad hoc: impedance measurement | p.21 |

No core item was dropped. Blinding and randomization (part of C-CONTROLS) do not apply to these instrument measurements.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [40] Kuhn 1996 | sole support for the prior Q limit | pp.3, 13 | matches | none found | high |
| [99] Li 2023 (PRL) | one of three supports, main source of disorder | p.4 | matches | none found | high |
| [100] Li 2023 (Sci. Adv.) | same | p.4 | matches | none found | medium |
| [101] Sun, Eckardt 2020 | same | p.4 | matches | none found | medium |
| [31] Friedt, Carry 2007 | room-temperature quartz Q | pp.2, 14 | matches | none found | medium |
| [32] Goryachev 2012 | millikelvin quartz Q | pp.2, 14 | matches | none found | medium |
| [71] Wang 2020 | noise near EPs | pp.3, 6, 13 | matches | none found | medium |
| [72] Lau, Clerk 2018 | noise near EPs | pp.3, 6, 13 | matches | none found | medium |
| [86] Zhao 2025 | one of five, gain and loss in topological lattices | p.3 | matches | none found | low |
| [69] Bai 2023 | EP noise | pp.3, 6 | matches | none found | low |
| [52] Chen 2018 | PT circuits | p.3 | matches | a correction is on the record (doi:10.1038/s41928-018-0088-y); no claim leans on it | low |

Other references ([1]–[30], [33]–[39], [41]–[51], [53]–[68], [70], [73]–[85], [87]–[98], [102]–[135], S1–S13): background or method citations, low priority; records not checked (no identifiers are printed in the list).

Incomplete citations: none noticed in the text. Relevant work not cited: none is asserted. Friedt and Carry [31] itself describes raising the Q of a quartz tuning fork by injecting in-phase energy (abstract), which is prior gain-type Q enhancement; the paper cites the work only for quartz Q values.
