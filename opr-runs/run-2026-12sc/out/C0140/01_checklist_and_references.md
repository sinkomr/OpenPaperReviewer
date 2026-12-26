# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all apply; C-CONTROLS 2 on blinding is kept as it bears on vortex counting; C-AVAILABILITY 2 kept).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available in a stated place? | C-AVAILABILITY | p. 10 |
| P-2 | Is the vortex counting and analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | pp. 4-8, 14-15 |
| P-3 | Does each quantity (memory strength, T*, Tc, RRR) carry an uncertainty and its origin? | C-UNCERTAINTY | Figs. 2, 3, S2, S3 |
| P-4 | Are uncertainties carried into derived ratios and non-detections? | C-UNCERTAINTY | p. 6, Fig. 2 |
| P-5 | Is the zero field and applied field calibration described? | C-UNCERTAINTY | p. 6 |
| P-6 | Is there a control where memory should be absent? | C-CONTROLS | Figs. 1, S3d |
| P-7 | Were counting or analysis protected against expectation? | C-CONTROLS | all |
| P-8 | Is each ordinary alternative for the interpretations tested by a measurement? | C-CONTROLS | pp. 8-10 |
| P-9 | Are processing steps and colour scales stated? | C-PROCESSING | Figs. 1, 3, S3, S4 |
| P-10 | Does more than one kind of measurement support each headline claim? | C-EVIDENCE | all |
| P-11 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, p. 10 |
| P-12 | Are values within established limits and prior reports? | C-EVIDENCE | p. 6, Fig. S2 |
| P-13 | Are samples and values the same everywhere? | C-CONSISTENCY | Figs. 2, S1, S2 |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY | p. 6, Fig. S3 |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, S4 |
| P-16 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1, 3, S3, S4 |
| P-17 | Is the number of independent samples stated for each result? | C-STATISTICS | Figs. 2, 3 |
| P-18 | Are effects given as sizes with uncertainties? | C-STATISTICS | Fig. 2 |
| P-19 | Are data selection choices disclosed? | C-STATISTICS | p. 6 |
| P-20 | Is the scatter in keeping with counting noise? | C-STATISTICS | Figs. S3, S4 |

Ad hoc items. Techniques at the headline: scanning SQUID vortex counting with thermal-cycling protocols; transport Tc/RRR; Se substitution with XRD/EDS. Items written for the first two and the last.

| Id | Question | Benchmark | Where |
|---|---|---|---|
| P-21 (ad hoc, SQUID) | Is a non-detection quoted with the smallest memory the area and training field could resolve? | Poisson counting statistics; unverified judgement | Fig. 1g-k |
| P-22 (ad hoc, SQUID) | Is the memory strength shown to be independent of training field and training temperature before samples trained differently are compared? | Persky et al. 2022, field dependence of the remnant field (arXiv:2206.07730) | Figs. 1, S3 |
| P-23 (ad hoc, SQUID) | Is T* taken from a stated criterion, the same for all samples? | Persky et al. 2022, T* protocol (arXiv:2206.07730) | Figs. 3, S4 |
| P-24 (ad hoc, transport) | Is bulk superconductivity (volume fraction) checked, not only a resistive Tc? | Chen et al. 2026 (arXiv:2606.07509) | Fig. S2 |
| P-25 (ad hoc, substitution) | Is what Se changes (disorder, band filling, CDW, layer spacing) measured on the samples used? | Chen et al. 2026; Souza et al. 2026 | pp. 2-3, 9 |

## Part B: Reference triage

Record check by `verify_citations.py` on all references with an identifier.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [8] Persky 2022 | source of 1% value and T*; basis of protocol | pp. 1-10 | matches | author correction (doi:10.1038/s41586-023-06196-0): duplicated Extended Data images replaced (read from a search summary of the notice; the page itself returned 503) | high |
| [14] Souza 2026 | support for inhomogeneity on "same series" | pp. 2, 9 | matches (year not in reference text) | none found | high |
| [15] Chen 2026 | background on disorder-induced SC | p. 2 | matches (year not in reference text) | none found | high |
| [17] Yang 2025 | sole support for CDW suppression with Se | pp. 2, 9 | matches by DOI/title (10.1103/PhysRevB.111.L041101) | none found | high |
| [19] Liu 2014 | prior Se series in 4Hb | p. 2 | matches | none found | medium |
| [21] Yang 2018 | CDW-SC-disorder link | p. 2 | matches | none found | medium |
| [22] Priour 2005 | disorder strengthens ferromagnetism | p. 2 | matches | none found | medium |
| [23] Gutiérrez 2006 | disorder enhances magnetic ordering | p. 2 | matches | none found | medium |
| [5-7] | TRSB, two-component order | pp. 1, 3 | [6], [7] match; [5] year not in text | none found | medium |
| [24-28] | disorder response of superconductors | pp. 2 | [24], [25], [27], [28] match; [26] erratum DOI not in registry, original is PRL 80, 161 | none found | low |

Other background, low priority: [1-4], [9-13], [16], [18], [20], [30-33]. [12] and [13] are cited without complete author or year fields; no other record problems.

Incomplete citations: [5], [13], [14], [15] are given by URL without year; [12] omits authors' journal details in part. [29] is the supplement itself.

Relevant work not cited: 4Hb-TaS2−xSex STM with Se, arXiv:2406.06104 (Geng et al.), on Se changing 1T-layer filling and 1H CDW. A reader would expect it beside the discussion of the CDW and 1T landscape.
