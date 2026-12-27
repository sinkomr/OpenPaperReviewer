# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards all apply. Dropped: protection against expectation (C-CONTROLS 2; no allocation or group comparison) and effect sizes against significance thresholds (C-STATISTICS 2; no tests are used).

Techniques: polarised microscopy, birefringence, DSC, XRD, resonant soft X-ray scattering (ad hoc items), synthesis and characterisation (ad hoc items), DFT.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with a stated location? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Figs. 5, 6 |
| P-3 | Do transition temperatures, d, q and pitch carry uncertainties, propagated to derived values? | C-UNCERTAINTY | Table S1, Figs. 5, 6 |
| P-4 | Are the XRD, RSoXS and temperature calibrations described? | C-UNCERTAINTY | SI 1.4, 1.5 |
| P-5 | Is there a comparison in which the claimed structure should be absent? | C-CONTROLS | Fig. 6a |
| P-6 | Are ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS | D, E claims |
| P-7 | Is every processing step from patterns to d and q stated; is raw data shown? | C-PROCESSING | Figs. 5, 6 |
| P-8 | Does each headline claim have more than one independent line of evidence, scaled to its size? | C-EVIDENCE | abstract |
| P-9 | Do abstract and conclusions stay within the results? | C-EVIDENCE | abstract, conclusions |
| P-10 | Do any values lie outside established limits or prior reports? | C-EVIDENCE | Figs. 5, 6 |
| P-11 | Are samples and values the same in text, figures, tables and SI? | C-CONSISTENCY | whole paper |
| P-12 | Can derived numbers (pitch, d/L, yields, masses) be recomputed? | C-CONSISTENCY | Fig. 6a, SI |
| P-13 | Do figures show what the text says, with correct labels? | C-CONSISTENCY | Figs. 2, 7, S2 |
| P-14 | Are separate panels separate data? | C-CONSISTENCY | Figs. 4, S1, S4 |
| P-15 | Is the number of independent samples or runs stated? | C-STATISTICS | DSC, RSoXS |
| P-16 | Is the scatter in keeping with the measurement, and are representative data choices stated? | C-STATISTICS | Figs. 5, 6 |
| P-17 | Are the resonant wavevectors indexed against a stated layer wavevector q0, with q4 = q0/4 checked? Benchmark: Salamończyk et al. 2019, doi:10.1038/s41467-019-09862-y | ad hoc (RSoXS) | p. 7 |
| P-18 | Is the long pitch obtained from the q4 ± qm splitting as 2π/qm? Benchmark: Pearson et al. 2026, doi:10.1038/s41467-026-72565-8; Salamończyk 2019 | ad hoc (RSoXS) | Fig. 6a |
| P-19 | Is the layer spacing compared with a stated molecular length before a packing mode is assigned? Benchmark: Pearson et al. 2026 | ad hoc (XRD) | Fig. 5 |
| P-20 | Do the NMR and mass data listed for each compound match its formula? Benchmark: arithmetic on the stated structures (unverified judgement for the shift assignments) | ad hoc (synthesis) | SI 3 |

## Part B: Reference triage

Record check with `verify_citations.py` on the 22 listed DOIs: all match ([8] and [9] were checked alone after the text extraction ran their entries together). One notice: [8] carries an addendum (doi:10.1038/s41467-018-05334-x); it is background only and the addendum was not read. No retraction or expression of concern was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [9] Salamończyk 2019 | basis of the SH/DH assignment and the transient-state argument | pp. 1, 7, 10 | matches | high |
| [15] Pearson 2026 | support for distorted clock structure and the CB6O/SmCTB background | pp. 2, 7 | matches | high |
| [13] Paterson 2018 | comparison series CB6O.Om | pp. 2, 8 | matches | high |
| [14] Cruickshank 2025 | comparison series CB6O.Om | pp. 2, 8 | matches | high |
| [21] Alshammari 2024 | support for the intercalated to bilayer pattern | p. 10 | matches | medium |
| [18] Alshammari 2022 | intercalated structure; similar behaviour | pp. 6, 10 | matches | medium |
| [17] Meyer 2015 | interpretation of Δn | p. 4 | matches | medium |
| [19] Cady 2001 | resonant scattering as a technique | p. 7 | matches | medium |
| [22] Takezoe 2010 | SmCA to SmCFI2 transition | p. 10 | matches | low |
| [3] Gibb 2024 | background | p. 1 | matches | low |

Background, low priority, records match: [1], [2], [4]-[8], [10]-[12], [16], [20].

Incomplete or placeholder citations: none found.

Relevant work not cited: none named; the search made was not exhaustive.
