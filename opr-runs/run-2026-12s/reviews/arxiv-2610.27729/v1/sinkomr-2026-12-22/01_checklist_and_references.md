# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: angle-resolved and van der Pauw (vdP) resistance measurements, cross-sectional ADF-STEM with AFM, and resistor or finite-element modelling. Ad hoc items (P-17 to P-23) were written for all three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data or a repository for the main results given? | C-AVAILABILITY | p. 6 |
| P-2 | Is the analysis or simulation code, or enough detail to rewrite it, given? | C-AVAILABILITY | Figs. 3, 4; AFM analysis |
| P-3 | Are the same samples, compositions and values used everywhere? | C-CONSISTENCY | pp. 4, 15 |
| P-4 | Can quoted and plotted numbers be recomputed? | C-CONSISTENCY | Figs. 3, 5 |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY | Figs. 1-5 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs. 1, 5 |
| P-7 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | weak-link claim |
| P-8 | Were sample choice and analysis protected against expectation? | C-CONTROLS | Figs. 1, 5 |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS | p. 2-4 |
| P-10 | Is the evidence proportional to the tier-3 claim? | C-EVIDENCE | origin claim |
| P-11 | Is there more than one independent line of evidence? | C-EVIDENCE | headline claims |
| P-12 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, summary |
| P-13 | Are processing steps described (autocorrelation, width extraction, normalization)? | C-PROCESSING | Figs. 2, 5 |
| P-14 | Is the number of independent samples stated for each result? | C-STATISTICS | all |
| P-15 | Are data-selection rules disclosed? | C-STATISTICS | Figs. 1, 5 |
| P-16 | Do reported quantities carry uncertainties? | C-UNCERTAINTY | widths, temperatures |
| P-17 | Is the anisotropy axis compared quantitatively with the terrace direction, and repeated on a second device with a different miscut azimuth? | ad hoc (C-001) | Fig. 2 |
| P-18 | Are excitation current and linearity reported for the resistance data? | ad hoc (C-001) | Figs. 1, 2, 5 |
| P-19 | Is weak-link behaviour probed by current or field dependence (I-V, critical current)? | ad hoc (C-001) | p. 3 |
| P-20 | Is the atomic image tied to a substrate step, with how many steps imaged, and to the measured film? | ad hoc (unverified judgement) | Fig. 2g |
| P-21 | Are film thickness and composition reported, given that step faults depend on thickness? | ad hoc (C-001) | Methods |
| P-22 | Are model parameters stated, and does the model geometry reproduce the plotted values? | ad hoc (unverified judgement) | Figs. 3, 4 |
| P-23 | Can the model discriminate steps from other inhomogeneity with the same symmetry? | ad hoc (C-004) | Figs. 3, 4 |

No core-card item was dropped.

## Part B: Reference triage

Record checks used Crossref and arXiv through `verify_citations.py`.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 1 | source of ξab 2-3 nm; two-step examples | pp. 2-4 | matches | none found | high |
| 2 | two-step example, Fig. 1a | p. 2 | matches | none found | medium |
| 3 | methods; two-step example; Jc, mutual-inductance statements | pp. 2, 4, 5 | matches | publisher author correction (Hall sign), seen in the arXiv copy | high |
| 20 | support for "sample inhomogeneity" explanation; Fig. 1a | p. 2 | matches | none found | high |
| 29 | structural disruption and strain at steps | p. 3, 4 | matches | none found | high |
| 30 | precedent for step weak links | p. 3, 4 | matches | none found | high |
| 34, 35 | no two-step on LaAlO3 / NdGaO3 | p. 5 | matches | none found | high |
| 18 | methods | p. 5 | matches | none found | medium |
| 36, 37 | YBCO continuity with thickness | p. 5 | matches | none found | low |

Background, low priority (records match unless noted): 4-17, 19, 21-28, 31-33, 38. Ref. 28 carries a published correction (doi:10.1038/s41467-018-06960-1); no claim here depends on it. Ref. 22: the arXiv lookup timed out; the PDF at that identifier was downloaded and carries the cited title. Ref. 13: the current arXiv title differs from the title as cited.

**Incomplete citations:** none seen.

**Relevant work not cited:** none that could be named with a specific, opened source that a reader would require. An earlier arXiv paper (C-006) reports a crystalline defect traced to a SLAO step edge; the paper cites a related 2026 article (ref. 29).
