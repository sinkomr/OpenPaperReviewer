# Checklist and reference triage

## Part A: Checklist

Ad hoc items were written for LEED/LEEM, STM structural assignment and DFT structure modelling.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis inputs available? | C-AVAILABILITY | Data statement |
| P-2 | Are the data behind each stated observation shown? | C-EVIDENCE | growth, annealing |
| P-3 | Do abstract and conclusions match results? | C-EVIDENCE, C-CONSISTENCY | abstract, conclusion |
| P-4 | Do numbers recompute and agree between places? | C-CONSISTENCY | DFT, Table S1 |
| P-5 | Do cited sources and quoted values match? | C-CONSISTENCY | introduction, discussion |
| P-6 | Are uncertainties given for lengths, angles, rates? | C-UNCERTAINTY | Figs. 2, 4; Methods |
| P-7 | Are STM assignments tested against simulated images? (benchmark: Tersoff and Hamann, doi:10.1103/PhysRevB.31.805) | ad hoc, STM | Figs. 3-5, S7 |
| P-8 | Is STM image processing and drift correction described? | C-PROCESSING | Figs. 3, 4 |
| P-9 | Is composition or coordination probed chemically? (unverified judgement) | ad hoc, STM | p. 8-13 |
| P-10 | Are competing DFT models compared by energies on the same footing? (unverified judgement) | ad hoc, DFT | p. 11-13 |
| P-11 | Are LEED lattice parameters given with fit precision? (unverified judgement) | ad hoc, LEED | Fig. 2 |
| P-12 | Is the LEED model checked against pattern and substrate reference? (modelling tool: ref. 46) | ad hoc, LEED | Fig. 2 |
| P-13 | Are exceptions and selection of images reported? | C-PROCESSING | p. 13 |
| P-14 | Is there a control and are alternatives tested? | C-CONTROLS | whole |
| P-15 | Is each headline claim supported independently and proportionately? | C-EVIDENCE | whole |
| P-16 | Are the number of preparations and their outcomes reported? | C-STATISTICS | Methods |

Dropped: blinding and randomisation (C-CONTROLS item 2), significance testing (C-STATISTICS), and the separate-panels duplication item beyond a visual check (no duplication seen).

## Part B: Reference triage

Records of all 59 references with a DOI were looked up and match (verify_citations.py); no notice was reported. Refs. 45, 47 (theses) and 58 (no DOI given) were not checked.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| 43 | support for weak substrate interaction and STM difficulty | p. 8, 14, 16 | matches | high |
| 44 | motivation (FM Fe2DCA3), MHK size | p. 5, 14 | matches | high |
| 56 | close-packed comparison; magnetic coupling outlook | p. 14, 15 | matches | high |
| 60 | cited for the PBE functional | p. 17 | matches | high |
| 15 | theoretical basis of motivation | p. 4 | matches | medium |
| 49 | Cu-DCA sizes | p. 14 | matches | medium |
| 57 | Fe-Se affinity | p. 15 | matches | medium |
| 39 | list of studied molecules | p. 4 | matches | low (label looked wrong) |

Background, low priority (records match): 1-14, 16-14 and 16-42, 46, 48, 50-55, 59, 61, 62.

Incomplete citations: none found. Relevant uncited work: none that can be named with confidence; the Tersoff-Hamann simulation method is a standard-practice benchmark, not a missing citation.
