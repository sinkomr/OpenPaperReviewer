# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: trajectory tracking and persistence (VACF) analysis; microfluidic rheotaxis measurement; PIV with squirmer-mode fitting. Ad hoc items were written for all three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available in usable form? | C-AVAILABILITY | data statement |
| P-2 | Do reported quantities carry uncertainties, carried into Pr and λ? | C-UNCERTAINTY | Table I, Fig. 7 |
| P-3 | Is there a control in which upstream swimming should be absent (passive droplet, no flow)? | C-CONTROLS | Sec. III.B |
| P-4 | Is each processing step (tracking, P(φ), VACF fit, β fit) described? | C-PROCESSING | Secs. II, III |
| P-5 | Do exceptional claims have evidence in proportion, and do conclusions match results? | C-EVIDENCE | abstract, Sec. IV |
| P-6 | Do values agree between text, figures and Table I, and can derived ones be recomputed? | C-CONSISTENCY | Table I, Figs. 7–10, S1 |
| P-7 | Are droplet and trial numbers stated, and the rule for choosing shown trajectories? | C-STATISTICS | Figs. 3–5, 8, 9 |
| P-8 | Is the record long compared with the persistence time extracted from it? | ad hoc; benchmark: Izzet et al. (persistence time from long-track statistics) [C-004] | τr, Table I |
| P-9 | Is the local flow at the droplet's position, not only the channel mean, used to scale flow strength? | ad hoc; benchmark: Zöttl and Stark (flow profile and position set the dynamics) [C-001]; Dwivedi et al. 2021 (droplets sediment; wall shear matters) [C-003] | λ, Fig. 7 |
| P-10 | Is droplet orientation distinguished from lab-frame velocity direction? | ad hoc; benchmark: Dey et al. [C-002] | P(φ) |
| P-11 | Are initial orientations recorded and outcomes tallied against them? | ad hoc; benchmark: Zöttl and Stark (outcome depends on initial condition) [C-001] | Sec. III.B |
| P-12 | Does the squirmer fit separate the droplet's surface slip from the imposed flow, with uncertainty and several droplets? | ad hoc; unverified judgement | Fig. 10 |

No core card was dropped.

## Part B: Reference triage

Record checks by identifier lookup (`verify_citations.py`); 15 records looked up, all matching, no notices reported.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [31] Zöttl & Stark 2012 | theory basis for wall departure and pusher/puller argument | Intro, Sec. III.F | matches | none | high |
| [24] Dey et al. 2022 | comparison; argument that wall hydrodynamics is not enough | Intro, Sec. III.F | matches | none | high |
| [29] Dwivedi et al. 2021 | prior droplet rheotaxis; nemato-elastic oscillations | Intro, III.F | matches | none | high |
| [34] Izzet et al. 2020 | persistence time vs surfactant | III.A | matches | none | medium |
| [11] Dwivedi et al. 2023 | Péclet explanation for PEO vs glycerol | III.C | matches | none | medium |
| [15] Dwivedi et al. 2025 | chemical repulsion from walls for pullers | III.F | not checked (no identifier in list; preprint arXiv:2404.13740 located) | — | medium |
| [38] Jing et al. 2020 | statement on bacterial transitions | III.D | matches | none | medium |
| [42] Uspal et al. 2015 | statement on Janus attractors | III.D | matches | none | medium |
| [25] Marcos et al. 2012 | mechanism of bacterial upstream rheotaxis | Intro | matches | none | medium |

Background, low priority: [1], [10], [12], [13], [22], [39], [43] record matches; [2]–[9], [14], [16]–[21], [23], [26]–[28], [30], [32], [33], [35]–[37], [40], [41], [44], [45] not checked.

Citation-list problems: [13] is the arXiv preprint of [34]; [23] and [27] are the same article. No placeholders.

Relevant work not cited: none added as a finding. (Peng and Brady, Phys. Rev. Fluids 5, 073102 (2020), treats upstream swimming of persistent particles in Poiseuille flow; only its record was confirmed here, so nothing rests on it.)
