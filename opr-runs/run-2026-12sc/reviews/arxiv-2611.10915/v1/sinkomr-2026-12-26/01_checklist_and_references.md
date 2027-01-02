# Checklist and reference triage

## Part A: Checklist

Techniques: CW VNA scattering of a nonlinear resonator with cryogenic calibration; coupled-mode fitting; pulsed time-domain power measurement; EM and layout simulation. Ad hoc items were written for the first three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Do scatter and residuals match the noise? | C-STATISTICS | Figs. 3-5 |
| P-2 | Do headline numbers carry uncertainties? | C-UNCERTAINTY | abstract, p. 6 |
| P-3 | Are data and code available? | C-AVAILABILITY | p. 14 |
| P-4 | Are there control or null measurements? | C-CONTROLS | Figs. 3d, 6 |
| P-5 | Are processing steps described and raw data available? | C-PROCESSING | Methods |
| P-6 | Do values agree between text, figures and recomputation? | C-CONSISTENCY | all |
| P-7 | Is reflection/transmission calibrated independently of the device model, and are background or leakage paths handled? | ad hoc; benchmark Rieger et al. [C-001], Probst et al. [C-002] | Methods, Calibration |
| P-8 | Are alternative fit models and parameter uncertainties reported? | ad hoc; [C-001] | p. 5, 12 |
| P-9 | Is each quoted value tied to a stated operating point? | C-EVIDENCE | p. 5-9 |
| P-10 | Are performance figures given per configuration and sweep direction, with artefact points removed? | ad hoc; bistable-resonator practice (unverified judgement) | Figs. 4, 5 |
| P-11 | Are pulsed traces shown at a stated setting for each width, with time resolution? | ad hoc (unverified judgement) | Fig. 5e-h |
| P-12 | Is pulse forward loss quoted with contrast? | ad hoc (unverified judgement) | p. 9 |
| P-13 | Number of devices and cooldowns | C-STATISTICS | Methods |
| P-14 | Is supplementary material available? | C-AVAILABILITY | all |
| P-15 | Are comparative and priority statements scoped and supported? | C-EVIDENCE | Introduction, Conclusions |

No core card was dropped.

## Part B: Reference triage

Record check of all 49 references with a DOI or arXiv identifier was run with verify_citations.py: 47 match; [39] and [49] flag only the first-author name form ("Eom" against "Ho Eom", "Suh" against "Wonjoo Suh"), which are not errors. No correction or retraction was reported. [4] and [51] are books, not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [21] | prior passive optical diode | Introduction | matches | high |
| [25] | theoretical basis (coupled-mode theory) | Eq. (1), Methods | matches | high |
| [30] | prior passive Fano isolator | Introduction | matches | high |
| [31] | dynamic reciprocity limit | Introduction, Conclusions | matches | high |
| [34] | prior superconducting diode | Introduction | matches | high |
| [35] | prior prediction | Introduction | matches | high |
| [37] | number for Qi = 3e4 | Design rules | matches | high |
| [40] | pump-power comparison | Conclusions | matches | high |
| [27] | lossless two-port bound | p. 7 | matches | medium |
| [42]-[45] | bifurcation, nonlinear loss, TLS | p. 4-9 | matches | medium |

Background, low priority: [1]-[20], [22]-[24], [26], [28], [29], [32], [33], [36], [38], [39], [41], [46]-[50] (records as above); [4], [51] not checked.

Placeholder citations: none found. Relevant uncited work brought in by the review: Rieger et al. on background paths in resonator measurements [C-001].
