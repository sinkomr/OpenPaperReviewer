# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Image-duplication item of C-CONSISTENCY kept for plots; no micrograph comparisons apply. Control and blinding items are read for a device study.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (CIM, HDC, energy) described enough to repeat? | C-AVAILABILITY | pp. 10–12 |
| P-3 | Do values and conditions agree across abstract, text, captions, table? | C-CONSISTENCY | all |
| P-4 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY | pp. 7, 12 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3–9 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 3–9 |
| P-7 | Are there control comparisons for the temperature and wake-up effects? | C-CONTROLS | Figs. 5, 7–9 |
| P-8 | Are ordinary alternatives tested? | C-CONTROLS | interpretations |
| P-9 | Is evidence in proportion to each claim; are conclusions matched to results? | C-EVIDENCE | abstract, conclusion |
| P-10 | Are headline results supported by independent lines of evidence? | C-EVIDENCE | CIM, HDC |
| P-11 | Are all processing steps described and raw data shown? | C-PROCESSING | PUND, fits, Monte Carlo |
| P-12 | Are device count and unit of replication stated? | C-STATISTICS | all |
| P-13 | Is the scatter consistent with the number of samples? | C-STATISTICS | Figs. 4a, 9a |
| P-14 | Do reported quantities carry uncertainties and calibration? | C-UNCERTAINTY | all |
| P-15 | Is ferroelectric switching separated from leakage and linear response? | ad hoc (PUND); unverified judgement | pp. 4–6 |
| P-16 | Are endurance stress and read conditions consistent, on stated devices, without recovery or leakage artefacts? | ad hoc (endurance); unverified judgement | Fig. 7 |
| P-17 | Does retention extend to the quoted time, with state and read defined? | ad hoc (retention); unverified judgement | Fig. 6a |
| P-18 | Is the capacitive weight measured per state, at the read voltage, non-destructively? | ad hoc (capacitive CIM), benchmark: ref. [10] | Figs. 6b, 8 |
| P-19 | Is the software (error-free) baseline accuracy given beside the device result? | ad hoc (HDC), benchmark: ref. [10] | Fig. 9c |
| P-20 | Do energy figures follow from device charge and capacitance, with peripherals stated? | ad hoc (energy), benchmark: ref. [10] | p. 12 |

Techniques with ad hoc items: PUND, endurance, retention, capacitive CIM simulation, HDC error injection, energy estimate.

## Part B: Reference triage

Records were checked with `verify_citations.py` on the references that have an identifier (Crossref, DataCite/arXiv).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] | background and Table I row | pp. 2, 3 | matches | none found | low |
| [6] | benchmark (PCM row) | pp. 2, 3 | matches | none found | high |
| [7] | comparison; support for degradation of Fe-based cryo HDC | pp. 2, 3, 6 | matches | none found | high |
| [8] | device stack and properties | p. 4 | matches | none found | high |
| [9] | switching speed | p. 6 | matches (venue listed as the 11th ESTC, cited as 12th) | none found | medium |
| [10] | definition of precision metrics; method | p. 10 | matches | none found | high |
| [13] | benchmark | p. 3 | matches | none found | medium |
| [14] | benchmark | p. 3 | matches | none found | medium |
| [15] | benchmark | p. 3 | matches | none found | medium |
| [17] | prior model and prediction confirmed | p. 6 | matches | none found | medium |
| [18] | prior cryogenic improvement | p. 9 | matches | none found | low |
| [20] | fatigue mechanism | p. 9 | matches | none found | medium |

Background, low priority: [1], [2], [4], [5], [11], [12], [16], [19]. Records of [1], [2], [4], [12], [19] match; [5] and [16] were found by title search (doi:10.1109/edtm65772.2026.11497528, doi:10.1109/iscas51556.2021.9401756); [11] is a dataset entry without an identifier, not checked. [4] appears at the Great Lakes Symposium on VLSI 2026 and is cited as "VLSI 2026".

Incomplete citations: [1] is printed without its opening bracket; [11] gives no venue.

Relevant work not cited: none named.
