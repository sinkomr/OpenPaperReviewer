# Checklist and reference triage

## Part A: Checklist

Core cards. Dropped: C-CONTROLS 2 (randomization/blinding: no sampled population or subjective outcome); C-STATISTICS 2 (no significance tests).

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p.10 |
| P-2 | Do measured and derived values carry uncertainties? | C-UNCERTAINTY | Figs. 3, 4 |
| P-3 | Is the field measurement calibrated and described (NV axis, bias, height)? | C-UNCERTAINTY | p.8–9 |
| P-4 | Is there a null or reference measurement (bare substrate, unmagnetized magnet)? | C-CONTROLS | Fig. 4 |
| P-5 | Are alternatives to the field-shortfall explanation tested? | C-CONTROLS | p.9 |
| P-6 | Are processing steps (component reconstruction, interpolation) described and raw BNV shown? | C-PROCESSING | Fig. 4 |
| P-7 | Is the strength of evidence matched to the claims, including independent lines? | C-EVIDENCE | abstract, p.10 |
| P-8 | Are values consistent between text, figures and conclusion, and recomputable? | C-CONSISTENCY | whole paper |
| P-9 | Is the number of devices stated? | C-STATISTICS | p.8 |
| P-10 | Does the simulated field follow from the stated geometry (independent recomputation)? | ad hoc (micromagnet simulation); benchmark doi:10.1016/j.softx.2020.100466 | Figs. 2–4 |
| P-11 | Is the uniform-magnetization approximation checked against micromagnetics or measurement? | ad hoc (micromagnet simulation); benchmark doi:10.1021/acs.nanolett.4c05037 | p.6–9 |
| P-12 | Are dephasing gradients and misalignment tolerance evaluated? | ad hoc (micromagnet design); benchmark doi:10.1063/5.0059939 | p.5–8 |
| P-13 | Does the scanning-NV measurement show the field at the working state (remanence vs applied field) at a calibrated stand-off? | ad hoc (NV magnetometry); benchmark doi:10.1038/s41467-018-05158-9 (reconstruction), unverified judgement for the calibration part | p.8–9 |
| P-14 | Is addressability evaluated by an actual frequency-collision count for ESR and NMR lines? | ad hoc (spin-qubit frequency allocation); unverified judgement | p.4, p.8 |

Techniques with ad hoc items: magnetostatic micromagnet simulation and design; scanning NV magnetometry; donor-cluster frequency allocation. SEM and e-beam lithography have none.

## Part B: Reference triage

Records were checked with verify_citations.py on the DOIs/arXiv ids in the paper's own bibliography: 41 match; [17] is reported as a first-author mismatch that is only the "Büch" umlaut escape (the record is Büch et al. 2013), so it matches. No correction or retraction notices were reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [31] Aldeghi 2025 | Co magnetization; G = 0.2 µm optimum; materials | p.6–7, 9 | matches | high |
| [29] Kranz 2023 | 3P total HF range 258–1050 MHz (sets 0.45 mT/nm) | p.6 | matches | high |
| [17] Büch 2013 | ΔA = 300 MHz | p.4 | matches | high |
| [22] Campbell 2023 | >70 % 3P probability | p.4 | matches | high |
| [11] Edlbauer 2025 | 13 nm spacing; Table 1 | p.3, 6 | matches | medium |
| [21] Jones 2023 | crosstalk formula; Stark coefficients | p.3–4 | matches | medium |
| [9] Hile 2018 | 1P range; electric field 4.5 MV/m | p.3–4 | matches | medium |
| [13] Zhang 2025 (preprint) | architecture, crosstalk suppression | p.3–4, 9 | matches | medium |
| [27] Ding 2015 | dynamical decoupling | p.6 | matches | medium |
| [28] Kawakami 2016 | dynamical decoupling | p.6 | matches | low |
| [36] Jaiswal 2007, [37] Kharmouche 2024 | saturation at 8 T | p.8 | matches | low |
| [38] Cheng 2022 | NV stand-off / quenching | p.8 | matches | low |
| [40] Dovzhenko 2018 | vector-field reconstruction | p.9 | matches | medium |

Background, low priority, records match: [1]–[8], [10], [12], [14]–[16], [18]–[20], [23]–[26], [30], [32]–[35], [39], [41], [42].

Incomplete citations: none seen.

Relevant work not cited: arXiv:2412.20055 (donor-array architecture that estimates the micromagnet gradient needed at about 0.08 mT/nm and lists limits of the micromagnet scheme, including non-tunable detuning and frequency crowding at large scale) is a direct point of comparison for the 0.45 mT/nm criterion.
