# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: waveguide-qubit wave-scattering power calibration; AC Stark shift sensing with a dispersive transmon; electromagnetic simulation of the feedline-to-resonator transfer function. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p. 13 |
| P-2 | Does each quantity have an uncertainty with stated origin? | C-UNCERTAINTY | Table 1 |
| P-3 | Are model-assumption and calibration uncertainties carried through to A_L? | C-UNCERTAINTY | pp. 5, 8 |
| P-4 | Is the room-temperature power reference calibrated and its uncertainty given? | C-UNCERTAINTY | SM A |
| P-5 | Is there an independent reference measurement of the attenuation (a control)? | C-CONTROLS | Sec. 5 |
| P-6 | Are ordinary alternatives for disagreement tested by measurement? | C-CONTROLS | p. 11 |
| P-7 | Were analysis choices protected against knowing the expected value? | C-CONTROLS | Sec. 5 |
| P-8 | Are all processing steps (normalisation, fits, averaging) described? | C-PROCESSING | pp. 5, 8, 10 |
| P-9 | Do results survive other reasonable processing choices? | C-PROCESSING | pp. 10-11 |
| P-10 | Is the evidence in proportion to the claims, with independent lines? | C-EVIDENCE | abstract, p. 12 |
| P-11 | Are any values beyond physical limits? | C-EVIDENCE | A_L at 8 GHz |
| P-12 | Same samples and values everywhere? | C-CONSISTENCY | whole paper |
| P-13 | Can quoted numbers be recomputed? | C-CONSISTENCY | Table 1, pp. 10-11 |
| P-14 | Do figures show what the text says, with consistent axes and matching fit curves? | C-CONSISTENCY | Figs. 2, 4, B3, B4, C3 |
| P-15 | Do separate panels show separate data and curves? | C-CONSISTENCY | Figs. B3, B4 |
| P-16 | Is the number of independent units stated behind each result? | C-STATISTICS | set means |
| P-17 | Is the scatter consistent with the quoted uncertainties? | C-STATISTICS | Table 1 |
| P-18 | Is the radiative fraction Γ1,rad/Γ1 established, given that power depends on it? | ad hoc (benchmark [18], C-003, compares several qubits; the dependence itself follows from the paper's Eq. 6) | Sec. 3, SM B |
| P-19 | Are several sensors at one reference plane compared and found consistent? | ad hoc (benchmark [18], C-003) | Table 1 |
| P-20 | Is the on-chip amplitude from the AC Stark shift validated against a known frequency or amplitude dependence? | ad hoc (benchmark [19], C-004) | Sec. 4 |
| P-21 | Is the simulated transfer function checked against a measured resonator frequency, linewidth or second method? | ad hoc (unverified judgement) | SM C.3 |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [16] Gaydamachenko 2025 | support for Y-factor statement; TWPA | pp. 2, 13, SM A | matches (arXiv:2503.02489) | none found | medium |
| [17] Astafiev 2010 | method basis; power-range statement | pp. 2, 3 | matches (arXiv:1002.4944) | none found | medium |
| [18] Hönigl-Decrinis 2020 | theoretical and method basis of LP sensing | pp. 2, 3, 5, 9 | matches apart from preprint year (arXiv:1905.05104) | none found | high |
| [19] Schneider 2018 | basis of HP method; prior-work statement | pp. 2, 6, 7 | matches (arXiv:1801.05144) | none found | high |
| [20] Kristen 2020 | prior-work statement | pp. 2, 6 | matches apart from preprint year (arXiv:1908.09556) | none found | high |
| [21] Kannan 2023 | relation Ω-P; agreement of LP qubits | pp. 5, 9 | matches apart from preprint year (arXiv:2203.01430) | none found | medium |

Notices were looked for only through the arXiv records returned by the lookup; journal notice pages were not opened.

Background, low priority, not checked (no identifier given): [1]-[15], [22]-[34].

- Incomplete or placeholder citations: none found. [5] has no venue or identifier.
- Uncited work a reader would expect: none named; the search made was not exhaustive.
