# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven (availability, uncertainty, controls, processing, evidence, consistency, statistics). Core items dropped: "protection against expectation" is kept as part of P-5; none dropped as inapplicable. Ad hoc items were written for two techniques: particle-tracking velocimetry/detection and the margination index.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available in a usable form? | C-AVAILABILITY | p. 11 |
| P-2 | Do reported quantities carry defined, propagated uncertainties and calibrations? | C-UNCERTAINTY | Figs. 4–8 |
| P-3 | Is there a null or control where margination should be absent (no RBCs, or a uniform-distribution reference)? | C-CONTROLS | Figs. 7, 8 |
| P-4 | Are ordinary alternatives to each interpretation tested by measurement? | C-CONTROLS | Sec. 3 |
| P-5 | Are processing steps, selection rules and analysis choices fully described and robust? | C-PROCESSING | Sec. 2.4 |
| P-6 | Is the evidence proportionate, with independent lines of support? | C-EVIDENCE | headline claims |
| P-7 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, Sec. 4 |
| P-8 | Do values obey established limits (conservation of flow, viscosity laws)? | C-EVIDENCE | Figs. 4–6 |
| P-9 | Do samples, values and definitions agree everywhere, and recompute? | C-CONSISTENCY | whole paper |
| P-10 | Do separate measurements show different data? | C-CONSISTENCY | Figs. 5, 6 |
| P-11 | Are sample size and unit of replication stated? | C-STATISTICS | Figs. 4–8 |
| P-12 | Is the margination index compared with its value for uniformly distributed particles in each channel width? | ad hoc; benchmark: geometry (calculation in 05_methods, Topic 2); C-008 measures concentration profiles directly | Eq. 1, Figs. 7, 8 |
| P-13 | Is the index a concentration or a flux fraction, and is one particle counted once? | ad hoc; unverified judgement | Eq. 1 |
| P-14 | Is detection performance shown per condition (Ht, illumination, speed)? | ad hoc; unverified judgement | Sec. 2.4, Table 1 |
| P-15 | Are velocities consistent with volume-flow conservation across the junction? | ad hoc; continuity equation | Figs. 4, 6 |
| P-16 | Is the near-wall velocity profile consistent with low-Reynolds-number suspension flow? | ad hoc; unverified judgement | Fig. 4 |

## Part B: Reference triage

Records were confirmed for [10], [20], [56] (Europe PMC), [18] (arXiv), [17], [26] (OpenAlex). No correction or retraction notice was seen on them; the Phase 7 script check covers those listed in citations.json.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [20] Bächer 2018 | sole support for antimargination; comparison for the headline drop at confluences | p. 1, 9, 11 | matches | high |
| [10] Kumar & Graham 2012 | theory for wall trapping mechanism | p. 1, 9 | matches | high |
| [56] Grandchamp 2013 | mechanism support | p. 9, 10 | matches | medium |
| [18] Chachanidze 2024 | rectangular-corner bias | p. 1 | matches | medium |
| [17] Coutinho 2023 | platelet-sized accumulation | p. 1 | matches | medium |
| [26] Balogh & Bagchi 2018 | source of network design | p. 2 | matches | medium |
| [22] Li et al. 2026 | margination at a bifurcation | p. 1 | not checked (DOI not given) | medium |

Background, low priority (not checked): [1–9], [11–16], [19], [21], [23–25], [27–35], [37–55], [57–63]. [36] (Trackpy, Zenodo) carries a DOI.

Citation defects in the text: p. 4 cites "[36]" for YOLO11m and "[37]" for Trackpy's linker, but [36] is Trackpy and [37] is the YOLOv7 paper.

Relevant work not cited:
- Doshi et al., J. Control. Release 146, 196 (2010), doi:10.1016/j.jconrel.2010.04.007: particle flow and adhesion in synthetic microvascular networks with bifurcations.
- Fitzgibbon et al., Biophys. J. (2015), doi:10.1016/j.bpj.2015.04.013: measured hematocrit dependence of margination.
- Pries et al., Am. J. Physiol. 263, H1770 (1992), doi:10.1152/ajpheart.1992.263.6.H1770: viscosity against hematocrit and diameter.
