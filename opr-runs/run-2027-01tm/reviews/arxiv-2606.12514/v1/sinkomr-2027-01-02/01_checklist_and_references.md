# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: temperature-modulated inductive dHvA; Lifshitz–Kosevich (LK) analysis of harmonics in field and temperature; FFT filtering and inverse FFT (IFFT) of single peaks. Ad hoc items are written for all three. Core card C-CONTROLS §2 (randomization, blinding) is dropped: it does not apply to a single-sample instrument demonstration.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis code available or described well enough to repeat? | C-AVAILABILITY | Data statement; IFFT and fits |
| P-2 | Does each quantity carry an uncertainty with its origin, carried into derived values? | C-UNCERTAINTY | Masses, ΔT, T0 |
| P-3 | Are thermometer, heater and ΔT calibrated, including in field? | C-UNCERTAINTY | Setup; Figs. 3, 4 |
| P-4 | Is there a control in which the claimed selectivity should be absent, e.g. conventional dHvA on the same crystal? | C-CONTROLS §1 | Abstract; Conclusion |
| P-5 | Is each alternative explanation tested by measurement or analysis? | C-CONTROLS §3 | Harmonics; field dependence |
| P-6 | Is each processing step described with parameters, and do features survive other choices? | C-PROCESSING | Windows; IFFT |
| P-7 | Is the evidence in proportion, and do conclusions match results? | C-EVIDENCE §1–3 | Abstract; Conclusion |
| P-8 | Do quoted values lie within established limits and agree with earlier reports? | C-EVIDENCE §4 | Masses; frequencies |
| P-9 | Are the same sample and values used everywhere? | C-CONSISTENCY §1 | Whole paper |
| P-10 | Can quoted numbers be recomputed from the paper's inputs? | C-CONSISTENCY §2 | Masses, percentages |
| P-11 | Do figures show what the text says? | C-CONSISTENCY §3 | Figs. 1, 3, 4 |
| P-12 | Do panels presented as separate measurements show different data? | C-CONSISTENCY §4 | Fig. 4 |
| P-13 | Are the number of samples and repeats stated? | C-STATISTICS §1–3 | Methods |
| P-14 | Is the scatter consistent with the measurement noise, with calculated curves marked? | C-STATISTICS §4 | Fig. 4(e,f) |
| P-15 | Do field and temperature maxima of each component agree with the LK expression including Dingle damping (exp(−p λ m T_D/B))? | ad hoc; benchmark: LK form as written in Pavlosiuk et al., PRB 105, 075141 (2022), Eq. 1 | Fig. 4(e,f) |
| P-16 | Is magnetic interaction (Shoenberg effect) excluded before harmonics are treated as orbits of mass p m*? | ad hoc; benchmark: same source | Harmonics |
| P-17 | Is the derivative-of-LK temperature dependence fitted over the full range, with the fit shown? | ad hoc; benchmark: Mercure et al., PRB 81, 235103 (2010), Fig. 3 | Fig. 4(f) |
| P-18 | Are filtered envelopes free of distortion at the ends of the field record? | ad hoc; unverified judgement, tested numerically in this review | Fig. 4(e) |
| P-19 | Does the heavy/light separation survive realistic Dingle damping and noise? | ad hoc; benchmark: Dingle temperatures in Matin et al., PRB 97, 205130 (2018) | SM III–IV |

## Part B: Reference triage

The reference list prints no DOIs or arXiv identifiers. DOIs were supplied by this review and checked with `verify_citations.py`.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [27] van Ruitenbeek 1987 | comparison (frequencies, β) | pp. 1, 3, 4 | matches | none reported | high |
| [28] Matin 2018 | comparison (frequencies) | pp. 1, 3 | matches | none reported | high |
| [29] Pavlosiuk 2022 | comparison (frequencies, β) | pp. 1, 3, 4 | matches | none reported | high |
| [36] Palacio Morales 2016 | prior derivative-of-LK technique | pp. 1, 5 | matches | none reported | high (bears on novelty) |
| [37] Mercure 2010 | prior derivative-of-LK technique | pp. 1, 5 | matches | none reported | high (bears on novelty) |
| [39] Oder and Maxwell 1965 | prior temperature modulation | p. 2 | matches (DOI 10.1016/0031-9163(65)90734-1, found by Crossref title search) | none seen | medium |
| [1] Shoenberg 1984 | theoretical basis | p. 2 | matches | none reported | medium (book, not opened) |
| [35] Huang 2021 | 3ω comparison | p. 5 | matches by Crossref title search (10.1063/5.0071939) | none seen | low |

Other references, background, low priority: [2]–[26], [30]–[34], [38], [40]–[43]. Those looked up ([4], [5], [13], [14], [22], [38], [41]–[43]) match their records; the rest were not checked.

**Incomplete citations:** none seen.

**Relevant work not cited:** none named.
