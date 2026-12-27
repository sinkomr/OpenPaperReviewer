# Phase 1: Checklist and reference triage

## Part A: Checklist

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis code available or described enough to redo? | C-AVAILABILITY | all |
| P-2 | Do 4.5%, 17%, 0.29 meV, shoulder amplitudes and densities carry uncertainties? | C-UNCERTAINTY | Figs. 2 |
| P-3 | Is energy resolution / electron temperature calibrated and shown? | C-UNCERTAINTY | p. 8 |
| P-4 | Is there a control where the effect should be absent (reference superconductor, positive PDW-like case)? | C-CONTROLS | Figs. 2, 4 |
| P-5 | Are alternatives to the claimed interpretation (ungapped sheets, Bogoliubov Fermi states, matrix elements, batch differences) tested by measurement? | C-CONTROLS | gap claims |
| P-6 | Are subtraction, smoothing, flattening, windowing and normalization stated and robust? | C-PROCESSING | Figs. 2, 4 |
| P-7 | Is evidence proportionate, with more than one line per headline claim? | C-EVIDENCE | all |
| P-8 | Are abstract and discussion statements no stronger than the results? | C-EVIDENCE | abstract |
| P-9 | Are values and sample lists consistent, recomputable, and shown in figures? | C-CONSISTENCY | all |
| P-10 | Are the number of independent samples/regions/spectra and the selection of representative data stated and shown? | C-STATISTICS | Figs. 2, 3 |
| P-11 | STS gap shape: is the zero-bias floor compared with the thermal, modulation and instrumental broadening expected for a full gap, using a reference spectrum? | ad hoc (benchmark C-001, C-002: both report a calibrated electron temperature; C-002 from a reference crystal) | Fig. 2 |
| P-12 | STS maps: is the lock-in modulation small compared with the energy feature being imaged? | ad hoc (unverified judgement; follows from lock-in averaging over ±√2 Vrms) | Fig. 3 |
| P-13 | Fourier analysis of periodic order: is piezo drift corrected, and does the null hold for short-range order and small q mismatch? | ad hoc (benchmark C-003: drift correction before PDW analysis) | Fig. 4 |
| P-14 | PDW test: is the superconducting gap or coherence-peak height mapped, as in the reports being addressed? | ad hoc (benchmark C-003, C-002) | Fig. 4, discussion |

No core card was dropped. Ad hoc items cover STS gap spectroscopy (P-11, P-12) and Fourier/PDW analysis (P-13, P-14). Resistivity and topography have no ad hoc items.

## Part B: Reference triage

Records were looked up by DOI or arXiv id with `verify_citations.py` (46 identifiers taken from the PDF's links). All 45 that resolved match; [2] failed on rate limiting and was confirmed through OpenAlex (title and authors' compound agree). No retraction or correction notice was reported by Crossref.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [30] Xu 2021 | shoulder, line shapes, vacancy; view being explained | p. 1, 2, 3, 5 | matches | high |
| [31] Chen 2021 | PDW being tested; V-shaped spectra | p. 1, 3, 4, 5 | matches | high |
| [41] Jin 2022 | theory basis of the PDW test | p. 1, 4, 8 | matches | high |
| [38] Deng 2024 | cited for 2×2 modulation | p. 1 | matches | high (bears on the gap interpretation) |
| [32] Song 2026 | U/V spectra | p. 1 | matches | high (same) |
| [40] Greenberg 2026 | no PDW; 3/4 peaks | p. 1, 5 | matches | high |
| [27] Grant 2025 | ξab; nodeless bulk | p. 1, 2, 5 | matches | medium |
| [29] Roppongi 2023 | irradiation | p. 1, 5 | matches | medium |
| [33] Zhao 2024 | residual DOS | p. 1, 5 | matches | medium |
| [35] Mine 2025 | gap anisotropy | p. 1, 5 | matches | medium |
| [22]–[26], [28], [36], [37], [46] | nodeless/anisotropy/PDW support | p. 1, 5 | match | medium |

Background, low priority (records match, no notices): [1]–[21], [34], [39], [42]–[45].

Incomplete or placeholder citations: none found.

Relevant uncited work: none named. The point that matters here is how cited works [32] and [38] are used, not a missing one.
