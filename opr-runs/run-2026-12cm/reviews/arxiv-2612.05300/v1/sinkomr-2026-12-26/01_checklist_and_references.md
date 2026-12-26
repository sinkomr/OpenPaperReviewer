# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: cw PL (temperature and power series), static reflectance with oscillator fit, time-resolved PL, first-principles phonon-assisted PL. Ad hoc items were written for temperature-dependent PL, power-dependent PL, time-resolved PL and the calculation.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available, including the supplement? | C-AVAILABILITY | whole paper |
| P-2 | Does each quantity carry an uncertainty with a stated origin? | C-UNCERTAINTY | pp. 2-6 |
| P-3 | Are spectrometer, IRF and power calibrations described? | C-UNCERTAINTY | Figs. 1-6 |
| P-4 | Is there a comparison where each claimed effect should be absent? | C-CONTROLS | Spots 1, 2 |
| P-5 | Are ordinary alternatives (heating, other defects, fit ambiguity, instrument) tested? | C-CONTROLS | pp. 6-8 |
| P-6 | Are fitting and normalization steps described and robust? | C-PROCESSING | Figs. 1-4 |
| P-7 | Is the evidence proportionate, with independent lines, and are conclusions matched to results? | C-EVIDENCE | abstract, conclusions |
| P-8 | Are values and samples consistent across text and figures? | C-CONSISTENCY | pp. 2-8 |
| P-9 | Can derived numbers be recomputed from the figures? | C-CONSISTENCY | Figs. 3, 4, 6 |
| P-10 | How many independent spots or crystals, and how chosen? | C-STATISTICS | p. 2 |
| P-11 | Do fitted laws describe the data within scatter? | C-STATISTICS | Figs. 3a, 4d |
| P-12 | Are activation energies from Arrhenius fits supported by a fit that describes the whole range? Benchmark: Huang et al., doi:10.1002/adma.202413438 | ad hoc | Fig. 3 |
| P-13 | Is the power-law exponent interpreted with the known range for excitonic emission, over enough dynamic range? Benchmark: Schmidt et al., doi:10.1103/PhysRevB.45.8989 | ad hoc | Fig. 4 |
| P-14 | Are lifetimes obtained after accounting for the instrument response? Benchmark: unverified judgement | ad hoc | Fig. 6 |
| P-15 | Does the calculation place the assigned dark state consistently with earlier calculations? Benchmark: Cervantes-Villanueva et al., doi:10.1103/PhysRevB.109.155133 | ad hoc | Fig. 5 |

No core card was dropped.

## Part B: Reference triage

Records of 38 references with DOIs were checked with verify_citations.py: all resolve and match on first author and year. No notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 34 | theory basis, binding energy, dark exciton | pp. 4, 7 | matches | high |
| 33 | binding energy comparison; basis of Eq. 2 | pp. 4, 5 | matches | high |
| 32 | X broadening; lifetime comparison | pp. 4, 8 | matches | high |
| 59 | lifetime comparison | p. 8 | matches | medium |
| 21 | iodine-vacancy assignment | p. 2 | not checked (no identifier given) | high |
| 22, 23, 24 | Lorentzian line at point defects | p. 2 | match; [23] is cited as Nat. Comm. 1, 8315 and the record is volume 6 | medium |
| 24, 26, 29 | X energy | p. 4 | match | medium |
| 13 | single-photon emission from point defects; discrimination | p. 2 | matches | medium |

Background, low priority: [1-12, 14-20, 25, 27, 28, 30, 31, 35-57]; [25] is a placeholder, [28] and others without identifiers not checked, [58] is an unpublished manuscript.

Incomplete citations: [25] "Supplemental Material at ..."; [58] in preparation. No uncited work is proposed.
