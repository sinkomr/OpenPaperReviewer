# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply; none dropped. Techniques: THz harmonic generation with a QCL pump and FTIR detection (ad hoc P-24 to P-28), Shubnikov-de Haas Landau-fan analysis (P-29), finite-element resonator modelling (P-30).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data available, and where? | C-AVAILABILITY | p. 17 |
| P-2 | Is code or analysis detail sufficient? | C-AVAILABILITY | p. 17, SI |
| P-3 | Does each quantity carry an uncertainty with a stated origin? | C-UNCERTAINTY | Tables 1, 2 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | χ3, A/B |
| P-5 | Are detector, filter and optics responses calibrated? | C-UNCERTAINTY | CE |
| P-6 | Is there a comparison in which the harmonic should be absent? | C-CONTROLS | Figs. 2c, 5 |
| P-7 | Were analysis choices protected from expectation? | C-CONTROLS | peak picking |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | origin of harmonics |
| P-9 | Is every processing step described? | C-PROCESSING | spectra, normalization, smoothing |
| P-10 | Are unprocessed data shown for headline results? | C-PROCESSING | Fig. 5 |
| P-11 | Do features survive reasonable processing choices? | C-PROCESSING | Figs. 2c, 5 |
| P-12 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE | origin, χ3 |
| P-13 | Is there more than one independent line of evidence? | C-EVIDENCE | headline claims |
| P-14 | Do conclusions match specific results? | C-EVIDENCE | abstract, p. 15-16 |
| P-15 | Are values beyond established limits or best values accounted for? | C-EVIDENCE | χ3, field enhancement, CE at zero pump |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | spot size, filter, frequencies |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY | χ3, n_SdH, A/B |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 3, 4, 5 |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2c, 5 |
| P-20 | Are sample and scan numbers stated? | C-STATISTICS | all harmonic spectra |
| P-21 | Are conclusions based on effect size against noise? | C-STATISTICS | peak detection |
| P-22 | Are selection and stopping choices disclosed? | C-STATISTICS | spectra shown |
| P-23 | Does the scatter fit the stated measurement? | C-STATISTICS | Figs. 2c, 5, SI power dependence |
| P-24 | Is the pump-power exponent of each harmonic measured at its own spectral line? (benchmark: Stensberg et al. [C-001]) | ad hoc | SI S11 |
| P-25 | Are bare-resonator and film-free controls measured in the harmonic band? (benchmark: Di Gaspare et al. 2024 [C-003]) | ad hoc | Figs. 2c, 5 |
| P-26 | Is the polarization dependence measured for each claimed harmonic? (benchmark: [C-003]) | ad hoc | Fig. 5 |
| P-27 | Is each harmonic at n times the measured pump frequency within the resolution? (arithmetic) | ad hoc | Figs. 2b, 2c, 5 |
| P-28 | Is high-pass filter transmission at pump and harmonics given and applied? (benchmark: [C-003]) | ad hoc | CE |
| P-29 | Is the carrier density from the SdH frequency consistent with the assumed level degeneracy? (unverified judgement; textbook relation n = g e F / h) | ad hoc | SI S9 |
| P-30 | Are repeated simulations of one structure consistent with each other? (unverified judgement) | ad hoc | Figs. 1, 4, S3, S5 |

## Part B: Reference triage

Record checks by `verify_citations.py`. Numbers are the main-text list; "S" numbers are the SI list.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 39 Stensberg 2024 | prior SHG in Bi2Se3; theoretical basis | intro, p. 7, p. 14 | matches | none | high |
| 40 Tielrooij 2022 | prior THG; basis of interpretation | intro, p. 7, p. 8 | matches | none | high |
| 27 Di Gaspare 2024 | model and benchmark CE | intro, p. 7, p. 8, p. 13 | matches | none | high |
| 19 Sirtori 1992 | source of comparison number | intro | matches | none | high |
| 44 Bai 2021 | even/odd harmonics from TI surfaces | intro, p. 14 | matches | none | high |
| 43 Niesler 2011 | support for surface-state SHG | intro | matches | none | medium |
| 30 Pistore 2023 | film and its parameters | p. 4, p. 7 | matches | none | medium |
| 58 Sobota 2014 | cooling time | p. 8 | matches | none | medium |
| 41 McIver 2012 | surface SHG | intro | matches | none | medium |
| S15 Chudpooti 2021 | sapphire absorption | SI S8 | matches (DOI added by this review) | none | medium |
| 14 Hafez 2018 | χ3 relation | p. 15 | matches | none | medium |

Background (low), record matches unless named: 1-4, 6-13, 15, 28, 62, 64, 65, S14. Mismatch: 5 (cited 2023, record 2018). Record with a notice: 31 (publisher correction, doi:10.1038/s41467-021-27558-0) [C-011]; no claim rests on the corrected content as far as the review checked. Identifier tried for 53 was not found; a Crossref search returns doi:10.1021/nl404363b with the same title. Not checked (background): 16-18, 20-26, 29, 32-38, 42, 45-52, 54-57, 59-61, 63, 66-68. Reference 42 is the preprint of reference 39 listed twice.

Incomplete citations in the text: none found. Reference 2 is attached to a semiconductor-laser χ3 value although it is a topological-insulator review.

Relevant work not cited: none named.
