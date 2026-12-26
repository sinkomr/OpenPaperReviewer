# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: AC susceptibility in a DAC, double-modulation susceptibility, RF transmission, DFT. Ad hoc items are written for the first three; DFT is covered by the core cards. All seven core cards apply; the image and randomization questions are not applicable to this kind of work and are dropped (C-CONSISTENCY 4 is kept for traces).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with location? | C-AVAILABILITY | p. 8, ref. 67 |
| P-2 | Can the analysis be rewritten from the description? | C-AVAILABILITY | Figs. 2-4 |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY | abstract, Figs. 4-5 |
| P-4 | Can quoted numbers be recomputed? | C-CONSISTENCY | pp. 2, 4, 7 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | all figures |
| P-6 | Do separate measurements show different data? | C-CONSISTENCY | Fig. 3 |
| P-7 | Is there a null or control measurement (empty gasket, KCl only, non-superconducting sample)? | C-CONTROLS | Figs. 2-4 |
| P-8 | Are ordinary alternatives for the high-temperature features tested? | C-CONTROLS | Fig. 4 |
| P-9 | Was Tc assignment protected against expectation (fixed rule)? | C-CONTROLS | p. 3 |
| P-10 | Is the evidence strong enough for a record Tc? | C-EVIDENCE | abstract |
| P-11 | Do independent methods agree for each headline value? | C-EVIDENCE | Fig. 4 |
| P-12 | Do conclusions match results? | C-EVIDENCE | pp. 7-8 |
| P-13 | Are values beyond established limits accounted for? | C-EVIDENCE | p. 1 |
| P-14 | Is every processing step described? | C-PROCESSING | Figs. 2-4 |
| P-15 | Are unprocessed data shown or available? | C-PROCESSING | ref. 67 |
| P-16 | Do the features survive other processing choices? | C-PROCESSING | Figs. 2, 4 |
| P-17 | Number of independent samples and runs? | C-STATISTICS | p. 2 |
| P-18 | Effect sizes against noise and background? | C-STATISTICS | Figs. 2-4 |
| P-19 | Are exclusions and run selection disclosed? | C-STATISTICS | Figs. 4-5 |
| P-20 | Does scatter fit the measurement and error bars? | C-STATISTICS | Fig. 5 |
| P-21 | Is each quantity given an uncertainty with its origin? | C-UNCERTAINTY | Fig. 5 |
| P-22 | Is thermometry and pressure calibration described and carried through? | C-UNCERTAINTY | pp. 2-3 |
| P-23 | AC: are both χ′ and χ″ consistent with one transition, χ″ lying within the χ′ transition? | ad hoc [13], unverified judgement (chapter not accessible) | Fig. 2 |
| P-24 | Double modulation: does the signal appear in amplitude and phase, and respond to modulation amplitude or bias field? | ad hoc [15], unverified judgement (paper not accessible) | Figs. 3-4 |
| P-25 | RF: is there a sharp transmission step that shifts with magnetic field, against a stated background? | ad hoc [16], C-013 (opened) | Fig. 4b |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 2026-12-26; no retraction or correction notice was reported for any record checked.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 5 | Comparison; Tc criterion; earlier non-monotonic Tc; Raman | pp. 1, 3-8 | matches | high |
| 8 | Structural basis; compression-mechanism change; DFT input | pp. 1, 6 | matches | medium |
| 10 | One of several supports for discrepant Tc data | p. 1 | matches | medium |
| 16 | Basis of the RF method | pp. 1, 3, 4 | matches | medium |
| 55 | Theoretical basis of the second dome | pp. 6-8 | matches | high |
| 56 | Support for the pressure-doping conclusion | p. 8 | matches (arXiv copy) | medium |
| 63 | Support: TEM, enhanced Tc under strain | p. 8 | matches | medium |
| 7 | Lifshitz-transition proposal | p. 6 | matches | medium |
| 45 | Number: Ba2CuO3+δ Tc and nH | p. 5 | matches | medium |
| 43 | Number: Sr2CuO4−δ Tc and nH | p. 5 | matches | low |
| 12 | Comparison data; media sensitivity | pp. 1, 4, 6 | matches | medium |
| 40 | Comparison data | pp. 4, 6 | matches | low |
| 66 | Previous record; outlook | p. 8 | matches | medium |
| 38 | Cited for AC technique | p. 4 | matches | low |
| 17 | Proposed second regime at ambient pressure | pp. 1, 7 | matches (10.1016/j.physc.2009.03.054) | medium |
| 25 | Source of Eq. 2 | pp. 2, 5 | matches | low |
| 13, 15 | Method basis | pp. 1-3 | 15 matches; 13 record not compared | low |

Other references, background, low priority. Records matching: 1-4, 6, 9, 11, 41, 44, 47, 54, 57-59, 64. Not checked (no identifier looked up): 14, 18-24, 26-37, 39, 42, 46, 48-53, 60-62, 65. Ref. 67 (Zenodo DOI, not in Crossref) was opened directly.

Placeholders: none. The title of ref. 67 says "enhanced superconductivity", not the paper's title.

Relevant work not cited: W. M. Li et al., PNAS (2019), the experimental report of Ba2CuO4−y superconductivity (C-003); a reader would expect it where the paper quotes 70 K for that compound.
