# Checklist and reference triage

## Part A: Checklist

Techniques that matter: resistivity size scaling, magnetotransport, structural analysis (TEM/EDS/XRD/Raman), DFT. Ad hoc items written for the first two and for DFT.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | p. 22 |
| P-2 | Are analysis and calculation settings given well enough to repeat? | C-AVAILABILITY | DFT, fits |
| P-3 | Do reported quantities carry uncertainties, carried into derived ones? | C-UNCERTAINTY | ρ, d, B_c, n, μ |
| P-4 | Are geometry measurements described and calibrated? | C-UNCERTAINTY | Fig. 4 |
| P-5 | Is there a comparison where the claimed surface effect should be absent? | C-CONTROLS | Fig. 4h |
| P-6 | Is each headline interpretation's alternative tested by measurement? | C-CONTROLS | surface transport, LMR |
| P-7 | Are processing steps (derivative, fits) described and robust? | C-PROCESSING | Figs. 5, S21 |
| P-8 | Is the evidence for tier-3 claims proportionate, from independent lines? | C-EVIDENCE | claims 4, 6 |
| P-9 | Do conclusions match results without outrunning them? | C-EVIDENCE | abstract, conclusions |
| P-10 | Do values agree between text, figures, captions and supplement, and can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-11 | How many independent samples carry each result? | C-STATISTICS | Figs. 4, 5 |
| P-12 | Is surface dominance shown by a systematic dependence of conductance on surface-to-volume ratio, with an independent check that carrier density is unchanged? | ad hoc; Cheon et al., arXiv:2503.04621 (C-009) | Fig. 4 |
| P-13 | Is surface or two-dimensional transport tested by the angle dependence of MR or by quantum oscillations? | ad hoc; Tang et al., arXiv:1101.2152 (C-007) | Fig. 5 |
| P-14 | Is the classical disorder origin of linear MR tested with the correct relation between crossover field and mobility or mobility spread? | ad hoc; Parish and Littlewood, cond-mat/0312020 (C-006) | p. 18 |
| P-15 | Are protected crossings established by symmetry analysis and topology by an invariant or surface-state test? | ad hoc; Schoop et al. arXiv:1509.00861 (C-004) | Fig. 3 |

Core-card items dropped: randomization and blinding (not applicable to single-device transport), figure duplication between independent panels is folded into P-10.

## Part B: Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 10 Guo 2020 | source of numbers for "4 to 11 times"; bulk MR comparison | pp. 14, 17 | not found by DOI lookup (DOI supplied by the reviewer, not printed); work confirmed as arXiv:2007.15437 | none seen | high |
| 43 Ryu 2012 | source of NbSiAs ρ300K and Tc | p. 14 | matches | none reported by lookup | high |
| 45 Wang 2020 | support for interband T² scattering | p. 15 | matches | none reported | high |
| 60 Tang 2011 | support for surface-state linear MR | pp. 17, 19 | matches | none reported | high |
| 65 Parish 2003 | theoretical basis of the classical test | p. 18 | matches | none reported | high |
| 66 Kozlova 2012 | relation μ = 1/B_c | p. 18 | matches | none reported | high |
| 58 Narayanan 2015 | classical LMR persists to room temperature | p. 18 | matches | none reported | medium |
| 26 Hasan 2010 | backscattering forbidden by spin-momentum locking | p. 15 | matches | none reported | high |
| 49 Cheon 2026 | nanoscale conductivity increase | p. 15 | not checked (no identifier printed); preprint arXiv:2503.04621 read | none seen | medium |
| 52 Lanzillo 2022 | grain boundaries and surface states | p. 16 | matches | none reported | medium |
| 3 Schoop 2016 | ZrSiS gap and crossings | p. 11 | matches | none reported | medium |
| 28 Roy 2025 | motivation, analogy | pp. 3, 9, 16 | matches | none reported | medium |
| 42 Neupane 2014 | C4 protection by analogy | p. 11 | matches | none reported | medium |
| 69 Bhattacharyya 2017 | surface-transport LMR | p. 19 | matches | none reported | medium |
| 33 Hulliger 1973 | structure; "bulk analogue" behaviour | pp. 4, 13 | not found (DOI supplied by the reviewer) | not checked | medium |

Background, low priority: references 1, 2, 4-9, 11-25, 27, 29-32, 34-41, 44, 46-48, 50, 51, 53-57, 59, 61-64, 67, 68. Those with DOIs that were looked up (2, 32, 34, 46, 53, 63, 64, 67, 68) match. The others were not checked (no identifier printed in the paper).

Incomplete citations: none; the reference list runs 1-69 without gaps.

Relevant work not cited: none that the review relies on.
