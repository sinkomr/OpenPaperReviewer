# Phase 1: Checklist and reference triage

Techniques: tip-height-dependent STS with decay-rate (κ) analysis (ad hoc items written), dI/dV mapping with Pearson correlation (ad hoc items written), lock-in STS and temperature dependence, MBE growth and ARPES characterization (no ad hoc items; not central to the headline).

## Part A: Checklist

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data and analysis available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities (κ/κN, energy boundaries) carry uncertainties and say how obtained? | C-UNCERTAINTY | Fig. 2b, abstract |
| P-3 | Are z, bias and temperature calibrations described? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control where Andreev reflection should be absent (above Tc, normal metal)? | C-CONTROLS | Fig. 2 |
| P-5 | Are ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS | p.6–10 |
| P-6 | Are fitting, normalisation and map stabilisation steps described? | C-PROCESSING | Figs. 2, 3 |
| P-7 | Do features survive changes of fit range and location (shown)? | C-PROCESSING | S7, S8 |
| P-8 | Does each conclusion correspond to a result, no stronger? | C-EVIDENCE | abstract, summary |
| P-9 | Is more than one independent line of evidence given for the gap bounds? | C-EVIDENCE | Figs. 2, 3 |
| P-10 | Do the figures show what the text says? | C-CONSISTENCY | Figs. 1–3 |
| P-11 | Are numbers consistent and recomputable? | C-CONSISTENCY | text, figures |
| P-12 | How many films, tips and locations stand behind each result? | C-STATISTICS | whole paper |
| P-13 | Are the tip heights, fit window and noise floor stated, and is G above the floor wherever κ is fitted? | ad hoc; benchmark [C-004] | Fig. 2 |
| P-14 | Is GN/G0 stated, and is the κA = 2κN weak-transmission reading valid at that GN? | ad hoc; benchmark [C-006] | Fig. 2 |
| P-15 | Is κ read against the pairing symmetry (lowest-order Andreev suppressed for sign-changing gaps; resonances and higher orders near contact)? | ad hoc; benchmark [C-007, C-006] | p.6 |
| P-16 | Are map correlations protected against the constant-current set-point normalisation? | ad hoc; benchmark [C-009] | Fig. 3 |

Dropped core-card items: randomisation and blinding (no allocation step); significance-test thresholds (none used).

## Part B: Reference triage

Record check by identifier lookup (scripts/verify_citations.py) where a DOI was looked up.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [26] Zhang et al. 2016 | source of ARPES gap range; comparison for 13 meV | p.3, 6, 9 | matches | none seen | high |
| [20] Fan et al. 2015 | STM gap range | p.3–4, 6 | matches | none seen | high |
| [22] Zhang et al. 2020 | STM gap range; defect states | p.3, 7, 9 | matches (doi:10.1038/s42005-020-0351-1) | none seen | high |
| [29] Ko et al. 2021 | basis of decay-rate method | p.3, 6 | matches | none seen | high |
| [30] Ko et al. 2022 | κA ≈ 2κN | p.6 | matches | none seen | high |
| [31] Maksymovych et al. | mixed-process reading | p.6 | arXiv:2601.20798 read; journal record not checked | none seen | high |
| [32] Ko et al. 2023 | mixed-process reading; method | p.3, 6 | matches | none seen | high |
| [37] Sukhachov et al. 2023 | GA ∝ GN² | p.6 | matches | none seen | high |
| [28] Tanaka et al. 2018 | STM gap range | p.3–4 | matches | none seen | medium (not read) |
| [2] Hsu et al. 2008 | bulk Tc | p.2 | matches | none seen | medium |
| [36] BTK 1982 | GA scaling | p.6 | matches | none seen | medium (not read) |

Background, low priority: [1], [3]–[19], [21], [23]–[25], [27], [33]–[35], [38]–[44]. Records looked up for [1], [3], [9], [12], [40], [41], [43], [44] (match); the others not checked.

Incomplete or placeholder citations: none found. The Supporting Information statement (p.12) names no file.

Relevant work not cited: a source on set-point (stabilisation) artefacts in STS mapping, for example Macdonald et al. [C-009]; a reader would expect the issue addressed because Fig. 3d is computed from maps stabilised by a constant-current condition.
