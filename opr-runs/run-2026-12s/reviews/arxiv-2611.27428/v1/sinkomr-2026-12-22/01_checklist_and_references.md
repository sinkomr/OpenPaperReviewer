# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: gate-voltage charge-stability mapping and bias spectroscopy of a double dot; magnetospectroscopy of pair breaking; Lorentzian line-shape analysis; rate-equation transport simulation. Ad hoc items are written for all four.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code deposited or described well enough to redo? | C-AVAILABILITY | whole paper |
| P-2 | Do values and units agree across text, figures, tables and supplement? | C-CONSISTENCY | Figs. 3, 4, S5; Tables I-III |
| P-3 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY | S5-S8 |
| P-4 | Is there a control or a test of each alternative for each headline interpretation? | C-CONTROLS | DQD, W, t_SO, pairing |
| P-5 | Is the evidence proportionate, with independent lines, and are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-6 | Are processing and fitting steps stated and robust? | C-PROCESSING | S5, S7 |
| P-7 | Is the number of independent devices stated and is the scatter consistent with quoted errors? | C-STATISTICS | S5 |
| P-8 | Are uncertainties given and propagated, including lever arms and calibration? | C-UNCERTAINTY | B_P, g, U, t |
| P-9 | Is the series or parallel coupling of the dots established (conductance at triple points only for series, weak-lead DQD)? | ad hoc: van der Wiel et al. [C-001] | Fig. 3a |
| P-10 | Does the transport calculation include the processes that carry current at a pair degeneracy (second-order pair tunneling)? | ad hoc: Koch et al. [C-002]; Kiršanskas et al. [C-003] | S9, Fig. 3 |
| P-11 | Are interdot parameters constrained relative to the measured linewidth? | ad hoc: DiCarlo et al. [C-006] (tunnel coupling versus thermal broadening) | S5-S7 |
| P-12 | Are linewidths compared with k_BT and tunnel broadening, and is the weak-coupling picture valid? | ad hoc: unverified judgement | Fig. 3f, Table III |

No core card was dropped.

## Part B: Reference triage

The paper prints no DOIs; identifiers below were looked up by the review and checked with verify_citations.py.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 21 Prawiroatmodjo 2017 | prior negative-U LAO/STO dot; basis of pairing reading | intro, results | matches | none found | high |
| 36 Kiršanskas 2017 | basis of the transport method | results, S9 | matches | none found | high |
| 37 van der Wiel 2002 | DQD background | discussion | matches | none found | high (series-DQD test) |
| 38 DiCarlo 2004 | source of numbers (Table II, Fig. 4c) | discussion, S8 | matches | none found | medium |
| 25 Meucci 2026 | negative-U in these membranes | intro, results | lookup failed (timeout); opened on arXiv | not checked | medium |
| 19 Cheng 2015 | pairing method | results | matches | none found | medium |
| 4 Sambri 2020 | fabrication | results, methods | matches (title markup differs) | none found | low |
| 39 Lai 2011 | Table II numbers | S8 | lookup failed (HTTP 429) | not checked | low |
| 55 Hamo 2016 | attractive interdot interaction | discussion | matches | none found | low |

References 1-3, 5-18, 20, 22-24, 26-35, 40-54 and 56-58 are background or minor support; they carry no identifier in the paper and were not checked.

**Incomplete citations:** none.

**Work not cited that a reader would expect:** Noro et al., a few-electron double quantum dot in a ZnO heterostructure [C-005], bearing on the claim of a first DQD in an oxide; Koch, Raikh and von Oppen on pair tunneling in negative-U transport [C-002].
