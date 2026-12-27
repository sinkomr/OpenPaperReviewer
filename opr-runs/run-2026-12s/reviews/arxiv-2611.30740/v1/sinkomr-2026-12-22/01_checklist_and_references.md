# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: (1) pulsed reset-write-read switching statistics of an STT-MTJ under a perpendicular field, used as a field sensor (ad hoc items P-20 to P-24); (2) NEF decoding and SNN simulation (P-25, P-26); TEM is supporting only (no items).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | all |
| P-2 | Is code available or the analysis reproducible from the text? | C-AVAILABILITY | Figs. 3-5 |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY | 2.91%/mT, Bmin, accuracies |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | extracted B, Bmin |
| P-5 | Are field and voltage calibrations described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | field dependence |
| P-7 | Was anything done to keep expectations from shaping the data (held-out data for readout)? | C-CONTROLS | Figs. 3, 4 |
| P-8 | Is every ordinary alternative to each headline interpretation tested? | C-CONTROLS | Figs. 2-4 |
| P-9 | Is every processing step described? | C-PROCESSING | LUT, decoding |
| P-10 | Is unprocessed data shown for headline results? | C-PROCESSING | Figs. 2f, 3b |
| P-11 | Do features survive reasonable processing choices? | C-PROCESSING | Fig. 4 decoding |
| P-12 | Is evidence strength in proportion to each claim? | C-EVIDENCE | all |
| P-13 | Does more than one independent line support each headline claim? | C-EVIDENCE | H1-H9 |
| P-14 | Does each conclusion correspond to a result, stated no more strongly? | C-EVIDENCE | Sec. 2.5 |
| P-15 | Does any value exceed established limits (binomial noise)? | C-EVIDENCE | Bmin |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | abstract, listing, figures |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY | Fig. 4, Fig. 5 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | all figures |
| P-19 | Is the number of independent devices and runs stated? | C-STATISTICS | all |
| P-20 | Is temperature dependence of Psw measured or controlled? Benchmark: MTJ switching probability is temperature dependent [C-007] | ad hoc | Fig. 2g |
| P-21 | Is noise measured against the binomial limit, with cycles shown independent? Benchmark: [C-006] | ad hoc | Eq. 3, Fig. 3e |
| P-22 | Is device-to-device variation of the switching response measured? Benchmark: [C-008] | ad hoc | array claims |
| P-23 | Is sensor performance compared like for like (noise density, range at fixed setting)? Benchmark: [C-003] | ad hoc | Table S1 |
| P-24 | Is range shown at a fixed operating setting and unknown-field readout across settings? Benchmark: TMR range-extension practice [C-010] | ad hoc | Fig. 2g |
| P-25 | Is the SNN result tested over seeds, a validation split and writer-independent split? Benchmark: unverified judgement | ad hoc | Fig. 5 |
| P-26 | Is the field model appropriate to the stated source? Benchmark: [C-012] | ad hoc | Eq. 4 |

No core card was dropped. Items on statistical significance thresholds and image duplication within C-STATISTICS and C-CONSISTENCY have little to act on here.

## Part B: Reference triage

Records were checked with `verify_citations.py` on the DOIs.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 27 | prior SOT stochastic field sensing | p. 3 | matches | none found | high |
| 25, 26 | prior STT-MTJ sensors | p. 3 | matches | none found | high |
| 37 | basis of Eq. 3 | p. 7 | matches | publisher correction (axis unit, Fig. 4f) | high |
| 43, 44 | basis of field profile Eq. 4 | p. 14 | matches | none found | medium |
| 6, 7 | support for artificial sensory neurons | p. 2 | matches | none found | medium |
| 34, 35 | range extension needs extra structures | p. 7 | matches | none found | medium |
| 29-31 | prior uses of stochastic switching | p. 3 | matches | none found | low |
| 32, 33 | Néel-Brown basis | p. 5 | matches | none found | medium |
| 36 | binomial standard deviation | p. 7 | matches | none found | low |
| 39, 41 | encoding and decoding | p. 8 | matches | none found | low |
| 50 | endurance and speed | p. 11 | matches | none found | low |

Background, low priority: refs 1-5, 8-24, 28, 38, 40, 42, 45-49. Ref 16 was flagged on first author by the script (record "Bo Yang", text "B. Yang"; same person as written); ref 28 on year (online 2025, issue 2026). Ref 40 is a book without DOI: not checked.

Incomplete citations: none; the received/revised dates are placeholders.

Relevant work not cited: a proposed stochastic-switching MTJ temperature sensor, evaluated in simulation [C-007] (the same transduction for temperature, and hence the main cross-sensitivity). A concurrent preprint on field sensing with actuated stochastic pMTJs [C-006] appeared four days after this one; it could not have been cited and is used here only as a benchmark.
