# Phase 1: Checklist and reference triage

Techniques central to the headline: ARPES with polarization, momentum microscopy, core-level photoemission, LEED, DFT. Ad hoc items were written for all five. No core card was dropped.

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind main results available? | C-AVAILABILITY | data statement |
| P-2 | Is the analysis reproducible (code, parameters)? | C-AVAILABILITY | SM |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY | two growth systems |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | Table I, Fig. S1 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 2–4 |
| P-7 | Is there a control where the effect is absent? | C-CONTROLS | substrate, thickness |
| P-8 | Protection against expectation shaping the analysis? | C-CONTROLS | Δz selection |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS | interpretations |
| P-10 | Evidence in proportion to each claim? | C-EVIDENCE | headline claims |
| P-11 | Independent lines of evidence? | C-EVIDENCE | headline claims |
| P-12 | Conclusions stated no more strongly than results? | C-EVIDENCE | abstract, conclusion |
| P-13 | Values beyond established limits or at odds with prior work? | C-EVIDENCE | STM literature |
| P-14 | Is every processing step described? | C-PROCESSING | spectra, maps |
| P-15 | Unprocessed data shown? | C-PROCESSING | Figs. 3, 4 |
| P-16 | Do features survive processing choices? | C-PROCESSING | core levels, cone |
| P-17 | Number of independent samples stated? | C-STATISTICS | all |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS | shifts, widths |
| P-19 | Analysis choices disclosed? | C-STATISTICS | bandwidth definition |
| P-20 | Scatter consistent with the measurement? | C-STATISTICS | Fig. 4 |
| P-21 | Uncertainty on each quantity? | C-UNCERTAINTY | a, W_VB, Δz, shifts |
| P-22 | Uncertainty carried into derived values? | C-UNCERTAINTY | Δz |
| P-23 | Calibrations described (E_F, k, LEED)? | C-UNCERTAINTY | methods |
| P-24 | Is thickness established independently of the model being tested? (benchmark: STM review, arXiv:2006.07547) | ad hoc, growth | SM p.1 |
| P-25 | Are polarization arguments consistent with dipole selection rules in the stated geometry? (benchmark: Damascelli, Hussain, Shen, RMP 75, 473) | ad hoc, ARPES | Fig. 3 |
| P-26 | Are substrate replica features separated from film features? | ad hoc, momentum microscopy; unverified judgement | Fig. 3a,b |
| P-27 | Are core-level shifts read with the sign expected for doping, with fits and background? (benchmark: arXiv:2409.08515) | ad hoc, XPS | Fig. 4a,b |
| P-28 | Is the rejected structural model calculated under the same constraints as the accepted one? | ad hoc, DFT; unverified judgement | Figs. 1, S1 |
| P-29 | Is graphene doping read from the Dirac crossing? (benchmark: Bostwick et al., arXiv:cond-mat/0609660) | ad hoc, ARPES | Fig. 4c,d |

## Part B: Reference triage

Record checks by `verify_citations.py` on DOIs supplied by the reviewer (the paper prints none).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] Chang 2016, Science | ferroelectric 1UC; lattice values | p.1, p.3 | matches | none | high |
| [4] Chang 2019, Adv. Mater. | puckered phase favoured | p.1 | matches | none | high |
| [18] Chang & Parkin 2019, APL Mater. | growth method; phases | p.1, SM | matches | none | high |
| [21] Chang 2019, PRL | STM on monolayer | p.1 | matches | none | high |
| [16] Liu 2014; [17] Liu 2015 | 2D TCI prediction | p.1 | matches | none | medium |
| [20] Jing 2026, Nat. Commun. | TCI on NbSe2 | p.1 | DOI 10.1038/s41467-025-67520-y found by title search | none found | medium |
| [29] Tan 2014; [30] Mishra 2024; [31] Hua 2021 | Sn vacancies as acceptors | p.4 | [29],[30] match; [31] at doi:10.1021/acsami.1c15447 (pages agree) | none | medium |

Background, low priority: [1], [2], [5]–[15], [19], [22]–[24], [26]–[28], [32]–[40]; those looked up ([6], [11], [12], [26]–[28]) match; the others were not checked.

- **Incomplete citations:** none seen.
- **Relevant work not cited:** none that changes a conclusion. K. Chang and S. S. P. Parkin, "Experimental formation of monolayer group-IV monochalcogenides" (arXiv:2006.07547), a review by authors of [18], reports no preferred SnTe orientation on graphene and a low Sn-vacancy density in the layered phase. Ref. [21], which is cited, places the monolayer valence-band edge below the Fermi level; that is not discussed.
