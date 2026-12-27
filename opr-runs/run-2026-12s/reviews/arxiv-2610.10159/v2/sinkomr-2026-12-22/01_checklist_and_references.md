# Checklist and reference triage

## Part A: Checklist

Core cards. Dropped: C-CONTROLS 2 (blinding) is kept in reduced form as ordering/selection; nothing else dropped.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are the data for the main results available? | C-AVAILABILITY 1 | p. 18 |
| P-2 | Is the analysis code or an adequate description given? | C-AVAILABILITY 2 | S3 |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | Figs 2-4 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | T, slopes, E_F |
| P-5 | Are calibrations described? | C-UNCERTAINTY 3 | S2.1 |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Si mode |
| P-7 | Were ordering and selection protected from expectation? | C-CONTROLS 2 | gate protocol |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | discussion |
| P-9 | Is every processing step described? | C-PROCESSING 1 | S3 |
| P-10 | Are unprocessed data shown or available? | C-PROCESSING 2 | spectra |
| P-11 | Do the features survive processing choices? | C-PROCESSING 3 | fits, intercept |
| P-12 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE 1 | mechanism |
| P-13 | Independent lines of evidence for headlines? | C-EVIDENCE 2 | platforms |
| P-14 | Do conclusions match results? | C-EVIDENCE 3 | abstract, conclusions |
| P-15 | Are any values beyond established limits, and accounted for? | C-EVIDENCE 4 | ratio at 1.5 mW |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Eq. 2, 0.0011, C |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs 2, S2, S6 |
| P-19 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Fig 4 / S7d |
| P-20 | Number of independent samples stated? | C-STATISTICS 1 | all platforms |
| P-21 | Conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | slopes, linearity |
| P-22 | Analysis choices disclosed? | C-STATISTICS 3 | fits |
| P-23 | Does scatter fit the stated errors? | C-STATISTICS 4 | Fig 2b, 3b |

Ad hoc items were written for two techniques: anti-Stokes/Stokes Raman thermometry, and Raman determination of the Fermi level under gating. BWF fitting and electrolyte gating are covered by the core cards.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-24 | Is the ratio's prefactor calibrated on graphene at a known temperature (low power), and compared with theory? | ad hoc; Berciaud et al. 2010, arXiv:1003.6101 | p. 9-10 |
| P-25 | Are substrate interference factors at the two scattered wavelengths applied? | ad hoc; Berciaud et al. 2010 | Eq. 2 |
| P-26 | Is laser heating separated from non-equilibrium occupation by a power series and an independent thermometer? | ad hoc; Berciaud et al. 2010 | Fig 3 |
| P-27 | Is the G-shift to E_F relation used only where it holds (not near |E_F| ~ hbar w/2 or neutrality)? | ad hoc; Lazzeri and Mauri 2006, arXiv:cond-mat/0611708 | Eq. 1 |
| P-28 | Do the two doping calibrations used (Eq. 1; 2D-G correlation) agree? | ad hoc (unverified judgement) | p. 6-7, S3.2 |

## Part B: Reference triage

All 38 numbered references were matched to records with `verify_citations.py` (38 of 38 match; no correction or retraction reported). The 3 SI references repeat ref 24 or are method citations (Choi 2018; Lee 2012) and were not checked separately.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 28 | source of Eq. 1 (key number) | p. 7 | high |
| 36 | theoretical basis of the linewidth argument | p. 14 | high |
| 35 | theory of correlated scattering; sole support for two statements | p. 10, 15-16 | high |
| 27 | sole support, earlier CW result on monolayer | p. 4, 15 | high |
| 38 | support for short-lifetime argument, repeated in conclusions | p. 16-17 | high |
| 15 | comparison; source of C values | p. 4, 10 | high |
| 4 | basis for doping-dependent cooling | p. 3-4, 14 | high |
| 20 | basis for heat-capacity argument | p. 4, 14 | high |
| 16 | related departure from thermometry | p. 13 | medium |
| 37 | reconciliation with lifetime data | p. 15 | medium |
| 26 | diamond correlation evidence | p. 15 | medium |
| 8 | Kohn anomaly | p. 3, 11 | medium |
| 18, 17, 19, 25 | doping-dependent dynamics | p. 4, 14 | medium |
| 5 | non-thermal anti-Stokes elsewhere | p. 3 | low |
| 29, 30 | prefactor of Eq. 2 | p. 9 | low |

Background, low priority, records match: 1-3, 6, 7, 9-14, 21-24, 31-34.

Incomplete citations: the data-repository link is a placeholder (p. 18). Acknowledgement and text have no "[ref]" placeholders. Uncited work: none named.
