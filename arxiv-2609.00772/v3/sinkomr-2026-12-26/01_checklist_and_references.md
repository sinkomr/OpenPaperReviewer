# Checklist and reference triage

Techniques central to the headline: SFQ flux memory cells (margins, retention, step size), flux detection with a tunable resonator, transmon spectroscopy. Ad hoc items are written for the first and, one each, for the other two.

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Do quoted values carry uncertainties and their origin? | C-UNCERTAINTY | Table 1, pp.7-11 |
| P-2 | Are uncertainties and model omissions carried into design comparisons? | C-UNCERTAINTY | Table 1 |
| P-3 | Are device parameters and calibrations given? | C-UNCERTAINTY | Figs. 3-9 |
| P-4 | Is each step from raw data to quoted value described? | C-PROCESSING | Table 1, Figs. 7-9 |
| P-5 | Are all features in the plots explained or shown in full? | C-PROCESSING | Figs. 5, 7 |
| P-6 | Is there a null or control where the effect should be absent (no memory programming)? | C-CONTROLS | Figs. 5-9 |
| P-7 | Are half-select disturb and operating margins measured for row-column addressing? | ad hoc (benchmark: Bunyk et al. 2014, Φ-DAC margining) | pp.3-4 |
| P-8 | Is the powered-off state documented? | C-CONTROLS | Fig. 7b |
| P-9 | Is retention measured over repeats, with the escape mechanism tested? | ad hoc (benchmark: Fulton and Dunkleberger 1974, lifetime distributions) | Fig. 7b |
| P-10 | Are step heights, reset and capacity measured over repeated cycles? | ad hoc (benchmark: Bunyk et al. 2014) | Figs. 7-9 |
| P-11 | Are write energy and speed given? | ad hoc (benchmark: Bunyk et al. 2014, energy per quantum) | pp.2-3 |
| P-12 | Are simulations overlaid on data? | C-EVIDENCE | Fig. 3 |
| P-13 | Are values, units and formulae consistent across text, table and figures? | C-CONSISTENCY | whole paper |
| P-14 | Is the biased qubit's coherence compared with room-temperature bias? | ad hoc, transmon (benchmark: Hu et al. 2026) | p.9, p.12 |
| P-15 | Are device and run counts stated? | C-STATISTICS | whole paper |
| P-16 | Are data or code available? | C-AVAILABILITY | whole paper |
| P-17 | Is the detector's flux axis calibrated and its two-branch response explained? | ad hoc, detector (unverified judgement) | Figs. 4, 5, 8, 9 |

Dropped core items: protection against expectation (C-CONTROLS 2) and significance thresholds (C-STATISTICS 2) do not apply to these deterministic device sweeps; the image-duplication part of C-CONSISTENCY 4 was checked by eye and no repeated panel was seen.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [11] Bunyk 2014 | prior art for flux memory and flux-lock design | pp.1-2 | matches | none found | high |
| [12] Butters 2021 | basis of the htron cell; kinetic inductance | pp.1, 3, Table 1 | matches | none found | high |
| [16] Fulton and Dunkleberger | support for thermal-noise attribution | p.9 | mismatch: cited year 2020 (actual 1974); DOI "10.1103/PhesRevB.9.4760" does not resolve (actual 10.1103/PhysRevB.9.4760) | none found | medium |
| [13] Jiang 2025 | related on-chip dc source | p.1 | matches | none found | low (no claim leans on it; abstract not obtainable) |

Background, records checked: [1]-[10], [14], [15] match (for [1] the registry lists the collaboration as first author). Corrections are attached to the records of [7] and [8]; no claim leans on either.

Incomplete citations: "[Tinkham]" (p.4) has no entry in the reference list.

Relevant work not cited: M. W. Johnson et al., arXiv:0907.3757 (earlier D-Wave flux DAC system, cited by [11]); R. Hu et al., arXiv:2604.25303 (millikelvin flux DAC with qubit coherence checks).
