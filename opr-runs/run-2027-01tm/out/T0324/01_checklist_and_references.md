# Phase 1: Checklist and reference triage

## A. Checklist
Techniques: AC magnetotransport (complex impedance), MFM, FIB device fabrication, collective-coordinate spin dynamics. Ad hoc items written for impedance and for the model. No core card was dropped.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do measured and derived values carry uncertainties? | C-UNCERTAINTY | Q, Q_DW, alpha, C3 |
| P-3 | Is there a control where the effect should be absent? | C-CONTROLS | Fig. 2f |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Im rho |
| P-5 | Is every processing step described? | C-PROCESSING | Figs. 2-4 |
| P-6 | Is the evidence in proportion to the claim? | C-EVIDENCE | headline claims |
| P-7 | Same samples, temperatures and values everywhere? | C-CONSISTENCY | 2 K, 3 K, 3.7 K; devices |
| P-8 | Do derived numbers recompute? | C-CONSISTENCY | Q, Q_DW |
| P-9 | Number of devices and replication? | C-STATISTICS | all data |
| P-10 | Is the out-of-phase signal checked against circuit (capacitive, contact) phase, with frequency and current dependence? | ad hoc, C-003 | Fig. 2f, ED Fig. 4 |
| P-11 | Is time-varying Joule heating excluded? | ad hoc, C-004 | Im rho |
| P-12 | Do the model's sign and size agree with the data using one parameter set? | ad hoc, judgement (C-003, C-010 for context) | Figs. 3a, 4 |
| P-13 | Are analytic expressions dimensionally and limit consistent? | ad hoc, logic | Eqs. 10-19 |

## B. Reference triage
All 49 records were looked up by DOI: 48 matched automatically; [6] matched on authors and year with the title unmatched because the record title holds markup. No retraction or correction was reported.

| Ref. | Role | Where | Record | Priority |
|---|---|---|---|---|
| [27] Gaudet | sole support: magnetic order of NdAlSi | pp. 3-4 | matches | high |
| [28] Bouaziz | support: near-degenerate walls | p. 4 | matches | high |
| [5] Nagaosa | theory basis, Q scaling, comparison | pp. 3, 6, 9, 21 | matches | medium |
| [9] Yokouchi | comparison for Q | p. 6 | matches | medium |
| [21] Furuta | energy picture | p. 3 | matches | medium |
| [31] Kobayashi | theory of DW scattering | p. 5 | matches | medium |
| [38] Seib, [39] Mankovsky | benchmark for alpha | p. 8 | matches | medium |
| [23] Kurebayashi | EEF linear response | pp. 3-4 | matches | low |

Background, low priority, records match: [1-4], [6-8], [10-20], [22], [24-26], [29, 30], [32-37], [40-49].

Incomplete citations: none in the text. "Extended Data" and "Supplementary" items are cited but absent from v1. Ref. [49] is listed apart from the others.

Relevant work not cited: time-varying Joule heating as a source of apparent out-of-phase impedance in emergent-inductor measurements [C-004], a standard alternative a reader would expect to see discussed (v1 addresses temperature oscillations only through Supplementary Note 9 and refs. [24, 37]).
