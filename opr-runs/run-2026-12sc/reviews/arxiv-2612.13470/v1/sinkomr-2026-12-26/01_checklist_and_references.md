# Checklist and reference triage

## Part A: Checklist

Techniques: flux biasing and tuning spectroscopy, filter microwave transmission, coherence/flux-noise measurement, randomized benchmarking, crosstalk measurement, cryogenic wiring and heat load. Ad hoc items written for: heat load, filter/decay, coherence, RB, crosstalk, flux distortion.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties with calibration carried through? | C-UNCERTAINTY | M, T1, crosstalk, attenuation |
| P-3 | Are there same-device or same-process controls for "comparable", "lower", "no added noise"? | C-CONTROLS | Sec. IV, App. G, H |
| P-4 | Is every processing step described and robust (fit model, pulse odd part, predistortion)? | C-PROCESSING | App. E, G, H |
| P-5 | Do conclusions match results in strength? | C-EVIDENCE | abstract, Sec. V |
| P-6 | Do values agree between text, figures and appendices, and can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-7 | Is the number of qubits/devices and repetitions stated, and does scatter fit? | C-STATISTICS | all |
| P-8 | Is heat load given per cryostat stage for the attenuation actually used? | ad hoc; C-003 (Ref. 8) | A-04 to A-06 |
| P-9 | Is decay into the control line bounded by a measurement or validated simulation? | ad hoc; C-003 (Ref. 8 wiring model), unverified judgement for the filter practice | B-02, C-07 |
| P-10 | Are coherence values compared with a same-process reference measured the same way? | ad hoc; C-001 (Ref. 45) | C-06 |
| P-11 | Does RB state gate length, decoherence limit, and isolated or simultaneous operation? | ad hoc; C-001 (Ref. 45) | D-01, D-02 |
| P-12 | Is the crosstalk protocol sensitive to the sign-dependent linear term, and compared like with like? | ad hoc; C-005 (Ref. 36), C-004 (Ref. 80) | F-02 to F-05 |
| P-13 | Is the distortion metric the same as the one compared against? | ad hoc; C-006 (Ref. 60) | D-04 |

No core card dropped.

## Part B: Reference triage

Record checks: scripts/verify_citations.py on the 95 entries with a DOI or arXiv identifier (run 2026-12-26): 91 match; [37], [41], [64], [69] flagged for year or first author on long author lists (the reference text passed to the script was truncated before the year; identifiers resolve to the titles cited). [64] carries a correction notice (doi:10.1038/s41586-026-10559-8); it supports only a range-of-T1 statement here. [17], [43], [56] not checked (no link extracted; [56] is a book).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 45 | comparator for T1, gate error, flux noise | Sec. IV, App. D, G | matches | high |
| 49 | comparator for flux and drive crosstalk, M | Sec. II, IV, App. H | matches | high |
| 8 | wiring, thermal model, heat-load values | Sec. II, App. D, G | matches | high |
| 36 | pulsed crosstalk comparator, T1 range | App. H | matches | high |
| 80 | crosstalk range and pulsed comparator | Sec. IV, App. H | matches | high |
| 60 | distortion method and benchmark | Sec. IV, App. E | matches | medium |
| 39 | heating of XYZ lines at low attenuation | Sec. I | matches | medium |
| 26 | prior XYZ lines, M | Sec. II | matches | medium |
| 78, 79 | crosstalk typical range | Sec. IV | matches | medium |
| 47, 48 | M of conventional lines | Sec. II | matches | medium (47 is closed access) |

All other references ([1]-[7], [9]-[35], [37], [38], [40]-[44], [46], [50]-[59], [61]-[77], [81]-[98]): background, low priority; record results as above.

Incomplete or placeholder citations: none seen. Uncited work: none that a specific opened source supports.
