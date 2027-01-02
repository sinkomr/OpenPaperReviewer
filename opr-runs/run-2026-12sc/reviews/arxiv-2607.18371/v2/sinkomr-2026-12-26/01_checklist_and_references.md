# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; no user concerns).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data and code for the main results available? | C-AVAILABILITY | Data availability, p. 5 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | App. B, p. 4 |
| P-3 | Do Ic, Te, R0/RN and fit parameters carry uncertainties? | C-UNCERTAINTY | p. 3-4 |
| P-4 | Are uncertainties (Rs, RN, Te) propagated? | C-UNCERTAINTY | Fig. 3 |
| P-5 | Is the voltage, current and field calibration described? | C-UNCERTAINTY | S-I.A |
| P-6 | Is there a comparison in which the skew should be absent? | C-CONTROLS | Fig. 2b high T, 0L, Fig. S8 |
| P-7 | Were choices protected from expectation (fit rules fixed)? | C-CONTROLS | Fig. 3 fit |
| P-8 | Are ordinary alternatives for the skew tested by measurement? | C-CONTROLS | p. 2-4 |
| P-9 | Is every processing step stated? | C-PROCESSING | Figs. 2, 3 |
| P-10 | Are unprocessed data shown or available? | C-PROCESSING | deposit |
| P-11 | Do features survive other processing choices? | C-PROCESSING | Figs. 2, 3 |
| P-12 | Is the evidence proportionate to the claims? | C-EVIDENCE | conclusions |
| P-13 | Is there an independent second line of evidence? | C-EVIDENCE | R0 versus peak |
| P-14 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-15 | Are any values beyond established limits (g factor)? | C-EVIDENCE | footnote 39 |
| P-16 | Are the same samples and values used everywhere? | C-CONSISTENCY | all |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY | Fig. 3, S7, S8 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 3 |
| P-19 | Are separately presented data separate? | C-CONSISTENCY | Figs. 2a, 3c |
| P-20 | Number of devices and unit of replication stated? | C-STATISTICS | S-II |
| P-21 | Are conclusions based on effect sizes (size of the skew)? | C-STATISTICS | p. 2, 4 |
| P-22 | Are exclusions and example choices disclosed? | C-STATISTICS | S-II |
| P-23 | Is the scatter consistent with the measurement? | C-STATISTICS | Figs. 2, 3 |

Techniques used: current-biased lock-in dV/dI of a nanowire Josephson junction; Little-Parks spectroscopy of a full shell; Ambegaokar-Halperin (AH) analysis; Keldysh tight-binding modelling with fitted parameters. Ad hoc items (the first three are marked as unverified judgement unless a source is named):

| Item | Question | Source | Where |
|---|---|---|---|
| P-24 | Does the AH model describe the whole dV/dI(I) curve from which Ic is extracted? | ad hoc, AH 1969 [C-008, record only: unverified judgement] | p. 4 |
| P-25 | Is fluxoid metastability excluded by sweeping the field both ways? | ad hoc, hysteresis reported in full-shell wires [C-002] | p. 2 |
| P-26 | Is the field zero and alignment checked against a symmetric feature? | ad hoc, unverified judgement | Fig. 2b |
| P-27 | Are model parameters constrained with stated procedure and correlations? | ad hoc, unverified judgement | p. 4 |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [27] Payá 2025 | theoretical basis; predicts the skew | p. 1-5 | matches (doi:10.1103/8mzs-dx7h found by title search) | none found | high |
| [7] Deng 2025 | CdGM analogs seen by tunneling | p. 1, 4 | matches | none | high |
| [6] San-Jose 2023 | model and level spacing | p. 1, 2, 5 | matches | none | medium |
| [30] Ambegaokar-Halperin 1969 | basis of Ic extraction | p. 1, 4 | matches | none | high |
| [2] Tinkham | dV/dI peak at Ic; overdamping | p. 1, 2 | not checked (book) | - | medium |
| [31] Gross et al. | AH relation | p. 1, 4 | not checked (book) | - | low |
| [11] Ibabe 2023 | Joule spectroscopy method and lead parameters | p. 3 | matches | none | medium |
| [13] Ibabe 2024 | earlier full-shell junctions | p. 1 | matches | none | low |
| [33] Woods 2019 | weak spin-orbit coupling | p. 3 | matches | none | medium |
| [43] Vaitiekėnas 2018 | range of effective g | footnote 39 | matches | none | medium |
| [18] Vaitiekėnas 2020 | topological potential; dome profile U(r) | p. 1, 2 | matches | editorial expression of concern (2021) [C-009] and erratum (2025) [C-010] | medium |
| [40] Zenodo deposit | data and code | p. 5 | found: 10.5281/zenodo.24135623 | none | high |

Background, record matches unless noted: [1], [3]-[5], [8], [9], [10] (script reports a first-author mismatch that comes from my transliteration of "Kringhøj"), [12], [17], [20]-[22], [25], [26], [28] (doi:10.1103/sdmw-qwcn by title search), [29], [35], [44]. Not checked: [14]-[16], [19], [23], [24], [32], [34], [36]-[39], [41], [42].

Placeholders: none. Uncited work: none I can name from an opened source. [27] mentions earlier "hints" of skew in refs that this paper does cite, as [12] and [13].
