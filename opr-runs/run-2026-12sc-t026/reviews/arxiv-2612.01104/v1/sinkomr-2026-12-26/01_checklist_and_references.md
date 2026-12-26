# Phase 1: Checklist and reference triage

## A. Checklist

Techniques behind the headline: SNSPD readout circuit design and simulation; count-rate-dependent bias and efficiency measurements; timing jitter; autocorrelation recovery. Ad hoc items were written for all four.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to repeat? | C-AVAILABILITY | all |
| P-2 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Figs. 3-6 |
| P-3 | Are the efficiency and flux calibrations described? | C-UNCERTAINTY | Figs. 3b, 4, 6 |
| P-4 | Is there a comparison in which the effect should be absent? | C-CONTROLS | Figs. 4-6 |
| P-5 | Is each headline interpretation tested against ordinary alternatives by measurement? | C-CONTROLS | Secs. 3.2, 3.3 |
| P-6 | Are processing steps (fitting, thresholding, normalization) described? | C-PROCESSING | Figs. 3-6 |
| P-7 | Do abstract and conclusion match the results in strength? | C-EVIDENCE | abstract, Sec. 4 |
| P-8 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | headline claims |
| P-9 | Are values within established limits and consistent with estimates? | C-EVIDENCE | Figs. 3d, 6 |
| P-10 | Same devices and circuit values everywhere; numbers recomputable? | C-CONSISTENCY | Secs. 2, 3 |
| P-11 | Do figures show what the text says, and are separate measurements separate data? | C-CONSISTENCY | Figs. 2-6 |
| P-12 | Is the number of devices and repeats stated, and scatter consistent with the measurement? | C-STATISTICS | Figs. 3-6 |
| P-13 | Are the measured circuit values, including amplifier input impedance and coupling capacitor, given for every configuration compared? | ad hoc (circuit; benchmark C-002) | Figs. 3-5 |
| P-14 | Is the count-rate-dependent bias shift compared with the DC-offset model for AC-coupled readout? | ad hoc (high count rate; benchmark C-002) | Fig. 4 |
| P-15 | Is jitter compared at matched bias and threshold, with time-walk or baseline separated? | ad hoc (jitter; benchmark C-010) | Fig. 5 |
| P-16 | Is the recovery curve compared quantitatively with tau = L_k/R_L? | ad hoc (recovery; benchmark C-009) | Fig. 3d |

Dropped: C-CONTROLS item 2 (randomization and blinding); not meaningful for these bench measurements.

## B. Reference triage

Record check: `verify_citations.py` on the 29 references with identifiers (ref. [15] has none).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [18] Wang 2026 | mechanism for the jitter gain; source for baseline shifts | Secs. 1, 3.2 | matches (the DOI is split over a line break) | none reported | high |
| [25] Cahall 2018 | one of several supports for prior RL networks | Sec. 1 | matches | none reported | high (bears on novelty) |
| [20] Kerman 2013 | prior work on readout nonlinearity | Sec. 1 | matches | none reported | high |
| [14] Wollman 2024 | DC-coupled readout prior art | Sec. 1 | matches | none reported | medium |
| [27] Li 2024 | prior RL networks | Sec. 1 | matches | none reported | medium |
| [9] Stasi 2025 | prior RL networks | Sec. 1 | matches | none reported | medium |
| [24] Perrenoud 2021 | prior RL networks | Sec. 1 | matches | none reported | medium |
| [21] Zhao 2014 | prior improved readout | Sec. 1 | matches | none reported | medium |
| [17] Kerman 2006 | tau_e = L_k/R | Sec. 1 | mismatch: year cited 2005, record 2006 | none reported | medium |

Background, low priority: [1]-[8], [10], [12], [13], [16], [19], [22], [23], [26], [28]-[30] match their records; [11] DOI is not in the registry queried (it resolves to the Chinese DOI service); [15] has no identifier, not checked.

Incomplete citations: [15] (garbled page range). No placeholders.

Relevant work not cited: A. Mueller et al., Appl. Phys. Lett. 122, 044001 (2023), doi:10.1063/5.0129147, on count-rate-dependent jitter from pulse-shape variation and its software correction [C-010]. A reader would expect it beside the jitter-versus-rate result.
