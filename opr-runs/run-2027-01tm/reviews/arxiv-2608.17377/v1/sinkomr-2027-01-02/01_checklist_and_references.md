# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (none dropped; statistical-test items apply weakly, as no test is reported).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or described enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do derived widths, magnification and Fresnel number carry uncertainties and calibration? | C-UNCERTAINTY | Sec. II, Table II |
| P-3 | Is there a control in which the effect should be absent (bare crystal, above TN)? | C-CONTROLS | Figs. 2, 4 |
| P-4 | Are alternatives to the interpretation tested by measurement? | C-CONTROLS | Sec. III |
| P-5 | Is every processing step described (cuts, normalisation, fit, added noise)? | C-PROCESSING | Figs. 2-5 |
| P-6 | Do fitted features survive other analysis choices? | C-PROCESSING | Table II |
| P-7 | Does each conclusion match a result, no more strongly? | C-EVIDENCE | abstract, Sec. IV |
| P-8 | Do samples, values and units agree everywhere, and do numbers recompute? | C-CONSISTENCY | Tables I, II; text |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-5 |
| P-10 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 2, 4, 5 |
| P-11 | How many independent images and stripes; how were examples chosen? | C-STATISTICS | Figs. 2, 4 |

Techniques: coherent soft X-ray cone-beam (zone-plate) reflection imaging, and its Fresnel-diffraction analysis. Ad hoc items:

| Item | Question | Benchmark | Where |
|---|---|---|---|
| P-12 | Is cone-beam propagation reduced with the Fresnel scaling theorem (M from focus distance, z_eff = D/M)? | cone-beam near-field practice as described in arXiv:2510.27282 (C-001) | Sec. II, III |
| P-13 | Is the Fresnel-integral argument u = sqrt(2/(λz)) x used? | arXiv:2201.03431 (C-002) | Eq. (1) and text |
| P-14 | Is the magnification calibrated on a known object on the sample? | Kim et al. 2018 used a burnt-spot grid (C-003) | Sec. II |
| P-15 | Is the object's transmission and phase (film height, optical constants) in the model? | unverified judgement | Eq. (1) |
| P-16 | Are illumination non-uniformity and finite coherence treated? | unverified judgement | Figs. 2-4 |

## Part B: Reference triage

Records were looked up with `verify_citations.py` for every reference with a DOI.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [38] Kim 2018 | the technique; prior result | Sec. I; abstract | matches | none | high |
| [39] Kim 2022 | thermal dynamics claim | Sec. I | matches | none | medium |
| [40] Yan 2019 | crystal growth | Sec. II | matches | none | medium |
| [41] Lee 2013 | TN | Sec. II | matches | none | medium |
| [42] Zeugner 2019 | TN | Sec. II | matches (year check affected by the truncated text given to the script) | none | medium |
| [43] Komrska 1967, [44] Šmíd 2012, [45] Amiri 2007 | Eq. (1) | Sec. III | matches ([44]: first-author flag is a diacritic) | none | medium; Eq. (1) checked by derivation |
| [46] Goodman, Fourier Optics | Fresnel number | Sec. III | not checked (book; author printed as "W. Goodman") | — | medium |
| [47] Sass 2020 | domain-wall thickness 500 nm | Sec. III, Fig. 5 | matches | none | high |

Background, low priority: [1]-[37]. Records match, except that the script flagged the year for [22] and [35] on reference text truncated before the year. Notices on records: [3] erratum (doi:10.1016/j.precisioneng.2021.03.007), [6] correction (doi:10.1038/ncomms7612), [12] erratum (doi:10.1134/s106377452134006x). [1], [8], [10] not checked (books, no DOI).

Incomplete or placeholder citations: none found.

Relevant work not cited (used as benchmarks above): C-001 and C-002 are sources for textbook relations, not claimed omissions.
