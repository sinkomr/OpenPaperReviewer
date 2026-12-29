# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: rf reflectometry SET charge sensing; current-driven superconducting switching; lumped-circuit simulation. Ad hoc items were written for all three. All core cards apply; the blinding item (C-CONTROLS 2) was dropped as not applicable to this device measurement.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Do reported t_min and other values carry uncertainties? | C-UNCERTAINTY | Fig. 3 |
| P-2 | Are calibrations (power, bias definition, demodulation) described? | C-UNCERTAINTY | Sec. III, IV |
| P-3 | Is there a control where the transition is absent at the same bias and drive? | C-CONTROLS | Fig. 3 |
| P-4 | Are alternatives to the transition tested by measurement? | C-CONTROLS | Sec. IV |
| P-5 | Are processing steps described? | C-PROCESSING | Figs. 2, 3 |
| P-6 | Is evidence in proportion, and are conclusions matched to results? | C-EVIDENCE | Abstract, Sec. VI |
| P-7 | Are values and samples consistent across text and figures? | C-CONSISTENCY | all |
| P-8 | Are repeats and sample sizes stated? | C-STATISTICS | Sec. IV |
| P-9 | Are data and code available? | C-AVAILABILITY | - |
| P-10 | Is t_min obtained from SNR measured versus integration time? | ad hoc; C-001 (that paper's practice) | Sec. IV |
| P-11 | Are drive power and matching reported and chosen to avoid overdriving each element? | ad hoc; C-002 | Sec. IV, V |
| P-12 | Is the sensor benchmarked against a well-tuned conventional rfSET? | ad hoc; C-002 | Sec. IV, V |
| P-13 | Are switching hysteresis, reset and response time measured? | ad hoc; unverified judgement | Sec. VI, App. B |

## B. Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 20 (Swift et al., superinductor) | source of L_K, thickness, zero-field I_C | pp. 2, 6 | matches (arXiv:2507.13202) | none seen | high |
| 17 (Vigneau et al., review) | t_min definition; β = 1 optimum | pp. 3, 6 | matches (doi:10.1063/5.0088229) | none seen | medium |
| 35 (Samkharadze et al.) | field dependence of L_K and coupling | p. 7 | matches (doi:10.1103/PhysRevApplied.5.044004) | none seen | medium |
| 30, 31 (SNSPD recovery) | recovery-time scale | p. 6 | 30 matches (title); 31 not checked | none seen | medium |
| 26, 27, 29 | SNR definition; current dependence; β ∝ C_C² | pp. 4, 5 | not checked (no identifier in the list) | not checked | low |

Background, low priority (not looked up; the list gives no DOI or arXiv identifier except for [5] and [20]): 1-16, 18, 19, 21-25, 28, 32-34.

Incomplete or placeholder citations: none seen.

Relevant uncited work: none named.
