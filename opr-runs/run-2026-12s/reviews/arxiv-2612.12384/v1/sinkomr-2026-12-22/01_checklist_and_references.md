# Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is analysis described enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | Figs. 6, 8, 9 |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | abstract, listing, text, figures |
| P-4 | Do numbers, units and figures agree? | C-CONSISTENCY 2, 3 | Figs. 3, 5, 8, 9 |
| P-5 | Controls, alternatives, evidence in proportion? | C-CONTROLS 1, 3; C-EVIDENCE 1-4 | headline claims |
| P-6 | Sample counts, scatter, uncertainties, calibration? | C-STATISTICS 1, 4; C-UNCERTAINTY | quantities |
| P-7 | Critical exponent: is window and Tc dependence shown? (benchmark: exponent values, arXiv:cond-mat/0605083) | ad hoc, critical scaling | Fig. 6a |
| P-8 | Is finite-size collapse shown and rival classes tested? (benchmark: same) | ad hoc, critical scaling | Sec. 2.3 |
| P-9 | Are model results tied to the model actually simulated? (benchmark: primary HoAgGe studies, arXiv:2003.06483, 2505.22544) | ad hoc, Monte Carlo | Sec. 2.3 |
| P-10 | Both field sweeps, rates and history shown for hysteresis? (benchmark: arXiv:2311.14626) | ad hoc, magnetometry | Figs. 6, 9 |
| P-11 | Are all symmetry-allowed tensor components stated? (benchmark: arXiv:2505.22544) | ad hoc, symmetry | Sec. 2.4 |
| P-12 | Is the AHC decomposition and geometry reported with uncertainty? (benchmark: doi:10.1073/pnas.2401970121) | ad hoc, Hall | Fig. 8 |
| P-13 | Is a topological Hall term separated from M-nonlinear and band effects? (benchmark: arXiv:2311.14626 supplement) | ad hoc, Hall | Fig. 8c |
| P-14 | Second harmonic: domain-state reversal and heating control? (benchmark: doi:10.1103/gfl2-bsjk) | ad hoc, nonlinear transport | Fig. 8e |
| P-15 | Can diffraction separate proposed degenerate structures? (benchmark: arXiv:2311.14626) | ad hoc, neutron refinement | Sec. 3.3 |

Techniques with ad hoc items: critical scaling, Monte Carlo, magnetometry, symmetry analysis, Hall analysis, nonlinear transport, neutron refinement. C-CONTROLS 2 (blinding) was dropped as not applicable.

## Part B: Reference triage

The list has 103 entries. Record check: a Crossref bibliographic query was run on all of them in this run. Where the query returned a different work or nothing, the record was looked up by identifier for those a claim leans on. That automated check is coarse; background entries are not individually confirmed.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| [37] Zhao 2020 Science | main source for Secs. 2, 3.1 | throughout | matches | high |
| [38] Zhao 2024 Nat. Phys. | sole source, Sec. 3.3 | Sec. 3.3, Fig. 9 | matches | high |
| [39] Zhao 2026 PRX | main source, Secs. 2.2-2.4 | Figs. 4-6 | matches | high |
| [41] Miyamoto 2025 PRL | sole source for nonlinear transport | Sec. 3.2 | matches | high |
| [43] Roychowdhury 2024 PNAS | sole source for Hall claims | Sec. 3.2, Fig. 8 | mismatch: authors printed with given names as surnames; article number printed "01970", is e2401970121 | high |
| [100] Wang 2026 PRResearch | Ce3MgBi5 | Sec. 3.3 | matches | medium |
| [101] Han 2026 PRB | Ce3MgBi5 ground state | Sec. 3.3 | not confirmed by Crossref query; manuscript read at OSTI | medium |
| [46] Wu 2025 PRB | Raman | Sec. 2.1 | matches | medium |
| [49] Li 2025 PRB | anisotropy | Sec. 2.1 | matches | medium |
| [20] Wills 2002 PRB | J1-J2 model | Sec. 1 | matches | medium |
| [42] Li 2022 PRB | transport | Sec. 1 group | matches | low |
| [33] Branford 2012 Science | Table 1 row | Table 1 | matches | low |

Background, low priority (all other entries [1-19, 21-32, 34-36, 40, 44, 45, 47, 48, 50-99, 102, 103]): no notice checked beyond the query; entries whose query did not return the cited work were [1, 4, 5, 26, 50, 54, 60, 68, 69, 70, 79, 81, 82, 93, 94, 95], which mostly reflects the query method (books, errata, missing page fields) and is not reported as an error.

Placeholder citations: none. Citation ranges that look misnumbered: [85-92] for Mn3X order (includes dilatometry [85, 86], a toroidal-moment review [87] and pyrochlores [88-90]); [88-98] in Sec. 3.3 for noncollinear antiferromagnets (includes pyrochlores). Relevant uncited work: the 2024 Monte Carlo study of partial order in kagome Ising models (arXiv:2310.02803), for the J1-J2 route.
