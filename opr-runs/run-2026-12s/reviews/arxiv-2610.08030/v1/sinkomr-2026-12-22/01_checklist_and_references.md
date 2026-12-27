# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (1) finite-momentum magnon Raman scattering in backscattering; (2) fitting of field-dependent magnon frequencies to a two-sublattice model. Ad hoc items are written for both. No user concerns (standard review).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, or a reason given? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to redo (free and fixed parameters, weights)? | C-AVAILABILITY | Secs. II.3–II.5, App. A–C |
| P-3 | Do reported quantities carry uncertainties with their origin? | C-UNCERTAINTY | Table I, Figs. 2, 6 |
| P-4 | Are uncertainties of fixed constants (HE, n, HMD(0)) carried through? | C-UNCERTAINTY | Table I, Fig. 6 |
| P-5 | Are frequency, field and temperature calibrations described? | C-UNCERTAINTY | Sec. II.1 |
| P-6 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | Figs. 3–5 |
| P-7 | Are ordinary alternatives to each headline reading tested? | C-CONTROLS | Secs. II.2–II.5 |
| P-8 | Are processing steps (Lorentzian fits, peak extraction, ROA) described? | C-PROCESSING | Figs. 2–5 |
| P-9 | Is unprocessed spectral data shown for key results? | C-PROCESSING | Figs. 3–5 |
| P-10 | Do headline claims rest on more than one independent line of evidence? | C-EVIDENCE | abstract |
| P-11 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, Sec. III |
| P-12 | Do any values exceed established limits or prior best without comment? | C-EVIDENCE | velocities |
| P-13 | Does each quantity have one value across text, table and figures? | C-CONSISTENCY | Figs. 2, 5, Table I |
| P-14 | Can derived numbers be recomputed from the quoted inputs? | C-CONSISTENCY | Eqs. (1)–(5), Table I |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–6 |
| P-16 | Do separately labelled panels show different data? | C-CONSISTENCY | Figs. 3–5 |
| P-17 | Is the number of samples stated? | C-STATISTICS | Sec. II.1 |
| P-18 | Does the scatter of fitted values match the quoted error bars? | C-STATISTICS | Fig. 6 |
| P-19 | Is the probed wavevector established from geometry and optical constants, with its spread (absorption, aperture)? Benchmark: Bragg condition as in Hortensius et al., doi:10.1038/s41567-021-01290-4 | ad hoc (Raman) | Eq. (1) |
| P-20 | Is sample temperature under laser illumination checked, and are zero-field and field runs on one temperature scale? Benchmark: unverified judgement | ad hoc (Raman) | Figs. 2, 5 |
| P-21 | Are the fitted parameters separately identifiable from the frequencies used? Benchmark: unverified judgement | ad hoc (fitting) | Sec. II.3 |
| P-22 | Is a velocity at one k measured, or computed from an assumed dispersion law? Benchmark: unverified judgement | ad hoc (fitting) | Figs. 2e, 3c,d |

No core card was dropped.

## Part B: Reference triage

Record checks were run with `verify_citations.py` or a Crossref query on the references read; the printed list gives identifiers only for [25].

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [11] Hamdi 2023 | source of YIG velocity comparison | Secs. I, II.2 | matches | none found | medium |
| [12] Wang 2023 | v0 governed by exchange | Secs. I, II.2 | matches | correction published 17 Aug 2023 (content not read) | medium |
| [18] Besser 1967 | basis of anisotropy model | Secs. I, II.3, II.5, App. C | matches | none found | high |
| [19] Morrish 1994 (book) | basis of Eqs. (3)–(5), A, B | throughout | not checked | — | high (not reachable) |
| [21] Xu 2026, Adv. Mater. | support for velocity behaviour | Secs. I, II.2 | matches | none found | high |
| [22] Li 2026 | velocity behaviour; neglect of in-plane anisotropy | Secs. I, II.2, App. | matches | none found | medium |
| [25] Xu 2026, Nat. Commun. | support for velocity behaviour; finite-k hematite benchmark | Secs. I, II.2 | matches | none found | high |
| [34] Hortensius 2021 | Bragg condition, dispersion law | Sec. II.1 | matches | none found | medium |
| [36] Sherman & Waite 1985 | 1.98 eV transition | Sec. II.1 | not checked | — | medium |
| [37] Chou 2012 | THz benchmark for k = 0 | Fig. 2c | matches | none found | medium |
| [38] Bae 2022 | CrSBr velocity comparison | Sec. II.2 | matches | none found | medium |
| [41] Lebrun 2019 | source of HE = 1040 T | Sec. II.3, II.5 | matches | none found | high |
| [45] Artman 1965 | source of HMD(0) | Sec. II.5 | matches | none found | high |
| [47] Callen & Callen 1966 | temperature law of HK2 | Sec. II.5 | matches (title) | none found | medium |

Background, low priority, not checked (no identifier printed): [1]–[10], [13]–[17], [20], [23], [24], [26]–[33], [35], [39], [40], [42]–[44], [46], [48]–[50].

- **Incomplete citations:** none with placeholders. [33] is a review-type article on Cr2O3 cited in the sentence describing the hematite measurement.
- **Uncited work:** none named.
