# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: relaxation and long-pulse calorimetry with magnetic-entropy extraction; magnetometry; capacitance dilatometry. Ad hoc items are written for all three. There are no user concerns.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY 2 | secs. II-IV |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY 1 | entropy, alpha, chi |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | Smag, gamma_mag |
| P-5 | Are the instruments' calibrations described? | C-UNCERTAINTY 3 | secs. II-IV |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | LaB6, GdB6 |
| P-7 | Were steps taken against expectation (choices fixed before the data)? | C-CONTROLS 2 | baseline tuning, theta |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | Discussion |
| P-9 | Is every processing step described? | C-PROCESSING 1 | pulses, Arrott, derivative |
| P-10 | Are unprocessed data shown? | C-PROCESSING 2 | Figs. 2, 3, 6 |
| P-11 | Do features survive reasonable processing and parameter choices? | C-PROCESSING 3 | baseline, theta |
| P-12 | Is the evidence for tier-3 claims strong enough? | C-EVIDENCE 1 | abstract |
| P-13 | Do independent lines support each headline claim? | C-EVIDENCE 2 | abstract |
| P-14 | Are conclusions stated no more strongly than the results? | C-EVIDENCE 3 | abstract, Discussion |
| P-15 | Does any value exceed an established limit? | C-EVIDENCE 4 | entropy |
| P-16 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | whole paper |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | secs. II, IV |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1-8 |
| P-19 | Is the number of independent samples stated? | C-STATISTICS 1 | secs. II-IV |
| P-20 | Are effects given as sizes with uncertainties? | C-STATISTICS 2 | chi deficit, alpha ratio |
| P-21 | Are analysis choices disclosed? | C-STATISTICS 3 | fits |
| P-22 | Is the scatter in keeping with the measurement? | C-STATISTICS 4 | Figs. 1, 6 |
| P-23 | Is the sensitivity of Smag to the lattice baseline shown? Benchmark: Ref. [13] practice (C-004). | ad hoc, calorimetry | sec. II.C |
| P-24 | Is the latent-heat method for first-order transitions validated (heat balance, several pulses, known standard)? Benchmark: Lashley et al., Cryogenics 43, 369 (2003), metadata only: unverified judgement. | ad hoc, calorimetry | sec. II.A |
| P-25 | Is the dilatometer cell effect subtracted and its resolution consistent with the noise? Benchmark: Kuechler et al., Rev. Sci. Instrum. 83, 095102 (2012) (C-008). | ad hoc, dilatometry | sec. IV |
| P-26 | Is a susceptibility departure from a single-ion CEF plus mean-field curve distinguished from short-range correlations and pair interactions? Benchmark: neutron evidence in Ref. [29] (C-002) and Ref. [16] (C-001). | ad hoc, magnetometry | sec. III |

C-CONSISTENCY 4 (repeated data) was checked under P-18: no two panels present the same data as separate measurements.

## Part B: Reference triage

Record checks by `verify_citations.py` (run in this phase) unless noted. No correction or retraction notice was reported for any record looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 12 Loewenhaupt & Prager 1986 | CEF level scheme: basis of SCEF and the chi curve | pp. 4, 14-17, 21 | matches | high |
| 13 Amara et al. 2020 | CeB6 precedent; method; theoretical basis | pp. 4, 6, 10, 16, 23 | matches | high |
| 2 Amara 2019 | theoretical basis of the cage splitting and centrifugal effect | pp. 2, 3, 10 | matches | high |
| 16 Lazukov et al. 2016 | support for a broadened ground state | p. 4 | matches | high |
| 15 Lazukov et al. 2007 | same | p. 4 | matches | medium |
| 29 Mignot et al. 2008 | correlation length used to argue against correlations | p. 22 | matches | high |
| 17 Morin et al. 1991 | previous susceptibility anomaly | pp. 4, 17 | lookup failed (HTTP 429); record seen on Crossref | medium |
| 14 Novikov et al. 2017 | previous expansion anomaly | pp. 4, 5, 23 | matches | medium |
| 28 Amara et al. 2025 | LaB6 expansion data, Grueneisen analysis | pp. 18, 20 | matches | medium |
| 19 Burlet et al. 1988 | literature transition temperatures | p. 5 | matches | medium |
| 9 Walker et al. 2009 | displacement waves | pp. 3, 5 | matches | low |
| 25, 26 | INS phonon energies | pp. 13-14 | 25 matches; 26 matches | medium |

Background, low priority: 1, 3-8, 10, 11, 18, 20-23, 27, 30, 31, and 24 (a footnote, not a reference). Ref 23 is cited as 1963 and the DOI record found says 1964 (translation year). Records for 5 and 31 were not confirmed (rate limit) and ref 30 (book chapter) was not matched.

- Incomplete or placeholder citations: none found.
- Relevant work not cited: none that the reviewer can name from an opened source beyond what the paper's own references contain (see Ref. 29's mention of 11B NMR evidence for fluctuations in PrB6).
