# Phase 1: checklist and reference triage

## Part A: checklist

Techniques: low-temperature magnetotransport with background subtraction; quantum-oscillation frequency analysis; Lifshitz-Kosevich (LK) mass analysis; angle-dependent magnetoresistance (AMRO); second-harmonic response. Ad hoc items written for frequency analysis, LK mass, AMRO and second harmonic.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and source data available? | C-AVAILABILITY | p. 11 |
| P-2 | Do extracted values carry uncertainties? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | Is there a control in which the effect is absent? | C-CONTROLS | Supp. Figs. 5-7 |
| P-4 | Are ordinary alternatives tested (subtraction artefact, noise, ordinary SdH, misalignment)? | C-CONTROLS | Results |
| P-5 | Is every processing step and parameter stated? | C-PROCESSING | Supp. Notes 1, 2 |
| P-6 | Do features survive changes of processing, and are they visible raw? | C-PROCESSING | Fig. 1 |
| P-7 | Is the evidence proportionate to tier-3 claims? | C-EVIDENCE | D, E, F |
| P-8 | Are samples, batches and values consistent everywhere? | C-CONSISTENCY | all |
| P-9 | Can quoted numbers be recomputed from the figures? | C-CONSISTENCY | Figs. 2-4 |
| P-10 | How many samples and batches show each result? | C-STATISTICS | all |
| P-11 | Is the rule for selecting extrema and assigning indices stated? | C-STATISTICS | Fig. 3 |
| P-12 | Do Landau-fan points come from identified extrema, with free intercept and enough periods per frequency? | ad hoc (unverified judgement) | Fig. 3d |
| P-13 | Does the temperature range of each LK fit span enough damping, and do all measured temperatures agree with the fit? | ad hoc (unverified judgement) | Fig. 2 |
| P-14 | Is the reference (band) mass taken at the same field orientation? Benchmark: Tang et al., Table I (C-001) | ad hoc | p. 6 |
| P-15 | Do magic-angle features respect the crystal symmetry, appearing at both +theta and -theta? Benchmark: Cmcm structure (C-004) | ad hoc | Fig. 4 |
| P-16 | Is a 2-omega signal shown to be thermoelectric (current and frequency dependence)? | ad hoc (unverified judgement) | Fig. 1e |

No core card was dropped. Calibration items of C-UNCERTAINTY apply only to the rotator angle (P-2).

## Part B: reference triage

Record checks were run with `verify_citations.py` on DOIs or arXiv identifiers (the paper's list gives none for most entries, so they were assigned here).

| Ref | Role | Cited for | Record | Notices | Priority |
|---|---|---|---|---|---|
| 14 Xing 2024 | main support: Zeeman picture, main oscillations, sample data | pp. 3-6, Fig. 2d | matches | none found | high |
| 24 Tang 2019 | source of normal mass, Fermi surface, anisotropy | pp. 3, 6, 9 | matches | none found | high |
| 13 Wang 2018 | quantum-limit oscillations exist | p. 3 | matches | none found | high |
| 15 Ribeiro 2025 | Zeeman picture | p. 3 | matches | none found | medium |
| 21 Fjellvag 1986 | lattice constants, c/b | pp. 3, 8 | matches | none found | low (not opened) |
| 44 Mutch thesis, 45 Zhu thesis | earlier AMRO in ZrTe5 | p. 8 | not checked (no identifier) | not checked | medium |
| 41-43, 46-49 | commensurability-resonance theory and experiment | p. 8 | 42, 43, 46, 48, 49 match; 47 identifier not resolved; 41 not checked | none found | medium (48 opened) |
| 50 Gu 2024 | field-induced transition | p. 9 | matches | none found | medium |

Background, low priority: refs 1-12, 16-20, 22, 23, 25-40. Records match except: 1 (year 2009 is a reissue of the 1984 book), 8, 32, 34 (the identifier assigned here did not resolve to the work; not checked further), 35 (thesis, not checked). Ref 12 carries a publisher correction (doi:10.1038/s41586-021-03296-7); no claim leans on it.

Added by this review: Weng, Dai, Fang (2014) for the space group (it is the paper's ref. 23).

Incomplete citations: none found.
