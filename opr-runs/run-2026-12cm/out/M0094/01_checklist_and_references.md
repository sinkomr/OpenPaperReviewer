# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: single-crystal neutron diffraction with magnetic superspace refinement; in-field neutron diffraction; magnetotransport (imported from ref. [10]). Ad hoc items were written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, unprocessed scans and analysis detail available? | C-AVAILABILITY | Data statement; SI |
| P-2 | Do reported quantities carry uncertainties with their components? | C-UNCERTAINTY | moments, TC, k |
| P-3 | Are intensity-to-moment calibrations described and propagated? | C-UNCERTAINTY | SI scale factors |
| P-4 | Is there a case where the effect should be absent (in-plane field, T outside the window)? | C-CONTROLS | Figs. 3, 4 |
| P-5 | Is each ordinary alternative for the headline interpretation tested by measurement? | C-CONTROLS | MR mechanism |
| P-6 | Is each processing step (background subtraction, scaling, offsets) stated? | C-PROCESSING | Figs. 2b, 4b; SI |
| P-7 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE | mechanism claims |
| P-8 | Does more than one independent measurement support each headline? | C-EVIDENCE | whole paper |
| P-9 | Is each abstract and summary statement no stronger than a result in the body? | C-EVIDENCE | Abstract, Summary |
| P-10 | Are samples and values the same everywhere (TC, moments, sample structure)? | C-CONSISTENCY | whole paper |
| P-11 | Can quoted numbers be recomputed, and do figures show what the text says? | C-CONSISTENCY | Figs. 1, 3, 4; Table S6 |
| P-12 | Is the number of independent samples stated, and does the scatter fit the errors? | C-STATISTICS | Figs. 3, S10 |
| P-13 | Are model-selection and data-exclusion choices disclosed? | C-STATISTICS | Table S6; removed points |
| P-14 | Is the inference of moment direction from satellite positions consistent with the selection rule that only moment components perpendicular to Q scatter [C-002]? | ad hoc (neutron) | p. 3–4 |
| P-15 | Are refinement statistics (R-factors), alternative models and a machine-readable magnetic structure given? | ad hoc (neutron; unverified judgement) | SI |
| P-16 | Does the in-field comparison of two crystals account for demagnetizing fields (shape)? | ad hoc (in-field; textbook magnetostatics, unverified judgement) | Fig. 4b |
| P-17 | Is MR compared at a stated field, on a characterized crystal of the same phase as the neutron crystal? | ad hoc (transport; unverified judgement) | Figs. 3b, 4b |

Core-card items dropped: randomization and blinding (not applicable to these measurements); image duplication (no image panels presented as independent repeats beyond the maps, which differ).

## Part B: Reference triage

Record check: all reference records with identifiers were looked up with `verify_citations.py`; authors, year and identifier agreed for all that resolved. Ref. [32] did not resolve under the DOI first tried; Crossref gives 10.1038/s41467-022-34193-w, which matches the cited title, volume and article number. Ref. [43] carries a correction (doi:10.1126/science.aec1372). Ref. [45] is unpublished and was not checked. Ref. [38] is a book, not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 10 | source of all MR and resistance data; MR window | p. 1–6 | matches | none found | high |
| 19 | one of several supports for "no canted measurements" | p. 1 | matches | none found | high |
| 17 | FM moment comparison; priority statement | p. 1, 3 | matches | none found | high |
| 18, 20 | priority statement | p. 1 | matches | none found | medium |
| 36 | structure; trigonal variant with higher TC | p. 2 | matches | none found | medium |
| 39 | spin-disorder scattering in itinerant FM | p. 4 | matches | none found | medium |
| 40, 42 | DMI from local inversion breaking | p. 5 | matches | none found | medium |
| 43 | DMI/centrosymmetry | p. 5 | matches | correction | medium |
| 11, 15 | skyrmions; anisotropy switch | p. 1, 5 | matches | none found | low |

Background (low), records match unless noted: [1]–[9], [12]–[14], [16], [21]–[35] ([32] see above), [37], [38] (not checked), [41], [44], [45] (not checked).

Incomplete or placeholder citations: [45] (main) and [10] (SI) are "unpublished"; SI [11] is a thesis.

Relevant work not cited: neutron studies reporting canted ordered moments in Cr3+δTe4 (arXiv:2512.06262, C-003) and in Cr7Te8 (arXiv:2601.15702, C-004); both bear on the priority statement.
