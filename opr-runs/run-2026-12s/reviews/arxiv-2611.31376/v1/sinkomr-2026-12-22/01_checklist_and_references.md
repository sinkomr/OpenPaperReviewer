# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: scanning SET compressibility, magnetotransport hysteresis, phenomenological mean-field and band modelling. Ad hoc items are written for all three. No user concerns (standard review). No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | p. 6 |
| P-2 | Is analysis and simulation code available or described fully? | C-AVAILABILITY 2 | Methods |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | whole paper |
| P-4 | Can quoted derived numbers be recomputed? | C-CONSISTENCY 2 | Methods, Figs. 1-3 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1-3, S1-S3 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 1b, S1a |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Fig. 3 |
| P-8 | Is protection against expectation stated? | C-CONTROLS 2 | level assignment, Fig. 3c,f |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | hysteresis |
| P-10 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE 1 | conclusion |
| P-11 | Do independent measurements support each headline? | C-EVIDENCE 2 | Figs. 2, 3 |
| P-12 | Are conclusions no stronger than results? | C-EVIDENCE 3 | abstract, discussion |
| P-13 | Does any value exceed established limits? | C-EVIDENCE 4 | all figures |
| P-14 | Is every processing step described? | C-PROCESSING 1 | Fig. 1f, Fig. 3b |
| P-15 | Are unprocessed data shown? | C-PROCESSING 2 | Fig. 1f, Fig. 3 |
| P-16 | Do features survive processing choices? | C-PROCESSING 3 | Fig. 1f |
| P-17 | Is the number of independent devices and repeats stated? | C-STATISTICS 1 | all results |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | Delta Rxy |
| P-19 | Are analysis choices disclosed? | C-STATISTICS 3 | representative D, traces |
| P-20 | Does scatter fit the measurement? | C-STATISTICS 4 | Figs. 1b, 3a |
| P-21 | Do quantities carry uncertainties? | C-UNCERTAINTY 1 | band parameters, LL splittings |
| P-22 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | reconstructed spectrum |
| P-23 | Is calibration described? | C-UNCERTAINTY 3 | capacitances, field |
| P-24 | Is compressibility extraction made quantitative (capacitance calibration, its error)? Benchmark: Zondiner et al., Nature 582, 203 (2020) [C-009] | ad hoc (SET) | p. 7 |
| P-25 | Are negative-compressibility features shown as line cuts with a zero reference? | ad hoc (SET), unverified judgement | Fig. 2a |
| P-26 | Is hysteresis separated from non-equilibrium quantum Hall currents by sweep-rate or relaxation tests? Benchmark: Pioro-Ladriere et al., cond-mat/0503438 [C-010] | ad hoc (transport) | Fig. 3 |
| P-27 | Is the temperature dependence of the hysteresis shown, as a test of its nature? Benchmark: Piazza et al. [C-002] | ad hoc (transport) | Fig. 3 |
| P-28 | Are transport and thermodynamic data compared at matched D, temperature and device? | ad hoc (transport), unverified judgement | Figs. 2, 3 |
| P-29 | Is the mean-field free energy written so that it reproduces the plotted result, with a parameter sensitivity? Benchmark: Pierce et al. [C-007] | ad hoc (model) | pp. 7-8 |
| P-30 | Are tight-binding parameters fitted or taken from a source, and which? Benchmark: Koshino and McCann 2011 [C-001] | ad hoc (model) | p. 7 |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [2] Piazza 1999 | precedent for hysteresis; prior-art framing | p. 1, p. 4 | matches (doi:10.1038/45189) | none | high |
| [14] Chen 2023 | graphene-multilayer hysteresis "single band" | p. 1 | matches (doi:10.1038/s41467-023-43796-w) | none | high |
| [19] Koshino-McCann 2011 | basis of band model and parameters | pp. 1, 7 | matches | none | high |
| [20] Stepanov 2016 | LL crossings, D dependence, basis of finite-D diagram | pp. 1, 3, 4, 8 | matches | none | high |
| [21] Datta 2017 | LL crossings; prior work | pp. 1, 3, 4 | matches | none | high |
| [25] Pierce 2025 | analogy for negative compressibility and model | p. 4 | matches (doi:10.1038/s41567-025-02956-z) | none | high |
| [22] Shi 2018 | LL crossings in tetralayer | pp. 1, 3, 4 | matches | none | medium |
| [24] Koshino-McCann 2009 | Hartree method | p. 2 | matches | none | medium |
| [26] Zondiner 2020 | mean-field method | p. 4 | matches | none | medium |

Background, low priority: [1], [3]-[13], [15]-[18], [23], [27], [28]. All match their records (the identifiers for [8] and [14] that were first looked up were wrong on the review's side; [8] was not re-resolved and is marked not checked). [10] carries a published correction (doi:10.1038/s41586-021-04181-z), which concerns author affiliations only [C-011].

Incomplete or placeholder citations: none found. Reference [24] is printed without an article number but with a DOI.

Relevant work not cited: Pioro-Ladriere et al., cond-mat/0503438 [C-010], on hysteresis in magnetotransport from long-lived quantum Hall eddy currents; a reader would expect this ordinary mechanism to be discussed.
