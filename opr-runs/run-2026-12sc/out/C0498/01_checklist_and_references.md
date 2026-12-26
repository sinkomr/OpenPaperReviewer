# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: THz scattering-probe near-field photovoltage (ad hoc items), DC transport of superconducting strips (ad hoc), TDGL simulation (ad hoc). All core cards apply except protection against expectation (randomisation/blinding), which is dropped as not applicable to a single-device physics measurement.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties with a stated origin? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Is the zero and calibration of V_PV stated? | C-UNCERTAINTY | Methods |
| P-4 | Is there a control in which the signal should be absent, and is it absent? | C-CONTROLS | Figs. 1–4 |
| P-5 | Are ordinary alternatives (bolometric, far-field, electronic offset) tested by measurement? | C-CONTROLS | pp.5–7 |
| P-6 | Is every processing step (averaging, shift, background, fit, detrending) described and are features robust to it? | C-PROCESSING | Figs. 2–4 |
| P-7 | Does the strength of evidence match tier-2/3 claims, with independent lines? | C-EVIDENCE | abstract |
| P-8 | Are conclusions stated no more strongly than results? | C-EVIDENCE | abstract, conclusion |
| P-9 | Are values consistent across text, figures, captions, and recomputable? | C-CONSISTENCY | whole paper |
| P-10 | Do separate panels show separate data and labels match? | C-CONSISTENCY | Figs. 1–4 |
| P-11 | How many independent samples/features/repeats underlie each result, and does scatter fit the noise? | C-STATISTICS | Figs. 2–3 |
| P-12 | Are near-field signals isolated by demodulating at a higher harmonic of the tapping frequency (or shown by approach curves)? Benchmark C-001, C-002, C-003 | ad hoc (near-field) | pp.3, 9 |
| P-13 | Is the spatial resolution measured on a known edge or structure? Benchmark C-001 | ad hoc (near-field) | pp.2–3, 7 |
| P-14 | Is the photoresponse separated from a bolometric (dV/dT, dI_c/dT) response of the biased superconductor? Benchmark C-007, C-006 | ad hoc (transport/photoresponse) | pp.5–7 |
| P-15 | Are simulation parameters and units self-consistent and tied to the sample, with a comparison that could fail? Benchmark: the paper's own Methods equations (unverified judgement) | ad hoc (TDGL) | pp.6, 9 |

## Part B: Reference triage

Record check by `verify_citations.py` on 38 of 39 entries with identifiers found by bibliographic search. Ref. 23 (Aslamazov and Lempitskii, JETP 1983; printed "Lemnitskii") has no identifier found: not checked. Refs 26–28 were flagged "year mismatch" only because the lookup strings omitted the year; the years printed in the paper (2011, 2014, 2014) agree with the records. Notices: ref. 17 (Chen et al.) and ref. 21 (Hesp et al.) carry published corrections; no retraction found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 14 Woessner 2016 | basis of method | p.2 | matches | high |
| 15 Lamura 2002 | grain morphology, resistivity comparison | p.3 | matches | medium |
| 16 Wu 2020 | number (2Δ) | p.3 | matches | medium |
| 20 Batlle Porro 2025 | basis of method (Ω detection) | p.3 | matches | high |
| 21 Hesp 2021 | basis of method | p.3 | matches, correction on record | high |
| 22 Hesp 2024 | basis of method | p.3 | matches | medium |
| 2, 27, 28, 31, 33 | support for the vortex-assisted phenomenology | p.6 | matches | medium |
| 32 Johnson 1996 | same, on NbN films | p.6 | matches | high |
| 29, 30 Ge et al. | V–AV pair creation at a hot spot | p.6 | matches | medium |
| 36 Zhuravel, 37 Sivakov | LTLSM resolution | p.7 | matches | medium |
| 38 Chapman 1996 | TDGL method | p.9 | matches | medium |

Background, low priority (record matches): 1, 3–13, 17–19, 24–26, 30, 34, 35, 39; ref. 23 not checked.

- Incomplete citations: none found.
- Uncited relevant work: "Bolometric Superconducting Optical Nanoscopy (BOSON)", arXiv:2504.14547 (C-007): near-field photocurrent imaging of a current-biased superconducting (Nb) structure in the mid-infrared, interpreted as a bolometric response. A reader would expect it both for the priority statement and as the main alternative mechanism.
