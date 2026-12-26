# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards all apply. Dropped items: C-CONTROLS 2 (randomization and blinding) is kept only as a note; C-EVIDENCE 1 has no tier-3 claim to apply to.

Techniques: co-sputtering and WDS; XRD (grain size, lattice parameter); TEM; indentation; four-point probe; DFT; MD growth. Ad hoc items written for XRD, TEM, MD and resistivity.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | data statement |
| P-2 | Do samples and values agree between text, figures and dataset? | C-CONSISTENCY | Figs. 3-5 |
| P-3 | Can quoted numbers and fits be recomputed? | C-CONSISTENCY | pp. 8-10 |
| P-4 | Do figures show what the text says, with all data visible? | C-CONSISTENCY | Figs. 3-5 |
| P-5 | Is there a comparison where the effect should be absent (pure Cu)? | C-CONTROLS | all series |
| P-6 | Are alternatives tested by measurement? | C-CONTROLS | mechanisms |
| P-7 | Do two independent methods support each headline? | C-EVIDENCE | structure claims |
| P-8 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusions |
| P-9 | Are processing steps and fit ranges described? | C-PROCESSING | XRD, fits |
| P-10 | Number of independent films; repeated use of one film? | C-STATISTICS | fits |
| P-11 | Effect sizes with uncertainties? | C-STATISTICS / C-UNCERTAINTY | H, ρ, d, a |
| P-12 | Calibration described? | C-UNCERTAINTY | WDS, XRD, H |
| P-13 | Is Scherrer used within its range, with instrumental and strain broadening handled? Benchmark: Miranda & Sasaki, Acta Cryst. A 74, 54 (2018), doi:10.1107/S2053273317014929 | ad hoc (XRD) | p. 3, Fig. 3 |
| P-14 | Is chemical location of the solute mapped (EDS/EELS/APT), since bright-field contrast alone cannot show it? Unverified judgement | ad hoc (TEM) | Fig. 1 |
| P-15 | Is the interatomic potential fitted to the binary it simulates? Benchmark: arXiv:2208.02223 (limits of mixing-rule cross terms) | ad hoc (MD) | p. 4 |
| P-16 | Are resistivity contributions separated (grain boundary, impurity, second phase)? Unverified judgement | ad hoc (resistivity) | Fig. 5b |

## Part B: Reference triage

Record check: `verify_citations.py` on all 51 entries: 49 match; [28] differs in year (book title says 2019, record 2020; the entry gives no year); [51] is not in the DOI registry queried but resolves at Zenodo. No notices were reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [34] Houska et al. 2025 | basis of Cu-Zr MD and mechanism | pp. 3, 5 | matches | high |
| [31] Zhadko et al. 2026 (SSRN) | earlier Cu-Ta study | p. 2 | matches | high |
| [10] Zhadko et al. 2025 | earlier Cu-Zr study | p. 2 | matches | high |
| [32] Atwater & Darling 2012 | sign and size of mixing enthalpies | pp. 2, 6 | matches | high |
| [33] Zhang et al. 2017 | same | pp. 2, 6 | matches | high |
| [43] Zhou et al. 2004 | Cu-W potential | p. 4 | matches | high |
| [45] Ataalite et al. 2026 | validation of Cu-W potential | pp. 4, 6 | matches | medium |
| [46] Wang et al. 2006 | Zr solubility 0.12 % | p. 6 | matches | medium |
| [41], [42] | Cu-Zr, Cu-Ta potentials | p. 4 | match | medium |
| [8], [50] | non-equilibrium Zr solubility | p. 8 | match | medium |
| [47] Miedema 1973 | electronegativity argument | p. 6 | matches | low |

Background, low priority, records match: [1]-[7], [9], [11]-[30], [35]-[40], [44], [48], [49].

- Incomplete or placeholder citations: none found.
- Relevant work not cited: none named.
