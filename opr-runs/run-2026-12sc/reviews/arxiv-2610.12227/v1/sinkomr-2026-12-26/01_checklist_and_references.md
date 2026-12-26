# Checklist and reference triage

## A. Checklist

Techniques with ad hoc items: T1/Ramsey under optical illumination, single-shot readout, QP-density estimate from loss.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, and is power calibrated? | C-UNCERTAINTY | Figs. 2, 3; App. B |
| P-3 | Is there a control isolating the claimed design element? | C-CONTROLS | Al vs Nb |
| P-4 | Are alternatives to each interpretation tested by measurement? | C-CONTROLS | pp.3–5, App. F |
| P-5 | Are fits and processing described? | C-PROCESSING | Figs. 2d, 3, 7 |
| P-6 | Does evidence match claim size; do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-7 | Are values the same everywhere, and do derived numbers recompute? | C-CONSISTENCY | Tables I, II; App. D, E; Figs. 2a, 9a |
| P-8 | How many devices and repeats? | C-STATISTICS | all |
| P-9 | Do frequency shifts follow the stated power law, relative to a zero-power reference? Benchmark: McEwen et al., PRL 133, 240601 (2024), https://doi.org/10.1103/PhysRevLett.133.240601 | ad hoc | Fig. 2d |
| P-10 | Is the reference device's sensitivity comparable with published strongly gap-engineered devices, using an internal QP probe instead of absolute optical power? Benchmark: McEwen et al. (above) | ad hoc | Fig. 2 |
| P-11 | Is readout recalibrated as the resonator moves, so that SPAM errors reflect the qubit? Benchmark: Sank et al., PRL 117, 190503 (2016), https://doi.org/10.1103/PhysRevLett.117.190503 (background on readout-induced transitions; unverified judgement) | ad hoc | Fig. 3 |
| P-12 | Do QP-density and loss estimates follow from their equations at the measured Q? Benchmark: Gao et al., J. Low Temp. Phys. 151, 557 (2008), https://doi.org/10.1007/s10909-007-9688-z (unverified judgement) | ad hoc | Apps. C–E |

No core card dropped.

## B. Reference triage

Record check: all 49 records looked up through their DOIs with verify_citations.py. 46 match; refs 8 and 11 differ only in that the paper cites the collective "Google Quantum AI and Collaborators" where the registry lists a first author; ref 49 (Caltech thesis DOI) is not in the registry queried. Notice: ref 10 has a published correction (doi:10.1038/s41586-026-10559-8); it is background here.

| Ref | Role | Cited | Priority |
|---|---|---|---|
| 30 McEwen 2024 | basis of Al reference design; comparison; frequency independence; √P law | pp.2–3 | high |
| 29 Marchegiani 2022 | Δ(t) model | pp.2, 6 | medium |
| 32 Kurilovich 2026 | QP-induced phase errors remain with junction gap engineering | p.1 | medium |
| 37 de Visser 2011 | ms QP lifetime in Al | p.2 | medium |
| 38 Gupta 2004 | subgap states in thin Au on Nb | p.2 | medium |
| 39 Connolly 2024 | hot-QP mechanism; thermalised energy distribution | pp.3, 9 | medium |
| 31 Nho 2026 | Arrhenius law; thermalised distribution | p.9 | medium |
| 48 Serniak 2018 | thermalised distribution | p.9 | medium |
| 45 Benevides 2024 | pe and pulse-response consistency | pp.5, 11 | medium |
| 43 Li 2025 | similar readout-resonator response | p.5 | medium |
| 3 Bal 2024 | Au capping improves T1 | p.2 | medium |
| 35, 36 | ns QP relaxation in Nb | p.2 | medium |

Background, low priority (records as above): 1, 2, 4–28 (except as listed), 33, 34, 40–42, 44, 46, 47, 49.

Incomplete or placeholder citations: none found.

Uncited relevant work: Kerschbaum et al., "Assessing the Sensitivity of Niobium- and Tantalum-Based Superconducting Qubits to Infrared Radiation", https://arxiv.org/abs/2602.05806 — reports that the base-layer metal changes infrared-induced QP tunnelling; a reader would expect it when a base-metal change is part of the improvement.
