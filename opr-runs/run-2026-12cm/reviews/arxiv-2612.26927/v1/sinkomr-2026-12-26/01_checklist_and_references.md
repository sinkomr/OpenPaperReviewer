# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: single-crystal synchrotron diffuse scattering (ad hoc items written); structure-factor symmetry analysis and Monte Carlo disorder modelling (ad hoc items written).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Uncertainties on width, ratio, displacements, length? | C-UNCERTAINTY | p. 10–11 |
| P-3 | Is there a comparison that excludes TDS and artefacts? | C-CONTROLS | Fig. 2 |
| P-4 | Are alternative models tested, not only argued? | C-CONTROLS | p. 7, 9 |
| P-5 | Processing steps described, background and corrections? | C-PROCESSING | App. A |
| P-6 | Evidence matches strength of "necessary", "quantitative"? | C-EVIDENCE | Abstract |
| P-7 | Text, tables, figures mutually consistent; numbers recompute? | C-CONSISTENCY | all |
| P-8 | How many reflections or crystals underlie the ratios? | C-STATISTICS | Fig. 2 |
| P-9 | Is the model compared with data quantitatively over many reflections (fit, R factor)? | ad hoc (benchmark C-012, abstract only) | Figs. 4, 5 |
| P-10 | Is the width-to-correlation-length convention stated and consistent with the reciprocal metric? | ad hoc, unverified judgement | p. 10 |
| P-11 | Is the model state set closed under the space-group symmetry and fully specified? | ad hoc, unverified judgement | p. 9 |
| P-12 | Are amplitudes consistent with the average-structure displacement parameters? | ad hoc, unverified judgement | p. 10 |

No core card was dropped.

## Part B: Reference triage

Record checks by `verify_citations.py` or index lookup.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [8] Guguschev 2022 | growth of the crystal | p. 2, 15 | matches | medium |
| [9] Mateika & Laurien 1981 | growth by Mg/Zr doping | p. 2 | matches (doi:10.1016/0022-0248(81)90341-9) | medium |
| [16] Li 2026 | substrate use | p. 2, 3 | matches | low |
| [17] Kimura 1990 | split Ga2 site | p. 2, 6 | found (doi:10.1016/0022-4596(90)90081-8) | high |
| [18] Graetsch & Gebert 1994 | split Ga2 site | p. 2, 6 | matches | high |
| [19] Harikrishnan 2023 | microscopy of Ga2 | p. 2, 9, 10 | found (doi:10.1093/micmic/ozad067.835) | high |
| [20] Rhode 2026 | Mg/Zr on 4f; Ga2 displacement | p. 2 | matches | high |
| [33] Giamarchi 1995 | algebraic correlations | p. 12 | matches | medium |
| [34] Münchhalfen 2025 | thermal expansion | p. 12 | found (doi:10.1063/5.0252715; article 025120) | medium |

Background, low priority: [1] (matches), [3] (matches), [5] (matches), [27] (matches); [2], [4], [6], [7], [10]–[14], [21]–[26], [28]–[32], [35] not checked (no identifier given). [13] and [14] are incomplete (no venue). [15] is in the list but not cited in the text.

Uncited work: none named.
