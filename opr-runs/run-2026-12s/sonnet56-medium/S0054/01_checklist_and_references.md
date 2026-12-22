# Checklist and reference triage

Techniques: ion-beam sputtering, NDP, ToF-ERDA, ex/in situ electrical biasing. Ad hoc items were written for NDP, ToF-ERDA and biasing.

## Part A: Checklist
| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | all |
| P-2 | Do reported quantities carry uncertainties, propagated, with calibration described? | C-UNCERTAINTY | p. 4-6 |
| P-3 | Is there a comparison where the effect should be absent (unbiased sample, repeated scans)? | C-CONTROLS | Fig. 3 |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | p. 6-7 |
| P-5 | Are integration and processing steps described; do features survive other choices? | C-PROCESSING | Fig. 2, 3 |
| P-6 | Is the evidence in proportion to the claim; do conclusions match results; independent methods? | C-EVIDENCE | abstract, p. 8 |
| P-7 | Do figures, text and numbers agree and recompute? | C-CONSISTENCY | p. 3-8 |
| P-8 | Are sample and cycle numbers stated; is scatter consistent with noise? | C-STATISTICS | Fig. 3 |
| P-9 | NDP: is the areal density consistent with the layer inventory, and is NDP repeated on the measured state? Benchmark: ref [8] (C-008) | ad hoc | p. 4, 7 |
| P-10 | ToF-ERDA: is the Li depth resolution at the buried depth stated or measured? Benchmark: ref [13] (C-013) | ad hoc | p. 3-6 |
| P-11 | ToF-ERDA: is beam-induced Li migration or damage checked (fluence series, fresh spots)? Benchmark: ref [13] (C-013) | ad hoc | Fig. 3 |
| P-12 | Biasing: are current, duration, polarity convention and charge passed reported? Benchmark: ref [9] (C-009), which pairs profiles with electrical measurements | ad hoc | p. 4-6 |

No core card was dropped. Randomisation and blinding (C-CONTROLS 2) do not apply in practice.

## Part B: Reference triage
Record check by scripts/verify_citations.py (DOIs found through Crossref). No correction or retraction was reported on any record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 6 | theory of potentials and space-charge layers | p. 2 | matches | high |
| 7 | interfacial storage between capacitive and battery-like | p. 2 | matches | medium |
| 8-12 | NDP capability (one of several) | p. 3 | 8-11 match; 12: the script reports a first-author mismatch (diacritics, "Pivarníková") | medium (8, 9, 11) |
| 9 | also bears on the novelty claim | p. 3 | matches | high |
| 13-16 | ToF-ERDA quantitative Li, nm resolution | p. 3, 4 | match | high (13), medium (15, 16) |
| 23 | amorphous energy landscape | p. 7 | matches | medium |

Background, low priority: 1-5, 10, 12, 14, 17-22. Record: 1-5, 10, 14, 17-19, 21, 22 match (18: title contains markup and was not machine-compared); 12 see above; 20 has no identifier in the paper (a Crossref title search gave doi:10.1039/d4ta07075e).

- Incomplete citation: [1] gives no journal, volume or page (the Crossref record is Nature Energy 10, 1301 (2025)).
- Uncited work: none added.
