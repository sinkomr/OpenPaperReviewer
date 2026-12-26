# Phase 1: checklist and reference triage

## Part A: checklist

Techniques: finite-element modelling; cryogenic microwave S-parameter measurement and calibration; time-gated delay-line analysis; spectrum-analyser transmission. Ad hoc items are written for the last three and the model. All seven core cards apply.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to repeat? | C-AVAILABILITY | VIII |
| P-2 | Are measured and derived quantities given with uncertainty and calibration? | C-UNCERTAINTY | Figs. 5-7 |
| P-3 | Is there a measurement in which the acoustic signal should be absent? | C-CONTROLS | Sec. V |
| P-4 | Is every processing step between raw data and figure described, and are raw data shown? | C-PROCESSING | Figs. 5-7 |
| P-5 | Is the evidence in proportion to each claim, and do conclusions match results? | C-EVIDENCE | Abstract, VI |
| P-6 | Do values agree across text, figures and abstract? | C-CONSISTENCY | all |
| P-7 | How many devices, and were choices (gate, thresholds) disclosed? | C-STATISTICS | Sec. V, App. B |
| P-8 | Are the S-parameters calibrated at the reference plane for both reflection and transmission, and passive (|S11|²+|S21|² ≤ 1)? Unverified judgement. | ad hoc | Fig. 5, App. A |
| P-9 | Is the drive power low enough for the nanowire to stay superconducting and linear? Benchmark: the paper's own I-V curve (unverified judgement beyond that). | ad hoc | Fig. 4c, App. B |
| P-10 | Is the acoustic delay separated from electromagnetic delay and reflections (second length, control device)? Unverified judgement. | ad hoc | Fig. 6 |
| P-11 | Does the model solve the coupled problem at one frequency with a matched phase velocity? Unverified judgement. | ad hoc | Sec. III |

## Part B: reference triage

Records were checked with `verify_citations.py`; all identifiers resolved. The flagged "mismatches" came from the abbreviated text submitted to the script (no year or first author). [18] is the 1993 journal paper (doi:10.1109/58.248204), matching the reference list.

| Ref | Role | Cited at | Record | Notices | Priority |
|---|---|---|---|---|---|
| [15] McCaughan et al., patent application | prior proposal of the concept | Sec. I | not checked by identifier | - | high |
| [17] Santavicca 2016 | kinetic inductance slows the EM wave | II.A | matches | none | high |
| [22] Guida and Ghosh 2024 | mode assignment and dispersion | II.B, V | matches | none | high |
| [19] Tabrizian 2009 | phonon-loss argument | II.A | matches | none | medium |
| [25] Colombo 2022 | explanation of simulated frequency shift | III | matches | none | medium |
| [27] Zhao 2017 | Klopfenstein taper | IV | matches | erratum doi:10.1038/nphoton.2017.158 | medium |
| [28] Zhu 2019 | taper raises SNR | IV | matches | correction doi:10.1063/1.5110497 | medium |
| [18] Da Cunha and Adler 1993 | split-finger configuration | II.A | matches | none | low |
| [30] Rytting, course notes | error model | App. A | not checked | - | low (the algebra is checked directly) |

Background, low priority, records matching or without an identifier: [1]-[14], [16], [20], [21], [23], [24], [26], [29].

Incomplete citations: none.

Relevant uncited work: none named with confidence. (Two older patents seen only as search snippets were dropped in Phase 7; they remain in the citations table as removed.)
