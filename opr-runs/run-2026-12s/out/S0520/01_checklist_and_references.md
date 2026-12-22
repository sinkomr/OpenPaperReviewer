# Checklist and reference triage

## A. Checklist

Techniques behind the headline: low-temperature magnetotransport on an oxide film/substrate stack, weak-antilocalization fitting, multicarrier Hall fitting, XRD/XPS growth characterisation. Ad hoc items are given for the first three and for characterisation.

| Item | Question | Source | Applies to | Benchmark |
|---|---|---|---|---|
| P-1 | Is substrate conduction excluded (bare substrate, insulating-substrate film, reoxidation)? | ad hoc | transport | C-008, C-009 |
| P-2 | Is the fitted correction of the size e²/h allows? | ad hoc | WAL | C-007 (length consistency check) |
| P-3 | Are multicarrier parameters fitted consistently with Rxx and Rxy, with uncertainties? | ad hoc | Hall | C-001 |
| P-4 | Is the carrier type and location established independently of the fit? | ad hoc | Hall | C-001 |
| P-5 | Is the classical magnetoresistance removed before the WAL fit, and is the fit stable? | ad hoc | WAL | unverified judgement |
| P-6 | Are the effective mass and relaxation mechanism behind αR stated and tested? | ad hoc | αR | C-002, C-007 |
| P-7 | Are literature comparisons like for like? | C-EVIDENCE 4 | Fig. 5d, p. 10 | - |
| P-8 | Is a control shown where the effect should be absent (parallel field, high T)? | C-CONTROLS 1 | MR | - |
| P-9 | Sample numbers, replicates, and consistent values everywhere? | C-STATISTICS 1, C-CONSISTENCY 1 | all | - |
| P-10 | Can quoted derived numbers be recomputed? | C-CONSISTENCY 2 | fits | - |
| P-11 | Are uncertainties given and propagated? | C-UNCERTAINTY 1, 2 | all quantities | - |
| P-12 | Are data and analysis available? | C-AVAILABILITY 1, 2 | paper | - |
| P-13 | Does structural evidence show what is claimed about film quality? | ad hoc | XRD, AFM | unverified judgement |
| P-14 | Is the relaxation state measured at the thickness claimed? | ad hoc | XRD | unverified judgement |
| P-15 | Are XPS fit constraints and uncertainties stated? | C-PROCESSING 1 | XPS | - |
| P-16 | Are power-law exponents and fit ranges tested? | C-PROCESSING 3 | Eq. 1, lφ | - |

Core-card items folded into the above or dropped as not applying: protection against expectation (C-CONTROLS 2; no randomisable selection), analysis fixed in advance (C-STATISTICS 3), separate data (C-CONSISTENCY 4; no duplicated panels seen), calibration (C-UNCERTAINTY 3; commercial PPMS, thickness by XRR).

## B. References

Record checks were run with `verify_citations.py` on the entries for which a DOI was obtained.

| Ref | Role | Cited for | Record | Notices | Priority |
|---|---|---|---|---|---|
| [28] (= [37]) | basis of the Hall model, value and interpretation | pp. 2, 5, 8, 10 | matches | none found | high |
| [30] | sole or main support for Rashba precedent and strain limit | pp. 2-4, 8 | matches | none found | high |
| [31] | comparison for mobility claim | pp. 2, 10 | matches | corrigendum (Nature 441, 120; content not read) | high |
| [59] | SrNbO3 comparison | p. 8 | matches | none found | medium |
| [29] | mobility support | pp. 4, 10 | matches | none found | medium |
| [43] | MR comparison | p. 7 | matches | none found | medium |
| [49] | point in Fig. 5d | p. 9 | matches | none found | medium |
| [33] | lattice constant; title says theoretical study | p. 3 | matches | none found | low |

Background, low priority: [1]-[27], [32], [34]-[36], [38]-[42], [44]-[48], [50]-[58], [60]-[65]. Of these [42] matches its record; [55] could not be looked up (HTTP 429); the others were not checked.

Incomplete citations: none seen. [28] and [37] are the same work listed twice.

Relevant work not cited: studies showing that low-pressure growth makes SrTiO3 itself a high-mobility conductor (Herranz et al. 2007, C-008; Kalabukhov et al. 2007, C-009). A reader would expect them because the films were grown on SrTiO3 at 3×10^-5 Torr and 750 °C.
