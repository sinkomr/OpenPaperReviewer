# Checklist and reference triage

## A. Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | whole paper, SM |
| P-2 | Do fitted and derived values carry uncertainties, propagated to the EP and RL statements? | C-UNCERTAINTY | Fig. 4d-f |
| P-3 | Is the S11 calibration (reference plane, noise floor) described? | C-UNCERTAINTY | Fig. 2, 4 |
| P-4 | Is there a comparison where the effect should be absent (off resonance, bare resonator)? | C-CONTROLS | -500 Oe trace |
| P-5 | Are ordinary alternatives to each interpretation tested? | C-CONTROLS | RL, doublet, angle dependence |
| P-6 | Are phase unwrapping, contour extraction, interpolation and fitting described? | C-PROCESSING | Fig. 2e, g, h; S7 |
| P-7 | Do values agree between text, figures and panels, and can derived numbers be recomputed? | C-CONSISTENCY | pp. 7-11 |
| P-8 | Does each conclusion correspond to a result, no more strongly? | C-EVIDENCE | abstract, conclusion |
| P-9 | Is the number of devices and repeats stated? | C-STATISTICS | all data |
| P-10 | Is the RL shown by complex S11 (both quadratures, phase singularity), not only by dip depth? | ad hoc, VNA reflectometry; benchmark C-002 | Fig. 2 |
| P-11 | Is the coupled-mode model overlaid on the measured complex data with fitted parameters and residuals? | ad hoc, coupled-mode fitting; benchmark: unverified judgement | Fig. 4 |
| P-12 | Are the EP parameters resolved against linewidths and measured on both sides? | ad hoc, EP identification; benchmark: unverified judgement | Fig. 4 |
| P-13 | Does the angle dependence of g agree with the magnetoelastic driving field for the SAW strain? | ad hoc, SAW-driven FMR; benchmark C-001 | Fig. 4d |
| P-14 | Is the magnon frequency-field relation measured or stated? | ad hoc, FMR; benchmark: Kittel relation, unverified judgement | Fig. 2c, 4c |

No core card was dropped. Ad hoc items were written for VNA reflectometry, coupled-mode/EP analysis and SAW-driven FMR.

## B. Reference triage

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [46] Dreher 2012 | basis for g-angle relation | 3.2 | matches | none found | high |
| [10] Sweeney 2020 | theoretical basis of RLs | introduction | matches | none found | high |
| [36] Todaka 2026 | prior non-Hermitian work | introduction | matches | none found | medium |
| [35] Kunstle 2025 | orientation modifies coupling | introduction | lookup failed (HTTP 429); article page opened, matches | none found | medium |
| [31] Chen 2026 | magnon-phonon coupling | introduction | matches | none found | medium |
| [41] Supplemental Material | basis of model, Q, fits | throughout | not supplied | not checked | high, unavailable |
| [42, 43] Wang and Xiao 2025 | input-output form of Eq. (2) | 2.1 | not checked | not checked | medium (Eq. (2) can be checked directly) |
| [44] | device stack | 2.2 | not checked | not checked | low |

Background, low priority, not checked (no identifier printed): [1-9, 11, 13-34 other than 31, 37-40, 45, 47-54]. [12] has a DOI; its record matches apart from a year that the paper does not print.

Incomplete citations: [12] "to be published"; [41] is the supplement.

Relevant work not cited: zero-reflection states tuned in a magnonic system, J. Qian et al., Nat. Commun. 14, 3437 (2023) (C-006), which a reader would expect beside the introduction's survey of reflectionless states.
