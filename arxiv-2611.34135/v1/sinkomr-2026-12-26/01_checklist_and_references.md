# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; "protection against expectation" (C-CONTROLS 2) is dropped as not meaningful for this hardware demonstration, and C-CONSISTENCY 4 applies only to Figs. 3 and 5).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | Sec. V |
| P-2 | Do headline and derived numbers carry uncertainties with a stated origin, propagated and calibrated? | C-UNCERTAINTY | latency, efficiency, g(2), power |
| P-3 | Is there a control or reference measurement for each main effect, and are alternatives tested? | C-CONTROLS | Figs. 3, 4 |
| P-4 | Is each processing step described and robust? | C-PROCESSING | Figs. 3c, 4b, 4c |
| P-5 | Is the evidence proportionate, independent and matched by the conclusions? | C-EVIDENCE | abstract, Sec. IV |
| P-6 | Are values consistent across text, figures, table and data, and recomputable? | C-CONSISTENCY | all |
| P-7 | Are sample size, replication and scatter adequate and disclosed? | C-STATISTICS | Fig. 4 |
| P-8 | Is the photon-number discrimination error (confusion between n = 1, 2, 3) quantified? (benchmark [C-010], timing encodes photon number) | ad hoc: timing-based PNR | Fig. 3c |
| P-9 | Is the reference used to validate the circuit independent of the circuit under test? | ad hoc: timing-based PNR, logical check [C-010] | Fig. 3c |
| P-10 | Is the heralded g(2) reduction quoted at stated source brightness and heralding efficiency, with the heralding rate cost? (benchmarks [C-003], [C-005]) | ad hoc: heralded single-photon sources | Sec. III |
| P-11 | Are literature g(2) improvements compared like for like (definition, μ, efficiency)? (benchmarks [C-003], [C-004], [C-005]) | ad hoc: heralded single-photon sources | Sec. III |
| P-12 | Is latency defined by reference planes and threshold, and compared with the same definition? (benchmark [C-002]) | ad hoc: cryogenic feedforward electronics | Sec. II |

Ad hoc items were written for: timing-based photon-number resolution, heralded single-photon sources, cryogenic feedforward electronics.

## Part B: Reference triage

Record check by `verify_citations.py` (DOIs from Crossref bibliographic search, arXiv ids as printed): 33 matches and 4 year differences between the preprint year and the printed year ([3], [4], [9], [22]), none of substance. [38] (book) and [39] (thesis) have no identifier and were not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [13] | "up to 98 %" efficiency | intro | matches | none | low |
| [20] | comparison value 26.9 % | Sec. III | matches | none | high |
| [22] | basis: hotspots and slew rate | intro | year differs (preprint) | none | medium |
| [28] | trigger design, simulation method, latency comparison | Sec. I, II, App. B, D | matches | none | high |
| [31] | large inductance improves separation | Sec. I | matches | none | medium |
| [33] | AC-coupling baseline shift | Sec. III | matches | none | medium |
| [34] | comparison value 13.0 % | Sec. III | matches | none | high |
| [35] | comparison value 20 % | Sec. III | matches | correction (APS, 2022-12-22) | high |
| [36] | 33 µW integrated readout | Sec. IV | matches (title not in the printed text to compare) | none | low |
| [37] | 10^-17 J/bit | Sec. IV | matches | none | low |
| [39] | POVM construction | App. B | not checked (thesis) | not checked | medium |

Background, low priority: [1]-[12], [14]-[19], [21], [23]-[27], [29], [30], [32], [38]. No record problem beyond the year differences above.

Incomplete or placeholder citations: none seen.

Relevant uncited work: none named.
