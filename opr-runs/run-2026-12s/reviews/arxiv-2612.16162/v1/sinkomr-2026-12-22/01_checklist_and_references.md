# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: LF/ZF μSR with Kubo–Toyabe analysis; effective-parameter modelling of fluctuating fields; dipolar-width estimates of packing; thermal analysis (DSC) and Fox–Flory scaling. Ad hoc items are written for the first three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Sec. IV |
| P-3 | Do reported quantities carry uncertainties? | C-UNCERTAINTY | Table III, Fig. 4 |
| P-4 | Are uncertainties carried into derived quantities and model assumptions? | C-UNCERTAINTY | Λ, T*, Φ, E |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | Mn series |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | headline interpretations |
| P-7 | Is every processing step described (background, fit ranges, fixed parameters)? | C-PROCESSING | Eqs. 12, 13 |
| P-8 | Do features survive other fit choices? | C-PROCESSING | Table III |
| P-9 | Is the evidence in proportion for tier-3 claims, with independent lines? | C-EVIDENCE | packing, JG |
| P-10 | Do abstract and summary match the results? | C-EVIDENCE | abstract, Sec. VI |
| P-11 | Are samples and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY | 34 %, 0.83, θ, fits |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3–5 |
| P-14 | Is the number of independent samples per trend stated and enough? | C-STATISTICS | four samples |
| P-15 | Does scatter fit the error bars, and do fits describe the data within them? | C-STATISTICS | Fig. 3 |
| P-16 | ad hoc: Is the Kubo–Toyabe description tested against field dependence at several temperatures, with goodness of fit? Benchmark C-006. | ad hoc | Fig. 2 |
| P-17 | ad hoc: Is the static width compared with a dipolar second-moment calculation including nearest protons? Benchmark C-007. | ad hoc | Λintra, Eq. 14 |
| P-18 | ad hoc: Has the effective-parameter model been validated for the line shape and number of modes used? Benchmark C-002. | ad hoc | Eqs. 5, 6 |
| P-19 | ad hoc: Are the effective parameters from the fitted equations consistent with the plotted curves? Benchmark C-002. | ad hoc | Table III, Fig. 3 |

No separate image-duplication item: the figures are plots of different samples (the only spectrum figure is one sample at one temperature).

## Part B: Reference triage

Records were checked with `verify_citations.py`; DOIs were taken from the links in the PDF (refs 5, 10, 11 re-run with the full DOI).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 6 | source of DFT Mu⁺ result, yields, E energy, high-cis contrast | pp.2–3, 5, 7 | matches | none found | high |
| 9 | basis of Eqs. 5, 6 | pp.2, 4 | matches | none found | high |
| 3 | source of 0.118 eV (with 6) | p.5 | matches | none found | medium |
| 2 | E and JG time scales | p.1 | matches | none found | medium |
| 25, 26 | Me ≈ 2 kDa | p.6 | match (26: record lists no authors) | none found | medium |
| 27, 28 | Fox–Flory | p.6 | match | none found | medium |
| 29 | Simha–Boyer ΔαTg = 0.113 | p.7 | matches | none found | low |

Background, records match: 4, 5, 7, 8, 10–13, 16–20, 22, 23. With notices: 14 (erratum, which is ref. 15) and 21 (correction, doi:10.1063/5.0253759); neither carries a claim of this paper beyond background citation. Ref. 1 (book) and ref. 24: not checked (no identifier for 1; 24 has a DOI link in the list's preprint but was not resolved).

- No placeholder citations found.
- Relevant work not cited: A. Arbe, D. Richter, J. Colmenero, B. Farago, Phys. Rev. E 54, 3853 (1996) (C-003), a neutron and dielectric study of the α and β relaxations in 1,4-polybutadiene that assigns β to mainly intrachain motion; a reader would expect it where JG motion is assigned in this polymer.
