# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped items: blinding and randomisation (C-CONTROLS 2), not meaningful for this single-slab transport study. Ad hoc items were written for second-harmonic and rectification transport (P-14 to P-18), and for XRD/Raman strain analysis (P-19, P-20).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and source data available? | C-AVAILABILITY | p. 9 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Methods |
| P-3 | Do headline values carry uncertainties, carried through δ and L? | C-UNCERTAINTY | Table I, Fig. 2h |
| P-4 | Are instruments and conversions calibrated and stated? | C-UNCERTAINTY | Raman, transport |
| P-5 | Is there a control in which the effect should be absent (unstrained slab)? | C-CONTROLS | mechanism |
| P-6 | Is each ordinary alternative tested by measurement? | C-CONTROLS | mechanism |
| P-7 | Is the evidence proportionate to a record and a new mechanism? | C-EVIDENCE | D-01, E-01 |
| P-8 | Is each headline claim supported by an independent second line? | C-EVIDENCE | headline |
| P-9 | Do values lie beyond what theory allows for the mechanism? | C-EVIDENCE | D-01, E-01 |
| P-10 | Are values and samples consistent across sections? | C-CONSISTENCY | all |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | Methods eqs |
| P-12 | Are number of samples and replication stated? | C-STATISTICS | p. 4, p. 9 |
| P-13 | Are exclusions of data disclosed? | C-STATISTICS | Fig. 4 |
| P-14 | Do DC rectified and 2ω amplitudes agree as a second-order response requires? | ad hoc (C-001) | Figs. 2, 3 |
| P-15 | Are thermoelectric and contact-heating signals excluded by measurement? | ad hoc (C-006, C-007) | p. 8 |
| P-16 | Are frequency dependence, 2ω phase, and current/voltage lead reversal shown? | ad hoc (C-001) | Fig. 2 |
| P-17 | Is the size of the signal checked against the proposed mechanism's formula? | ad hoc (C-002) | p. 5 |
| P-18 | Does the scaling analysis use all temperatures with the responsivity? | ad hoc (C-001) | Fig. 4 |
| P-19 | Are rotation and d-spacing variation separated in the RSM? | ad hoc, unverified judgement | Fig. 1f |
| P-20 | Is the Raman-to-strain conversion stated with its uncertainty? | ad hoc, unverified judgement | Fig. 1i |

## Part B: Reference triage

Records were checked with `verify_citations.py` or a bibliographic search.

| Ref | Role | Record | Priority |
|---|---|---|---|
| [7] He et al. 2021 | baseline for "six orders"; surface BCT mechanism; temperature trend | matches (doi:10.1038/s41467-021-20983-1) | high |
| [10] Schade et al. 2019 | theoretical basis of the classical geometric effect | matches | high |
| [9] Makushko et al. 2024 | geometric and BCT effects in Bi; scaling law | matches | medium |
| [28] Ortix et al. 2011 | basis for "curved neutral plane" | matches | medium |
| [27] Cavallin et al. 2016 | strain-free lattice position; multiple-cleavage reports | matches (doi:10.1016/j.susc.2015.09.001) | medium |
| [24] and other Table I entries | comparison values | not all checked | medium |

Background, low priority: [1]-[6], [8], [11]-[23], [25], [26], [29]. Record lookups were run for [5], [6], which match; the others were not checked. No notices were reported on the records looked up.

Incomplete or placeholder citations: none seen. The introductory "up to 13%" conversion efficiency (p. 1) carries no citation.

Relevant work not cited: Fauqué et al. (arXiv:1209.1312), on the Seebeck coefficient of Bi2Se3, bears on the thermoelectric alternative (C-006).
