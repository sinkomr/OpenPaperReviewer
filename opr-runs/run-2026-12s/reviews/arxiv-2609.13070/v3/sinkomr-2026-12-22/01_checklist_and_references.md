# Checklist and reference triage

## Part A: Checklist
Techniques central to the headline claims: NV T1 relaxometry (ad hoc items P-14 to P-16), NV gradiometry with current reconstruction (P-17), twisted-cuprate device fabrication (P-18), static NV magnetometry (no ad hoc items). No core card was dropped. Core-card items on randomization/blinding (C-CONTROLS 2) and on p-value thresholds (C-STATISTICS 2) apply only loosely.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results deposited? | C-AVAILABILITY | p. 7 |
| P-2 | Is code or enough analysis detail given (fit model, parameters)? | C-AVAILABILITY | Eq. 1, SM |
| P-3 | Do Γ, ΔΓ, εΔ, T̃c, J carry uncertainties? | C-UNCERTAINTY | Figs. 2-4 |
| P-4 | Are uncertainties and model assumptions carried into εΔ and T̃c? | C-UNCERTAINTY | Fig. 3D, E |
| P-5 | Is calibration (NV height, axis, gradiometry) described? | C-UNCERTAINTY | p. 3, Fig. 4 |
| P-6 | Is there a null where the effect should be absent? | C-CONTROLS | L3, 37°, B = 0 |
| P-7 | Are ordinary alternatives for each headline interpretation tested by measurement? | C-CONTROLS | Figs. 2-4 |
| P-8 | Are processing steps (background subtraction, reconstruction) described and raw data shown? | C-PROCESSING | Figs. 3, 4 |
| P-9 | Is evidence proportional to tier-3 claims, with more than one independent line? | C-EVIDENCE | all |
| P-10 | Do abstract and conclusions match results, and do values respect established limits (flux quantization, fluctuation-dissipation)? | C-EVIDENCE | Figs. 3, 4 |
| P-11 | Are values, samples and statements consistent across text and figures? | C-CONSISTENCY | p. 4-5, Fig. 3 |
| P-12 | Are independent devices counted and stated per condition? | C-STATISTICS | Fig. 3 |
| P-13 | Does the scatter fit the measurement, and are calculated curves marked? | C-STATISTICS | Figs. 2, 3 |
| P-14 | Is the measured noise magnitude compared with the thermal (Nyquist) current noise the proposed source can give? Benchmark: Agarwal et al., Phys. Rev. B 95, 155107 (2017) (noise tied to wave-vector-dependent conductivity) [C-009] | ad hoc | Fig. 3 |
| P-15 | Is the distance dependence of the edge signal checked against the known NV height? Benchmark: same [C-009] (unverified judgement as to the line-source exponent) | ad hoc | Fig. 2G |
| P-16 | Is the intrinsic background of the NV and the sample bulk measured, and critical fluctuations near Tc excluded? Benchmark: Liu et al., arXiv:2502.04439 [C-008] | ad hoc | Fig. 2F, 3B |
| P-17 | Does the reconstructed current reproduce the measured field? Benchmark: Biot-Savart law (unverified judgement) | ad hoc | Fig. 4 |
| P-18 | Are twist angle and interface quality verified per device (e.g. Josephson measurements)? Benchmark: Zhao et al., Science 382, 1422 (2023) [C-001] | ad hoc | p. 2 |

## Part B: Reference triage
Records of [55] and [66] were checked with verify_citations.py (both match). Others were checked where listed as opened or in Crossref; no notice was seen on those records.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 6 (Zhao 2023) | basis of fabrication; interfacial TRS breaking | p. 2 | matches (Crossref) | none seen | high |
| 7 (Can 2021) | theoretical basis of edge modes, gap, T̃c | p. 2-6 | matches (arXiv v1 read; journal DOI given by search) | not checked | high |
| 27 (Volkov 2023) | basis of field-induced domains | p. 6 | matches (Crossref) | none seen | high |
| 34 (Pathak 2024) | edge currents, domain picture | p. 6 | matches (Crossref) | none seen | high |
| 55 (Liu 2025) | nodal-quasiparticle noise; fluctuations | p. 3-5 | matches | none seen | medium |
| 22 (Yu 2019) | monolayer d-wave | p. 2 | matches | not checked | medium |
| 26 (Avraham 2001) | cited for nodal d-wave to monolayer | p. 2 | matches (Crossref) | none seen | medium |
| 40 (Supplement) | carries model, controls, other devices | throughout | not found (not supplied) | - | not readable |
| 43 (Huxter 2022) | gradiometry method | p. 6 | not checked (content not needed) | - | low |
| 65 (Agarwal 2017) | listed; likely SM theory | SM only | arXiv:1608.03278 opened | none seen | low |

Background, low priority, records not checked (no identifier in the list): 1-5, 8-21, 23-25, 28-33, 35-39, 41, 42, 44-54, 56-64, 67.

- Placeholder citations: none. Refs. 61-67 are not cited in the main text (presumably Supplement).
- Relevant work not cited: Zhu et al., Phys. Rev. X 11, 031011 (2021) [C-006] and arXiv:2301.03838 (2023) [C-007] report Josephson coupling at 45° twist that they read as not supporting a simple d+id' picture; a reader would expect this where the paper states the hybrid order parameter.
