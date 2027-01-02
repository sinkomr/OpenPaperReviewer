# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven. Dropped as not applicable: blinding/randomization (C-CONTROLS 2) and significance thresholds (C-STATISTICS 2).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY | p. 9 |
| P-2 | Is analysis code or detail sufficient to repeat? | C-AVAILABILITY | ADMR fit, sum rules, DFT |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY | whole paper |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | sum rules, MR, ADMR, RRR |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–6 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 2–4 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | MR, ADMR, XMCD |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | MR, ADMR, XMCD, ARPES |
| P-9 | Is evidence in proportion to each claim? | C-EVIDENCE | headline claims |
| P-10 | Does more than one independent method support each headline? | C-EVIDENCE | headline claims |
| P-11 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-12 | Any value beyond established limits, unexplained? | C-EVIDENCE | Figs. 1f, 2, 4 |
| P-13 | Is every processing step described? | C-PROCESSING | MR, ADMR, XAS, ARPES |
| P-14 | Are unprocessed data shown? | C-PROCESSING | same |
| P-15 | Do features survive processing choices? | C-PROCESSING | XMCD integrals, ARPES |
| P-16 | Number of independent samples stated? | C-STATISTICS | all measurements |
| P-17 | Are analysis choices disclosed? | C-STATISTICS | symmetrization, backgrounds |
| P-18 | Is the scatter what the measurement should give? | C-STATISTICS | Figs. 3, 4 |
| P-19 | Uncertainties stated? | C-UNCERTAINTY | all numbers |
| P-20 | Uncertainties propagated? | C-UNCERTAINTY | sum-rule moments, fit coefficients |
| P-21 | Calibration described? | C-UNCERTAINTY | XMCD polarization, ARPES E_F, angle zero |
| P-22 | Is the XMCD (TEY) surface prepared and shown unoxidized? | ad hoc: XAS/XMCD; benchmark Edmonds et al., APL 84, 4065 (2004) [C-015] | Sec. V |
| P-23 | Are polarization degree, jj mixing and the dipole term handled? | ad hoc: XMCD sum rules; benchmark Goering (2005) [C-018], Chen et al. PRL 75, 152 (1995) [C-022] | Eqs. 1, 2 |
| P-24 | Is XMCD checked against bulk M at the same T and H? | ad hoc: XMCD; unverified judgement | Sec. V |
| P-25 | Is a linear-MR mechanism tested (quantum-limit condition, carrier data)? | ad hoc: magnetotransport; benchmark Abrikosov, PRB 58, 2788 (1998) [C-012] | Sec. VI |
| P-26 | Is the rotation geometry and angle definition unambiguous and consistent with field sweeps? | ad hoc: angle-dependent MR; unverified judgement | Fig. 4 |
| P-27 | Is k⊥ addressed when comparing ARPES with bulk calculations? | ad hoc: ARPES; benchmark Damascelli et al., RMP 75, 473 (2003) [C-023] | Figs. 5, 6 |
| P-28 | Are dispersions extracted (EDC/MDC) before comparison with bands? | ad hoc: ARPES; unverified judgement | Fig. 6 |

Techniques with ad hoc items: XAS/XMCD, magnetotransport/ADMR, ARPES. None written for magnetometry, XRD or DFT.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs or arXiv ids found for the references (the paper prints no DOIs), then by Crossref search where a first guess failed. No retraction or correction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 46 | same compound, independent work | Note added | matches | high |
| 21 | growth recipe; TC comparison | Intro, Methods, Sec. IV | not checked (DOI outside the registry; publisher host blocked) | high |
| 22 | sole support for "unusually large" anisotropy and SOC origin | Intro, Sec. V | matches | high |
| 40 | support for linear-MR interpretation | Sec. VI | matches on DOI; the list's title says HoMn6Sn6, the record and arXiv say HoMn6Ge6 | high |
| 41 | theoretical basis of linear MR | Sec. VI | matches | high |
| 42 | sole 166-family support for fourfold term | Sec. VI | matches | high |
| 12, 16, 5 | prior ARPES on the family | Intro | matches | high (12, 16) |
| 15 | Mn kagome Dirac bands | Sec. VI | matches | medium |
| 9, 43, 44, 45 | fourfold terms "in several other systems" | Sec. VI | 43 matches after Crossref search; 9, 44, 45 match | medium |
| 23 | DFT context | Intro | matches (Crossref search) | medium |
| 32, 33 | Sn-flux resistive anomaly | Sec. III | match | medium |
| 34, 35 | Mn multiplet XAS | Sec. V | match | medium |
| 37, 38 | sum-rule correction factor | Sec. V | match | medium |
| 39 | XMCD orbital moment used as SOC measure | Sec. V | matches | medium |

Background, low priority: 1–4, 6–8, 10, 11, 13, 14, 17–20, 24–31, 36. Records match or were found by Crossref title search.

Incomplete citations: Ref. [38] author printed as "E. G. *" (Goering).

Relevant work not cited: K. W. Edmonds et al., Appl. Phys. Lett. 84, 4065 (2004), on MnO-like surface layers in Mn L-edge spectra [C-015]: it bears directly on the multiplet structure in Fig. 2(d).
