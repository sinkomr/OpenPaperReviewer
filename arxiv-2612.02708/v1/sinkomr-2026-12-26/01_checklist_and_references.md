# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: polarized optical microscopy (POM) with video tracking of defects; conoscopic tilt measurement; hybrid lattice Boltzmann simulation with simulated POM. Ad hoc items were written for all three. No user concerns (standard review). No core card was dropped.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data, and are code, available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given and carried through, and calibrations described? | C-UNCERTAINTY | tilt, dimensions, velocities |
| P-3 | Is there a comparison where the claimed effect (tilt, splay/bend pairing) is absent? | C-CONTROLS | tilt, dynamics |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | boojum, stable line |
| P-5 | Are processing steps described (contrast, position tracking, isosurface thresholds)? | C-PROCESSING | Figs. 1–3 |
| P-6 | Does more than one independent line support each headline claim? | C-EVIDENCE | all |
| P-7 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, p. 6 |
| P-8 | Do dimensions, conditions and descriptions agree everywhere? | C-CONSISTENCY | pp. 2–6 |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–3 |
| P-10 | Are numbers of wells and events stated, and the choice of examples? | C-STATISTICS | states, dynamics |
| P-11 | POM: are director statements tested by several polarizer angles, and are point or line defects separated from inclusions? (benchmark: Miller et al. 2013, C-001) | ad hoc | Figs. 1, 2 |
| P-12 | Conoscopy: are images shown, and is the model relating cross shift to surface tilt given, for the same surface treatment as the wells? (unverified judgement) | ad hoc | pp. 3, 7 |
| P-13 | Simulation: do box aspect ratio, length and time units, anchoring extrapolation length and initial conditions match the experiment and permit reproduction? (unverified judgement) | ad hoc | Table I |
| P-14 | Defect dynamics: is the sign of each end point defined independently of its speed, and compared with known backflow asymmetry? (benchmark: Blanc et al. 2005, C-002) | ad hoc | Fig. 3a–d |

## Part B: Reference triage

The paper's reference list gives no identifiers; identifiers used for the record check were supplied by the reviewer and checked with verify_citations.py.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [39] Pawale 2023 | comparison (end-point dynamics) | p. 5 | matches | none reported | high |
| [51] Blanc 2005 | comparison | p. 5 | matches | none reported | high |
| [52] Krommydas 2023 | comparison | p. 5 | matches | none reported | medium |
| [53] Vromans 2016 | comparison | p. 5 | matches | none reported | medium |
| [54] Missaoui 2020 | comparison | p. 5 | matches | none reported | medium |
| [59] Fournier & Galatola 2005 | basis of anchoring energy | p. 7 | matches as doi:10.1209/epl/i2005-10253-5 (to be confirmed in Phase 7) | none seen | high |
| [48] Schimming & Viñals 2022 | basis of defect tensor | p. 8 | matches | none reported | medium |
| [47] Liu 2013 | basis of boojum identification | p. 3 | matches | none reported | medium |
| [43] Miller 2013 | DMOAP homeotropic anchoring; sensing | pp. 3, 6 | matches | none reported | medium |
| [12], [31], [32], [42] | anchoring at solid, water and air interfaces | p. 3 | match | none reported | low (textbook-level usage) |
| [3], [35], [55] | sensing implications | p. 6 | [3] matches; [35], [55] not checked (no identifier) | — | low |

Background, record checked and matching: [8], [11], [18], [30], [34], [62]. Other references: not checked (no identifier in the paper). [38]: the identifier first tried by the reviewer was wrong; the work was located as arXiv:2109.10318; background.

Incomplete or placeholder citations: none seen in the text.

Relevant work not cited: none named.
