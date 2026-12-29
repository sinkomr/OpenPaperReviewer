# Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headlines: infrared-thermography front tracking; gravimetric porosity and sorption surface area; dilatometry; hydraulic (Lucas-Washburn/Darcy) analysis. Ad hoc items are written for all four.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data for the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code available or fully described? | C-AVAILABILITY 2 | Γ extraction, network fit |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | all |
| P-4 | Can derived numbers be recomputed from given inputs? | C-CONSISTENCY 2 | porosity, av, av·Γ, qcap, ratios |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 4, 5, ED |
| P-6 | Are separate measurements separate data? | C-CONSISTENCY 4 | ED Figs. |
| P-7 | Is there a control where each effect should be absent? | C-CONTROLS 1 | cooling, actuation |
| P-8 | Were protections against expectation used? | C-CONTROLS 2 | front extraction, step reading |
| P-9 | Are ordinary alternatives tested? | C-CONTROLS 3 | headline interpretations |
| P-10 | Does evidence match the size of tier-3 claims? | C-EVIDENCE 1 | interface activation |
| P-11 | Is there more than one independent line of evidence? | C-EVIDENCE 2 | Γ, strain |
| P-12 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-13 | Do values exceed established limits, and is it accounted for? | C-EVIDENCE 4 | capillary-bundle limit |
| P-14 | Is every processing step described? | C-PROCESSING 1 | front extraction |
| P-15 | Are unprocessed data shown or available? | C-PROCESSING 2 | thermograms, dilatometry |
| P-16 | Are features robust to processing choices? | C-PROCESSING 3 | plateau Γ, release step |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | all |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | ratios |
| P-19 | Are choices of which data to show disclosed? | C-STATISTICS 3 | Si10 rod runs |
| P-20 | Is scatter consistent with measurement noise? | C-STATISTICS 4 | fit curves |
| P-21 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | headline numbers |
| P-22 | Is uncertainty propagated to derived quantities? | C-UNCERTAINTY 2 | av·Γ, qcap |
| P-23 | Is calibration described? | C-UNCERTAINTY 3 | camera, image scale, dilatometer |
| P-24 | Does the porosity/area budget conserve mass between processing steps? | ad hoc (porosimetry); unverified judgement, a matter of mass conservation | Supp. Tables 2-3, Note 1 |
| P-25 | Are thermographic temperatures corrected or bounded for emissivity, and the thermal front tied to the liquid front? | ad hoc (thermography); unverified judgement | Figs. 4a, 5 |
| P-26 | Is the pre-imbibition humidity of the compared dilatometry runs controlled and matched? | ad hoc (dilatometry); benchmark C-002 | Fig. 4d, 5e,g |
| P-27 | Are wetted-surface and suction radii in the hydraulic closure consistent with the measured pore structure? | ad hoc (imbibition); benchmark C-001 | Supp. Table 1 |

Core-card items dropped: none.

## Part B: Reference triage

Record check: the 118 references with a DOI or arXiv identifier were looked up with `verify_citations.py`; 117 matched. Ref. 94 returned "not found" only because the year was parsed into the DOI string; marked not checked. References 3, 53, 106 have no identifier: not checked. No correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 8 Gruener 2009 | benchmark Γ and source of "12 h" comparison | pp.6, 10, 28 | matches | none | high |
| 9 Sanchez 2024 | benchmark strain, time, Δf | pp.7-8, 38 | matches | none | high |
| 57 Babin 2007 | basis of pseudomorphic method | pp.9, 26 | matches | none | high |
| 40 Li 2026 | sole support for wick-range comparison | p.7 | matches | none | medium |
| 120 Ćoso 2012 | device flux comparison | p.39 | matches | none | medium |
| 27 Gries 2023 | novelty: bidisperse layers only as films | p.2 | matches | none | medium |
| 7 Vincent 2024 | novelty: same | pp.1-2 | matches | none | medium |
| 34 Jeong 2025 | novelty: dealloying of AlSi10Mg confined to surface | p.3 | matches | none | medium |
| 99 Gruener 2012 | second source of Vycor Γ | p.28 | matches | none | medium |

All other references: background or method, low priority; records match except as noted above.

Incomplete or placeholder citations in the text: none found. Ref. 46 is a preprint; ref. 53 is an unpublished Master's thesis, cited for the 99 % aluminium removal (p.9).

Relevant uncited work: none named (nothing was found that the review could verify and that a reader would clearly expect).
