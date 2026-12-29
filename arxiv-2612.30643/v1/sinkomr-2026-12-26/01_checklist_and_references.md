# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: temperature-dependent VSM magnetometry (ad hoc items), AFM roughness (ad hoc), magnetron-sputtered ultrathin multilayers (ad hoc), atomistic spin simulation (one ad hoc item). No core card was dropped whole. Core items not applicable: expectation protection (blinding) is kept but judged in context.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available or their absence explained? | C-AVAILABILITY | whole paper |
| P-2 | Is analysis (TComp extraction, decomposition) described well enough to repeat? | C-AVAILABILITY | p. 8, 18 |
| P-3 | Same samples and values everywhere; data for every sample listed? | C-CONSISTENCY | p. 7-8, Figs. 4, 5, S2, S3 |
| P-4 | Can derived numbers and agreement statements be recomputed? | C-CONSISTENCY | Fig. 4, text p. 11 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-5, S |
| P-6 | Do separate measurements show different data? | C-CONSISTENCY | Figs. 2, S1a |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | buffer series |
| P-8 | Are ordinary alternatives tested by measurement (oxidation, dead layers, composition drift)? | C-CONTROLS | p. 11-13 |
| P-9 | Were analysis choices fixed or blind? | C-CONTROLS | p. 8 |
| P-10 | Evidence proportional to tier; independent lines per headline claim? | C-EVIDENCE | headline claims |
| P-11 | Do conclusions match results in strength? | C-EVIDENCE | Abstract, p. 12-13 |
| P-12 | Any value beyond a measurable or established limit? | C-EVIDENCE | TComp up to 400 K |
| P-13 | Processing steps described; raw data shown; robust to choices? | C-PROCESSING | background subtraction, decomposition |
| P-14 | Number of independent samples; unit of replication | C-STATISTICS | both series |
| P-15 | Effect sizes with uncertainties; choices of representative data disclosed | C-STATISTICS | Figs. 2, 5 |
| P-16 | Uncertainty stated, propagated, instruments calibrated | C-UNCERTAINTY | TComp, RMS |
| P-17 | Are substrate background and spurious small moments controlled for moments of order 1e-5 emu? | ad hoc (benchmark: García et al. 2009, C-017) | p. 8 |
| P-18 | Is the TComp criterion applied the same way to all samples and validated by the sign change? | ad hoc (unverified judgement) | p. 10, 18 |
| P-19 | Is the roughness measured on the interfaces that matter, with stated scan size and tip, or by XRR/TEM? | ad hoc (unverified judgement) | p. 8-9 |
| P-20 | Are deposited amounts and Tb oxidation verified (XRR, RBS/EDS, depth profile)? | ad hoc (benchmark: Kiphart et al., C-009, on selective Tb oxidation) | p. 7-8 |
| P-21 | Do the simulated composition, period and parameters represent the samples? | ad hoc (unverified judgement) | SI |

## Part B: Reference triage

Record check: `verify_citations.py` on all 28 references with DOIs found through Crossref (the paper prints none): 28 of 28 match; no correction or retraction was reported by the script.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [15] Verbeno 2023 | basis of the method; Ms unchanged; Cu buffers | p. 7-9 | high |
| [28] Avilés-Félix 2021 | support for mixing raising TComp; simulation parameters | p. 13 | high |
| [20] Frąckowiak 2018 | alloy-like behaviour; Au spacer; coercivity divergence | p. 11-12 | high |
| [11] Zhang 2022 | two-step loops and decomposition | p. 10-13 | high |
| [23] Ertl 1992 | interface-region ordering; alloy-like structure | p. 11-12 | medium |
| [6] Suzuki 2023 | thickness dependence, dead layer | p. 6, 11 | medium |
| [25] Heigl 2021 | intermixing, annealing | p. 12-13 | medium |
| [27] Kiphart 2025 | irradiation-induced oxidation; reason for no TEM | p. 12-13 | medium |
| [26] Rodriguez 2026 | interfaces, tilted anisotropy | p. 12 | medium |
| [8] Hunt 2025, [9] Frąckowiak 2021 | ion treatment shifts TComp | p. 6 | medium |
| [5], [14] Avilés-Félix 2019, 2020 | tuning, annealing | p. 6, 13 | medium |
| [24] Tang 2015 | Ta spacer decoupling | p. 11 | low |
| [12] Al-Qawasmeh 2022, [4] Binder 2006 | roughness sensitivity; compensation signature | p. 6, 11 | low |

Background, low priority, records match: [1], [2], [3], [7], [10], [13], [16], [17], [18], [19], [21], [22].

Incomplete or placeholder citations: none. Uncited work: none that the review can name from a source opened in this run.
