# Checklist and reference triage

## Part A: Checklist

Core cards (all apply; C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS):

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Data for main results available in an identified repository? | C-AVAILABILITY | p15 |
| P-2 | Code or analysis described enough to redo? | C-AVAILABILITY | p12–14 |
| P-3 | Each reported quantity has an uncertainty, with method? | C-UNCERTAINTY | Fig. 3, τ |
| P-4 | Uncertainty carried into derived quantities, including model assumptions? | C-UNCERTAINTY | τ, n_mag |
| P-5 | Calibrations (time zero, resolution, energy zero) described? | C-UNCERTAINTY | p11–13 |
| P-6 | Is there a comparison where the effect should be absent, and is it absent? | C-CONTROLS | −10 ps, 1.20 eV |
| P-7 | Order of acquisition randomised or protected against drift? | C-CONTROLS | p12 |
| P-8 | Ordinary alternatives to each headline interpretation tested by measurement? | C-CONTROLS | Fig. 2, 3 |
| P-9 | All processing steps described; features robust to choices; raw data available? | C-PROCESSING | p13–14 |
| P-10 | Evidence proportionate to the tier-3 claim; more than one independent line? | C-EVIDENCE | abstract |
| P-11 | Abstract and discussion no stronger than the results? | C-EVIDENCE | p1, p10 |
| P-12 | Samples and values consistent across sections; numbers recomputable; figures show what text says? | C-CONSISTENCY | all |
| P-13 | Panels presented as separate measurements show different data? | C-CONSISTENCY | Figs 2, 3, S2 |
| P-14 | Unit of replication and number stated? | C-STATISTICS | p12 |
| P-15 | Conclusions rest on effect sizes with uncertainty, not single points? | C-STATISTICS | Fig. 3e |
| P-16 | Exclusions disclosed; scatter consistent with errors? | C-STATISTICS | p12–13 |

Ad hoc items. Techniques: trRIXS with optical pump (items below), spin-wave modelling (no items; secondary). Benchmark status: no review of trRIXS practice was opened that states these requirements, so each is marked unverified judgement.

| Id | Question | Source | Where |
|---|---|---|---|
| P-17 | Pump-fluence dependence shown, to separate linear resonant absorption from heating or multiphoton excitation? (unverified judgement) | ad hoc | p11–12 |
| P-18 | Anti-Stokes weight compared with the excitation density deposited, by estimate or detailed balance? (unverified judgement) | ad hoc | Fig. 3, Note 2 |
| P-19 | Pump-induced changes separated from elastic-line, resolution-tail and broad-background changes? (unverified judgement) | ad hoc | Fig. 3 |
| P-20 | Assignment by incident-energy dependence uses windows that isolate the feature? (unverified judgement) | ad hoc | Fig. 2c |
| P-21 | Time zero and drift verified for the pumped data? (unverified judgement) | ad hoc | p12–13 |

No core items dropped.

## Part B: Reference triage

Record lookup (verify_citations.py, this run): 49 of the 49 references with an identifier match (ref 20 matched on a retry after a rate limit); ref 44 (book) not checked. Titles of refs 32 and 33 could not be compared automatically (markup in the record); first author and year agree. Notices: ref 9 has a correction (10.1038/s41567-020-0977-7); ref 47 has a correction (10.1063/1.2204597). Neither is leaned on for a number at issue. No retractions reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 14 (Bossini 2016) | source of 167 fs, comparison | p2, p8 | matches | high |
| 19 (Dietz 1971) | source of 270 fs and of pump resonance | p2, p4, p8 | matches | high |
| 34 (Merzoni) | CT-exciton signature | p5 | matches | high |
| 36 (Nag 2020) | double-magnon assignment | p3–5 | matches | high |
| 12, 37 (Lorenzana–Sawatzky) | phonon-assisted absorption theory | p3–5 | matches | medium |
| 21 (Betto) | source of 28 fs | p2, p8 | matches | medium |
| 23 (Newman–Chrenko) | absorption coefficients | p4, Note 2 | matches | medium |
| 35 (Hutchings) | J1, J2 | p14 | matches | medium |

Background, low priority (records match unless noted): 1–11, 13, 15–18, 20, 22, 24–33, 38–43, 45–50; 44 not checked.

Incomplete or placeholder citations: none seen. Uncited work a reader would expect: none named.
