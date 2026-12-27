# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques used: PUND switching-current hysteresis on coplanar electrodes; SHM imaging of x-cut thin-film domains; ramp-rate scaling of coercive field. Ad hoc items were written for all three. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the headline results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat (integration windows, centring, E_C fits, SHM intensity analysis, power-law fit)? | C-AVAILABILITY, C-PROCESSING | pp.10–17 |
| P-3 | Are uncertainties stated and carried through (area, E = U/d, E_C, α)? | C-UNCERTAINTY | P_S, E_C, α |
| P-4 | Are instruments calibrated (shunt, voltage monitor, time response)? | C-UNCERTAINTY | p.10 |
| P-5 | Is there a comparison in which each claimed effect should be absent? | C-CONTROLS | geometry, ramp rate |
| P-6 | Are ordinary alternatives for each headline interpretation tested by measurement? | C-CONTROLS | internal field, buried domains, ramp law |
| P-7 | Were measurement order and analysis choices protected against expectation? | C-CONTROLS | all loops |
| P-8 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Does more than one independent measurement support each headline? | C-EVIDENCE | P_S, buried domains |
| P-10 | Does any value lie beyond established limits or the measurement's own limits? | C-EVIDENCE | Fig. 9b |
| P-11 | Same values and samples everywhere; numbers recomputable; figures and table match text? | C-CONSISTENCY | Table I, Figs. 7, 9 |
| P-12 | Do separately labelled panels show separate data? | C-CONSISTENCY | Figs. 5–9 (Fig. 5a is replotted in Figs. 6, 9b, which the paper states or implies) |
| P-13 | Is the number of devices stated and is scatter between devices measured? | C-STATISTICS | all E_C comparisons |
| P-14 | Are analysis choices and exclusions disclosed; does scatter fit the measurement? | C-STATISTICS | loops, fits |
| P-15 | Are processed curves shown next to raw data, and do features survive processing choices? | C-PROCESSING | Figs. 4, 5, 9 |
| P-16 | PUND: could a closed or open loop come from non-switching currents (leakage, injected or polarity-dependent conduction) that the U and D pulses do not cancel? | ad hoc; benchmark C-012 (Scott, leakage can mimic hysteresis) | Figs. 4, 5 |
| P-17 | PUND: is switching complete within the pulse, so that E_C is independent of the pulse amplitude? | ad hoc; unverified judgement | Fig. 9b |
| P-18 | Ramp-rate comparison: are waiting time and poling history controlled between measurements? | ad hoc; benchmark C-001 (Koppitz, abstract) | Fig. 9 |
| P-19 | SHM: is the depth contrast normalised to a reference and is its ambiguity (f versus 1−f) resolved? | ad hoc; benchmark C-002 (Rüsing) | Fig. 6 |

## Part B: Reference triage

Record checks by `scripts/verify_citations.py` on references with a DOI. Extraction artefacts (hyphens lost at line breaks in the DOIs of refs. 10, 32, 82) were corrected by hand and are not errors in the paper.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 107 Koppitz 2025 | bulk ramp-rate data in the power law; bulk coercive fields; waiting time | pp.6, 8–11, 16–19 | matches (OpenAlex) | none seen | high |
| 70 Nagy & Reano 2020 | only prior TFLN hysteresis study | pp.4, 17 | matches (OpenAlex) | none seen | high |
| 67 Rüsing 2019 | SHM depth contrast, basis of buried domains and area | pp.4, 10, 14 | matches | none | high |
| 115, 117, 118 | range α = 0.1–0.3 "for congruent bulk LN"; Eq. 12 | pp.9, 17 | match | none | high |
| 93 Hurtado 2025 | related switching study | p.4 | matches (OpenAlex) | none seen | medium |
| 121 Hu 2003 | P_S benchmark | p.11 | matches (OpenAlex) | none seen | medium |
| 122 Marchesano 2015 | P_S benchmark | p.11 | matches (OpenAlex) | none seen | medium |
| 54 Ishizuki 2003 | bulk 4.5 kV/mm | pp.2, 10, 19 | matches | none | medium |
| 80 Chen 2024, 19 Zhao 2019 | field decay with depth "≤1 kV/mm" | pp.9, 10, 19 | match | none | medium |
| 63, 75 | recipes below the fitted curve | p.18 | 63 matches; 75 not checked (no DOI) | none seen | medium |
| 61, 62 | long-pulse poling as support for dynamics | p.18 | 62 matches; 61 matches by title (OpenAlex) | none seen | medium |
| 45 Bocchini 2025 | bulk P_S and coercive field | pp.11, 19 | not checked (no DOI) | — | medium |

Other references were treated as background, low priority. Records checked by DOI for them: all resolve except 9 (lookup failed). Ref. 8 carries a correction notice (doi:10.1038/s42254-025-00858-w); only background statements lean on it. References without a DOI in the list were mostly not checked.

Incomplete or placeholder citations: none seen.

Relevant work not cited: none named.
