# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: transport R(T) of powder composites; XRPD/Rietveld; TGA-MS; relaxation calorimetry; finite-element quench simulation. Ad hoc items were written for transport, calorimetry, Rietveld and simulation (none for TGA-MS).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | all |
| P-2 | Is the analysis and simulation described well enough to repeat? | C-AVAILABILITY 2 | Figs. 11, 12, 15 |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | §1–§5 |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | 127 K, contrasts, cp |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 11–14 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS 1 | hysteresis, current sharing |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | hysteresis, 127 K |
| P-9 | Does the evidence match the size of each claim? | C-EVIDENCE 1–3 | headline claims |
| P-10 | Is any value beyond established limits? | C-EVIDENCE 4 | cp, ρ |
| P-11 | Is every processing step described (heating/cooling assignment, ρ conversion, thresholds)? | C-PROCESSING 1–3 | Figs. 11–13 |
| P-12 | Are sample numbers and selection stated? | C-STATISTICS 1, 3 | §3 |
| P-13 | Do measured quantities carry uncertainties and calibration? | C-UNCERTAINTY 1–3 | R, ρ, T, cp, phase fractions |
| P-14 | Is each transition temperature defined by a stated criterion on the specimen's own R(T)? | ad hoc (transport); unverified judgement | §3.1–3.2 |
| P-15 | Is hysteresis separated from thermal lag by rate dependence or dwell points? | ad hoc (transport); unverified judgement | §3.2 |
| P-16 | Is the latent heat of a first-order transition handled explicitly in the relaxation-calorimetry data? | ad hoc (calorimetry); benchmark Bar & Bansal 2021 | §3.4 |
| P-17 | Are Rietveld fractions given with fit quality and uncertainty? | ad hoc (XRPD); unverified judgement | §2.3, §3.2 |
| P-18 | Does the simulation show an energy balance and a no-bypass reference run? | ad hoc (simulation); unverified judgement | §4 |

Dropped: C-CONTROLS 2 (blinding does not apply); C-STATISTICS 2 and 4 as separate items (no significance tests; scatter covered by P-12, P-13).

## Part B: Reference triage

Record check by identifier lookup (Crossref via `verify_citations.py`); identifiers were found by bibliographic search.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [4] | NZPV values; NI model | §1.2, §4 | matches | none found | medium |
| [14], [15] | number of MIT compounds; Table 1 | §1.3, Table 1, Fig. 3 | matches | none found | high |
| [16]–[19] | V2O3 in coils; 10^5–10^6 contrast; 150/170 K | §1.3 | not checked (no titles or DOIs found) | not checked | high |
| [20] | VOx coatings on tape | §1.3, Fig. 2 | matches | none found | medium |
| [21] | V2O3 dip coating; Fig. 2 | §1.3 | matches | none found | medium |
| [22] | detector-magnet concept; Fig. 2 | §1.3 | not checked | not checked | low |
| [23] | V8O15 curve | Fig. 2 | not checked | not checked | medium |
| [24], [25] | Al:ZnO, PYCCO tunability; Table 1 | §1.4 | matches | none found | medium |
| [30] | V3O7 anomaly is AFM | Table 1, §3.3 | matches | none found | high |
| [31] | V9O17 jump ~10^2 | Table 1 | matches | none found | low |
| [32], [33] | doping shifts V2O3 transition | §1.4, §5 | matches | none found | medium |
| [34] | strained nanoclusters 1.5–27 K | §1.4 | matches | none found | low |
| [37] | model cp input | §4.1 | matches | none found | high |
| [38] | model k(T) input | §4.1 | not checked (lookup rate-limited) | not checked | low |
| [39] | refined model results (in preparation) | §4.3, §5 | not checkable (unpublished) | — | high, not obtainable |

Background, low priority: [1]–[3], [5]–[13], [26]–[29], [35], [36]. [2], [5]–[9], [11]–[13], [26], [28], [29], [35], [36] match; [10] appears to be the same work as [11] and has no venue; [1], [3], [27] not checked. No notice found on any record checked.

Incomplete citations: [4], [5], [11], [12], [16]–[20], [22], [24] lack volume or page; [10] has no venue; [30] lacks a page; [39] is in preparation.

Relevant work not cited: T. Bar and B. Bansal, "Absolute calibration of the latent heat of transition using differential thermal analysis" (arXiv:2110.05046), for the latent heat of V2O3, which a quench model of a V2O3 layer needs.
