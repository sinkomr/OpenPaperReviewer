# Checklist and reference triage

## Part A: Checklist

Core cards are cited by card id and item. Dropped: C-CONTROLS 2 (blinding and randomization do not apply to these instrument demonstrations), C-STATISTICS 2 (no significance tests), C-CONSISTENCY 4 (no two panels are offered as independent samples of the same thing).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available, with an identifier? | C-AVAILABILITY 1 | p. 16 |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY 2 | Methods |
| P-3 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY 1 | sensitivity, finesse, mass, Q |
| P-4 | Are calibration uncertainties propagated? | C-UNCERTAINTY 2 | Fig. 4 |
| P-5 | Is each calibration described? | C-UNCERTAINTY 3 | displacement, power, finesse |
| P-6 | Is there a comparison in which the effect should be absent? | C-CONTROLS 1 | noise floor, lifetime |
| P-7 | Are ordinary alternatives tested for headline interpretations? | C-CONTROLS 3 | heating, frequency drift |
| P-8 | Are processing steps described? | C-PROCESSING 1 | Figs. 3, 4 |
| P-9 | Are raw data shown for headline results? | C-PROCESSING 2 | Figs. 1e, 3, 4 |
| P-10 | Do features survive processing choices? | C-PROCESSING 3 | Fig. 4a floor |
| P-11 | Is the evidence strong enough for tier-3 claims? | C-EVIDENCE 1 | dissipation |
| P-12 | Is there more than one line of evidence? | C-EVIDENCE 2 | headlines |
| P-13 | Do abstract and conclusions match results? | C-EVIDENCE 3 | Abstract, Sec. V |
| P-14 | Does any value break an established limit? | C-EVIDENCE 4 | shot noise, ROC |
| P-15 | Same values everywhere? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | photons, amplitudes, mass |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 2, 3, 4 |
| P-18 | Is the number of devices and runs stated? | C-STATISTICS 1 | all |
| P-19 | Are selection choices disclosed? | C-STATISTICS 3 | device, data window |
| P-20 | Does the scatter fit the measurement? | C-STATISTICS 4 | Figs. 2b, 4b |

Ad hoc items. Techniques: (i) homodyne interferometric displacement readout; (ii) superconducting quadrupole levitation; (iii) Fabry–Pérot finesse measurement. Items written for all three.

| Item | Question | Source | Benchmark | Where |
|---|---|---|---|---|
| P-21 | Is the displacement calibration independent of the phase lock's signal suppression (known-amplitude drive or piezo mirror)? | ad hoc (i) | Hansen et al., arXiv:2508.11731 (C-001) | p. 14 |
| P-22 | Is the quoted shot-noise limit consistent with the detected power? | ad hoc (i) | C-001 | p. 9 |
| P-23 | Are trap frequencies compared with the quadrupole-trap formula, and against trap current? | ad hoc (ii) | Hofer et al., arXiv:2211.06289 (C-007) | p. 13 |
| P-24 | Is Q obtained from ringdown or from a linewidth that resolves it? | ad hoc (ii) | C-007 | p. 10 |
| P-25 | Is the cavity length measured (e.g. from the free spectral range) and the finesse given with uncertainty? | ad hoc (iii) | Wachter et al., arXiv:1904.01106 (C-009) | p. 15 |

## Part B: Reference triage

Record checks were run on the listed DOIs and arXiv identifier (verify_citations.py) with no mismatch; DOIs for [10], [14], [28], [29], [30], [33], [34], [24] were found by title in Crossref and matched. No notice was reported on any looked-up record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [15] Hansen et al. | Comparison and benchmark; basis of method | p. 2, 5–8, 11, 12 | read as arXiv:2508.11731v1 (journal record not looked up: no DOI) | high |
| [10] Jiang et al. | Background; closest prior work | p. 1 | matches | high |
| [28] Hofer & Aspelmeyer | Theoretical basis of trap model | p. 7, 8, 12 | matches | high |
| [30] Chanin & Torre | Source of Eq. (3) | p. 7, 13 | matches | medium |
| [29] Resare et al. | Support for device-to-device variation | p. 7 | matches | medium |
| [33] Hofer; [34] Bort-Soldevila et al. | Support for deformation effect | p. 8, 13 | matches | medium |
| [14] Hofer et al. | Background; dissipation and vibration isolation | p. 1, 11 | matches | medium |
| [24] Wachter et al. | Fabrication background | p. 3 | matches | low |

Background, low priority (all other entries): [1]–[9], [11]–[13], [16]–[23], [25]–[27], [31], [32], [35]–[47]. Those with identifiers in the list ([9], [16]–[19], [27], [45]) matched; the rest were not checked.

Incomplete citations: none found. Uncited relevant work: none named.
