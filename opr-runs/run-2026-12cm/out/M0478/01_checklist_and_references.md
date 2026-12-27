# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Techniques: powder XRD of amorphous composites, Raman, steady-state thermal conductivity, multi-term Arrhenius fitting. Ad hoc items are written for all four; no external benchmark for them was opened in this run, so they are **unverified judgement**. Core items dropped: randomization/blinding (C-CONTROLS 2) and effect-size thresholds (C-STATISTICS 2) do not apply to this kind of measurement.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind headline results available? | C-AVAILABILITY | Data statement |
| P-2 | Is the fitting and processing described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Secs. 2, 3.3 |
| P-3 | Do headline quantities carry uncertainties, carried into fits and differences? | C-UNCERTAINTY | Sec. 2.3, Table 4 |
| P-4 | Is thermometry/heat-flow calibration described? | C-UNCERTAINTY | Sec. 2.3 |
| P-5 | Is there a control in which the GO effect is absent (neat epoxy, matched hardener)? | C-CONTROLS | Secs. 3.3, 4 |
| P-6 | Are ordinary alternatives to each interpretation tested? | C-CONTROLS | Sec. 4 |
| P-7 | Do smoothing, background and exclusion choices change the features relied on? | C-PROCESSING | Secs. 2.2, 3.2 |
| P-8 | Does evidence match claim size; is each conclusion matched to a result? | C-EVIDENCE | Abstract, Sec. 5 |
| P-9 | Are samples and values the same everywhere; do recomputed numbers agree? | C-CONSISTENCY | Tables 1–4 |
| P-10 | Do figures show what the text says; separate measurements separate data? | C-CONSISTENCY | Figs. 1–7 |
| P-11 | How many specimens per composition? | C-STATISTICS | Sec. 2 |
| P-12 | Are omitted data and choices disclosed? | C-STATISTICS | Sec. 3.3.2 |
| P-13 | XRD: is the starting GO shown to have (001), and is a detection limit given? | ad hoc (unverified judgement) | Sec. 3.1 |
| P-14 | XRD: is sample-holder/air background measured before features are discarded? | ad hoc (unverified judgement) | Sec. 2.2 |
| P-15 | Raman: are all bands discussed shown, with a baseline robust to fluorescence? | ad hoc (unverified judgement) | Sec. 3.2 |
| P-16 | κ: are geometry errors and radiation losses (high T) quantified per specimen? | ad hoc (unverified judgement) | Sec. 2.3 |
| P-17 | Fits: are parameters stable, identifiable and within the measured T window? | ad hoc (unverified judgement) | Table 4 |

## Part B: Reference triage

Record checks by `verify_citations.py` (43 references with DOI/arXiv id): all match. Ref. [26] title could not be machine-compared. [15] carries a published correction (doi:10.1103/PhysRevX.12.041011); it is background here. [9], [32], [40] have no identifier and are not checked.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| [41] | basis of the multichannel method; carbon comparison data | 3.3.1, Fig. 5 | matches | high |
| [23] | comparison data (DGEBA); cryogenic-composite statement | 1, Fig. 5 | matches | high |
| [38] | basis of the multichannel method | 3.3.1 | matches | medium |
| [7] | interfacial resistance in epoxy composites | 1, 4.1 | matches | medium |
| [8] | interfacial resistance graphene–epoxy | 1, 4.1 | matches | medium |

Background, low priority (record matches unless noted): [1]–[6], [10]–[22], [24]–[31], [33]–[37], [39], [42]–[46]; [9], [32], [40] not checked.

Incomplete or placeholder citations: none found. Uncited work a reader would expect: none named.
