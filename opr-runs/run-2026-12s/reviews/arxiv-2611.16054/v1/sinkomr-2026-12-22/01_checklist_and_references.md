# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: XFEL x-ray diffraction thermometry from thermal expansion; laser drive and ablation-plasma x-ray source; radiation-transport modelling. Ad hoc items were written for the first two. Items P-24 and P-25 use Pamato et al. [C-001] as benchmark; P-26 to P-29 have no verified benchmark and are unverified judgement.

Dropped core items: C-CONTROLS 2 (blinding and randomization) and C-EVIDENCE 1 (no tier-3 claim).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | §II |
| P-3 | Does each temperature carry an uncertainty with stated components? | C-UNCERTAINTY | §II B, Figs. 3, 4 |
| P-4 | Are uncertainties carried into derived values? | C-UNCERTAINTY | §II, §IV |
| P-5 | Are detector, spectrum and laser calibrations described? | C-UNCERTAINTY | §II |
| P-6 | Is there a comparison where heating should be absent? | C-CONTROLS | Figs. 3, 4 |
| P-8 | Are ordinary alternatives tested? | C-CONTROLS | §III, §IV |
| P-10 | Is there a second line of evidence for headline claims? | C-EVIDENCE | Abstract |
| P-11 | Are conclusions no stronger than results? | C-EVIDENCE | §IV, summary |
| P-12 | Does any value exceed an established limit? | C-EVIDENCE | Figs. 3, 4 |
| P-13 | Is every processing step described? | C-PROCESSING | §II |
| P-14 | Are unprocessed or reference data shown? | C-PROCESSING | S1, S2 |
| P-15 | Do results survive reasonable processing choices? | C-PROCESSING | Le Bail fits |
| P-16 | Is the number of independent shots stated? | C-STATISTICS | Figs. 3, 4 |
| P-17 | Are effects quoted with sizes and uncertainties? | C-STATISTICS | §III |
| P-18 | Are exclusions disclosed with a rule? | C-STATISTICS | Fig. 3 asterisks |
| P-19 | Does the scatter fit the error bars? | C-STATISTICS | Figs. 3, 4 |
| P-20 | Are values and samples the same everywhere? | C-CONSISTENCY | whole paper |
| P-21 | Do derived numbers recompute? | C-CONSISTENCY | §II, §IV |
| P-22 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–5 |
| P-23 | Do separate panels show separate data? | C-CONSISTENCY | S1, S2 |
| P-24 | Is the thermal-expansion reference used inside its measured range? | ad hoc, C-001 | §II A |
| P-25 | Is the reference lattice parameter verified per shot and consistent across reflections? | ad hoc, C-001 | §II, S1, S2 |
| P-26 | Is the stress state of the heated foil addressed? | ad hoc, unverified judgement | §II A |
| P-27 | Are depth gradients modelled when a volume average is quoted? | ad hoc, unverified judgement | §II C |
| P-28 | Are irradiance and its uncertainty stated per shot? | ad hoc, unverified judgement | Figs. 3, 4 |
| P-29 | Is the x-ray source spectrum measured or bounded? | ad hoc, unverified judgement | §IV A |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [31] Pamato 2018 | basis of every temperature | §I, §II A, B | matches (opened at PMC) | none seen | high |
| [5] Sharma 2019 | corroboration for reinterpretation; target description | §IV B | matches (OSTI record) | none seen | high |
| [6] Briggs 2019 | target description | §IV B | matches (OSTI record) | none seen | high |
| [22] Nagler 2015 | source of laser capability numbers | §I | matches (opened at PMC) | none seen | medium |
| [37] Pereira 2025 | 50% encircled energy; pressure axis | §II, Fig. 3 | not checked | not checked | medium |
| [30] Henke 1993 | attenuation curves | Fig. 1(c) | not checked | not checked | medium |
| [45] MCNP, [46] Elam | basis of the gap model | §IV A | [46] matches; [45] not checked | none seen | medium |
| [44] Weck 2020 | Au melt line | §III | not checked | not checked | low |
| [16] Krygier 2026 | Be impurity heating | §IV B | matches | none seen | low |

Background, low priority: [1], [3], [9]–[11], [13]–[15], [17], [43], [51] were looked up by DOI. All match except [3] (lookup failed, HTTP 429, not checked). [51] carries a published correction (doi:10.1038/s41586-022-04751-9); no claim leans on it. The other references have no identifier in the list and were not checked.

Incomplete or placeholder citations: none found. [43] is Le Bail's 1995 work on modelling silica glass; it is cited for the refinement uncertainty.

Relevant work not cited (unverified): experimental preheat measurements in laser-driven shock targets, for example Honrubia et al., JQSRT 61, 647 (1999) [C-005, record and search summary only].
