# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (a) room-temperature PL with multi-Gaussian decomposition, (b) power-dependent saturation analysis, (c) AFM-tip indentation as a strain method, (d) DFT plus rate-equation modelling. Ad hoc items are written for all four. Benchmarks for ad hoc items are the sources named; they are listed in `citations.json`.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the figures available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is analysis code or a repeatable description available? | C-AVAILABILITY 2 | fits, model |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY 1 | Figs. 2, 4 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | 1/S, widths, first moment |
| P-5 | Are spectrometer and strain calibrations described? | C-UNCERTAINTY 3 | Figs. 1, 4 |
| P-6 | Is there a control in which the effect should be absent (monolayer, large-twist bilayer, unstrained area)? | C-CONTROLS 1 | Figs. 1, 2 |
| P-7 | Were analysis choices protected against expectation? | C-CONTROLS 2 | fits |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | moiré assignment, narrowing, shift |
| P-9 | Is every processing step described? | C-PROCESSING 1 | fits, normalization |
| P-10 | Are unprocessed data shown? | C-PROCESSING 2 | spectra |
| P-11 | Do the features survive other fit choices? | C-PROCESSING 3 | six-Gaussian fits |
| P-12 | Is the evidence in proportion to the claim, and are there independent lines? | C-EVIDENCE 1, 2 | headline claims |
| P-13 | Do the conclusions match the results? | C-EVIDENCE 3 | abstract, summary |
| P-14 | Are quoted values within established limits and earlier values? | C-EVIDENCE 4 | potential depth, shifts |
| P-15 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | Figs. 1, 4 |
| P-16 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | wavelength, shifts |
| P-17 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-18 | Do panels presented as separate measurements differ? | C-CONSISTENCY 4 | Figs. 1, 4 |
| P-19 | Is the number of independent samples stated? | C-STATISTICS 1 | all |
| P-20 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | shifts, widths |
| P-21 | Are choices of shown data and exclusions disclosed? | C-STATISTICS 3 | spectra |
| P-22 | Does the scatter fit the measurement? | C-STATISTICS 4 | Figs. 2b, 4b |
| P-23 | Is the number of fitted components justified against alternatives, with constraints stated? | ad hoc (multi-peak PL); benchmark: ref. 15 (four components at 5 K) and ref. 20 (three peaks seen without fitting at 300 K) | Figs. 1d, 1e, 4e |
| P-24 | Does the saturation analysis separate localized-state filling from other sub-linearity, over a range that determines S? | ad hoc (power dependence); benchmark: ref. 20 | Fig. 2 |
| P-25 | Is strain obtained from a mechanical model or measurement, with both in-plane and out-of-plane parts? | ad hoc (indentation); benchmark: ref. 35 | Fig. 4 |
| P-26 | Is the optical collection area compared with the strained area? | ad hoc (indentation); benchmark: ref. 35 | Figs. 1, 4 |
| P-27 | Do model level energies, linewidths and power dependence reproduce the data without free placement? | ad hoc (modelling); unverified judgement | Figs. 3, 4 |

No core card was dropped.

## Part B: Reference triage

Records were looked up by DOI (found through Crossref) with `verify_citations.py`: 45 of 47 matched on first pass or a retry; two lookups returned HTTP 429 (refs. 30, 40) after their DOIs had been found through Crossref. Ref. 31 has a published correction (doi:10.1038/s41563-020-0773-x); it is background here.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 4 | source of moiré period | p. 2 | matches | medium |
| 15 | comparison at cryogenic temperature; basis of cascade model | pp. 3, 4 | matches | high |
| 16 | prior room-temperature moiré IXs | p. 1 | matches | medium |
| 20 | prior room-temperature moiré IXs; support for assignment | pp. 1, 3 | matches | high |
| 24 | basis for linewidth mechanism | p. 7 | matches | medium |
| 26 | prior strain tuning | p. 1 | matches | medium |
| 29 | prior strain effects | p. 1 | matches | medium |
| 33 | application motivation | p. 2 | matches | medium |
| 35 | basis of tensile-strain picture and of the technique | pp. 2, 7 | matches | high |
| 36 | momentum-direct IX near 1 eV | p. 3 | matches | high |
| 37 | momentum-direct IX near 1 eV | p. 3 | matches | medium |
| 38, 39, 40 | basis of compression attribution | p. 6 | 38, 39 match; 40 lookup failed | medium |
| 46 | strain values and deformation potentials of the model | p. 7 | matches | high |

Background, low priority, records match unless noted: 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 17, 18, 19, 21, 22, 23, 25, 27, 28, 30 (lookup failed), 31 (correction), 32, 34, 41, 42, 43, 44, 45, 47.

Incomplete citations: none found.

Relevant uncited work: none named. The points that would have needed it are covered by the paper's own references (20, 39).
