# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Techniques with ad hoc items: terminal electrical identification of a nonlinear branch; thermal bistability and load-line analysis; dynamic-model validation.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind main results available? | C-AVAILABILITY | p.44 |
| P-2 | Is analysis described well enough to repeat? | C-AVAILABILITY | §3-6 |
| P-3 | Are uncertainties stated on headline quantities? | C-UNCERTAINTY | §5, §6 |
| P-4 | Are they propagated into derived quantities? | C-UNCERTAINTY | §5.4, §6.2 |
| P-5 | Is channel calibration described? | C-UNCERTAINTY | §3.5 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | §5.6 |
| P-7 | Were analysis choices fixed before seeing data? | C-CONTROLS | §3.3, §5.6 |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | §5, §6.3 |
| P-9 | Is every processing step described? | C-PROCESSING | §3.5 |
| P-10 | Is unprocessed data shown for headline results? | C-PROCESSING | Figs 3-8 |
| P-11 | Do results survive processing choices? | C-PROCESSING | §6 |
| P-12 | Is evidence in proportion to each claim? | C-EVIDENCE | all |
| P-13 | Is more than one line of evidence offered? | C-EVIDENCE | §5 |
| P-14 | Do abstract and conclusion match the results? | C-EVIDENCE | pp.1, 33 |
| P-15 | Are values consistent across sections? | C-CONSISTENCY | all |
| P-16 | Can quoted numbers be recomputed? | C-CONSISTENCY | all |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Figs |
| P-18 | Do separate panels show separate data? | C-CONSISTENCY | Figs, B atlas |
| P-19 | Is the number of independent units stated? | C-STATISTICS | §5, §6 |
| P-20 | Are exclusions and selection rules disclosed? | C-STATISTICS | App. A |
| P-21 | Does the scatter fit the measurement? | C-STATISTICS | Figs 7, 10 |
| P-22 | Is the branch current well conditioned where it is a small difference? | ad hoc (terminal identification; unverified judgement) | §5.2, §7.5 |
| P-23 | Is the bistability boundary tested with outcomes on both sides near it? | ad hoc (load-line analysis; Gurevich and Mints) | §5.4 |
| P-24 | Is the thermal settling time shown to be short against the circuit time? | ad hoc (load-line analysis; Gurevich and Mints) | §5.4 |
| P-25 | Is the model tested on data not used to fit or choose it? | ad hoc (model validation; unverified judgement) | §5.5-5.6 |
| P-26 | Is the terminal inductance at short times equal to the slow inductance (coupled circuits)? | ad hoc (Marinozzi et al. 2015) | §6.3 |

No core item was dropped.

## Part B: Reference triage

Record check by `verify_citations.py` on refs [1]-[9]: all nine match; no notices reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [1] Gurevich, Mints 1987 | theoretical basis (bistability, load line) | §2 | matches | high |
| [2] Skocpol et al. 1974 | one of two supports, same | §2 | matches | medium |
| [3] Li et al. 2011 | retrapping term | §2, §7.2 | matches | medium |
| [4] Nguyen et al. 2025 | latching term | §2, §7.2 | matches | medium |
| [5] Dane et al. 2022 | latching term | §2, §7.2 | matches | medium |
| [6] Bottura 2014 | cryostability contrast | §2 | matches | low |
| [7] Balchandani et al. 2005 | PCS resistance vs heater power | §2 | matches | medium |
| [8] Li et al. 2019 | REBCO switch heater requirements | §2 | matches | medium |
| [9] Nandawadekar et al. 2021 | numbers (90 Ω, 12.5 Ω); closest prior art | §2 | matches | high |
| [10] Avasthi et al. 2022 | second support for the same numbers | §2 | not checked (INIS record only) | low |

- Placeholder or incomplete citations: none.
- Relevant work not cited: Marinozzi et al., Phys. Rev. ST Accel. Beams 18, 032401 (2015), on the change of a superconducting magnet's apparent inductance during fast transients; a reader of §6.3 would expect the coupled-current question to be addressed.
