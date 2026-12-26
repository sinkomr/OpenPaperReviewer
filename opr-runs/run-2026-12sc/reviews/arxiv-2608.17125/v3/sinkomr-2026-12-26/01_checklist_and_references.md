# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: SINIS secondary thermometry, NIS cooler operation, inferred hot-side temperature from a boundary-resistance calibration, electrical heat-lift measurement, FEM thermal modelling. Ad hoc items were written for thermometry, thermal calibration and heat-load measurement, and modelling. Ad hoc items rest on [C-001] (review of NIS thermometry and refrigeration) or are marked unverified judgement.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Does each temperature and power carry an uncertainty? | C-UNCERTAINTY | Figs. 8, 12, 13 |
| P-3 | Are calibrations of thermometers and thermal resistance described and shown? | C-UNCERTAINTY | pp. 11-14 |
| P-4 | Is there a control in which the claimed geometric effect is absent? | C-CONTROLS | title, abstract |
| P-5 | Are ordinary alternatives (noise, local heating, thermometer artefact) tested? | C-CONTROLS | Figs. 8, 10 |
| P-6 | Are processing and selection steps (optimum choice, single-point minimum) described? | C-PROCESSING | Figs. 8, 12 |
| P-7 | Does more than one independent line support each headline? | C-EVIDENCE | whole paper |
| P-8 | Do abstract and summary match the body? | C-EVIDENCE, C-CONSISTENCY | pp. 1, 16-17 |
| P-9 | Can derived numbers be recomputed from the stated inputs? | C-CONSISTENCY | pp. 13-16 |
| P-10 | Do figures show what the text says, with correct units and labels? | C-CONSISTENCY | Figs. 12, 13 |
| P-11 | Are the numbers of devices and repeat measurements stated? | C-STATISTICS | whole paper |
| P-12 | Does the thermometer stay a valid NIS thermometer at the quoted temperatures (no proximity or Andreev distortion, known sensitivity)? | ad hoc [C-001] | Figs. 9, 10 |
| P-13 | Is the heater power known to be deposited in the cooled volume? | ad hoc (unverified judgement) | p. 15 |
| P-14 | Is the hot-side temperature measured on the device under test? | ad hoc (unverified judgement) | Figs. 12a, 13 |
| P-15 | Are model parameters independently measured, and is the model compared with data beyond the fit set? | ad hoc (unverified judgement) | Fig. 8, Eq. 2 |

No core card was dropped. No uncertainty on image duplication arises: Figs. 9 and 10 show distinct traces.

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on the 36 references that carry a DOI: all 36 match; no correction or retraction was reported.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 10 Mykkänen 2020 | main comparison; source of -83 mK; nearest precedent for "first" | pp. 2, 15 | matches | none | high |
| 9 Nguyen 2015 | prior phonon cooling; bears on "comparable to the best" | p. 2 | matches | none | high |
| 6 Luukanen 2000 | comparison value -97 mK | p. 15 | matches | none | high |
| 34 Bardeen et al. 1959 | theoretical basis of Eq. 2 | p. 10 | matches | none | high |
| 23/42 Swartz and Pohl 1989 | AMM model and coefficient | pp. 8, 13 | matches | none | high |
| 44 Hätinen 2024 | 17 ohm um^2 barrier for projection | p. 15 | matches | none | medium |
| 37 Stegen et al. 2017 (meeting abstract) | source of Sigma and n | p. 11 | not checked (no DOI; host blocked) | not checked | medium |
| 11 Lowell 2013 | comparison | p. 2 | matches | none | medium |

Background, low priority (records match unless noted): 1-5, 7, 8, 12, 13, 15, 17-22, 24-26, 28, 29, 31, 32, 35, 36, 38-41. Not checked (no DOI or arXiv id): 16 (conference abstract), 30 (thesis), 43 (blog). Ref 33 is "manuscript in preparation" and carries the derivation of Eq. 2.

Duplicate entries: refs 2 and 14 are the same paper, as are 21 and 27, and 23 and 42.

**Incomplete citations.** Ref 33 (unavailable manuscript).

**Relevant work not cited.** None named.
