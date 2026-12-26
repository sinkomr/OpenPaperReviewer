# Checklist and reference triage

## Part A: Checklist

Techniques: deterministic transfer and mechanical twisting; micro-reflectance spectroscopy with derivative processing; guided-mode/momentum-folding modelling and RCWA. Ad hoc items were written for all three. No core card was dropped.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available where stated? | C-AVAILABILITY 1–2 | availability statement |
| P-2 | Do values carry uncertainties and calibration (angle zero, energy)? | C-UNCERTAINTY 1–3 | Figs. 1–5 |
| P-3 | Is there a control where twist effects should be absent? | C-CONTROLS 1, 3 | Figs. 2, 5 |
| P-4 | Are processing steps described, raw data shown, features robust? | C-PROCESSING 1–3 | SI S2, S12 |
| P-5 | Do conclusions match results; independent lines of evidence? | C-EVIDENCE 1–3 | abstract, conclusion |
| P-6 | Are values consistent across text, figures, SI? | C-CONSISTENCY 1–4 | whole paper |
| P-7 | Number of independent devices; selection rules; repeatability? | C-STATISTICS 1–4 | Figs. 1, 5, S16 |
| P-8 | Is the lateral registry measured or set when registry claims are made? | ad hoc; benchmark ref. 44 (Ni et al. 2024, lateral shift as a control variable) | Fig. 5 |
| P-9 | For quasi-BIC claims, is the protecting symmetry identified and a linewidth/Q trend shown? | ad hoc; benchmark Overvig et al. 2020 (selection rules under in-plane symmetry breaking) | Fig. 5e–g |
| P-10 | Is the folding model evaluated at the full 2D momentum, and convergence shown for full-wave checks? | ad hoc; benchmark Lou et al. 2021 (correspondence relation); unverified judgement for the convergence part | SI S13 |
| P-11 | Are model and data compared quantitatively (positions, widths), with finite NA? | ad hoc; benchmark Tang et al. 2023 (on-chip TBPhC, theory vs experiment) | Figs. 3, 4 |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 9 Lou 2021 | theoretical basis of the folding model | p. 10; S13.2 | matches | high |
| 8 Tang 2023 | higher orders weaker; folding picture | p. 4, 14 | matches | high |
| 27 Tang 2024 | prior MEMS twisted PhC platform | p. 4 | matches | high |
| 30 Yang 2020 | prior in situ twisting method | p. 4 | matches | medium |
| 43 Saadi 2024 | finite-size moiré near alignment | p. 16 | DOI not printed; found as 10.1364/optica.498089 | medium |
| 44–47 | lateral displacement sets response | p. 16 | 44, 46 match; 47 year differs (2019 record, v3 of 2026 cited); 45 not checked | medium (44) |
| 12 Tang 2021 | gap attenuation of higher harmonics | p. 14 | matches | medium |
| 32 Biswas 2026 | centring method | p. 5 | matches | low |

Background, record matches: 7, 11, 20, 26, 34, 49, 60, 61, 62. Background, not checked (no identifier looked up): 1–6, 10, 13–19, 21–25, 28, 29, 31, 33, 35–42, 45, 48, 50–59, 63–68.

No retraction or correction notice was seen on any record checked.

Citation problems:
- Page 4 cites ref. 7 (Lou et al. 2022) among measurements at isolated angular configurations; ref. 7 varied the twist angle continuously in a microwave bilayer [C-014] (found in Phase 7).
- References 48–53 appear in the list but no main-text or SI passage cites them (searched the extracted text for their numbers).
- Relevant work not cited: Quard et al., "Twist-Reconfigurable van der Waals Moiré Photonic Crystals", arXiv:2608.12128 (August 2026), reports a bilayer photonic crystal re-twisted after fabrication from 3.8° to 8.4° with dispersion measurements. It re-assembles at discrete angles and does not remove the paper's claim of continuous rotation.
