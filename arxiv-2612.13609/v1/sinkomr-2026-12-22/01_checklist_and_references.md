# Checklist and reference triage

## Part A: Checklist
Techniques the headline rests on: steady-state longitudinal thermal conductivity in field, thermal Hall measurement, replotted magnetization. Ad hoc items are written for the first two.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY, C-PROCESSING | Appendix |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Figs. 2, 3 |
| P-4 | Is calibration uncertainty carried into κ ratios? | C-UNCERTAINTY | Figs. 1b, 2, 3 |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | Fig. 3a |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | interpretation |
| P-7 | Are processing steps stated (averaging, antisymmetrisation, normalisation)? | C-PROCESSING | Figs. 2–4 |
| P-8 | Is the evidence in proportion to the claim? | C-EVIDENCE | interpretation |
| P-9 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-10 | Do panels and text give the same value for the same quantity? | C-CONSISTENCY | Figs. 1–3 |
| P-11 | Is the number of samples stated and sufficient? | C-STATISTICS | whole paper |
| P-12 | Does the scatter fit the stated uncertainty? | C-STATISTICS | Figs. 2, 4 |
| P-13 | Is κ(H) checked against field history and a second sample, as earlier work did (three crystals, up and down ramps)? | ad hoc; benchmark Hong et al., ref. [36] (C-001) | κxx |
| P-14 | Are thermometer offsets removed by heater-off zeroing at each field? | ad hoc; unverified judgement | κxx |
| P-15 | Is the assignment of field window to plateau consistent with thermodynamic data on the same compound? | ad hoc; benchmark ref. [40] (C-002) | interpretation |
| P-16 | Is the Hall null quantified, with its sign bias and noise examined? | ad hoc; unverified judgement | Fig. 4 |

No core card was dropped.

## Part B: Reference triage
Record checks were run with verify_citations.py (DOIs supplied by the reviewer, since the paper prints none).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [36] Hong 2022 | comparison; corroboration of field dependence; energy scale | pp. 2–4 | matches | none found | high |
| [22] Suetsugu 2024 | magnetization data, plateau range (sole support) | pp. 1–4 | matches | none found | high |
| [40] Zheng 2025 | specific heat comparison | p. 4 | matches | none found | high |
| [11] Liu 2022 | layer spacing, J, disorder | pp. 2, 5 | matches | none found | medium |
| [29] He 2024 | chiral state with vanishing Chern number | p. 5 | matches | none found | medium |
| [37] Suetsugu 2024 | plateaus in same batch; J | p. 2 | matches | none found | medium |
| [23] Jeon 2024 | 1/9 plateau observation | p. 2 | matches | none found | low |
| [41] Peroni 1999 | manganin κ for lead estimate | p. 6 | matches | none found | medium |

Background, record matches: [2]–[9], [12], [24], [28], [31]–[33], [38]. [13]: the DOI tried by the reviewer was not found and no second lookup succeeded (not checked). [18], [30]: lookup timed out (not checked). [1], [10], [14]–[17], [19]–[21], [25]–[27], [34], [35], [39]: not checked.

Incomplete or placeholder citations: none seen.

Relevant work not cited: none identified that the reviewer opened. Ref. [40] is cited, but its report of gapless excitations inside the plateau is not mentioned (see F-03).
