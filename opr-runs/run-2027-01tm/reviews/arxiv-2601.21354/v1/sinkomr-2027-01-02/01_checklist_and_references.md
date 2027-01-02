# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: AC susceptibility via tank circuit (items P-14, P-15), 125Te T1 and Knight shift (P-16 to P-19), Mo NQR/NMR, DFT DOS. No ad hoc items were written for Mo NQR or DFT. Core items dropped: C-CONTROLS 2 (blinding), code for image processing.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | all |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | fits, DFT, Fig. 12 |
| P-3 | Do headline values carry uncertainties, carried into derived values? | C-UNCERTAINTY | Table II, Fig. 11 |
| P-4 | Are calibrations (pressure, field, K reference) described? | C-UNCERTAINTY | Sec. 3 |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | Fig. 13 |
| P-6 | Are ordinary alternatives tested? | C-CONTROLS | Secs. 4.4, 4.5 |
| P-7 | Is every processing step described and robust? | C-PROCESSING | Tc criterion, fits |
| P-8 | Do conclusions match results in strength? | C-EVIDENCE | abstract, Sec. 5 |
| P-9 | Does a second kind of measurement support each headline claim? | C-EVIDENCE | headlines |
| P-10 | Are values consistent between text, tables and figures? | C-CONSISTENCY | all |
| P-11 | Can quoted numbers be recomputed? | C-CONSISTENCY | NQR, fits, K |
| P-12 | Is each feature larger than the scatter? | C-STATISTICS | Figs. 11, 13 |
| P-13 | Is the number of independent samples and points stated? | C-STATISTICS | all |
| P-14 | Is the Hc2 model compared with the correct WHH curve and a slope-based orbital limit? | ad hoc; Hu et al. [C-004] | Sec. 4.1 |
| P-15 | Is positive curvature near Tc considered as multiband or clean-limit behaviour before coupling strength is inferred? | ad hoc; Mueller et al. [C-008] | Sec. 4.1 |
| P-16 | Is a superconducting-state T1 anomaly checked against field, since fields suppress coherence peaks? | ad hoc; Curro [C-011] | Sec. 4.4.2 |
| P-17 | Is the recovery in the superconducting state shown, with a check for heating at the measurement temperature? | ad hoc; unverified judgement | Sec. 3.2, Fig. 13 |
| P-18 | Do fitted Kiso and Kax reproduce the measured powder lineshape? | ad hoc; unverified judgement | Figs. 6, 9 |
| P-19 | Are structural phase coexistence and its volume fraction considered? | ad hoc; Piva et al. [C-001] | Secs. 4.3, 4.4 |

## Part B: Reference triage
Records of all 23 references with a DOI were looked up (verify_citations.py, 2027-01-02): all match on first author and year. Ref. 22 (Slichter's book, printed without a title) was not checked. Ref. 12 has a published Author Correction (doi:10.1038/s41467-017-02460-w) that adds to the acknowledgements.

| Ref. | Role | Where cited | Record | Notice | Priority |
|---|---|---|---|---|---|
| 6 Qi 2016 | Tc under pressure; structure | Secs. 1, 4.3 | matches | none found | medium |
| 7 Hu 2019 | Tc and transition under pressure | Secs. 1, 4.3 | matches | none found | medium |
| 8 Takahashi 2017 | Tc points in Fig. 12; Tt | Secs. 1, 4.4 | matches | none found | high |
| 9 Piva 2023 | Tc points in Fig. 12; phase diagram | Secs. 1, 4.3, 4.4 | matches | none found | high |
| 10 Heikes 2018 | 1T' above 1 GPa | Secs. 1, 4.3 | matches | none found | medium |
| 11 Zhang 2024 | pairing symmetry | Sec. 1 | matches | none found | medium |
| 12 Guguchia 2017 | pairing symmetry, multigap | Secs. 1, 4.4.2 | matches | correction (acknowledgements) | high |
| 14 Tran and Blaha 2009 | cited for WIEN2k | Sec. 2 | matches | none found | low |
| 16, 17 | crystal growth | Sec. 3.1 | matches | none found | low |
| 19 Mueller 2001 | power-law form for Hc2 | Sec. 4.1 | matches | none found | high |

Background or textbook theory, records match, low priority: 1-5, 13, 15, 18, 20, 21, 23, 24; ref. 22 not checked.

Placeholder citations: none. Relevant work not cited: none named. Ref. 7 reports Hc2 in the 1T' phase (see [C-004]) but the paper cites it only for the transition and Tc.
