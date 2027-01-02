# Phase 1: checklist and reference triage

## Part A: checklist
Techniques: Bragg coherent diffraction imaging (BCDI) and EAM molecular statics. Ad hoc items written for both.

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are data, code and inputs available? | p.15 |
| P-2 | C-UNCERTAINTY | Do strain values and maps carry uncertainties and resolution? | Figs. 5-10 |
| P-3 | C-CONTROLS | Are alternatives to each interpretation tested (same potential, same size)? | Figs. 7, 8, 10 |
| P-4 | C-PROCESSING | Are phasing, isosurface, averaging and scaling steps stated and robust? | Methods, Figs. 3, 6 |
| P-5 | C-EVIDENCE | Is "quantitative" agreement shown with a metric? Do conclusions match results? | Abstract, Conclusion |
| P-6 | C-CONSISTENCY | Same values everywhere; figures show what text says; repeated data marked? | all |
| P-7 | C-STATISTICS | How many particles underlie each statement? | all |
| P-8 | ad hoc (BCDI) | Is the phase-to-displacement sign convention stated correctly? Benchmark: Carnis et al. 2019, doi:10.1038/s41598-019-53774-2 | Eqs. 1-3 |
| P-9 | ad hoc (BCDI) | Is the measured strain amplitude above reconstruction artefacts and isosurface sensitivity? Benchmark: same | Figs. 5, 7, 8, 10 |
| P-10 | ad hoc (MS) | Is the potential validated for surface stress and elastic constants of the metal? Benchmark: Foiles et al. 1986, doi:10.1103/PhysRevB.33.7983 | p.9 |
| P-11 | ad hoc (MS) | Is scaling from small to real size justified by surface-stress elasticity (strain ~ 1/size)? Benchmark: Eq. 1 of Dupraz et al. 2022, doi:10.1038/s41467-022-30592-1 | Figs. 5, 10 |

No core card was dropped.

## Part B: reference triage
Records were looked up with verify_citations.py for the 45 references with a DOI or arXiv id: 40 match; refs 19 and 26 flag only a name-format difference; refs 32, 62, 67 returned no record (identifiers broken across lines in the reference list, or a software DOI). Ref. 46 carries an erratum (doi:10.1038/nmat2702) and ref. 56 a correction (doi:10.1038/s41598-020-75649-7); neither carries a claim whose verdict depends on the corrected item as far as the notices' records show (the notices themselves were not read).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 51 | prior MS-BCDI comparison on the same particles | p.14 | matches | high |
| 38 | main potential | pp.5, 9 | matches | high |
| 39 | second potential | pp.5, 9 | not checked beyond title | high |
| 44 | transferability argument | p.9 | matches | medium |
| 43 | OVITO strain method | p.5 | matches title | medium |
| 16 | RMD/FEA example | p.14 | matches | medium |
| 54, 55 | MLIP performance | p.14 | matches | medium |
| 33 | theoretical surface energies | p.2 | matches title | medium |
| 6, 34, 46, 49, 15, 50, 52, 47, 48 | supporting statements | various | matches (46: erratum) | low to medium |

Background, low priority (not flagged unless noted): 1-5, 7-14, 17-32, 35-37, 40-42, 45, 53, 56-69.

Incomplete or placeholder citations: ref. 68 has no venue or year; ref. 25 is "Unpublished".
Uncited relevant work: Carnis et al. 2019 (doi:10.1038/s41598-019-53774-2), on sign convention, artefacts and isosurface in BCDI strain; a reader would expect it next to Eqs. 1-4 and the isosurface remark.
