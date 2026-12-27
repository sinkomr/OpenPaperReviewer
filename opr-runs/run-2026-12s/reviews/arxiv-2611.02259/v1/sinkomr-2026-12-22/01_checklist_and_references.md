# Checklist and reference triage

## Part A: Checklist

Techniques: XPS with Kraut band-offset analysis (items written); Raman spectroscopy (items written); ion-beam depth profiling (item written); XRD/AFM of the starting Ge (no items: not headline).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Does each offset carry an uncertainty that is propagated? | C-UNCERTAINTY | Table 1, Fig. 4 |
| P-3 | Are energy calibration and Fermi-level referencing described and checked? | C-UNCERTAINTY | XPS |
| P-4 | Is there a control that separates the Al2O3 layer from other process differences? | C-CONTROLS | two heterostructures |
| P-5 | Are peak fits, backgrounds and VBM extrapolations described and robust? | C-PROCESSING | Figs. 1-3 |
| P-6 | Are headline claims proportionate and supported by independent evidence? | C-EVIDENCE | abstract, conclusions |
| P-7 | Do offsets lie near established Si/Ge values, and is any departure discussed? | C-EVIDENCE | Table 1 |
| P-8 | Do text, table, figures and SI agree, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-9 | How many independent samples lie behind each result? | C-STATISTICS | all results |
| P-10 | Are the core-level-to-VBM references measured with a method comparable to precise determinations (benchmark C-002, C-005)? | ad hoc (XPS) | Fig. 2 |
| P-11 | Is strain in either layer considered in the Si/Ge offset (benchmark C-004)? | ad hoc (XPS) | offsets |
| P-12 | Is a mode near 400 cm-1 separable from second-order Ge and alloy features, and consistent with the amount of Si-Ge bonding sampled (benchmark C-007)? | ad hoc (Raman) | Fig. 1 |
| P-13 | Is ion damage or mixing from sputtering bounded, and is the analysis depth stated? | ad hoc (depth profiling); unverified judgement | Figs. S5, S6 |

No core card dropped. C-CONSISTENCY item 4 (duplicated panels): the panels compared (Fig. 1d-f, Fig. 3, S5/S6) show different noise.

## Part B: Reference triage

Records were looked up by identifier; most identifiers were found by title search in this run.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 13 | source of diode figures, anneal conditions, performance claim | p. 3, 11, 12 (via "17") | matches | high |
| 26 | basis of the Kraut method | p. 6, 9 | matches | high |
| 8 | source of bonded-diode figures | p. 2, 12 | matches | high |
| 17 | cited for diode figures and for separation by Al2O3 | p. 5, 12 | matches | high |
| 24, 25 | Raman Si-Ge assignment | p. 5 | 24 matches; 25 matches | high |
| 7 | equivalence of this bonding to wafer bonding | p. 2-4 | lookup returned HTTP 429; record seen through OpenAlex | medium |
| 22 | bonding anneal conditions | p. 4 | matches | medium |
| 27, 28 | Al2O3 charge and dipoles | p. 11 | matches | medium |

Background, low priority: refs 1-4, 6, 9-12, 14-16, 18-21, 23. Records match where looked up, except ref. 16 (year 2025 as cited, 2026 in the record). Refs 5 and 18 were not checked (no confirmed identifier). No notices were reported by the lookup.

Incomplete or placeholder citations: none. The diode values on p. 12 are cited as "17, 8"; ref. 17 is a Si/MgCdTe paper, and ref. 13 appears to be meant.

Relevant work not cited: published XPS valence-band offsets for Si/Ge heterojunctions (C-003, C-004), against which the paper's values should be compared.
