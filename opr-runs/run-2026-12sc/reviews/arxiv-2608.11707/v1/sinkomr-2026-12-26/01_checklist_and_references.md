# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: four-probe resistive transport with shadow-mask circuits; thickness series for a superconductor-insulator transition (SIT); XRD; SEM; HAADF-STEM. Ad hoc items were written for the first two. No card item was dropped except those on randomization and code, which apply only in part.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available, and in what form? | C-AVAILABILITY 1 | p. 13 |
| P-2 | Is the analysis (Tc0 criterion, thickness) described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | Figs. 3, 4 |
| P-3 | Do samples and values agree everywhere? | C-CONSISTENCY 1 | all |
| P-4 | Can quoted ratios and values be recomputed? | C-CONSISTENCY 2 | pp. 8-12 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3, 4 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 3, 4 |
| P-7 | Is there a control in which the recovery should be absent? | C-CONTROLS 1 | Fig. 4 |
| P-8 | Were ordinary alternatives tested by measurement? | C-CONTROLS 3 | pp. 9-13 |
| P-9 | Is evidence in proportion to tier-3 claims, with more than one method? | C-EVIDENCE 1, 2 | abstract, p. 12 |
| P-10 | Are conclusions matched to results? | C-EVIDENCE 3 | p. 13 |
| P-11 | Are raw data shown and features robust? | C-PROCESSING 2, 3 | Figs. 3, 4 |
| P-12 | Is the number of independent samples stated? | C-STATISTICS 1, 3 | all |
| P-13 | Are effects given with sizes and uncertainties? | C-STATISTICS 2, C-UNCERTAINTY 1, 2 | Tc, thickness |
| P-14 | Is scatter consistent with the measurement? | C-STATISTICS 4 | Fig. 3f |
| P-15 | Is instrument and thickness calibration described? | C-UNCERTAINTY 3 | p. 5 |
| P-16 | Do the voltage probes sense the layer the claim is about, or can a superconducting underlayer short it? | ad hoc (transport); unverified judgement from circuit theory | Figs. 1e, 3a, 4c |
| P-17 | Are sheet resistance or resistivity, contact geometry and measurement current given? | ad hoc (transport); unverified judgement | pp. 5, 8 |
| P-18 | Is the SIT bracketed by several thicknesses, followed to low temperature, with the transport of the insulator characterized? | ad hoc (SIT); unverified judgement | Figs. 3f, 3g |
| P-19 | Are disorder and pair localization measured (resistivity, magnetoresistance, tunnelling) and not inferred from Tc alone? | ad hoc (SIT); unverified judgement | p. 12 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on identifiers supplied by the reviewer. Reference 25 (Ioffe and Regel 1960) has no identifier and was not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 15 | sole support: LSCO thickness dependence and SIT near 10 nm | pp. 2-3 | matches | none | high |
| 23 | benchmark Tc0 96 K; disorder argument | pp. 7, 12 | matches (10.1088/1361-6668/ab5eef) | none | high |
| 29 | theoretical basis of the "phase reference" | p. 12 | matches | none | high |
| 14 | monolayer Bi-2212 | p. 2 | matches | none | medium |
| 16 | cited for the YBCO torque result | p. 2 | matches the record; it is not a torque study by its title | none | medium |
| 18 | listed but not cited by number; the torque result matches it | none | matches | none | medium |
| 19 | trilayer proximity effect | p. 2 | matches | none | medium |
| 22 | underdoping and saturation | p. 7 | matches | none | medium |
| 24 | MIR saturation | pp. 7, 12 | matches | none | medium |

Background, low priority: 1-13, 17, 20, 21, 25-28, 30-33. Record notes: reference 1 carries a publisher correction (2023; Phys. Rev. B 108, 054510), which no claim leans on; reference 26 is printed as "Philos. Mag. A 26:1249", while the record with its title is Philos. Mag. 26, 1015 (1972), doi:10.1080/14786437208226973; reference 17 has doi:10.1103/gkvs-4vsb.

Incomplete or displaced citations: no numbered citation of [2]-[9], [18], [21] or [33] was found in the body ([11-13], [15-17] cover 12, 13 and 17); the S-F, S-N and S-TI statements on pp. 1-2 carry no citation; [16] stands where [18] fits.

Relevant work not cited: cuprate bilayer and trilayer proximity studies, namely Bozovic et al., Phys. Rev. Lett. 93, 157002 (2004) (C-010), and Yuli et al., Phys. Rev. Lett. 101, 057005 (2008) (C-011), the second of which already discusses phase stiffness supplied by one cuprate layer to another. Both were read as abstracts.
