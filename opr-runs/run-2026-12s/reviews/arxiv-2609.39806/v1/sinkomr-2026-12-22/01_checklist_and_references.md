# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques with ad hoc items: zero-field µSR with DFT+µ site simulation; critical-exponent analysis. Dropped core items: controls 2 (blinding), statistics 2 (no significance tests).

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data deposited with an identifier? | C-AVAILABILITY 1 | p. 7 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Eqs. 1, 2 |
| P-3 | Do quantities carry justified uncertainties? | C-UNCERTAINTY 1 | B, β, TC |
| P-4 | Are model assumptions propagated into derived values? | C-UNCERTAINTY 2 | moment, β |
| P-5 | Are instrument calibrations described? | C-UNCERTAINTY 3 | asymmetries |
| P-6 | Is there a null or control comparison? | C-CONTROLS 1 | spectra |
| P-7 | Are alternatives tested by measurement? | C-CONTROLS 3 | FM/AFM, 170 K |
| P-8 | Are processing steps and raw data shown? | C-PROCESSING 1, 2 | fits |
| P-9 | Do results survive other processing choices? | C-PROCESSING 3 | β, background |
| P-10 | Does the evidence match each claim's size? | C-EVIDENCE 1, 3 | abstract |
| P-11 | Is there an independent line of evidence? | C-EVIDENCE 2 | headlines |
| P-12 | Are values within established limits or comparable reports? | C-EVIDENCE 4 | 0.45 µB/Fe |
| P-13 | Are values consistent across text, figures, tables? | C-CONSISTENCY 1-3 | all |
| P-14 | Are separate measurements separate data? | C-CONSISTENCY 4 | Figs. 3, 6 |
| P-15 | Are the number of samples and choices disclosed? | C-STATISTICS 1, 3 | one crystal |
| P-16 | Does the scatter fit the quoted errors? | C-STATISTICS 4 | Fig. 6 |
| P-17 | Is β taken in the asymptotic region, with fit-window tests? | ad hoc (critical analysis; C-008) | Eq. 2 |
| P-18 | Does β ± error exclude XY and Heisenberg values? | ad hoc (C-008) | p. 6 |
| P-19 | Is the muon contact hyperfine field considered? | ad hoc (µSR; C-009) | moment, simulations |
| P-20 | Are all candidate sites and magnetic structures simulated? | ad hoc (µSR with DFT+µ; unverified judgement) | Figs. 4, 7, 8 |
| P-21 | Is the sample fraction of the asymmetry calibrated (for example weak transverse field)? | ad hoc (µSR; unverified judgement) | Table II |

## Part B: Reference triage
| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [32] Fei 2018 | source of the 3D Ising comparison | p. 6 | matches | none reported by lookup | high |
| [21] Yi 2017 | the AFM proposal being tested; input structure | pp. 1, 2, 4 | matches | none reported | high |
| [12] May 2016 | composition variability; neutron moment | p. 1 | matches | none reported | high |
| [23] Kim 2019 | surface-oxide AFM picture | p. 1 | matches | none reported | medium |
| [30] Drachuck 2018 | agreement of early-time spectra | p. 3 | matches | none reported | medium |

Background (low): [5], [7], [8] records match. [1]-[4], [6], [9]-[11], [13]-[20], [22], [24]-[29], [31]: not checked (no identifier given in the paper).

Incomplete or placeholder citations: the data DOI "XXX". No in-text "[ref]".

Relevant work not cited:
- B. Liu et al., Sci. Rep. 7, 6184 (2017) (C-006): bulk critical analysis of Fe3GeTe2 with TC near 215 K giving β = 0.327 and γ = 1.079, which the authors say fit no conventional universality class.
- Y. Liu et al., PRB 96, 144429 (2017) (C-007): Fe-deficient crystals giving β = 0.372, near 3D Heisenberg.
