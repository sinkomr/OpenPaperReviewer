# Phase 1: Checklist and reference triage

## Part A: Checklist
| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Sec. 3.3, Fig. S4 |
| P-3 | Are samples, values and conditions consistent everywhere? | C-CONSISTENCY 1 | all |
| P-4 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | Sec. 3 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2–5, S1, S6 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 4, 5, S6 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Fig. S5 |
| P-8 | Was anything done against expectation bias? | C-CONTROLS 2 | analysis choices |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | CaO deviation, inhibition |
| P-10 | Do independent methods support headline claims? | C-EVIDENCE 2 | FTIR vs TG |
| P-11 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract, Sec. 5 |
| P-12 | Do values exceed established limits? | C-EVIDENCE 4 | hydration numbers |
| P-13 | Is every processing step described? | C-PROCESSING 1 | band areas, TG baselines |
| P-14 | Is unprocessed data shown? | C-PROCESSING 2 | spectra, TG |
| P-15 | Do results survive other processing choices? | C-PROCESSING 3 | integration range, axis scaling |
| P-16 | Is the number of independent samples stated? | C-STATISTICS 1 | every curve |
| P-17 | Are effect sizes with uncertainty used? | C-STATISTICS 2 | agreement claims |
| P-18 | Are selection and stopping choices disclosed? | C-STATISTICS 3 | representative runs |
| P-19 | Does scatter fit the measurement? | C-STATISTICS 4 | Figs. 4, 5 |
| P-20 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | Δm, x, pH2O |
| P-21 | Are uncertainties propagated? | C-UNCERTAINTY 2 | x(t) |
| P-22 | Is instrument calibration described? | C-UNCERTAINTY 3 | TG, humidity sensor |
| P-23 | Is absorbance response of transflection to loading checked (nonlinearity, standing wave)? | ad hoc; benchmark Mayerhöfer et al. 2020 (ref 24) | band areas |
| P-24 | Is agreement between FTIR and TG tested beyond a two-point rescaling? | ad hoc; unverified judgement | Fig. 4 |
| P-25 | Is the TG signal corrected or bounded for drift and gas-switching artefacts against its size (3–20 µg)? | ad hoc; unverified judgement | Figs. 4, S6 |

Ad hoc items cover transflection FTIR and micro-gram TG. C-EVIDENCE 1 (tier-3 strength) dropped: no tier-3 claim.

## Part B: Reference triage
Record check by `verify_citations.py` with identifiers supplied by the reviewer (the paper gives none).

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 22 Ullrich 2026 | support: integral areas suffice | Intro, Sec. 4 | matches | none found | high |
| 24 Mayerhöfer 2020 | transflection nonlinearity | Intro, Sec. 4 | matches | none found | high |
| 23 Bassan 2013 | transflection artefacts | Intro | matches | none found | medium |
| 31 Tang 2019 | CaSO4 water insertion | Sec. 3.2 | matches | none found | high |
| 30 Toyoura 2017 | La water channels | Sec. 3.2 | matches (10.1039/c7ta05714h) | none found | medium |
| 26 Hatada 2017 | amorphous intermediate, La as material | Intro, Sec. 3.1 | matches | none found | medium |
| 33 García 2024 | carbonate layer impedes hydration | Sec. 3.4 | matches | none found | high |
| 34 Song & Kim 1990 | same | Sec. 3.4 | matches | none found | high |
| 28, 29 | band assignments | Sec. 3.2 | 28 matches (10.1016/0020-0891(93)90117-p); 29 matches | none found | low |

Other references (background, low): 1–21, 25, 27, 32. Records matching by identifier: 1–5, 7, 9, 12–16, 18, 21, 32. Ref 3 carries a correction notice (doi:10.1039/d2me90023h); background only. Refs 6, 8, 17, 19, 25 were located by a Crossref title search (not compared field by field). Refs 10, 11, 20, 27: not checked.

Placeholder citations: none. No uncited work is named as missing.
