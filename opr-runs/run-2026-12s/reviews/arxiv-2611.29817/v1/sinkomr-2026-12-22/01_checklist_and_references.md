# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used: DC longitudinal and Hall resistance in Van der Pauw and Hall-bar geometry; field symmetrization; transport-criterion critical fields; a current-partition analysis. Ad hoc items were written for the Van der Pauw transverse measurement, the critical-field extraction and the mixed-state Hall analysis. No core card was dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available, or the analysis described well enough to redo? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties, carried through to derived ones, with calibration described? | C-UNCERTAINTY | Tables I, II; Figs. 4, 6 |
| P-3 | Is there a control where the claimed effect should be absent, and are alternatives tested by measurement? | C-CONTROLS | even signal |
| P-4 | Is every processing step (symmetrization, derivative, offset, onset field) described and robust? | C-PROCESSING | Figs. 5 to 7 |
| P-5 | Is the evidence proportionate, and do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do samples, values and figures agree with each other and with the text, and do recomputed numbers match? | C-CONSISTENCY | whole paper |
| P-7 | Is the number of independent samples stated, and does the scatter fit the measurement? | C-STATISTICS | all figures |
| P-8 | Were reciprocal contact configurations or current reversal used to test the transverse signal? Benchmark: C-004, which found the even part of transverse resistance depends on the contact combination. | ad hoc | Fig. 5 |
| P-9 | Is the even signal compared with the derivative terms that sample inhomogeneity produces (∂Rxx/∂H)? Benchmark: C-001. | ad hoc | Fig. 5, discussion |
| P-10 | Do the critical fields follow from the stated criterion applied to the plotted data? Benchmark: internal (no outside source; unverified judgement). | ad hoc | Table II |
| P-11 | Is the Hall analysis in the mixed state compared with the flux-flow expectation for the Hall angle? Benchmark: C-005. | ad hoc | Fig. 6 |

## Part B: Reference triage

Record check by DOI (scripts/verify_citations.py): every reference with a DOI found matched on author and title; the only flags were "year", caused by the query strings used here having no year. Crossref showed no correction or retraction notices on the records looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 28 Kanduri et al. 2024 | basis of the partition method | p. 4, 6, 8 | matches | high |
| 38 Vegesna et al. 2022 | normal-state mobility; earlier stray-field remark | p. 2, 3, 7 | matches | high |
| 43 Segal et al. 2011 | even-in-field voltages; mixing | p. 5, 8 | matches | high |
| 44 Zhao et al. 2022 | mixing term δRxx | p. 5, 9 | matches | high |
| 45 Sengupta et al. 2025 | non-Hall transverse effects | p. 5, 8 | matches | medium |
| 46 Janeček and Vašek 2004 | odd/even decomposition | p. 5 | matches | medium |
| 47 Meilikhov 1993 | even Hall effect | p. 8 | matches | medium |
| 36 Bardeen and Stephen 1965 | normal-core dissipation model | p. 2, 8 | matches | medium |
| 37 van Otterlo et al. 1995 | vortex Hall contributions | p. 2, 8 | matches | low |
| 48 Aharonov and Bohm; 49 Kogan and Nakagawa; 35 Abrikosov; 42 Tinkham | discussion background | p. 8 | matches (42: book, not checked) | low |

Background, low priority, records matching by DOI: 2 to 10, 12 to 27, 29 to 35, 39 to 41. Refs. 1 and 11 were not checked (lookup rate limit).

Incomplete citations: none found. Relevant uncited work: none named.
