# Checklist and reference triage

## Part A: checklist

All seven core cards apply; none dropped. No user concerns. Techniques: resistivity and magnetotransport, XPS/UPS, core-level peak fitting, DFT+U. Ad hoc items were written for the first, third and fourth and for near-E_F photoemission.

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data, code and supplementary items available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and fitted quantities carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2-11, Tables III-VI |
| P-3 | Are contamination and null checks shown? | C-CONTROLS | Sec. IV C |
| P-4 | Are symmetrisation, background and normalisation described? | C-PROCESSING | Figs. 3, 4, 6-11 |
| P-5 | Is the evidence in proportion to each claim? | C-EVIDENCE | Secs. IV, V |
| P-6 | Do text, figures and tables agree, and do controls agree with attributions? | C-CONSISTENCY | whole paper |
| P-7 | Are literature values and statements quoted as the sources give them? | C-CONSISTENCY | Secs. I, IV |
| P-8 | Are alternative explanations addressed for each mechanism? | C-EVIDENCE | Sec. IV |
| P-9 | Quantum linear MR: is the ultraquantum condition (field, pocket, velocity) shown? Benchmark: Wang and Petrovic (arXiv:1604.07819) | ad hoc | Sec. IV A |
| P-10 | Kohler and multiband: are Hall data or carrier changes considered? Benchmark: arXiv:1604.07819 | ad hoc | Fig. 3(e) |
| P-11 | Power law: is the phonon (Bloch-Grüneisen) crossover separated and the window stated? Benchmark: arXiv:2407.01664 | ad hoc | Figs. 2(b), 2(c) |
| P-12 | Is a small temperature effect reproduced, bracketed by several temperatures and cycled? (statistics) | C-STATISTICS | Figs. 3(f), 6(b), Tables III-VI |
| P-13 | DFT versus photoemission: broadening, cross sections and a metric? Unverified judgement | ad hoc | Fig. 4 |
| P-14 | Core-level fitting: line shape, background, constraints, residuals, uncertainty, uniqueness? Unverified judgement | ad hoc | Figs. 7-10 |

## Part B: reference triage

DOI record lookup (scripts/verify_citations.py) matched the records of the references checked ([1]-[24], [26], [28]-[32], [34], [36], [39]-[41]); the one notice reported is a correction on [36] (the lookup gives the article's own DOI for it; the notice was not opened). Reference [25] has no registry record under the DOI tried.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [5] | support for LaCuSb2 SC and no CDW | Secs. I, IV A | mismatch: title names LaAgSb2, the work is on LaCuSb2 | high |
| [6] | source of n ≈ 2.8; SC of LaAgSb2 | Secs. I, IV A | matches | high |
| [21] | Dirac cone, Sb 4d splitting, Ag d states | Secs. I, IV | matches | high |
| [22] | ARPES of LaAgSb2 | Secs. I, IV B | matches | medium |
| [23] | ARPES, nesting, no CDW gap | Secs. I, IV B | matches | high |
| [25] | HAXPES comparison for the CDW claim | Secs. I, IV C | not found in DOI registry | high |
| [29] | MR, Kohler, quantum limit | Sec. IV A | matches | high |
| [32] | linear MR in density-wave metals | Sec. IV A | matches | high |
| [24] | Dirac bands in LaCuSb2 | Sec. I | matches | medium |
| [34] | Sb core-level assignment in CeCuSb2 | Sec. IV C | matches | medium |
| [36] | La 3d final states | Sec. IV C | matches; correction notice | medium |
| [3], [8], [30], [31], [37], [39]-[41] | methods, values, theory | various | matches or not checked ([37]) | medium |

Background, low priority: [1], [2], [4], [7], [9]-[20], [26]-[28], [33], [35], [37], [38], [42]; [27], [33], [35], [37], [38], [42] not checked.

Incomplete citations: none with placeholders. "Sawani et al.[34]" names the author by first name. Relevant uncited work: none named.
