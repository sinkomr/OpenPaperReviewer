# Checklist and reference triage

## Part A: Checklist
Ad hoc items written for two techniques: cleanroom SRF assembly (robotic) and vision-guided pose estimation/assembly. Automated blow cleaning gets one item.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code for the automation and any test results available? | C-AVAILABILITY | pp.3–4 |
| P-2 | Do reported quantities carry uncertainties and calibration? | C-UNCERTAINTY | pp.3–4 |
| P-3 | Is there a before/after or manual-assembly comparison for contamination claims? | C-CONTROLS | p.2 |
| P-4 | Are performance statements tied to a stated number of trials, with failures? | C-STATISTICS | pp.2–4 |
| P-5 | Is each abstract and conclusion statement matched by a result in the body? | C-EVIDENCE | abstract, p.5 |
| P-6 | Do sample lists, counts and hardware descriptions agree throughout? | C-CONSISTENCY | pp.2–4 |
| P-7 | Is "first" established against earlier work elsewhere? | C-EVIDENCE | title, p.5 |
| P-8 | Robotic cleanroom assembly: are particle counts and a leak check recorded at connections? Benchmark: Fermilab SSR1 string assembly practice [C-006] (particle counts at particle-free connections). | ad hoc | pp.2–3 |
| P-9 | Robotic cleanroom assembly: is cavity RF performance (Q0, field-emission radiation) compared before and after installation? Benchmark: LPC/HPC comparison in [C-001]. | ad hoc | p.2 |
| P-10 | Vision-guided assembly: is pose accuracy checked against an independent reference and compared with the mating clearance? Unverified judgement (no benchmark source opened). | ad hoc | pp.3–4 |
| P-11 | Automated cleaning: is a particle-count acceptance criterion and the result given? Benchmark: [C-006]. | ad hoc | p.4 |

C-PROCESSING items were dropped: the paper shows no processed data plots.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Narug et al., LINAC2024-MOPB056 | sole outside support for single-cavity installation | p.2 | matches (opened) | none found | high |
| [15] Sukhanov et al., LINAC2024-MOPB050 | support for prior cavity qualification | p.2 | matches (opened) | none found | high |
| [11] Passarelli et al., SRF2019-TUP095 | cleanroom practice | p.1 | matches (opened) | none found | medium |
| [12] Passarelli et al., IPAC2018-WEPML014 | tooling practice | p.1 | matches (opened) | none found | medium |
| [10] Parise et al., LINAC2024-MOPB070 | HPR simulation statement | p.1 | matches (opened) | none found | medium |

Background, low priority: [1]–[9], [13], [16]–[19]. [18] and [19] match on record lookup (arXiv, Crossref). The record-lookup script reported "not found" for the JACoW DOIs; JACoW DOIs for [2], [14], [15] resolve at doi.org, so this is a registry coverage limit, not a mismatch. [1], [9], [13], [16], [17] have no DOI or arXiv identifier: not checked. [2]–[8] not checked beyond that lookup.

Incomplete or placeholder citations: none. [8] (2022 design paper) is cited after "It was integrated into the ppSSR2 cryomodule"; it can describe the cryomodule, not the 2025 integration.

Uncited relevant work: S. Berry et al., "Cobotisation of ESS cryomodule assembly at CEA", SRF2023 TUPTB024 [C-003], which reports cobot use on ESS cavity strings in the CEA cleanroom before 2025.
