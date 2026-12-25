# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: HVPE growth, XRD rocking curves, SEM, EBSD polarity mapping, STEM polarity, KOH etching. Ad hoc items written for XRD, EBSD/STEM, KOH and growth.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | EBSD, Fig. 3 |
| P-3 | Do headline numbers carry uncertainties? | C-UNCERTAINTY | Table 1, Fig. 3 |
| P-4 | Are calibrations (XRD optics, temperature, flows, thickness) described? | C-UNCERTAINTY | methods |
| P-5 | Is there a control where the effect should be absent (no free HCl)? | C-CONTROLS | p.2 |
| P-6 | Are alternatives (thickness, growth rate) tested by measurement? | C-CONTROLS | Figs. 2, 3, 6 |
| P-7 | Are processing steps behind EBSD maps and fits stated? | C-PROCESSING | Figs. 3, 4 |
| P-8 | Does each headline rest on independent evidence? | C-EVIDENCE | polarity |
| P-9 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, summary |
| P-10 | Are values beyond established benchmarks? | C-EVIDENCE | XRD widths |
| P-11 | Same samples and values everywhere? | C-CONSISTENCY | abstract, Table 1, figures |
| P-12 | Do recomputed numbers agree? | C-CONSISTENCY | Table 1 |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-6 |
| P-14 | Are the numbers of films and regions stated? | C-STATISTICS | all |
| P-15 | Are representative images' selection rules stated? | C-STATISTICS | Figs. 2, 4-6 |
| P-16 | Are film thickness and growth rate held fixed or reported for each XRD point? | ad hoc (XRD; unverified judgement) | Fig. 3 |
| P-17 | Is EBSD polarity assignment cross-checked against an independent reference at the same location? | ad hoc (EBSD; unverified judgement) | Fig. 4 |
| P-18 | Is KOH etch morphology read with the Al-polar (dislocation pits, slow) versus N-polar (fast, pyramids) signatures? | ad hoc (KOH; C-005, C-006) | Fig. 6 |
| P-19 | Are STEM imaging mode and zone axis stated? | ad hoc (STEM; unverified judgement) | Fig. 5 |
| P-20 | Are NH3 flow, V/III, pressure and carrier gas stated? | ad hoc (growth; unverified judgement) | methods |

Dropped: blinding and randomization (C-CONTROLS 2) and significance thresholds (C-STATISTICS 2), which do not apply.

## Part B: Reference triage
Record check by verify_citations.py. The paper gives no DOI for [15], [16], [17]; DOIs I first guessed for them were wrong and were replaced after a title search (10.1016/j.jcrysgro.2007.04.005, 10.1016/j.jcrysgro.2017.03.031, 10.35848/1882-0786/ac9952). No retraction is flagged by OpenAlex for the records looked up.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| [10] | support: HVPE needs >1200 °C | Intro | matches | medium |
| [11] | basis: AlCl3 and quartz | Intro | matches | high |
| [12] | source of 400 °C number | Intro | matches | medium |
| [13] | source of KOH selectivity (basis of Fig. 6 reading) | Results | matches | high |
| [14] | interface polarity argument | Summary | matches | medium |
| [15] | mechanism analogy | Summary | found by title | medium |
| [16] | mechanism analogy | Summary | found by title; printed title omits "hydride" | medium |
| [17] | HVPE rate >100 µm/h | Intro | found by title; author printed "Kumigai" (record: Kumagai) | low |
| [4], [9] | HVPE temperature limit | Intro | matches | medium |

Background, low priority, records match: [1], [2], [3], [5], [6], [7], [8].

Incomplete citations: none found; [15]-[17] lack DOIs.
Uncited work: none named.
