# Phase 1: Checklist and reference triage

Techniques: polymer-free transfer (mica stamp), STM/STS, AFM, Raman, shadow-mask metallization, FET transport. Ad hoc items are written for transfer yield, STM/STS, AFM and Raman. None for transport: its data are in the unavailable supplement.

## Part A: Checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Are methods and analysis described well enough to repeat? | C-AVAILABILITY 2 | whole paper |
| P-3 | Do quantities carry uncertainties? | C-UNCERTAINTY 1, 2 | gap, yields, G width, RMS |
| P-4 | Are instrument calibrations described? | C-UNCERTAINTY 3 | STM, AFM, Raman |
| P-5 | Is there a control in which the effect should be absent (polymer stamp)? | C-CONTROLS 1 | STM, AFM |
| P-6 | Were scoring choices protected against expectation? | C-CONTROLS 2 | Fig. 2h |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | cleanliness, D band |
| P-8 | Is each processing step described? | C-PROCESSING 1-3 | STM, AFM, Raman |
| P-9 | Does more than one kind of measurement support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-10 | Do conclusions go no further than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-11 | Same samples and values everywhere? | C-CONSISTENCY 1 | whole paper |
| P-12 | Can quoted numbers be recomputed from the figures? | C-CONSISTENCY 2, 3 | Fig. 1g, 2h |
| P-13 | Are sample size and unit of replication stated? | C-STATISTICS 1, 2 | all results |
| P-14 | Is the choice of shown examples disclosed? | C-STATISTICS 3 | images |
| P-15 | Is pickup yield reported with per-condition counts, outcome definitions and flake descriptors, as in an earlier polymer-free method paper? (benchmark C-005) | ad hoc: transfer | Fig. 2h |
| P-16 | On a gold substrate, is splitting of the layered flake on release excluded before the exposed face is assigned? (benchmark C-004) | ad hoc: STM | Fig. 1 |
| P-17 | Is the STS gap read from a stated onset criterion and consistent with published STS on the same material? (benchmark C-001) | ad hoc: STS | Fig. 1g |
| P-18 | Is absence of a graphene D peak assessed where it is not overlapped by the hBN phonon? (benchmark C-006) | ad hoc: Raman | Fig. 2g |
| P-19 | Are before/after AFM images of the same area, scale and colour range, with roughness on stated regions? (unverified judgement) | ad hoc: AFM | Figs. 2, 3 |

No core card was dropped.

## Part B: Reference triage

Record checks by DOI lookup (scripts/verify_citations.py, with OpenAlex for records it did not return). No retraction was found. Correction notices are on record for refs 6 and 16 (background; their contents were not read).

| Ref | Role | Cited for | Record | Priority |
|---|---|---|---|---|
| 25 Babich 2026 | sole support; comparison | mica as transfer medium; adhesion vs T | matches | high |
| 28 Velicky 2018 | basis of method | choice of Au(111) | matches | high |
| 29 Lu 2014 | source of a number | MoS2 gap | matches | high |
| 30 Addou 2015 | source of a number | MoS2 gap | matches | medium |
| 18 Wang 2023 | comparison | SiN stamps; temperature dependence | matches | medium |
| 12 McKenzie 2024 | support | contamination; polymer residue; masks | matches | medium |
| 35 Kinoshita 2019 | basis of method | PPC | matches | medium |
| 36 Tien 2016 | support | gas desorption | matches | medium |
| 37 Huard 2008 | support | contact-induced asymmetry | matches | medium |
| 31-33 | support | mica and proteins | matches | medium |
| 10, 11 | support | in situ growth for STM | matches | medium |

Background, low priority: 1-9, 13-17, 19-24, 26, 27, 34. All records match; refs 6 and 16 carry correction notices.

- Incomplete citations: reference 36 carries a leftover "From NLM PubMed-not-MEDLINE"; reference 32's DOI is printed as "Doi 10.1038/12898".
- Uncited relevant work: none named.
