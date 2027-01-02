# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: flux growth with EDS/XRD; dc magnetometry; Hall/resistivity; Nernst/Seebeck thermoelectric transport; Mott-relation analysis. Ad hoc items were written for composition, Nernst transport and the Mott/scaling analysis.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data for the main results available? | C-AVAILABILITY | p.5 |
| P-2 | Analysis described well enough to repeat? | C-AVAILABILITY | p.3-4 |
| P-3 | Uncertainties stated on headline quantities, with origin? | C-UNCERTAINTY | Fig. 4, Table I |
| P-4 | Uncertainties carried into σ and α? | C-UNCERTAINTY | Fig. 4 |
| P-5 | Thermometry and voltage calibration described? | C-UNCERTAINTY | p.3 |
| P-6 | Parent-compound control measured the same way? | C-CONTROLS | 40 % claim |
| P-7 | Alternatives to the Berry-curvature interpretation tested? | C-CONTROLS | p.3-4 |
| P-8 | Antisymmetrization and extrapolation described and robust? | C-PROCESSING | p.3-4 |
| P-9 | Unprocessed data shown? | C-PROCESSING | Figs. 3, 4 |
| P-10 | Number of crystals per composition stated? | C-STATISTICS | all |
| P-11 | Same samples and values everywhere? | C-CONSISTENCY | all |
| P-12 | Derived numbers recomputable? | C-CONSISTENCY | p.3-5 |
| P-13 | Figures show what the text says? | C-CONSISTENCY | Figs. 1-5 |
| P-14 | Separate measurements show separate data? | C-CONSISTENCY | Figs. 2-4 |
| P-15 | Conclusions no stronger than results; more than one line of evidence? | C-EVIDENCE | abstract, conclusion |
| P-16 | Composition x of the crystals measured quantitatively? | ad hoc (unverified judgement) | p.2 |
| P-17 | Is the low-temperature α fit proportional to T, as the Mott relation requires? | ad hoc (Pu et al., arXiv:0807.4942) | Fig. 4(g-i) |
| P-18 | Does σAxy behave as intrinsic (roughly independent of σxx)? | ad hoc (Nagaosa et al., RMP 82, 1539) | p.3 |

No core card dropped.

## Part B: Reference triage
Record check by DOI lookup (verify_citations.py); DOIs were supplied by the review because the paper prints none.

| Ref | Role | Record | Notices | Priority |
|---|---|---|---|---|
| 26 | source of parent 4.6 µV/K, σ≈50, Weyl points | matches | none | high |
| 30 | basis of intrinsic-mechanism inference | matches | none | high |
| 15, 29 | theoretical basis of Mott relation | matches | none | medium |
| 31 | support for non-monotonic behaviour | matches | none | medium |
| 28 | support for domain-dynamics reading | matches | none | medium |
| 9, 10 | intro benchmark numbers | matches | none | medium |
| 18, 19, 23 | intro benchmark numbers | matches | none | medium |
| 33-38 | Fig. 5 values | 35: author name differs (record first author Feng, cited Fan); 37: year 2022 (cited 2020) | none | low |
| 27 | TC = 840 K | matches | none | low |
| 22 | Heusler ANE | year differs: record 2023 (DOI 10.1063/5.0126870), cited 2019 | none | low |
| 14 | background | matches | correction (10.1038/s41586-020-2584-2) | low |
| 2 | background | matches | correction (10.1038/nature11645) | low |
| 1 | background (applications) | record found: DOI 10.1117/12.920325, title "Chiral interconnects based on topological insulators" | none | low |

Background, low priority: [3-8, 11-13, 16, 17, 20, 21] match; [24] repeats [21], [25] repeats [20]; [32] is listed but not cited in the text.

Incomplete citations: none. Uncited relevant work: Pu et al., PRL 101, 117208 (2008), on the Mott relation for anomalous Nernst transport.
