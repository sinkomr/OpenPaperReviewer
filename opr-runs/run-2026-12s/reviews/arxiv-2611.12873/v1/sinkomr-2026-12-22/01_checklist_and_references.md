# Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped as not applicable: blinding/randomization (C-CONTROLS 2), separate-unit sample-size statistics in the clinical sense (kept as replication).
Techniques: capacitive dilatometry (ad hoc items written), DFT+U (ad hoc item), renormalized-band calculation and resistivity under pressure (no separate ad hoc items).

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | all |
| P-2 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | δ, T0, dT1/dp |
| P-3 | Are uncertainties carried into derived values? | C-UNCERTAINTY | δ, dT1/dp |
| P-4 | Is instrument calibration and cell background described? | C-UNCERTAINTY | Figs. 1-4 |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | above T0, equivalent directions |
| P-6 | Are alternatives tested by measurement? | C-CONTROLS | stress, misalignment |
| P-7 | Are processing steps described and robust? | C-PROCESSING | background, δ, derivative |
| P-8 | Do conclusions match results and do independent methods agree? | C-EVIDENCE | abstract, conclusion |
| P-9 | Are values the same everywhere and recomputable? | C-CONSISTENCY | text, SM |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1c, 5 |
| P-11 | Replication: how many crystals, mountings, runs? | C-STATISTICS | Figs. 1-4 |
| P-12 | Is δ separated from the force-induced elastic/nematic response (force dependence or modulus correction)? | ad hoc; Böhmer et al., Nat. Commun. 6, 7911 (2015), C-007 | Fig. 1 |
| P-13 | Are equivalent directions and twinned/detwinned states consistent with the assumed symmetry? | ad hoc; C-007 | Fig. 1 |
| P-14 | Does a volume coefficient in a field combine expansions measured in one field direction? | ad hoc; unverified judgement (thermodynamics: β is the trace of the strain derivative at fixed H) | Fig. S2 |
| P-15 | Are the DFT relaxation constraints consistent with the symmetry tested? | ad hoc; unverified judgement | SM III |

## Part B: Reference triage

Record check by `verify_citations.py` on all 54 references with a DOI or arXiv id: all found and matching (the one reported mismatch, ref. 38, is the diacritic in "Bławat"; six first-pass lookups that failed with HTTP 429 were repeated or matched on rerun). No correction or retraction notice reported. Refs. 45, 52, 53, 54 (handbook, thesis, reviews) have no identifier: not checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 26 | C66 anomaly, pressure test of SC order parameter | intro, p. 4, p. 6 | matches | high |
| 27 | earlier Ehrenfest analysis said to be wrong; Fermi surface | p. 2-3, p. 5-6 | matches | high |
| 43 | phase I suppressed at 0.5 GPa, SC unaltered | p. 2, p. 4, p. 6 | matches | high |
| 32 | field-angle dependence used to check misalignment | p. 2, p. 5 | matches | high |
| 56, 57 | δ ∼ 1e-5 in URu2Si2 | p. 6 | matches | medium |
| 48, 49 | domain picture; method for δ | p. 3-4 | matches | medium |
| 47 | 0.8 MPa sign reversal | p. 3 | matches | low |
| 52 | α001 data; dT1/dp input | p. 5, SM | not checked (thesis) | medium, not reachable |

Background (records match, low priority): refs 1-25, 28-31, 33-42, 44, 46, 50, 51, 55, 58.

Placeholders in the text: none found. Uncited work a reader would expect: Nye, Physical Properties of Crystals (symmetry of second-rank tensors), for the in-plane isotropy used in B-08; recalled, not opened, and dropped in Phase 7 in favour of the derivation in B-08.
