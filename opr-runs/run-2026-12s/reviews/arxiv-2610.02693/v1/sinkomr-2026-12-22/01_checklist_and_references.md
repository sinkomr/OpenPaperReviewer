# Checklist and reference triage

## Part A: Checklist
Techniques the headline depends on: Raman mapping, powder XRD, SHG. Ad hoc items were written for all three.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis code available, or described well enough to redo? | C-AVAILABILITY | Methods |
| P-2 | Are uncertainties given for plotted and derived values? | C-UNCERTAINTY | Figs. 3–7 |
| P-3 | Are intensities referenced or calibrated so that specimens can be compared? | C-UNCERTAINTY | Sec. II C, Fig. 3 |
| P-4 | Are there null or control measurements (bare source, hBN reference, SHG control)? | C-CONTROLS | Figs. 2, 7, 8 |
| P-5 | Were selections and exclusions protected against expectation? | C-CONTROLS | Sec. II C, III H |
| P-6 | Are baseline, fit and window choices stated and tested? | C-PROCESSING | Sec. II C |
| P-7 | Is the evidence in proportion to each headline statement? | C-EVIDENCE | Abstract, Sec. IV |
| P-8 | Do samples, values and figure descriptions agree? | C-CONSISTENCY | all |
| P-9 | Is there replication of growths, and are statistics suited to the data? | C-STATISTICS | Sec. III E–G |
| P-10 | Is the rBN assignment of the Raman features supported against hBN and other origins? (benchmark C-001) | ad hoc, Raman | Sec. III B |
| P-11 | Is the correlation tested against common scaling with total BN signal? (unverified judgement) | ad hoc, Raman | Sec. III E |
| P-12 | Are XRD reflections used for phase identification separated from those of every other phase present, with positions calibrated? (benchmark C-004 for the boride lines) | ad hoc, XRD | Fig. 7 |
| P-13 | Does the SHG signal show the expected power law and polarization symmetry, with a null reference? (unverified judgement) | ad hoc, SHG | Fig. 8 |

No core card was dropped.

## Part B: Reference triage
Record checks used `verify_citations.py`, Crossref and Europe PMC.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 9 Desrat | basis of both Raman observables and the window | Intro, III B, III F | matches | none found | high |
| 2 Wang 2024 | rBN stacking control; SHG six-fold comparison | Intro, III H | matches | none found | medium |
| 10 Shi 2019 | prior Fe–B outcome (hBN) | Intro, III F | matches (DOI 10.1039/c9ra00595a) | none found | medium |
| 11 Shi 2020 | prior Fe–B outcome (hBN) | Intro, III F | matches | none found | medium |
| 15 Laleyan | hBN feature near 800 cm−1 is weak | III B | matches | none found | medium |
| 16 Serrano | hBN phonons in that range | III B | matches | none found | low |
| 1 Moret | rBN and hBN differ in diffraction and optics | Intro | matches | none found | low |

Other references, background, low priority: 3, 4, 5, 6, 7, 8 (introduction), 12, 13, 14 (phase-diagram guides). Refs. 3, 5, 6 and 8 were located (ref. 8 only as a ChemRxiv preprint); no record mismatch was seen. Refs. 4, 7, 12–14 have no identifier in the paper and were not checked.

Incomplete or placeholder citations: none.

Relevant work not cited: none that can be named with a source opened in this run.
