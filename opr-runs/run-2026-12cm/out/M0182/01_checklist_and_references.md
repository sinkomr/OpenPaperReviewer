# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: iSCAT edge tracking, front-kinetics model fitting, photodegradation testing. Ad hoc items were written for all three. All core cards apply.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is the number of independent flakes stated for each result, and enough for it? | C-STATISTICS | Figs. 2-4 |
| P-2 | Do values agree between text, figures and SI, and can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-3 | Is each conclusion scoped to the samples measured? | C-EVIDENCE | abstract, conclusion |
| P-4 | Is there a control in which the claimed effect is absent? | C-CONTROLS | environment claims |
| P-5 | Are processing steps, exclusions and failures described and robust? | C-PROCESSING, C-STATISTICS | edge detection |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | mechanism claims |
| P-7 | Are competing kinetic laws compared with equal freedom and residuals shown? | ad hoc, benchmark C-006 | Figs. 2, 3, 4 |
| P-8 | Do reported values carry uncertainties that are carried through? | C-UNCERTAINTY | τ, D, v, dose |
| P-9 | Is localization precision or contrast-to-noise shown for the tracked edge? | ad hoc, benchmark C-008 | iSCAT tracking |
| P-10 | Are data and code available? | C-AVAILABILITY | p. 14 |
| P-11 | Is the probe shown not to degrade the sample? | ad hoc, benchmark C-008 | iSCAT |
| P-12 | Is the environment varied, or is the barrier shown to work? | ad hoc, benchmark C-011 | encapsulation, interior |
| P-13 | Are irradiance, atmosphere, humidity and temperature reported? | ad hoc, benchmark C-011 | all degradation rates |
| P-14 | Does more than one kind of measurement support each headline claim? | C-EVIDENCE | headline claims |
| P-15 | Do panels offered as separate measurements show different data? | C-CONSISTENCY | Figs. 1-4, S |
| P-16 | Does any value exceed an established limit without comment? | C-EVIDENCE | all |
| P-17 | Are calibrations (pixel size, power, spot profile) described? | C-UNCERTAINTY | microscope |
| P-18 | Was anything done against selection by expectation? | C-CONTROLS | flake and edge choice |

"Benchmark" names a related work, not a text quoted for the item; [C-011] was read as an abstract only.

No user concerns (standard review).

## Part B: Reference triage

Record checks by `verify_citations.py` for the references below with a DOI; it reported no correction or retraction on them.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [34] Seitz 2019 | support for edge localization | p. 5 | matches | high |
| [35] Deal and Grove 1965 | theoretical basis | p. 5 | matches | high |
| [36] Aristidou 2017 | support for the transport picture | p. 6 | matches | high |
| [37] Eames 2015 | benchmark number | p. 7 | matches | medium |
| [38] Zu 2020 | degradation under inert gas | p. 8 | matches | high |
| [39] Juarez-Perez 2018 | same | p. 8 | matches | medium |
| [40] Macpherson 2022 | defect analogy | p. 9 | matches | medium |
| [18] Fang 2018 | PL-induced degradation, same compound | p. 2 | matches | medium |
| [29] Taylor 2019 | iSCAT principle | p. 3 | matches | medium |
| [19] deQuilettes 2016 | photobrightening | p. 2 | matches | medium |

Background, record matches: [5], [26], [30], [32]. [14] matches apart from the spacing of the first author's name. All other references: background, low priority, not checked (the list prints no DOI or arXiv identifier).

Incomplete citations: [11], [15], [18], [20] print "eprint:" URLs in place of page data. No placeholder citations were found.

Relevant uncited work: none named.
