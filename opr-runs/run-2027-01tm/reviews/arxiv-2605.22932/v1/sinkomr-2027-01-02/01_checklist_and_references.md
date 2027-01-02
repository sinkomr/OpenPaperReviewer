# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques behind the headline: MBE growth and thickness calibration; THz emission spectroscopy; spin-transport modelling; DFT slab calculations. Ad hoc items are written for the last three and for growth.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplementary items available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline values carry uncertainties, carried into ratios and fits? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Is there a control where the effect should be absent (no conversion layer)? | C-CONTROLS | Figs. 2, 3 |
| P-4 | Are alternatives to the headline interpretations tested by measurement? | C-CONTROLS | mechanism |
| P-5 | Are processing and fit steps described? | C-PROCESSING | Figs. 2–4 |
| P-6 | Does the evidence match the size of each tier-3 claim? | C-EVIDENCE | abstract |
| P-7 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do values, samples and captions agree throughout, and can numbers be recomputed? | C-CONSISTENCY | all |
| P-9 | How many samples per thickness? | C-STATISTICS | Fig. 3 |
| P-10 | Is the emitted amplitude normalised for pump absorption in the ferromagnet and THz impedance loading of the stack before it is read as conversion efficiency? (benchmark: Seifert 2016, C-005; Abdukayumov 2024, C-006) | ad hoc (THz emission) | Fig. 3 |
| P-11 | Does the thickness model match the ISHE expression of its cited source, and its length the cited literature? (benchmark: Krishnia 2024, C-004; Tao 2018, C-003) | ad hoc (spin transport) | Eq. (1) |
| P-12 | Do the calculated slabs contain the interface and thicknesses the conclusions speak of? (benchmark: unverified judgement) | ad hoc (DFT) | Fig. 4 |
| P-13 | Is film thickness verified independently of nominal deposition? (benchmark: Lin 2020 used layer-resolved band mapping to count layers, C-001) | ad hoc (MBE) | Fig. 3 |

Dropped: the randomization/blinding question of C-CONTROLS and the significance-test question of C-STATISTICS (no group comparison or test in the paper).

## Part B: Reference triage
Records checked with verify_citations.py (Crossref DOIs): all 23 references match their records. No retraction or correction was reported by the script.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 12 Yan 2017 | type-II Dirac and surface states | Intro | matches | none | medium |
| 13 Politano 2018 | cited for ARPES phase evolution | Intro, Results | matches | none | high |
| 16 Yadav 2024 | PtTe2/Co vs Pt/Co; prior result | Intro | matches | none | medium |
| 17 Lin 2020 | electronic phase diagram | Intro | matches | none | high |
| 21 Krishnia 2024 | source of Eq. (1) | p. 13 | matches | none | high |
| 22 Tao 2018 | benchmark for l_sf | p. 13 | matches | none | high |
| 9 Abdukayumov 2024 | PtSe2 thickness analogue | Intro | matches | none | medium |
| 10, 14, 15 Xu, Hao, Fu | conductivity and spin Hall conductivity | Intro | matches | none | medium |

Background, low priority, records match: 1–8, 11, 18–20, 23.

Incomplete citations: none found. Relevant work not cited: Seifert et al., Nat. Photonics 10, 483 (2016), the standard account of how metal-stack thickness changes emitted THz amplitude through the stack impedance (C-005); a reader would expect it where thickness dependence is fitted.
