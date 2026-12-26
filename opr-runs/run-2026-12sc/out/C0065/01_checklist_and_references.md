# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: flux-compensation measurement of the transfer function, model fitting of that function, and 3D inductance extraction. Ad hoc items were written for the last two. None was written for the compensation measurement, for which no benchmark source was opened.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the results available? | C-AVAILABILITY | all figures |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | fits, pp. 3–5 |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY | abstract, pp. 3–5 |
| P-4 | Can quoted numbers be recomputed? | C-CONSISTENCY | pp. 3–5 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–4 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | Fig. 2 inset, Fig. 3 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS | crosstalk methods |
| P-8 | Are expectations kept from shaping the data? | C-CONTROLS | fits |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS | crosstalk attribution |
| P-10 | Is evidence in proportion to each claim? | C-EVIDENCE | C-05, C-06, C-11 |
| P-11 | Does more than one line of evidence support headline claims? | C-EVIDENCE | headline claims |
| P-12 | Are conclusions matched to results? | C-EVIDENCE | abstract, conclusion |
| P-13 | Are values within established limits? | C-EVIDENCE | σ, Msq |
| P-14 | Is every processing step described? | C-PROCESSING | normalisation, offsets |
| P-15 | Are unprocessed data shown? | C-PROCESSING | Fig. 2 |
| P-16 | Do results survive processing choices? | C-PROCESSING | logistic fit |
| P-17 | Is the number of samples and unit of replication stated? | C-STATISTICS | B-group |
| P-18 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | σ, α, f′(0) |
| P-19 | Are analysis choices disclosed? | C-STATISTICS | fit ranges |
| P-20 | Does scatter fit the measurement? | C-STATISTICS | Fig. 2 |
| P-21 | Is each quantity given an uncertainty? | C-UNCERTAINTY | pp. 3–5 |
| P-22 | Are uncertainties propagated to derived values? | C-UNCERTAINTY | 10 % estimate |
| P-23 | Is calibration described? | C-UNCERTAINTY | currents |
| P-24 | Is the extractor validated at the size of coupling quoted? | ad hoc (benchmark: Tarasova et al., doi:10.3762/bjnano.17.8) | Fig. 4 |
| P-25 | Are screen truncation and mesh stated for screen-mediated coupling? | ad hoc (same benchmark) | Fig. 4 |
| P-26 | Is a fitted linear slope separated from crosstalk in σ? | ad hoc (same benchmark, its Eqs. 1–2) | Eq. (1) fits |
| P-27 | Are the logistic target and the fit's free parameters the same in theory and experiment? | ad hoc (benchmark: Eq. (3) of the paper; no outside source, unverified judgement) | rms comparison |

No core card was dropped.

## Part B: Reference triage

Record checks by Crossref bibliographic search or identifier. No correction or retraction was found on any record that was looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 31 (Tarasova 2026) | previous design, screen enlargement, simulation accuracy | pp. 2–5 | matches (doi:10.3762/bjnano.17.8) | high |
| 34 (Shuravin 2024) | Eqs. (1), (2), (4), (6); rms minimum | pp. 2–4 | matches (doi:10.1134/s0021364024603427) | high |
| 33 (Ionin 2023) | first prototype, f′(0) = 0.47, screen effect | pp. 2–4 | matches (doi:10.1134/s1063776123120191) | high |
| 22 (Soloviev 2018) | neuron concept, kT ln 2 | pp. 1–2 | matches (doi:10.1063/1.5042147) | medium |
| 39 (Ionin 2024) | reverse line; return currents | pp. 4 | matches (doi:10.83906/pss.2024.07.58963.25hh) | medium |
| 38 (Schegolev 2026) | similar curves | p. 3 | matches (doi:10.1103/y84t-zzch) | medium |
| 35 (Karelina 2026) | wxLL simulation and accuracy | p. 3 | matches (doi:10.1134/s1027451026701685) | medium |
| 41 (Razorenov 2025) | earlier crosstalk effect | p. 3 | matches (doi:10.3762/bjnano.16.85) | low |
| 3 (Schegolev 2016) | logistic target, simple circuit | pp. 1–2 | matches (doi:10.3762/bjnano.7.130) | medium |

Background, low priority, record not checked (no DOI or identifier given in the paper, or arXiv preprints used as general background): refs 1, 2, 4–21, 23–30, 32, 36, 37, 40, 42.

- Incomplete or placeholder citations: none seen. Ref. 7 has no volume ("Chip, 100220"). Ref. 42 spells an author "Bolg'ginov".
- Relevant uncited work: none named.
