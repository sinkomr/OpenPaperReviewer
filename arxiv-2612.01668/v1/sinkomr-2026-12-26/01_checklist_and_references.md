# Phase 1: Checklist and reference triage

## Part A: Checklist

Dropped core items: C-CONTROLS 2 (randomization and blinding does not apply to deterministic device measurements); C-STATISTICS 2 (no significance tests are used).

Techniques: (i) acoustoelectric transport and RF S-parameter measurements of SAW devices; (ii) laser switching of PCM films; (iii) optical beam-deflection imaging; (iv) finite-element simulation. Ad hoc items were written for (i) and (iv).

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are data available, and where? | end of paper |
| P-2 | C-AVAILABILITY | Are code and analysis steps sufficient to repeat? | Methods, S4 |
| P-3 | C-UNCERTAINTY | Do headline quantities carry uncertainties? | dB/µm, π shifts, contrasts |
| P-4 | C-UNCERTAINTY | Are uncertainties and model constants carried into derived values? | group delay, group velocity |
| P-5 | C-UNCERTAINTY | Is calibration described (VNA, probe, tilt)? | Methods |
| P-6 | C-CONTROLS | Is there a control where the effect should be absent? | AE current, phase shift |
| P-7 | C-CONTROLS | Is each ordinary alternative tested by measurement? | mechanism claims |
| P-8 | C-PROCESSING | Is every processing step described with parameters? | time-gating, wavelet filtering |
| P-9 | C-PROCESSING | Are unprocessed data shown or available? | surface-tilt maps |
| P-10 | C-PROCESSING | Do features survive reasonable processing choices? | Figs. 3D, 5C, 5E, S5 |
| P-11 | C-EVIDENCE | Is there independent support for each headline claim? | all |
| P-12 | C-EVIDENCE | Do conclusions match results in scope? | abstract, conclusion |
| P-13 | C-EVIDENCE | Is any value beyond an established limit (K²/2)? | Figs. 2C, 4C, S5 |
| P-14 | C-CONSISTENCY | Same values and samples everywhere? | text, figures, supplement |
| P-15 | C-CONSISTENCY | Can quoted numbers be recomputed? | all derived numbers |
| P-16 | C-CONSISTENCY | Do figures show what the text says? | all figures |
| P-17 | C-CONSISTENCY | Do separate measurements show separate data? | cycles, map panels |
| P-18 | C-STATISTICS | Is the number of devices stated? | all devices |
| P-19 | C-STATISTICS | Are exclusions and choices of shown data disclosed? | frequencies, devices |
| P-20 | C-STATISTICS | Is the scatter plausible for the method? | Fig. 2C, S2 |
| P-21 | ad hoc | Do measured attenuation and velocity contrasts obey the thin-film acoustoelectric relations for the measured sheet conductance? Benchmark: Müller et al. (C-001), Eqs. 2-6. | Figs. 1, 2 |
| P-22 | ad hoc | Is the acoustoelectric current separated from rectification or heating, for example by reversing the SAW direction? Benchmark: unverified judgement. | Fig. 2D |
| P-23 | ad hoc | Is a phase shift taken from wrapped S21 phase unambiguous and consistent across devices? Benchmark: unverified judgement. | Figs. 4C, 5D |
| P-24 | ad hoc | Is retention of a programmed PCM state measured over a stated time? Benchmark: unverified judgement. | all devices |
| P-25 | ad hoc | Is measured data compared quantitatively with the corresponding simulation? Benchmark: unverified judgement. | Figs. 3B, S4 |

## Part B: Reference triage

Records were looked up with verify_citations.py: 47 records with identifiers were checked, 46 matched; the one reported mismatch (ref. 36, first author) comes from a dotless i in the text extraction of "Ríos" and is not an error.

| Ref. | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 31 Wixforth 1989 | theoretical basis (Eqs. 1-2) | p. 3 | matches | none | high |
| 30 Kato 2005 | source of GST conductivity in Fig. 1A | p. 4 | matches | none | high |
| 32, 3 | source of K²eff | p. 5 | 32 matches; 3 not checked (book) | none | high |
| 23 Shao 2022 | prior approach and its numbers | p. 2, S6 | matches | none | medium |
| 26 Zhang 2026 | closest prior work | p. 2, S6 | matches | none | high |
| 14 Xu 2025 | thermoacoustic numbers | S6 | matches | none | medium |
| 21 Müller 2005 | prior thermal approach | p. 2, S6 | matches | none | medium |
| 25 Rotter 1998, 24 | gate tuning; numbers in S6 | p. 2, S6 | match | none | medium |
| 40 Weinreich 1959 | AE current relation | p. 6 | matches | none | medium |
| 35 Najmi 2026 | prior simulation | p. 5 | matches | none | medium |
| 43 Yamagata 2023 | waveguide principle | p. 9 | matches | none | medium |
| 39 El-Hinnawy 2013 | GeTe RF switches | p. 5 | matches | none | medium |
| 20 Yamaguchi 1980 | magnetoelastic number | S6 | matches | none | medium |

Background, low priority, records matching (those without an identifier, refs. 1, 3, 29, 50-53, 55, 56, not checked): 2, 4-13, 15-19, 22, 27, 33, 34, 36, 41, 42, 44-49, 54. Notices on records: ref. 28 (Wuttig and Yamada 2007) has an erratum, doi:10.1038/nmat2077; ref. 37 (Feldmann et al. 2021) has a correction, doi:10.1038/s41586-021-03216-9. Both are cited as background only.

Incomplete or placeholder citations: none seen. Uncited relevant work: none that can be named from a source opened in this run.
