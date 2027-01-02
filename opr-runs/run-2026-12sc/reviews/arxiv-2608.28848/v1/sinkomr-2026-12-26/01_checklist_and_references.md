# Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Techniques: STM/STS spectroscopy and mapping, QPI, impurity-bound-state analysis, T-matrix modelling. Ad hoc items are written for STS/QPI and impurity-state analysis.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (fits, subtraction, model) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Figs. 1–5, Methods |
| P-3 | Do energies and widths carry uncertainties? | C-UNCERTAINTY | Δ, E_imp |
| P-4 | Is energy resolution calibrated and compared with the features claimed? | C-UNCERTAINTY | SI 6, SI 8 |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | SI 5, Fig. 2d |
| P-6 | Is each ordinary alternative tested by measurement? | C-CONTROLS | magnetic defects |
| P-7 | Is the choice of defects shown disclosed? | C-CONTROLS, C-STATISTICS | Figs. 2, 5, SI 12 |
| P-8 | Are all processing steps and unprocessed data shown? | C-PROCESSING | Figs. 2g, 5g |
| P-9 | Is evidence for tier-3 claims strong enough to exclude ordinary explanations, with independent methods? | C-EVIDENCE | pairing symmetry |
| P-10 | Do conclusions match results, and do any values exceed established limits? | C-EVIDENCE | abstract, discussion |
| P-11 | Are samples, values, symbols and figure references consistent, and recomputable? | C-CONSISTENCY | whole paper |
| P-12 | Do panels presented as separate data differ? | C-CONSISTENCY | all spectra |
| P-13 | Are sample sizes and units of replication stated, and does scatter fit the noise? | C-STATISTICS | spectra, maps |
| P-14 | Is scalar plus exchange scattering considered when using asymmetry to identify pairing? (benchmark C-001) | ad hoc, impurity states | Sec. 2.2, Discussion |
| P-15 | Is a nonmagnetic assignment tested beyond the absence of a Kondo line shape, e.g. field splitting or spin-polarised STM? (benchmark C-009 for a magnetic case) | ad hoc, impurity states | Figs. 2h, 5h |
| P-16 | Is the lock-in modulation small compared with the energy separations resolved? (unverified judgement: lock-in arithmetic) | ad hoc, QPI | SI 8 |

## Part B: Reference triage

Record check: the 92 references with a DOI or arXiv identifier were looked up with verify_citations.py: 91 match; one ([12]) differs in year (cited 2023, record 2022). [50], [84], [85] have no identifier (not checked). [86] carries a correction on its record (background support only). No retractions found. [84] and [85] appear to be the same Abrikosov–Gor'kov paper entered twice.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [31] | source of Tc, CDW suppression, DFT | pp. 2, SI 4 | matches | none found | high |
| [36] | sole support for µSR in Ti-doped CsV3Sb5 | p. 2 | matches | none found | high |
| [37] | sole basis for spin-singlet assumption | pp. 2, 6, 10 | matches | none found | high |
| [45] | theory of impurity states | p. 2 | matches | none found | high |
| [47] | magnetic YSR asymmetry, no Kondo | pp. 6, 10 | matches | none found | high |
| [57] (with [56]) | basis of Eq. (4) and fingerprint | pp. 2, 7 | matches | none found | high |
| [19] | BTRS phenomenology under pressure | p. 11 | matches | none found | medium |
| [27], [32], [33] | nodeless gap in Ti-doped CsV3Sb5 | p. 2 | matches | none found | medium |
| [75] | gap assignment | p. 4 | matches | none found | medium |
| [88] | s+is double transition | p. 11 | matches | none found | medium |

All other references: background, low priority. The record check of [12] is the only mismatch.

Incomplete citations: none in the text; [50] has no identifier. Relevant uncited work: none named (Balatsky et al. [45], which the paper cites, already contains the mixed-scattering result the review relies on).
