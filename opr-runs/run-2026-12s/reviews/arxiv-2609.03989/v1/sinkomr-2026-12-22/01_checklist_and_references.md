# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: pulsed EPR (Hahn echo, inversion recovery), CW EPR quantification, noise-spectroscopy inference from echo decay, spin-bath decoherence modelling, model fitting. Ad hoc items are written for the echo/noise analysis and for vibration controls. No core card was dropped; the blinding part of C-CONTROLS 2 is of little relevance to instrument measurements.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available or the analysis reproducible? | C-AVAILABILITY | all |
| P-2 | Do fitted and headline quantities carry uncertainties, propagated? | C-UNCERTAINTY | Eq. 11, 12, T2 |
| P-3 | Are calibrations (concentrations, field noise) described and valid? | C-UNCERTAINTY | App. A, F |
| P-4 | Is there a control where the effect should be absent? | C-CONTROLS | pump, tightness, θ |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. III D |
| P-6 | Are processing steps (decay fits, magnitude detection, fit of model) described and robust? | C-PROCESSING | Fig. 3, 4, 18 |
| P-7 | Do headline claims have independent lines of evidence, and are conclusions no stronger than results? | C-EVIDENCE | abstract, V |
| P-8 | Do values agree across text, figures, captions and appendices, and recompute? | C-CONSISTENCY | all |
| P-9 | Do figures show what the text says (monotonicity, agreement with model)? | C-CONSISTENCY | Fig. 2, 3, 15, 17, 19 |
| P-10 | Are numbers of repeats, data selection and scatter disclosed? | C-STATISTICS | pump test, Fig. 3 |
| P-11 | Does the echo attenuation function and spectral-density convention reproduce the cited 1/f result? | ad hoc; Ithier et al., arXiv:cond-mat/0508588 | Eq. 8-12 |
| P-12 | Is the decay-time convention (τ or 2τ) consistent between fit formula and figures? | ad hoc; Ithier et al., same | Sec. III B, Fig. 4b |
| P-13 | Is the assumed noise spectrum tested (dynamical decoupling, or decay exponent)? | ad hoc; Ithier et al., same | Sec. III C 2 |
| P-14 | Is instrumental phase noise excluded by an adequate detection protocol? | ad hoc; Tyryshkin et al., arXiv:cond-mat/0512705 | Sec. III D |
| P-15 | Is mechanical motion measured independently (accelerometer or second probe)? | ad hoc; Kalra et al., arXiv:1603.03146 (paper ref. 28) | Sec. III C 1, IV |

## Part B: Reference triage

Record checks were by Crossref title search and, where a preprint was found, by opening it. Several Crossref lookups were rate-limited and are marked not checked.

| Ref | Role | Record check | Priority | Notices |
|---|---|---|---|---|
| 51 Ithier 2005 | basis of the 1/f echo formula (Eq. 8-10), headline numbers | matches (arXiv:cond-mat/0508588) | high | none seen |
| 47 Breen & Copland 1968 | T1 coefficients (Eq. 7) | matches (author order differs in one index) | high (not accessible) | not checked |
| 48 Antipin 1968 | T1 coefficients | not checked | medium | not checked |
| 10 Forrester & Hempstead 1962 | g∥, Δ, A∥ | not checked | medium | not checked |
| 30 Ross 2019 | instrumental field-noise bound; vibration coupling | matches | medium | none seen |
| 22 Tyryshkin 2006 | magnitude detection removes phase noise | matches | medium | none seen |
| 5 Le Dantec 2021 | Er calibration standard, 183W estimate | matches | medium | none seen |
| 52 Bar-Gill 2013, 53 Mondal & Lunghi 2023 | spin-phonon dephasing precedent | matches | medium | none seen |
| 40 Louchet-Chauvet 2022 | sensor benchmark | matches | low | none seen |
| 25 Car 2019 | flip-flop model | matches | low | none seen |
| 49 Kanai 2022 | 183W scaling | matches | low | none seen |

Other references (1-4, 6-9, 11-21, 23, 24, 26-29, 31-39, 41-46, 50, 54-68): background or secondary, low priority, not individually verified except 7, 11, 27, 36, 46, 55, 57, 64 (Crossref records found).

- No placeholder citations seen. Ref. 32-33 are web articles.
- Uncited work a reader would expect: none named.
