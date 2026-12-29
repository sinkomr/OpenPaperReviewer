# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Dropped: C-CONTROLS blinding/randomisation (no allocation in an instrument study; scan-order randomisation is kept under P-4); C-CONSISTENCY 4 is kept only for Figs. 2, 7, 19.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, and is the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Does each derived quantity carry an uncertainty, propagated from fit and corrections? | C-UNCERTAINTY | Fig. 4, Fig. 7, V |
| P-3 | Is calibration (energy, MEMS position) described? | C-UNCERTAINTY | V.A, App. A |
| P-4 | Is there a comparison that separates position effects from time or scan-order effects? | C-CONTROLS | III, App. A2 |
| P-5 | Is each alternative explanation of the radial trends tested by a measurement? | C-CONTROLS | V.A, VII |
| P-6 | Are processing steps and their effect on results shown (HV correction, fit-quality cut, baseline)? | C-PROCESSING | V.A, App. A |
| P-7 | Does the evidence match each conclusion's strength and scope? | C-EVIDENCE | Abstract, VII |
| P-8 | Do any values exceed established limits? | C-EVIDENCE | Fig. 4 |
| P-9 | Do the same quantities agree across text, figures and cited work? | C-CONSISTENCY | throughout |
| P-10 | Can quoted numbers be recomputed from the figures? | C-CONSISTENCY | V.A, VII |
| P-11 | Is the unit of replication stated (events, pixels, devices)? | C-STATISTICS | one device |
| P-12 | Are exclusion rules and their effect disclosed? | C-STATISTICS | V.A.1, App. A |
| P-13 | Are fitted resolution and collection efficiency consistent with the same detector's earlier characterisation, including which facility? | ad hoc (athermal-phonon TES calorimetry); benchmark: ref. 1 | V.A, App. A3 |
| P-14 | Is the noise-limited resolution separated from fit-model contributions? | ad hoc (athermal-phonon TES calorimetry); benchmark: ref. 1 | App. A3 |
| P-15 | Are the charge-trapping, impact-ionisation and surface-trapping parameters separable per position, and stable with bias drift? | ad hoc (CTII modelling); benchmark: ref. 38 | V.A.1 |
| P-16 | Are ML train and test sets separated so that no input can encode scan time or pixel identity? | ad hoc (ML position reconstruction); unverified judgement | VI.B, App. C |
| P-17 | Are competing cuts compared on the same events, so that passage fraction, acceptance and rejection obey f = pA + (1-p)(1-R)? | ad hoc (fiducialisation); benchmark: probability identity | VII |
| P-18 | Do the calibration events probe the backgrounds the cuts are meant to reject (lateral edge only, or faces and depth)? | ad hoc (fiducialisation); unverified judgement | VII |

Techniques with ad hoc items: athermal-phonon TES calorimetry, CTII response modelling, ML position reconstruction, fiducial-cut evaluation.

## Part B: Reference triage

Record check: verify_citations.py, this run.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 1 Kennard et al. 2026 | benchmark for resolution and efficiency; device basis | I-III, V, App. A | matches | none | high |
| 38 Wilson et al. 2024 | basis of CTII fit | V.A | matches | none | high |
| 19 Stifter et al. 2025 | basis of MEMS system | I | matches | none | high |
| 26 Tabassum et al. 2025 | MEMS mirror and focusing unit | II | matches | none | medium |
| 25 Simchony et al. 2024 | corner-contact holder design | II | matches | none | medium |
| 32 Kelsey et al. 2023 | simulation method | IV | matches | none | medium |
| 34, 35, 36, 40 | simulation parameters | IV, App. B | match (35: title not compared by the script) | none | low |
| 39 private communication | phonon-spectrum feature | App. B | not checked | n/a | low |
| 41 Baldi et al. 2016 | parameterised network | App. C | matches | none | low |

Background, low priority: refs 2-18, 20-24, 27-31, 33, 37. Records with identifiers checked match; ref 17 carries a correction (doi:10.1140/epjc/s10052-026-16224-8), cited only as background for the low-energy excess. Refs 3-8, 10-13, 22, 28-30, 33, 37 were not checked (background).

Incomplete or placeholder citations: none found. Ref 39 is a private communication. Ref 33 has no usable venue.

Uncited work: none asserted.
