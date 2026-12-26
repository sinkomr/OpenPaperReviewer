# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: STEM/EDS, SEM, XRD with pole figures, transport and magnetometry (Tc, Hc2), XPS, ToF-SIMS. Ad hoc items are written for XRD, Hc2/Tc extraction, EDS composition, and XPS/SIMS oxide thickness. No core card is dropped.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, carried through and calibrated? | C-UNCERTAINTY | Table I, Fig. 5 |
| P-3 | Is there an undoped control, and are alternatives tested? | C-CONTROLS | all series |
| P-4 | Are processing steps (fits, threshold, background) described and robust? | C-PROCESSING | Figs. 4–6 |
| P-5 | Is the evidence proportionate, with independent lines and matched conclusions? | C-EVIDENCE | abstract, Sec. IV |
| P-6 | Are samples and values the same everywhere; do numbers recompute; do panels match text; are values within known limits? | C-CONSISTENCY | whole paper |
| P-7 | Is replication stated; does scatter fit? | C-STATISTICS | all series |
| P-8 | Is Hc2(0) obtained with a stated criterion and a named model that the plotted curve follows, and compared with binary Nb3Sn values? (benchmark: Godeke 2006, C-001; Li and Gao 2017, C-002) | ad hoc | Fig. 5 |
| P-9 | Are two Tc steps tested against A15 Sn-content variation? (benchmark: Godeke 2006, C-001) | ad hoc | Fig. 5b |
| P-10 | Does each phase assignment match the d-spacings of the cited structure? (benchmark: Kisi et al. 1989, C-003; Lee et al. 2024, C-005) | ad hoc | Fig. 2 |
| P-11 | Are film compositions quantified with an L-line overlap treatment (Nb, Zr)? (unverified judgement) | ad hoc | Secs. II, III.A |
| P-12 | Is oxide thickness obtained with a calibrated depth or an XPS overlayer model? (unverified judgement) | ad hoc | Fig. 6 |

## B. References

Record checks used `verify_citations.py`. The reference list has no DOIs; the identifiers looked up were supplied by the review.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 14 | 100 MV/m prediction | Intro | matches | none found | medium |
| 15 | 24 MV/m demonstration | Intro | matches | none found | medium |
| 16 | groove field enhancement | Intro; III.B | matches (DOI 10.1088/1361-6668/ad9416) | none found | medium |
| 22 | internal oxidation in wires | Intro; III.A | matches | none found | high |
| 23 | Zr oxide precipitates in Nb3Sn | Intro; III.A | matches | none found | high |
| 29 | oxygen from sapphire | III.A | matches | none found | medium |
| 32 | structure of the ZrO2 phase | III.A | matches | none found | high |
| 34 | critical normal-state resistivity | III.C | matches | none found | high |
| 35, 38 | same Godeke review, listed twice; two-transition argument, resistivity threshold | III.C | matches | none found | high |
| 39, 40 | surface states with different coordination | III.C | 40 matches; 39 not checked (no identifier) | none found for 40 | medium |
| 41 | WHH theory | III.C | matches | none found | medium |
| 42, 43 | model agreement with wires | III.C | matches | none found | high (42) |
| 44 | oxygen diffusivity in Nb-Zr | III.D | page field printed "25, 10, 12221"; no DOI lookup succeeded | not checked | high |

Background, low priority: [1]–[13], [17]–[21], [24]–[28], [30], [31], [33], [36], [37], [45], [46]. Records of [1], [3], [4], [10], [17], [19], [21], [24], [28], [45] match; the rest were not checked (no identifier, or the lookup found no record for the identifier the review supplied).

- Duplicates: [5] and [7] are one article; [35] and [38] are one review.
- [36] and [37] are listed without authors.
- Incomplete in-text citations: none found.
- Uncited relevant work: none named.
