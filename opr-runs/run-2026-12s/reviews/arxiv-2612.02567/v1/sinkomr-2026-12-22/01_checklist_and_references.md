# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: XY-8 many-body noise spectroscopy and DROID (ad hoc items written); disorder-winding autocorrelation (ad hoc items written); cluster DTWA and exact diagonalization (covered by core items and P-15); neutron irradiation, AFM, ODMR (core items only). No core card was dropped.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code or full procedure available? | C-AVAILABILITY | simulations, fits |
| P-3 | Do densities, T2 and β carry uncertainties and their origin? | C-UNCERTAINTY | Table I |
| P-4 | Are model-assumption uncertainties carried into densities? | C-UNCERTAINTY | density |
| P-5 | Is there a control where the effect should be absent, and is it absent? | C-CONTROLS | transport, dimensionality |
| P-6 | Is every ordinary alternative tested by measurement? | C-CONTROLS | headline claims |
| P-7 | Is each processing step described and robust? | C-PROCESSING | fits, coefficient inversion |
| P-8 | Is unprocessed data shown for headline results? | C-PROCESSING | transport |
| P-9 | Does evidence match claim size, with independent lines? | C-EVIDENCE | headline claims |
| P-10 | Do conclusions match results? | C-EVIDENCE | abstract |
| P-11 | Are values consistent and recomputable across text, tables, supplement? | C-CONSISTENCY | whole paper |
| P-12 | Do figures show what the text says, and separate data? | C-CONSISTENCY | figures |
| P-13 | Number of flakes or spots, and fit exclusions disclosed? | C-STATISTICS | all data |
| P-14 | Does scatter match stated errors? | C-STATISTICS | Figs. 2, 3 |
| P-15 | Is the dimensionality read from β in a regime (correlation time, filter) where β = D/α holds, after backgrounds are removed? | ad hoc; C-001 | Fig. 2, Eq. (1) |
| P-16 | Is the interaction-limited regime confirmed by DROID extension on the sample that carries the claim? | ad hoc; C-002 | H2, H3 |
| P-17 | Is saturation versus pulse spacing shown for the claimed samples? | ad hoc; C-002 | H2, H3 |
| P-18 | Is wind–unwind fidelity (dynamic disorder) measured for each sample compared? | ad hoc; C-006 | Fig. 3d |
| P-19 | Are cross-site terms suppressed and pulse errors calibrated for each sample? | ad hoc; C-006, C-007 | Fig. 3 |

## Part B: Reference triage
Record checks used `verify_citations.py`. No notices were reported on any record looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [19] Davis 2023 | theoretical basis of Eq. (1) | p.3 | matches | high |
| [25] Martin 2023 | basis of method | p.2, 4 | matches | high |
| [26] Peng 2023 | basis of method | p.2, 4 | matches | high |
| [51] Gong 2023 | DROID/XY-8 diagnostic; densities (supp. [7]) | p.2; supp. | matches | high |
| [12] Zu 2021 | diffusion, t^-d/2, disorder | p.1, 4, 5 | matches | medium |
| [46] Gong 2024 | isotope XY-8 comparison (supp. [2]) | supp. p.12 | matches | medium |
| [60] Bulchandani 2017 | long memory in strongly coupled clusters | p.4 | matches | medium |
| [53] Ivády 2020, [54] Clua-Provost 2023 | hyperfine values | p.2 | [53] matches; [54] lookup failed (HTTP 429) | low |

Other references, background, low priority: [2], [40], [48], [52], [55], [56], [58], [59], [8] looked up and match. The rest were not checked.

Placeholders: ref. [42] gives "Supplemental Material at [URL]".
Uncited work: none that a verdict depends on.
