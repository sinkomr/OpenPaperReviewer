# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: dual-gated magnetotransport; identification of Chern insulators; identification of superconductivity and pairing symmetry; single-particle continuum-model calculation. Ad hoc items were written for all four. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data statement |
| P-2 | Is the analysis described well enough to repeat, or code shared? | C-AVAILABILITY 2 | Methods |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | All |
| P-4 | Do derived numbers follow from the inputs? | C-CONSISTENCY 2 | ξ, BP, θ |
| P-5 | Do figures show what the text says, with readable units? | C-CONSISTENCY 3 | All figures |
| P-6 | Are separate measurements separate data? | C-CONSISTENCY 4 | ED Fig. 1 against Ref. 55 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | SC, B∥ response |
| P-8 | Were steps taken against expectation bias (selection of regions, criteria fixed in advance)? | C-CONTROLS 2 | SC region selection |
| P-9 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | SC, pairing, anomalous metal |
| P-10 | Is evidence in proportion for tier-3 claims? | C-EVIDENCE 1 | Spin-polarized SC, coexistence |
| P-11 | More than one independent line of evidence per headline? | C-EVIDENCE 2 | Headlines |
| P-12 | Do abstract and conclusions match the results? | C-EVIDENCE 3 | Abstract, Discussion |
| P-13 | Any value beyond established limits, acknowledged? | C-EVIDENCE 4 | Pauli limit, ξ |
| P-14 | Is each processing step described? | C-PROCESSING 1 | Symmetrization, LOESS, thresholds |
| P-15 | Unprocessed data shown for headline results? | C-PROCESSING 2 | Hysteresis, Rxx(B⊥) |
| P-16 | Do features survive other processing choices? | C-PROCESSING 3 | B⊥c threshold |
| P-17 | Uncertainties on quoted quantities? | C-UNCERTAINTY | Tc, TBKT, ξ, θ |
| P-18 | Number of devices per claim and reproducibility? | C-STATISTICS | Angle and layer dependence |
| P-19 | Superconductivity: zero resistance within noise, critical current, B⊥ suppression; is a finite-resistance state told apart from SC? | ad hoc (benchmark C-008) | SCL states |
| P-20 | BKT analysis applied only where a transition to zero resistance exists? | ad hoc (benchmark C-008) | TBKT values |
| P-21 | Pairing inference from B∥: Pauli estimate, orbital depairing, competing-order and magnetism routes considered? | ad hoc (benchmark C-006) | Discussion |
| P-22 | Chern number established by quantization at zero field and Středa slope? | ad hoc (benchmark C-001, C-002) | HCI claims |
| P-23 | Is the model specified so that its Chern numbers can be recomputed, and do they follow? | ad hoc (benchmark C-012) | Fig. 1b |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 55 Li et al., fractional HCI in twisted RMG | source of 2+4 HCI result; likely same device family | B-01, Introduction | not checked against the publisher (no DOI given); preprint arXiv:2512.21612 matches title and first author | high |
| 59 Chen et al. | C = n comparison | B-06 | matches | high |
| 58 Wang et al. | C = n comparison | B-06 | matches | high |
| 68 Kapitulnik et al. | theory basis of puddle argument | E-06 | not checked (no identifier); arXiv:1712.07215 matches | high |
| 28 Seo et al. | similar B∥-boosted SC | D-03 | matches | medium |
| 42 Kumar et al. | similar B∥ SC; weak coupling | D-03, E-04 | matches | medium |
| 60 Zhou et al. | similar B∥-induced SC | D-03 | not checked (no identifier); arXiv:2110.11317 matches | medium |
| 40 Okounkova et al. | anomalous-metal comparison | E-05 | matches | medium |
| 35 Kumar et al. | weak coupling | E-04 | mismatch: DOI as printed is split across a line and did not resolve from the parsed string; preprint arXiv:2507.18598 matches title and authors | medium |
| 72 Herzog-Arbeitman et al. | basis of the model | A-01 | not checked; arXiv:2311.12920 matches | medium |
| 74 Zhang et al. | source of model parameters | A-01 | not checked; arXiv:2504.06251 matches title | medium |

Background references with identifiers, checked in one batch (`verify_citations.py`): 18 records match, none carries a notice; Ref. 71 differs in year (cited 2026, arXiv record 2025). All other background references have no DOI or arXiv identifier and were not checked: 1–27, 29, 31, 34, 37–39, 41, 44–46, 50, 53–56, 60, 62–69, 72–74 except where listed above; Refs. 19 and 61 were not parsed and not checked.

Incomplete or placeholder citations: none seen. Ref. 28 is cited with page range "1–3" (online-first). Relevant uncited work: none named.
