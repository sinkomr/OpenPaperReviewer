# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped items: blinding and randomization (C-CONTROLS 2), significance thresholds (C-STATISTICS 2), image duplication across samples was checked by eye with no finding.

Techniques: synchrotron XRD with Rietveld refinement (ad hoc P-12), HAADF-STEM and multislice ptychography (P-11), XAS/RIXS (P-13), EELS (covered by C-PROCESSING), DFT (P-14), galvanostatic cycling (P-15).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Is there a comparison in which the claimed effect should be absent, and is it shown to be absent? | C-CONTROLS 1 | N20 reference; composition series; protocol variants |
| P-2 | Do measured and derived quantities carry uncertainties, propagated where derived? | C-UNCERTAINTY 1-3 | capacity, energy, refinement, valence |
| P-3 | How many independent cells, samples and fields stand behind each result? | C-STATISTICS 1 | Figs. 1, 2, 3, 5 |
| P-4 | Is each ordinary alternative to a headline interpretation tested by a measurement? | C-CONTROLS 3 | SLX, voltage stability, mechanism |
| P-5 | Were representative images, lines and regions chosen by a stated rule, and are all shown? | C-STATISTICS 3 | Figs. 1b, 1e, 3b-h |
| P-6 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | redox, stability, O loss |
| P-7 | Can quoted numbers be recomputed, and do they agree between places? | C-CONSISTENCY 1-3 | abstract, Figs. 2, 4, 5 |
| P-8 | Are data, code and supplementary material available? | C-AVAILABILITY 1-2 | whole paper |
| P-9 | Is each conclusion no stronger than a specific result? | C-EVIDENCE 3 | abstract, introduction, discussion |
| P-10 | Is every processing step described, raw data available, and features robust to processing? | C-PROCESSING 1-3 | EELS, ptychography (DIP regularization), XAS |
| P-11 | Are ptychographic depth and light-element features checked against simulation and the depth resolution? | ad hoc; benchmark C-011 | Fig. 3d-h |
| P-12 | Are Rietveld results given with standard uncertainties, fit indices and phase fractions? | ad hoc; benchmark C-012 | Figs. 1a, 3a |
| P-13 | Are valence states quantified against references or linear-combination fits with uncertainty? | ad hoc; unverified judgement | Figs. 1c,d, 4 |
| P-14 | Are the DFT functional, U values and magnetic order appropriate and stated? | ad hoc; benchmark C-007 | Methods p. 35 |
| P-15 | Is a claimed stable structure examined again after extended cycling? | ad hoc; unverified judgement | stability claims |

## Part B: Reference triage

**Refs. 1–38 are cited in the text and absent from the reference list**, which starts at 39. Their role and record cannot be checked. Among them are 33, 34 (δ-DRX protocol and comparison), 37, 38 (Cr redox hysteresis and cation mixing: main outside support for several statements), 12–23 (conventional LMR degradation).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 39 | Cr hysteresis; similar compound | pp. 18, 22 | matches | none | high |
| 41 | sole support: LiMn0.85Cr0.15O2 transforms to spinel | pp. 21, 22 | matches | none | high |
| 57 | support: LiMnO2–Li2MnO3 immiscibility | p. 21 | matches | none | medium |
| 59 | anomalous capacity growth in Ni LMRs | p. 22 | matches | none | medium |
| 66, 67, 68 | support for no beam damage at this dose | p. 29 | matches | none | medium |
| 80 | DFT U values | p. 35 | matches | none | medium |
| 40, 42 | Cr solubility, layered Li-rich Cr compounds | pp. 4, 21 | matches | none | low |
| 45, 46 | rate capability benchmark | p. 8 | matches | none | low |
| 52, 53 | EXAFS, high-voltage redox, Ni LMR O redox | pp. 15, 34 | matches | none | low |

Background, low priority, records matching by DOI lookup: 43, 44, 47–51, 54–56, 58, 60–62, 64, 65, 71–75, 77–79. Ref. 69 has a published correction (doi:10.1557/s43577-026-01149-0) and ref. 76 an erratum (doi:10.1038/srep01428); neither carries a claim of this review. Refs. 63 and 70 (Zenodo software releases) were not checked: the registry host for their DOIs could not be reached. Title matches for 39, 46, 62 and 75 were compared by eye where formula markup defeated the automatic comparison.

Incomplete citations: the 38 missing entries. Relevant work not cited: not assessed, because the missing entries could contain it.
