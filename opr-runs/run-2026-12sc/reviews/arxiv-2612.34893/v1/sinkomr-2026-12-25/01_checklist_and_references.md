# Checklist and reference triage

## Part A: checklist

Techniques: single-photon pulse averaging with MKIDs; Rothwarf–Taylor modelling with diffusion; MKID resolving-power analysis. Ad hoc items written for all three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Is scatter/noise consistent and shown? | C-STATISTICS 4 | Figs. 3, 4 |
| P-2 | Is every processing step described? | C-PROCESSING 1 | Sec. III C |
| P-3 | Are data and code available? | C-AVAILABILITY 1, 2 | Data availability |
| P-4 | Are uncertainties given and carried through? | C-UNCERTAINTY 1, 2 | τtail, R, heights |
| P-5 | Is the responsivity calibration described? | C-UNCERTAINTY 3 | Sec. II C |
| P-6 | Do derived numbers recompute? | C-CONSISTENCY 2 | Secs. II, V |
| P-7 | Are controls shown for read power, phonon trapping, volume? | C-CONTROLS 1 | Apps. B, C, Fig. 4 |
| P-8 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | Secs. V, VI |
| P-9 | Is model agreement quantitative, with parameter dependence? | ad hoc; benchmark ref. 35 (C-002), which fits full pulses with D and η free | Figs. 3, 4 |
| P-10 | Are cited works used for what they say? | C-CONSISTENCY 1, C-EVIDENCE 1 | citations |
| P-11 | Is excitation-energy dependence tested by normalised shapes wherever self-recombination is claimed or excluded? | ad hoc; unverified judgement | Figs. 3, 4 |
| P-12 | Are ordinary alternatives tested for each interpretation? | C-CONTROLS 3, C-EVIDENCE 2 | Sec. V |
| P-13 | Is resolving power separated into noise and intrinsic parts? | ad hoc; benchmark ref. 20 (C-005) | App. D |
| P-14 | Is the same sample and value given everywhere, and do figures match text? | C-CONSISTENCY 1, 3, 4 | all |

Dropped: C-CONTROLS 2 (blinding and randomisation) and C-STATISTICS 2 (significance thresholds), which do not apply. C-EVIDENCE 4 is covered by P-8; C-PROCESSING 2, 3 by P-2, P-3; C-STATISTICS 1, 3 by P-4 and P-2.

## Part B: reference triage

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 18 | basis of mechanism; same devices; parameters | Secs. I, II, V, App. A | matches | high |
| 35 | competing explanation rejected | Secs. I, IV, V | matches | high |
| 33 | amplitude/phase anomaly; other materials | Sec. I, App. B | matches | high |
| 37 | scattering times | Secs. II, V | matches (not opened) | high |
| 23 | attribution to self-recombination; Fig. 1 | Sec. I | lookup rate-limited; opened on arXiv | medium |
| 20 | method for R; Al membrane | App. C, D | matches | medium |
| 22 | Fig. 1 comparison | Sec. I | matches | medium |
| 9 | premise on dissipation | Sec. I | matches | medium |
| 69 | cited for Shockley–Read–Hall | Sec. V B | record is a paper on tantalum film structure | medium |

Other references checked with scripts/verify_citations.py (86 with identifiers; no correction or retraction reported): refs. 6 and 7 show a first-author mismatch that comes from the umlaut in the extracted text; refs. 24 and 28 have identifiers not in the queried registry; ref. 23's lookup failed (HTTP 429). Refs. 38, 47, 53, 63, 71, 79, 81, 85, 90 have no identifier (47 and 71 are footnotes): not checked. All are background, low priority.

Incomplete citations: none found. Uncited relevant work: none that can be named with confidence.
