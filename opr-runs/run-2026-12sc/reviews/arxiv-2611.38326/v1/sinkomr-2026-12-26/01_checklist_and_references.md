# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: SRF cavity Q0 measurement (ad hoc items), finite-element RF loss modelling, frozen-image levitation mechanics (ad hoc items), cavity-optomechanics estimates (ad hoc item). No user concerns. No core card dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and model inputs available? | C-AVAILABILITY | whole paper |
| P-2 | Does Q0 carry an uncertainty with stated components? | C-UNCERTAINTY | Fig. 1b |
| P-3 | Are power and coupling calibrations described? | C-UNCERTAINTY | p. 2–3 |
| P-4 | Are there reference or repeat measurements (cooldowns, couplings)? | C-CONTROLS | Fig. 1b |
| P-5 | Are processing and fitting steps described? | C-PROCESSING | decay fits |
| P-6 | Is each headline claim backed by evidence in proportion, measured or modelled? | C-EVIDENCE | abstract, summary |
| P-7 | Do values agree between text, equations and figures and recompute? | C-CONSISTENCY | p. 3–8 |
| P-8 | How many independent cavities and cooldowns support each value? | C-STATISTICS | Fig. 1b |
| P-9 | Is the coupling factor near unity, or its error propagated into Q0? | ad hoc; benchmark C-007 | A-01 |
| P-10 | Does the image model reproduce the textbook potential of a dipole above a superconductor? | ad hoc; benchmark C-006 | Eqs. (1)–(3), Fig. 3 |
| P-11 | Is the power absorbed by each element, and its heating, estimated? | ad hoc; unverified judgement (energy balance) | p. 6–8 |

## Part B: Reference triage

Record check: identifiers were looked up in Phase 4 for references opened and again in Phase 7. "Not checked" marks entries not looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [24] Takenaka | comparison (highest coaxial Q) | p. 8, p. 1 | matches | high |
| [25] Oriani | comparison | p. 8 | matches | high |
| [31] Bafia | source of α | p. 4 | matches | high |
| [32] Dhavale | source of Jc(B) | p. 3, p. 5 | matches | high |
| [40] Sass | validation of FEM method | p. 5 | matches | high |
| [42] Schmidt | comparison of g0/κ | p. 7 | matches | high |
| [9] Timberlake, [10] Wang | source of Qm = 10^4 | p. 1, p. 7 | matches | medium |
| [11] Gieseler, [12] Vinante | mechanical Q > 10^7, NV coupling | p. 1, p. 7 | matches | medium |
| [36] Hull, [37] Cansiz | basis of image model | p. 4–5 | not checked (no full text used) | medium |
| [38] Arsenault, [39] Grilli | basis of H–φ FEM | p. 5 | not checked | medium |

Background, low priority, not checked: [1]–[8], [13]–[23], [26]–[30], [33]–[35], [41], [43]–[51].

Incomplete citations: [30] is given only as "Tech. Rep. (2012)"; [27] has no page or article number.

Relevant work not cited: an error analysis of RF Q0 measurements at large coupling factor [C-007] would be expected beside A-01.
