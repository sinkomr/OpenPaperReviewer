# Phase 1: Checklist and reference triage

Techniques central to the headline: Stiffnessometer magnetometry (long-coil, ring geometry), magnetic relaxation analysis, proximity-junction modelling. Ad hoc items are written for all three.

## Part A: Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to repeat? | C-AVAILABILITY | p. 5, SM |
| P-2 | Do headline quantities carry uncertainties, with origin stated, including calibration and geometry? | C-UNCERTAINTY | Fig. 2, SM |
| P-3 | Is there a comparison where the effect should be absent (same ring repeated; a non-graphene interlayer; zero-flux time series)? | C-CONTROLS | Figs. 2–4 |
| P-4 | Is each ordinary alternative (growth change on graphene, oxygen content, sample-to-sample spread) tested by measurement? | C-CONTROLS | Discussion |
| P-5 | Are processing steps (coil subtraction, slope window, combining setups, normalization) described and robust? | C-PROCESSING | SM, Fig. 2 |
| P-6 | Is the evidence proportionate to the mechanism claim? | C-EVIDENCE | abstract, summary |
| P-7 | Do numbers, text, figures and tables agree; do overlapping datasets agree? | C-CONSISTENCY | all |
| P-8 | How many independent samples support each conclusion? | C-STATISTICS | p. 1 |
| P-9 | Does the stiffness extraction state its geometry assumptions (thin film d ≪ λ, ideal-solenoid Aec ∝ 1/r, linear regime)? (benchmark: Mangel et al. 2020, [18]) | ad hoc | EM, SM |
| P-10 | Are relaxation rates compared between samples at matched reduced temperature and matched drive relative to critical flux? (benchmark: Yeshurun, Malozemoff and Shaulov 1996, [45]) | ad hoc | Fig. 4 |
| P-11 | Is the creep formula used consistently with the sign and size of μ, and is the cited regime right for it? (benchmark: [45], [40]) | ad hoc | p. 5, SM |
| P-12 | Does the junction model make a prediction that could have failed, given its number of free parameters? (benchmark: none verified; unverified judgement) | ad hoc | Eqs. (2)–(5) |

## Part B: Reference triage

Record checks by `verify_citations.py` on the identifiers printed or found in this run (see `04_references/` and `citations.json`).

| Ref | Role | Where | Priority |
|---|---|---|---|
| [11] Khvalyuk et al. 2024 | source of a comparison number | p. 3 | high |
| [17] Daptary et al. 2022 | prior result on the same hybrid | p. 1 | high |
| [15] Feigel'man et al. 2008 | theoretical basis of the mechanism | p. 1, 5 | high |
| [16] Lutchyn et al. 2008 | theoretical basis of the mechanism | p. 1, 5 | high |
| [18] Mangel et al. 2020 | basis of the method | p. 1 | medium |
| [40] Abulafia et al. 1996 | basis of the plastic-creep reading | p. 5 | medium |
| [12] Charpentier et al. 2025 | support for the phase-fluctuation reading | p. 4 | medium |
| [37] Bourgeois et al. 2003 | contrast with metal shunts | p. 4 | medium |
| [22] Khanukov et al. 2022 | "negligible stray fields" | p. 1 | medium |

Other references ([1]–[10], [13], [14], [19]–[21], [23]–[36], [38], [39], [41]–[45]) are background or textbook method support, low priority. [19] is the paper's own Supplemental Material with a placeholder URL ("[URL will be inserted by publisher]"); the material is in the arXiv PDF. [20], [21] are manufacturer documents with no identifier: not checked.

- Incomplete or placeholder citations: [19] only.
- Uncited work: none named (no specific source verified as a necessary omission).
