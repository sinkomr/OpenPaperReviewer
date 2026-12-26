# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Dropped items: C-CONTROLS 2 (randomization and blinding) is not material for a synthesis study. Techniques given ad hoc items: thin-film resistivity, thermal analysis, XPS, particle sizing, SEM porosity. The ad hoc benchmarks are elementary relations or unverified judgement, as marked.

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are the supplementary items and data behind the results available? | throughout |
| P-2 | C-AVAILABILITY | Is the analysis (sizing, Scherrer, porosity, XPS fits) described enough to redo? | Methods |
| P-3 | C-UNCERTAINTY | Do sizes, resistivities and porosities carry uncertainties, propagated? | Figs. 8, 9, 17, 18 |
| P-4 | C-UNCERTAINTY | Are the thickness gauge, resistance tester and STA calibrated and adequate for the quantity? | p. 6 |
| P-5 | C-CONTROLS | Are alternatives to the headline interpretations tested? | pp. 10–22 |
| P-6 | C-PROCESSING | Are thresholding, peak fitting and radial integration described and robust? | Figs. 6, 11, 13, 17 |
| P-7 | C-EVIDENCE | Do independent measurements support each headline claim, and do conclusions match results? | Abstract, Conclusion |
| P-8 | C-EVIDENCE | Does any value lie beyond a physical limit or far beyond reported values? | Figs. 18, 19 |
| P-9 | C-CONSISTENCY | Do the same quantities agree between text, figures and conclusion; can derived numbers be recomputed? | throughout |
| P-10 | C-STATISTICS | Are n and the unit of replication stated? | throughout |
| P-11 | ad hoc (elementary bound: conductivity of a porous film cannot exceed the metal volume fraction times the bulk value; no outside source needed) | Is ρ consistent with the silver deposited and the thickness measured? | Figs. 15, 18 |
| P-12 | ad hoc (unverified judgement) | Is the STA run under a stated atmosphere, with DSC features assigned against a solvent-only or particle-only baseline? | Fig. 15 |
| P-13 | ad hoc (unverified judgement) | Are XPS components assigned consistently between samples, with constraints stated? | Figs. 6, 11 |
| P-14 | ad hoc (unverified judgement) | Are particle sizes reported with count, method and spread? | Fig. 8 |
| P-15 | ad hoc (unverified judgement) | Is porosity measured on cross-sections or on several fields with a stated threshold? | Fig. 17 |

## Part B: Reference triage

Record check by `verify_citations.py` on 2026-12-26 for the 59 references with a DOI; reference 37 (a book) has none and was not checked. All DOIs resolve. Reference 31 differs in year only (record 2023, cited 2024). The record for reference 53's DOI is a journal item with the book's title (Journal of Raman Spectroscopy), not the book as cited. No retraction or correction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 58 | comparison benchmark | p. 21, Fig. 19 | matches | high |
| 59 | comparison benchmark | p. 21, Fig. 19 | matches | high |
| 60 | comparison benchmark | p. 21, Fig. 19 | matches | high |
| 46 | basis for precursor coordination and structure | pp. 7–12 | matches | medium |
| 26 | basis for coordination assignment | pp. 3, 7 | matches | medium |
| 24, 25 | support for the amine-structure explanation of size | p. 11 | matches | medium |
| 34 | support for "decomposition temperature was too high" | p. 2 | matches | medium |
| 36 | support for the same | p. 2 | matches | medium |

Background, low priority (records match unless noted above): 1–23, 27–33, 35, 37–45, 47–57.

Incomplete or placeholder citations: none found.

Relevant work not cited: none named. Reference 34, which the paper cites, reports resistivities that belong in the benchmark (see claim E-05).
