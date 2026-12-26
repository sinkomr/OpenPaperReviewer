# Phase 1: Checklist and reference triage

## Part A: Checklist
| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Do values agree across abstract, text, tables, figures and conclusions, and do derived numbers recompute? | C-CONSISTENCY | all |
| P-2 | Are data and analysis available or described well enough to repeat? | C-AVAILABILITY | all |
| P-3 | Are alternative causes of a performance change separated by measurement? | C-CONTROLS | Secs. II-C, III |
| P-4 | Is there a comparison in which the claimed mitigation is absent? | C-CONTROLS | flange covers |
| P-5 | Are Q0 and gradient given with mode, coupling and uncertainty, and is the evidence proportional to the claim? | C-EVIDENCE, C-UNCERTAINTY | RF results |
| P-6 | Are the data behind a diagnosis shown? | C-PROCESSING | passbands |
| P-7 | Are model inputs stated and matched to the hardware? | ad hoc (thermal simulation); unverified judgement | Fig. 11 |
| P-8 | Is a quench or defect localisation shown with its timing data? | ad hoc (RF testing); unverified judgement | Fig. 10 |
| P-9 | Are weld qualification sections shown? | ad hoc (fabrication); unverified judgement | Sec. II-A |
| P-10 | Does the fitted expression match the plotted quantity, and is model dependence quoted? | ad hoc (frequency-shift fit); benchmark: the paper's own Eq. 2; unverified judgement | Fig. 16 |
| P-11 | Are excluded sensors justified and their effect stated? | C-STATISTICS | Fig. 24 |
| P-12 | Are ambient field and thermal gradient at Tc reported and controlled? | ad hoc (conduction-cooled testing); benchmark C-002 | Sec. III |
| P-13 | Are external comparisons like for like (mode, duty, definition)? | ad hoc (RF comparison); benchmark C-001 | Sec. IV |

Ad hoc items were written for: SRF RF testing, fabrication, frequency-shift analysis, thermal simulation and conduction cooling. Core cards were applied; the replication and blinding questions of C-CONTROLS and C-STATISTICS do not apply to a single-prototype engineering report and were dropped.

## Part B: Reference triage
| Ref | Role | Where | Record check | Priority |
|---|---|---|---|---|
| [5] IMP e-linac | benchmark for comparison | Secs. I, IV | matches (10.1088/1361-6668/ad9998) | high |
| [17] single-cell HTC test | basis of set-up; 50 mT benchmark | Secs. II-C, III, IV | matches (10.1103/PhysRevAccelBeams.26.044701) | high |
| [12] multicell Nb3Sn | hysteresis and deformation precedents | Sec. II | not checked (no identifier) | high |
| [23] JLab cryomodule | achievability | Sec. IV | not checked | medium |
| [6] 10 MeV design | target and simulation parameters | Secs. I, II-C | not checked | medium |
| [11] SRF2025 conference paper | plating, welding detail | Sec. II | not checked | medium |
| [4] 21 CFR 179.26 | energy limit | Sec. I | not checked (host not reachable) | low |
| [19] copper κ | comparison value | Sec. II-C | not checked | medium |
| [13], [15], [20] | method basis | Sec. II | [15]: registry first author differs from the cited "M. Uhrmacher" (cosmetic); [13], [20] not checked | low |

Background, low priority, records matching: [2], [3]. Background, not checked (no identifier): [1], [7]-[10], [14], [16], [18], [21], [22], [24]-[28]. No notices were seen on the records looked up.

Incomplete or placeholder citations: none seen. The 150-200 kHz damage threshold (p. 12) has no citation.
Relevant work not cited: G. Eremeev et al., arXiv:2307.10268 (C-003), on degradation of Nb3Sn cavities by room-temperature mechanical handling.
