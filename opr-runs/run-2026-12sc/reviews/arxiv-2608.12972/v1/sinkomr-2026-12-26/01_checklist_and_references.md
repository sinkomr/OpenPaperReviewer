# Phase 1: Checklist and references

## Part A: Checklist

Techniques: microwave reflectometry and power calibration; dispersive readout and quantum-jump monitoring; photon-detector characterisation (efficiency, dark counts, bandwidth, dead time); analytical absorption model. Ad hoc items are written for the last three.

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Data and code available or analysis reproducible? | whole |
| P-2 | C-CONSISTENCY | Same quantity has one value everywhere? | Figs. 2, 3, 7 |
| P-3 | C-CONSISTENCY | Derived numbers recomputable? | dark counts, T_eff, model |
| P-4 | C-CONSISTENCY | Figures show what the text says? | Figs. 2e, 3d |
| P-5 | C-CONTROLS | Control with effect absent (pump off, flux zero)? | dark counts |
| P-6 | C-CONTROLS | Ordinary alternatives tested? | backaction, dark counts |
| P-7 | C-EVIDENCE | Conclusions no stronger than results? | abstract, Sec. III |
| P-8 | C-EVIDENCE | Values compared with best earlier ones and limits? | significance |
| P-9 | C-PROCESSING | Filter, threshold, fit choices described and robust? | continuous mode |
| P-10 | C-STATISTICS | Number of shots, records, repeats stated; scatter consistent? | Figs. 2, 3 |
| P-11 | C-UNCERTAINTY | Uncertainties stated and propagated; calibration described? | all efficiencies |
| P-12 | ad hoc (benchmark C-003, Balembois et al.) | Dark counts split into qubit, pump-induced and input-photon parts by controls? | Sec. II B |
| P-13 | ad hoc (C-003) | Efficiency counted against all incoming photons, with duty cycle and dead time? | Secs. II B, C |
| P-14 | ad hoc (unverified judgement) | Time resolution (jitter) measured with timed pulses? | abstract |
| P-15 | ad hoc (C-005, Gambetta et al.) | Readout backaction (dephasing, ac-Stark shift) included for all driven levels? | App. E |

C-AVAILABILITY, -CONSISTENCY, -CONTROLS, -EVIDENCE, -PROCESSING, -STATISTICS, -UNCERTAINTY all applied. Dropped: the blinding/randomization item (bench measurement with an automated analysis) and the duplicated-panel item (no panels presented as separate measurements look alike).

## Part B: Reference triage

Record checks by DOI lookup (the paper prints no DOIs; identifiers were supplied by the reviewer and checked against the registry record).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [28] Balembois 2024 | method (cyclic protocol), Eq. (1) | Secs. I, II B | matches | none reported | high |
| [21] Haldar 2024 | background on QD detectors, bears on novelty | Sec. I | matches | none reported | high |
| [34] Aamir 2022 | basis of symmetry-selective coupling | Sec. II A | matches | none reported | medium |
| [41] Gambetta 2006 | basis of Eq. (6) | App. E | matches | none reported | medium |
| [40] Schuster 2005 | line shape, n̄ calibration | App. G | matches | none reported | medium |
| [29] Pallegoix 2026 | comparison literature | Sec. I | matches | none reported | medium |
| [20] Oppliger 2026 | QD detector background | Sec. I | matches | none reported | low |

Background, low priority, record matches: [15], [17], [18], [23]–[27], [31], [32], [36], [38], [42]. [22]: the identifier tried (doi:10.1103/PhysRevApplied.24.044074) has no registry record; the identifier was guessed by the reviewer, so this says nothing about the paper's entry (not checked). Not checked (no identifier in the list, background): [1]–[14], [16], [19], [30], [33], [35], [37], [39].

**Placeholder citations:** none found.

**Relevant work not cited:**
- Basset et al., arXiv:2511.17470 (v1 November 2025): continuous, time-resolved single microwave photon detector [C-001]. Expected because the paper claims to be the first.
- Koshino et al., arXiv:1509.05858: proposal for continuous itinerant-photon detection with a Λ-system qubit and a separate monitoring resonator [C-008].
