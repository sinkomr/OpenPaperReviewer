# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: SAW delay-line transmission with time gating (items written), SAW-driven FMR (items written), broadband FMR (covered by P-27 and core items), sputtered films (none written).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | p. 11 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | p. 6 |
| P-3 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | 4πMeff, fields, ΔS21 |
| P-4 | Are uncertainties carried through? | C-UNCERTAINTY 2 | Kittel comparison, ΔS21 |
| P-5 | Is calibration described? | C-UNCERTAINTY 3 | S21, field |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS 1 | bare LiNbO3; θ; lower harmonics |
| P-7 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | p. 7 |
| P-8 | Is every processing step described? | C-PROCESSING 1 | ΔS21, gate |
| P-9 | Is unprocessed data shown? | C-PROCESSING 2 | Figs. 3, 4 |
| P-10 | Do features survive other processing choices? | C-PROCESSING 3 | gate position |
| P-11 | Is the evidence strong enough for tier-3 claims? | C-EVIDENCE 1 | mechanism, novelty |
| P-12 | Is there more than one line of evidence? | C-EVIDENCE 2 | mechanism |
| P-13 | Do conclusions match results? | C-EVIDENCE 3 | pp. 9, 10 |
| P-14 | Does any value pass an established limit? | C-EVIDENCE 4 | S21 above 0 dB; gain |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY 1 | device dimensions |
| P-16 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | Kittel fields, transit time |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2, 4 |
| P-18 | Do separate panels show separate data, and agree? | C-CONSISTENCY 4 | Figs. 3, 4 |
| P-19 | Is the number of independent samples stated? | C-STATISTICS 1 | whole paper |
| P-20 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | ΔS21 |
| P-21 | Are analysis choices disclosed? | C-STATISTICS 3 | field windows, traces |
| P-22 | Does scatter fit the measurement? | C-STATISTICS 4 | Fig. 4 |
| P-23 | Does the time gate contain the acoustic transit for the stated path? Benchmark C-001, C-002 | ad hoc | p. 3 |
| P-24 | Does f × λ equal the SAW velocity of the cut? Benchmark C-003 | ad hoc | Fig. 1(b) |
| P-25 | Is the dependence on the angle between H and k shown, including angles where coupling vanishes? Benchmark C-001, C-004 | ad hoc | p. 3 |
| P-26 | Is the sign and size of the change reconciled with the absorption expected in SAW-driven FMR? Benchmark C-002, C-005 | ad hoc | p. 7 |
| P-27 | Does the SAW-FMR linewidth agree with the conventional FMR linewidth of the same film? Benchmark C-001 | ad hoc | Figs. 2(a), 4 |

Dropped: C-CONTROLS 2 (randomization and blinding), which does not plainly apply to an instrument sweep.

## Part B: Reference triage

Records were looked up with `verify_citations.py` and a Crossref title search.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [12] Zhao 2020 | prior work on the same effect; cited for spin pumping and in a range for the dB conversion | pp. 2, 6 | matches | none found | high |
| [2] Dreher 2012 | theoretical basis of SAW-driven FMR | p. 2 | matches | none found | high |
| [4] Gowtham 2016 | back-action of magnetization on the SAW | p. 2 | matches | none found | high |
| [28] Mosendz 2010 | one of four cited for 4πMeff = 6900 G | pp. 5, 6 | matches | none found | high |
| [5] Sasaki 2017 | SAW transmission in Ni/LiNbO3 | p. 2 | matches | none found | medium |
| [1], [3], [7] | SAW-driven FMR and spin pumping | p. 2 | match | none found | medium |
| [6], [9] Holanda 2018, 2021 | phonon pumping, phonon spin | p. 2 | match | none found | medium |
| [14] Streib 2018 | phonon pumping theory | p. 2 | matches | none found | medium |
| [16] Cunha 2015 | source of the Kittel equation and γ | p. 5 | matches (doi:10.1063/1.4921002) | none found | medium |
| [27] McCurrie 1967 | cited for 4πMeff | pp. 5, 6 | matches | none found | medium |
| [18], [20] | cited for angular-momentum transfer and Einstein–de Haas effect | p. 2 | match | none found | medium |

Background, low priority: [8], [10], [11], [13], [15], [21], [22], [23], [24], [26], [30] match; [19] not checked (registry refused the request). [25] differs in one title word: the record reads "…in thick Ni films" (doi:10.1063/1.326804), the paper "…in thin Ni films". [17] repeats [16] and [29] repeats [23].

Incomplete citations in the text: none. 

Relevant work not cited:

- Rovirola et al., arXiv:2312.15269: SAW transmission of Co and Ni on 128° LiNbO3 delay lines, the same film and substrate [C-004].
- Zhang et al., arXiv:2003.02519: pumping of SAWs by an externally driven magnet, the configuration where magnetization does supply energy to phonons [C-008].
