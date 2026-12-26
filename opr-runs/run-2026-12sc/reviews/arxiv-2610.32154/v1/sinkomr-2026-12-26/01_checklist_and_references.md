# Phase 1: Checklist and reference triage

## A. Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Is the supplementary material the claims rely on available? | C-AVAILABILITY | pp. 3, 5, 6 |
| P-3 | Do reported values carry uncertainties with a stated meaning? | C-UNCERTAINTY | Figs. 3–5 |
| P-4 | Are optical power, photon number and timing chain calibrated? | C-UNCERTAINTY | Sec. II |
| P-5 | Is there a control in which photon-number timing should be absent (electronic walk, rise time)? | C-CONTROLS | Sec. II, IV |
| P-6 | Are ordinary alternatives for the interpretations tested? | C-CONTROLS | Secs. IV–V |
| P-7 | Is every processing and fitting step described (constraints, weights, shared parameters)? | C-PROCESSING | Sec. III |
| P-8 | Is unprocessed data shown, with residuals, for the headline results? | C-PROCESSING | Fig. 2 |
| P-9 | Is the evidence proportionate, with an independent line for photon-number assignment? | C-EVIDENCE | abstract |
| P-10 | Do abstract and conclusion match the results in the body? | C-EVIDENCE | abstract, Sec. VI |
| P-11 | Are values the same wherever they appear (text, legends, equations)? | C-CONSISTENCY | Figs. 3–5 |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY | pp. 4–7 |
| P-13 | Do figures show what the text says, with usable axes? | C-CONSISTENCY | Figs. 2, 4 |
| P-14 | Are counts per histogram, number of devices and choice of shown powers stated? | C-STATISTICS | Fig. 2 |
| P-15 | Does the scatter fit the measurement (residuals against counting noise)? | C-STATISTICS | Fig. 2 |
| P-16 | Does the fitted mean photon number scale linearly with optical power, and do component weights follow the Poisson law of the source? | ad hoc (photon-number assignment), benchmark Sidorova et al. 2025 [C-001] | Fig. 2 |
| P-17 | Is the highest component treated as "Nmax or more" when higher numbers are probable? | ad hoc (photon-number assignment), benchmark [C-001] | Sec. III |
| P-18 | Is resolvability judged by a stated criterion on peak separation against width? | ad hoc (PNR metric), benchmark Schapeler et al. 2025 [C-003] | Fig. 5 |
| P-19 | Are the timing contributions (laser, electronics, noise, walk) budgeted? | ad hoc (TCSPC timing), benchmark [C-001] | Sec. II |
| P-20 | Is the absorption-site distribution consistent with the measured illumination profile? | ad hoc (focused illumination), unverified judgement (geometry) | Sec. III |

Techniques with ad hoc items: TOA histogramming with EMG mixture fits; photon-number assignment from a coherent source; focused-spot illumination. No core card was dropped.

## B. Reference triage

Record checks by `verify_citations.py` with identifiers found by the reviewer (the paper prints DOIs for almost none).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 17 Sidorova 2025 | basis of the EMG method; comparison for the headline contrast | pp. 2, 3, 6 | matches | high |
| 18 Renema 2017 | source of the 25 nm length | pp. 2, 4, 7 | matches | high |
| 20 Schapeler 2025 (SPIE) | basis of the separation metric | p. 4 | matches | medium |
| 21 Schapeler 2026 | basis of the fidelity metric | p. 4 | matches | medium |
| 14 Engel 2015, 19 Renema 2015 | edge-response motivation | p. 3 | matches | medium |
| 15 Vodolazov 2015, 16 Korneeva 2018, 12–13 Bulaevskii | theoretical basis (vortex picture) | pp. 2–3 | matches | medium |

Background, low priority, records match: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11. No notice was reported for any record by the lookup.

Incomplete or placeholder citations: none.

Relevant work not cited: L.-D. Kong et al., Advanced Photonics 6, 016004 (2024), reports photon-number resolution up to ten with a superconducting microstrip detector using rising-edge timing. It is the closest prior work for a microstrip photon-number claim; described as such by [C-003], which the paper does cite. The original was not reached (publisher and mirror hosts blocked in this environment).
