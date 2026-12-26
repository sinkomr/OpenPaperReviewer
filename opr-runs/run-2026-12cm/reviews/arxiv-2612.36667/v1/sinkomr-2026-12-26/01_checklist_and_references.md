# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: dual-gated magnetotransport (Rxx, Rxy, σ), temperature and field dependence of a reentrant state, phenomenological Ginzburg–Landau fitting. Ad hoc items were written for the first three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available, and is it said where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code available or described well enough to rewrite? | C-AVAILABILITY 2 | Figs. 3–5, 15, 16 |
| P-3 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY 1 | T0, ν0, widths |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | Figs. 5, 16 |
| P-5 | Are the gate-voltage calibrations of ne, ν and D described and consistent? | C-UNCERTAINTY 3 | App. A, Figs. 6, 12 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | Figs. 1c, 14 |
| P-7 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | stripes, single-valley solid |
| P-8 | Is every processing step (threshold, fit) described? | C-PROCESSING 1 | App. D |
| P-9 | Do fitted features survive a different threshold? | C-PROCESSING 3 | 100 Ω contour |
| P-10 | Do independent lines support each headline claim? | C-EVIDENCE 2 | B-01, C-02, E-02 |
| P-11 | Are abstract and conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract |
| P-12 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | Figs. 2, 3 |
| P-13 | Can derived numbers be recomputed from given values? | C-CONSISTENCY 2 | T0, widths, energy scale |
| P-14 | Do figures, axes and units show what the text says? | C-CONSISTENCY 3 | Figs. 6, 7, 12, 16 |
| P-15 | Is the number of devices and cooldowns stated? | C-STATISTICS 1 | App. B |
| P-16 | Are fixed choices in analysis disclosed? | C-STATISTICS 3 | manual ellipses |
| P-17 | Are excitation current and electron temperature stated, so that heating and depinning can be excluded? | ad hoc (transport); benchmark: onset-temperature studies [37], [10] | T dependence |
| P-18 | Is reentrance shown in Rxy quantization together with vanishing Rxx, in more than one configuration? | ad hoc (RIQHE); benchmark [37] | Figs. 2, 7 |
| P-19 | Is the onset temperature defined, with its uncertainty, when a scaling with B is discussed? | ad hoc (B dependence); benchmark [37], [10] | Fig. 4h |
| P-20 | Does the fitted functional form get tested against data not used in the fit and against another form? | ad hoc (GL fit); unverified judgement | Figs. 3, 15 |
| P-21 | Is the displacement-field-to-valley-splitting conversion stated? | ad hoc (BLG); benchmark [23] | energy scale |

Core cards dropped: C-CONTROLS 2 (blinding and randomization), C-STATISTICS 2 and 4 (no significance thresholds or error statistics), C-EVIDENCE 1 (no tier-3 claim), C-EVIDENCE 4 (no value beyond an established limit), C-CONSISTENCY 4 (the panels show distinct conditions), C-PROCESSING 2 (maps shown are the measured values).

## Part B: Reference triage

All 45 references carry a DOI or arXiv identifier. One run of `verify_citations.py` returned "matches" for all 45 records and reported no correction or retraction (first author and year compared; the reference list prints no titles).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [24] | prior hint; value comparison; daughter states | intro, p. 3, App. C | matches | none | high |
| [23] | energy scale; alternative scenario | p. 2, p. 6 | matches | none | high |
| [29] | n = 1 polarization; transition slopes | p. 3, p. 6 | matches | none | high |
| [10] | prior RIQHE, scaling, parabolas | pp. 1–6 | matches | none | medium |
| [37] | onset scaling, saturation | pp. 5–6 | matches | none | medium |
| [18] | prior bilayer electron solid and its boundary | pp. 1, 5 | matches | none | medium |
| [38] | narrowing in ν | p. 6 | matches | none | medium |
| [13] | orbital-mixing RIQHE; particle-hole breaking | pp. 2, 6 | matches | none | medium |
| [31] | field where gaps are maximal | p. 6 | matches | none | medium |
| [36] | prior RIQHE in graphene | p. 3 | matches | none | low |

Background, low priority, all records matching with no notice: [1]–[9], [11], [12], [14]–[17], [19]–[22], [25]–[28], [30], [32]–[35], [39]–[45].

Incomplete or placeholder citations: none. Relevant uncited work: none named (one web search for reentrant states at valley crossings in bilayer graphene surfaced no further specific source that a reader would expect).
