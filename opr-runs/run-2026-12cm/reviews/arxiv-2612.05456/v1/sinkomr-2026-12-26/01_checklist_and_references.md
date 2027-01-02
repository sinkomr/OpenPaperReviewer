# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: solution-cast multilayer films, SEM, FTIR/NMR/DSC, impedance spectroscopy, Weibull breakdown, unipolar D-E loops, leakage current, DFT, phase-field. Ad hoc items were written for breakdown statistics, D-E energy storage and layered dielectrics.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and the supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Figs. 3, 5 |
| P-3 | Are there controls separating cellulose, activation, KNbO3 and layering? | C-CONTROLS | design |
| P-4 | Are processing choices (interpolation at η = 90 %) stated? | C-PROCESSING | Fig. 5d |
| P-5 | Is the evidence in proportion to each claim? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do text, figures and captions agree? | C-CONSISTENCY | whole paper |
| P-7 | Are sample numbers and replication adequate? | C-STATISTICS | Figs. 3, 5 |
| P-8 | Weibull fits: confidence bounds, and are differences between films tested? (benchmark: IEEE 930 guide, C-011) | ad hoc | Fig. 3c-e |
| P-9 | D-E and leakage: fields, frequency, electrode area, specimen number and leakage data reported? (benchmark: C-012) | ad hoc | Fig. 5 |
| P-10 | Is the permittivity consistent with the D-E slope and with series layers? (unverified judgement: textbook electrostatics) | ad hoc | Figs. 3a, 5 |

## Part B: Reference triage

DOIs were not printed; they were recovered from Crossref by the reference text (references 2, 35, 41 and 48 returned a rate-limit error and were not checked). `verify_citations.py` on the other 49 gave 48 matches and one year mismatch (ref. 4: cited 2002, record 2001). Ref. 1 carries a published correction (doi:10.1038/nature17673); no claim under review rests on a number from it. Ref. 23's pages are cited as 576-579; the record gives 2055-2061.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 29 | source of numbers (23.64 J/cm3, 84.2 %) | Sec. 1 | matches | high |
| 30, 32, 33, 47, 53 (and 34, cited for Weibull analysis) | comparison for "outperforms most" | Secs. 2, Fig. 6 | matches | high |
| 21 | source of numbers (17.6 J/cm3, 71.2 %, 510 MV/m) | Sec. 1 | matches | medium |
| 28 | FTIR assignments, conduction model | Sec. 2 | matches | medium |
| 11 | breakdown under heat; Weibull | Secs. 1, 2 | matches | low |
| 24-27 | hydrogen bonding, cellulose | Secs. 1, 2 | matches | medium |
| 41-46, 48-52 | comparison points in Fig. 6 | Sec. 2 | 41, 48 not checked; others match | low |

Background, low priority: 1-10, 12-20, 22, 31, 35-40 (2 and 35 not checked).

Placeholder or missing citations: none found. Uncited work: an independent measurement of the permittivity and modulus of a comparable 6FDA-based polyimide would be expected for the pristine values (e.g. doi:10.3390/polym14030649, C-003).
