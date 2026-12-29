# Checklist and reference triage

## Part A: Checklist

Core cards applied: availability, uncertainty, controls, processing, evidence, consistency, statistics. Dropped items: blinding/randomization (not meaningful for gate-swept transport); effect-size versus significance thresholds (no hypothesis tests are used).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do contrasts, periods and fluxes carry uncertainties that follow from their inputs? | C-UNCERTAINTY | p. 3, 6 |
| P-3 | Is there a control in which the nonlocal effect should be absent? | C-CONTROLS | Secs. II-III |
| P-4 | Is each ordinary alternative to the parity reading tested by measurement? | C-CONTROLS | Sec. IV |
| P-5 | Are processing steps (normalization, contrast, masking) described? | C-PROCESSING | Figs. 3, 4, S3 |
| P-6 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, conclusions |
| P-7 | Do numbers agree between text, figures and formulae, and can they be recomputed? | C-CONSISTENCY | Figs. 2-4, S3, Methods |
| P-8 | Do separate panels show separate data, and is reuse stated? | C-CONSISTENCY | Fig. S1 |
| P-9 | Are number of devices, sweeps and gate regions stated, and the choice of shown regions explained? | C-STATISTICS | whole paper |
| P-10 | Flux-biased loop: is the period calibrated against Φ0 reproducibly for each device? (benchmark: geometry and flux quantization, the paper's own Eqs.) | ad hoc: phase biasing | Methods B |
| P-11 | Zero-bias conductance as Josephson proxy: is the phase-diffusion regime shown, e.g. by fitting I-V curves to extract Ic? (benchmark: Jørgensen et al., ref [20]) | ad hoc: phase-diffusion transport | Supp. II |
| P-12 | Switching current: are statistics given and is Isw distinguished from Ic? (benchmark: ref [45], appendix on Isw versus Ic) | ad hoc: switching current | Supp. IV |
| P-13 | Parity assignment: are the charge state and ground-state parity identified independently of the signal interpreted (Coulomb diamonds, subgap spectroscopy, stability diagram)? (benchmark: ref [20]) | ad hoc: quantum-dot junctions | Sec. IV |
| P-14 | Does the model's regime (U, Γ, Δ) match what is known about each device? (benchmark: ref [45]) | ad hoc: modelling | Sec. IV, Methods C |

Techniques with ad hoc items: phase biasing with a flux line, zero-bias-conductance detection, switching-current measurement, quantum-dot parity assignment, effective double-dot modelling.

## Part B: Reference triage

Record check: all 57 references were looked up with `scripts/verify_citations.py` (PDF hyperlinks supply 55 DOIs; refs [30] and [51] were given DOIs by hand). All 57 resolve with matching first author and year. One notice: ref [9] has an erratum (doi:10.1038/nature12934); only background introduction statements lean on [9].

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [45] Annabi 2024 | device method, supercurrent magnitude, quantum-dot behaviour of device B, fabrication | pp. 2, 3, 6, 11 | matches | high |
| [20] Jørgensen 2007 | basis of zero-bias-conductance detection; 0-π | pp. 1, 2, 11 | matches | high |
| [39] Pillet 2019 | basis of nonlocal effect | p. 2, 3 | matches | high |
| [41] Pillet 2023 | basis of detection through Ic(δR) | p. 2 | matches | medium |
| [42]-[44] Matsuo 2022, 2023; Haxell 2023 | prior observations of nonlocal effect | pp. 1-3 | matches | medium |
| [49] Kocsis 2024 | stability diagram gives spectrum | p. 3 | matches | medium |
| [50] Kürtössy 2026 | same | p. 3 | matches | low |
| [24], [33] | model basis | p. 5 | matches | low (model checked directly here) |

Background, low priority, records match: [1]-[8], [10]-[19], [21]-[23], [25]-[32], [34]-[38], [40], [46]-[48], [51]-[57]; [9] matches and carries an erratum.

Placeholder citations: none. Uncited work: none that the findings depend on.
