# Checklist and reference triage

## Part A: Checklist

Core cards. No tier-3 claim is made, so C-EVIDENCE 1 is dropped. C-CONTROLS 2 (randomization, blinding) is dropped as not applicable to band mapping.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the figures available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described enough to repeat? | C-AVAILABILITY | methods |
| P-3 | Do energies and momenta carry uncertainties? | C-UNCERTAINTY | Figs. 1–2 |
| P-4 | Are uncertainties carried into derived statements? | C-UNCERTAINTY | kz, EF |
| P-5 | Are EF, energy and momentum calibrations described? | C-UNCERTAINTY | methods |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | surface states |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | SP, VHS, SS |
| P-8 | Is every processing step described? | C-PROCESSING | second derivatives |
| P-9 | Are unprocessed data shown for headline features? | C-PROCESSING | Figs. 1(c), 2(d,e) |
| P-10 | Do features survive processing choices? | C-PROCESSING | Fig. 2(d,e) |
| P-11 | Does more than one line of evidence support each headline? | C-EVIDENCE | headlines |
| P-12 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-13 | Is any value beyond an established limit? | C-EVIDENCE | VHS in 3D |
| P-14 | Same samples and values everywhere? | C-CONSISTENCY | whole paper |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | kz, parity |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 2, 4 |
| P-17 | Are separate measurements separate data? | C-CONSISTENCY | Fig. 2(a) and ref. 16 |
| P-18 | Number of crystals and cleaves stated? | C-STATISTICS | methods |
| P-19 | Effect sizes given? | C-STATISTICS | not a statistical study |
| P-20 | Are selection choices disclosed? | C-STATISTICS | cuts, photon energies |
| P-21 | Is scatter consistent with the measurement? | C-STATISTICS | spectra |

Ad hoc items were written for ARPES and for DFT topology.

| Id | Question | Technique | Benchmark |
|---|---|---|---|
| P-22 | Is a saddle point shown by dispersion along two directions, visible in spectra or EDC/MDC fits? | ARPES | reviewer's judgement |
| P-23 | Is a surface state shown to be independent of photon energy (kz)? | ARPES | same |
| P-24 | Is kz assigned with a stated final-state model and inner potential? | ARPES | same |
| P-25 | Does the character of a 3D critical point follow from dispersion in all three directions? | band structure | Van Hove 1953, doi:10.1103/PhysRev.89.1189 |
| P-26 | Do the claimed topological surface states connect as the parity invariants require? | DFT topology | Fu and Kane 2007, doi:10.1103/PhysRevB.76.045302 |

## Part B: Reference triage

Records were checked with `verify_citations.py` using DOIs found by this review (the paper prints none). No correction or retraction was reported by the lookup for any record checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 16 Tu et al., arXiv:2410.10443 | samples, TC, electride, e-ph coupling | pp. 1, 2 | matches | high |
| 32 Yun et al. 2021 | sole support for oxygen in interstitial sites | p. 3 | matches record; subject unrelated | high |
| 37 Fu and Kane 2007 | theoretical basis of Z2 | p. 5 | matches | high |
| 36 Wang et al. 2013 | symmetry argument for gapped crossings | p. 5 | matches | medium |
| 15 Ziegler et al. 1953 | TC of fcc La | p. 2 | matches | medium |
| 12 Gschneidner, 13 Heiniger, 10 Garde, 11 Smith | La3X superconductivity | p. 1 | matches | medium |
| 35 Haken, Wolf | SOC scaling formula | p. 4 | matches | medium |
| 33, 34 | free-electron final-state kz mapping | p. 3 | matches | medium |

Background, low priority, record matches: 1–9, 14, 17–31.

**Incomplete or placeholder citations:** none. Ref. 35 has no volume or edition.

**Relevant work not cited:** none identified for certain. The paper cites ref. 16 but does not say that ref. 16 already presents ARPES of La3In (its Fig. 4).
