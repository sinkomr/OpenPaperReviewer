# Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; individual items dropped: none; blinding/randomisation in C-CONTROLS.2 is kept only as a disclosure question).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code accessible or described well enough to repeat? | C-AVAILABILITY | p.12 |
| P-2 | Do derived quantities carry uncertainties and calibration? | C-UNCERTAINTY | Figs 2–4, Table S1 |
| P-3 | Is there a control in which interference should vanish? | C-CONTROLS | Fig 2 |
| P-4 | Are processing steps (FFT, normalisation, background) stated and robust? | C-PROCESSING | Figs 3, 4 |
| P-5 | Do several independent lines support each headline claim? | C-EVIDENCE | all |
| P-6 | Do values agree across text, figures and tables; do recomputed numbers agree? | C-CONSISTENCY | all |
| P-7 | Is the number of devices and repeats stated; does scatter fit the fits? | C-STATISTICS | Figs 3, 4 |
| P-8 | Is the diagonal conductance consistent with the two QPC transmissions? | ad hoc (FP transport; Halperin et al. 2011; Chamon et al. 1997) | Figs 1F, 2A |
| P-9 | Do fringe slope, field period and gate period identify the AB regime and a single consistent area? | ad hoc (Halperin et al. 2011; Zhang et al. 2009) | Fig 2 |
| P-10 | Is the visibility-vs-T analysis fitted per cavity, with the scaling of T0 with 1/L tested? | ad hoc (Déprez et al. 2021) | Fig 3D |
| P-11 | Are lobe nodes and π phase slips resolved in bias data? | ad hoc (McClure et al. 2009; Chamon et al. 1997) | Fig 4 |
| P-12 | Are the capacitances in the bulk–edge estimate those of the actual gate geometry? | ad hoc (Déprez et al. 2021, supplement) | S3 |

Techniques: QH Fabry–Pérot transport, finite-bias spectroscopy, electrostatic estimate. Items P-8 to P-12 cover them.

## Part B: Reference triage

Record check: the script `verify_citations.py` was run on all references with a DOI or arXiv identifier (identifiers found by bibliographic lookup, or supplied from memory and then checked against the reference text).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [27] Déprez 2021 | comparison (velocity, Δ); basis of Δ model (S3) | p.6, S3 | matches | none found | high |
| [44] McClure 2009 | basis of bias analysis; source of dephasing attribution | p.7 | matches | none found | high |
| [9] Halperin 2011 | theoretical basis of AB/CD | p.1–6 | matches | none found | high |
| [5] Chamon 1997 | basis of thermal and bias model | p.6, 10 | matches (script flags first-author form "de C. Chamon"; same author) | none found | high |
| [26] Ronen 2021 | comparison (velocity, Δ) | p.6 | matches | none found | medium |
| [36] Shi 2020 | platform claim (fractional states) | p.2 | matches | none found | medium |
| [24] Zhang 2009 | background (AB vs CD) | p.2 | matches | none found | medium |
| [14] Samuelson 2026 | background | p.1 | arXiv preprint 2403.19628 has the same title; journal record not found with the identifier tried | not checked | low |

Background references, low priority: [1]–[4], [6]–[8], [10]–[13], [15]–[23], [25], [28]–[35], [37]–[43], [45]; no mismatch or notice found.

Incomplete citations: none. S3 cites a second reference list ([1] Déprez, [2] Evans et al. 1993).

Uncited work a reader would expect: none identified with a specific source.
