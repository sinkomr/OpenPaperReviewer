# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: SX-ARPES and UV-ARPES (ad hoc items written), magnetotransport (ad hoc items written), DFT (ad hoc item written).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and analysis available? | C-AVAILABILITY | Data availability |
| P-2 | Do headline quantities (band shift, anisotropy, MR) carry uncertainties? | C-UNCERTAINTY | Figs. 8, 9, 11 |
| P-3 | Are kz assignment, EF and V0 calibrated and described? | C-UNCERTAINTY | p. 25 |
| P-4 | Is there a like-for-like x = 0 comparison for each Nb-doping effect? | C-CONTROLS | Figs. 8–11 |
| P-5 | Are confounds (structure, Te deficiency, kz, disorder) tested? | C-CONTROLS | Sec. IV B |
| P-6 | Are curvature and symmetrization steps described and shown beside raw data? | C-PROCESSING | Figs. 6, 9 |
| P-7 | Is each conclusion no stronger than the result behind it? | C-EVIDENCE | Abstract, Sec. V |
| P-8 | Does the headline shift have more than one independent line of evidence? | C-EVIDENCE | Figs. 8–10 |
| P-9 | Are values consistent across text, captions and figures? | C-CONSISTENCY | whole paper |
| P-10 | Can quoted ratios be recomputed from the figures? | C-CONSISTENCY | Appendix B |
| P-11 | Is the number of crystals and cleaves stated? | C-STATISTICS | Sec. II |
| P-12 | Are bulk dispersions compared at matched kz (same reduced kz for each sample and for DFT)? | ad hoc (SX-ARPES; benchmark: free-electron final-state kz relation, Strocov 2003, doi:10.1016/S0368-2048(03)00054-9, C-007) | Figs. 8, 9 |
| P-13 | Is a band shift tested on more than one band or point, against resolution? | ad hoc (ARPES; unverified judgement) | Figs. 8, 9 |
| P-14 | Is the light source's polarization state consistent with its type? | ad hoc (UV-ARPES; unverified judgement) | Fig. 10 |
| P-15 | Are resistance-anisotropy ratios from four-probe data tied to contact geometry and resistivity? | ad hoc (transport; unverified judgement) | Fig. 11 |
| P-16 | Does the DFT approximation (structure, U, doping model) match what the comparison needs? | ad hoc (DFT; benchmark: Xu et al. 2018, doi:10.1103/PhysRevLett.121.136401, C-004) | Sec. II B, IV |

No core card was dropped.

## Part B: Reference triage

Record check: 91 references with an identifier were looked up with `verify_citations.py`: 88 match, 2 "mismatch" on year only ([50], [60]), 1 not found ([48], identifier supplied by the reviewer from the printed IOP link, not by the paper; treated as not checked). [66], [67], [68], [72], [73] and [88] were not checked this way. Notices: [11] and [26] carry corrections; [36] carries a correction and an expression of concern. All three are background only.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [12] Sakai 2016 | structure, suppression of Td, transport of Nb alloys | Intro, Methods, App. B | matches | none found | high |
| [52] Ikeura 2015 | source of the 125 meV rigid shift; support for rigid-band model | Sec. II B | matches | none found | high |
| [59] Hisama 2021 | support for rigid band and dopant insensitivity | Sec. II B | matches | none found | high |
| [22] Xu 2018 | SX-ARPES method, 4π/c periodicity | Intro, Sec. III C, V | matches | none found | medium |
| [23] Qi 2016 | Td lattice parameters used in DFT | Sec. II B, App. B | matches | none found | medium |
| [80] Ono 2021 | polarization selection rules | Sec. IV A 4, App. A | matches | none found | medium |
| [91] Aryal 2019 | selection rules, free-electron final state | App. A | matches | none found | medium |
| [21] Weber 2018 | surface calculations, transition | Sec. II B, IV | matches | none found | medium |
| [19] Rüßmann 2018 | x = 0 sample synthesis | Sec. II A | matches | none found | low |

Background, low priority: all other references ([1]–[11], [13]–[18], [20], [24]–[51], [53]–[58], [60]–[79], [81]–[90], [92]–[97]).


Incomplete citations: Sec. II B reads "Ref. for instance estimated a rigid shift" (the number is missing before "for instance"; [52] follows later in the sentence). [88] has no identifier in the printed text (the PDF link gives doi:10.5281/zenodo.23390453). [66] has no URL in print.

Relevant uncited work: none identified with confidence. One web search for prior ARPES on Mo1−xNbxTe2 returned only this paper's own preprint and [52]; the search was not exhaustive.
