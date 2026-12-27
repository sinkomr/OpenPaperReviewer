# Phase 1: Checklist and reference triage

## Checklist

Techniques: transport critical current vs field angle (four-probe, 77 K); Blatter-type scaling analysis; vortex-path (Gaussian/Lorentzian) fitting; anisotropic-pinning-model fitting.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or described enough to redo? | C-AVAILABILITY | Figs. 3-14, Tables 2-4 |
| P-2 | Are uncertainties on Ic, angle and fit parameters given? | C-UNCERTAINTY | Tables 1-4 |
| P-3 | Are there controls (polarity, remounting, zero angle, surface/self-field) and nulls? | C-CONTROLS | Figs. 3-5 |
| P-4 | Are processing and fitting steps stated (data selection, fit function, R definition)? | C-PROCESSING | Tables 2-4 |
| P-5 | Is the evidence in proportion to each claim? | C-EVIDENCE | conclusions |
| P-6 | Do equations, tables, figures and text agree? | C-CONSISTENCY | whole paper |
| P-7 | How many samples per composition, and are comparisons between models statistically meaningful? | C-STATISTICS | Table 1, conclusions |
| P-8 | Is mass-anisotropy scaling tested as Ic(H,θ)=Ic(H·ε(θ)) across fields, not only by fitting ε to one curve? (benchmark: Blatter et al. 1992; Wimbush & Long 2012) | ad hoc (scaling) | Figs. 7, 8 |
| P-9 | Is the angle convention stated and consistent between equations and data? (benchmark: Guryev et al. 2021, the APM source) | ad hoc (APM) | Eqs. 1, 6, 7 |
| P-10 | Is surface-barrier asymmetry excluded when Ic depends on current polarity? (benchmark: Harrington et al. 2009) | ad hoc (transport) | Fig. 5 |
| P-11 | Are vortex-path components constrained and reproducible from the listed parameters? (benchmark: Wimbush & Long 2012) | ad hoc (VPM) | Table 3 |

No core card was dropped.

## Reference triage

Record check by `verify_citations.py` (Crossref) on all 34 references with DOIs.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 28 | source of Eqs. (6), basis of APM | p.6 | matches | high |
| 33 | sole support: c-axis tilt correlates with asymmetry | p.16 | matches | high |
| 34 | sole support: demagnetisation role in asymmetry | p.16 | matches | high |
| 13 | theoretical basis of scaling | p.3 | matches | medium |
| 12 | γ independent of T and H | p.3 | matches | medium |
| 25 | basis of APM | p.5 | matches | low (not opened) |
| 3, 18, 19 | vortex path model | pp.4-5 | match | low (not opened) |
| 24, 26, 27, 29 | APM experiments | pp.5-6 | 29 lookup failed (HTTP 429; DOI resolves) | low |

Background, low priority: 1-2, 4-11, 14-17, 20-23, 30-32. Problems: [10] DOI printed as 10.1088/13616668/ac95d6 (hyphen missing; 10.1088/1361-6668/ac95d6 resolves); [14] first author printed "Civare", record "Civale"; [31] and [1], [29] not confirmed in Crossref (lookup not found or HTTP 429) but each DOI resolves at doi.org. No record lists a retraction or correction.

Placeholders: none. Relevant work not cited: Blatter, Geshkenbein and Larkin, Phys. Rev. Lett. 68, 875 (1992), the original scaling paper; Harrington, MacManus-Driscoll and Durrell, "Practical vortex diodes from pinning enhanced YBa2Cu3O7−δ" (2009), which reports polarity-dependent Jc from asymmetric surface barriers in-plane, the obvious alternative for Fig. 5.
