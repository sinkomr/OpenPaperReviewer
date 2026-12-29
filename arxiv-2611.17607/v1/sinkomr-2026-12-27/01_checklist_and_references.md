# Checklist and reference triage

## A. Checklist

Techniques behind the headline: tight-binding diagonalisation, two-terminal transmission, LDOS, and node impedance spectroscopy of an RLC circuit. Ad hoc items are written for the circuit measurement (P-9 to P-12) and for the tight-binding argument (P-13). Dropped core-card items: randomisation and blinding, sample size and significance tests (one circuit, deterministic measurement), image duplication as such.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are measured data and code available? | C-AVAILABILITY | Figs. 2-7 |
| P-2 | Do measured values carry uncertainties, and are component tolerances carried into the predicted frequencies? | C-UNCERTAINTY | Figs. 6, 7 |
| P-3 | Is there a configuration in which the claimed effect should be absent? | C-CONTROLS | Secs. II, IV |
| P-4 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS | Secs. II, IV, V |
| P-5 | Is each step from voltages to plotted impedance described? | C-PROCESSING | Eq. 5 |
| P-6 | Do conclusions match the results in scope and strength? | C-EVIDENCE | Abstract, Sec. V |
| P-7 | Do text, figures, captions and equations agree? | C-CONSISTENCY | all |
| P-8 | Is the number of independent measurements stated? | C-STATISTICS | Sec. IV |
| P-9 | Are the measured component values and inductor series resistance reported? Benchmark: English et al. measured element resistance [C-002]. | ad hoc | Sec. IV |
| P-10 | Is the predicted impedance of the actual circuit (with losses) compared with the data on one axis? Benchmark: Lee et al. compare ideal and measured impedance [C-003]. | ad hoc | Figs. 6, 7 |
| P-11 | Is the drive and probe chain (source impedance, probe loading) specified? Benchmark: English et al. list drive coupling and parasitics [C-002]. | ad hoc | p. 14 |
| P-12 | Do peak frequencies move with C3 as the model predicts? (logic; no external benchmark, unverified judgement) | ad hoc | Fig. 6 |
| P-13 | Is a result attributed to topology also absent in a chain without it? (logic; unverified judgement) | ad hoc | Sec. II |

## B. Reference triage

Records were looked up by DOI with `verify_citations.py` (the paper prints no DOIs; identifiers were found by this review).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [28] English, Halchenko, Palmero 2026 | basis of the circuit method; prior DW circuit | pp. 3, 13 | matches | none found | high |
| [9] Zurita, Creffield, Platero 2023 | basis of the multi-domain chain; support for the second end state | pp. 2, 4, 5 | matches | none found | high |
| [31] Ramírez, Medina-Amayo 2017 | basis of the transport calculation | p. 10 | matches (name accents trip the automatic check) | none found | medium |
| [26] Lee et al. 2018 | topolectrical circuits | p. 3 | matches | none found | medium |
| [14] Munoz et al. 2018 | multi-domain construction | pp. 2, 4 | matches | none found | low |
| [34] Helbig et al. | support for "higher-order topological insulators" as a further platform | p. 18 | mismatch: the printed volume and article number, PRB 101, 161116 (2020), belong to Benalcazar and Cerjan, "Bound states in the continuum of higher-order topological insulators"; the Helbig paper with a near-matching title is Nature Physics 16, 747 (2020) | none found | low |
| [35] Farchioni et al. 1992 [C-007] | background on effective parameters | p. 23 | mismatch: printed volume 49, record volume 45 | none found | low |

Background, low priority, records match by DOI: [1], [3]-[8], [10]-[25], [27], [30] (ref [16] shows the same accent artefact as [31]). Not checked (books, no DOI looked up): [2], [29], [32], [33].

Incomplete or placeholder citations: none.

Relevant uncited work: none is named. Eigenvalue interlacing under a single-site potential and impurity bound states in 1D chains are textbook results that bear on Sec. II; the review checks them by direct calculation instead of citing a source it did not open.
