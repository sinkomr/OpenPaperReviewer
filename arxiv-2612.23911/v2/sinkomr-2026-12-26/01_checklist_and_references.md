# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: time-resolved x-ray diffraction of thin films; thermoelastic and elastic-wave modelling; Clausius–Clapeyron-type thermodynamic modelling. Ad hoc items are written for all three. No core card was dropped; items on blinding and randomisation are marked not applicable at close-out.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available at a working identifier? | C-AVAILABILITY | p. 5, ref [51] |
| P-2 | Is the analysis code available or described well enough to rewrite? | C-AVAILABILITY | p. 3, Eqs. (1)–(8) |
| P-3 | Does each headline quantity carry an uncertainty? | C-UNCERTAINTY | Table I, Q_tr |
| P-4 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY | Table I |
| P-5 | Are temperature and fluence calibrations described? | C-UNCERTAINTY | p. 2 |
| P-6 | Is there a comparison in which the effect should be absent? | C-CONTROLS | Fig. 2 |
| P-7 | Were allocation, blinding or a pre-fixed analysis used? | C-CONTROLS | whole paper |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | p. 4 |
| P-9 | Is every processing step described? | C-PROCESSING | pp. 2–3 |
| P-10 | Are unprocessed data shown or available? | C-PROCESSING | Figs. 1, 2 |
| P-11 | Do features survive reasonable changes of processing and model choices? | C-PROCESSING | Eqs. (5), (8) |
| P-12 | Is the evidence proportionate to each claim? | C-EVIDENCE | abstract |
| P-13 | Do independent lines of evidence support headline claims? | C-EVIDENCE | abstract |
| P-14 | Is each conclusion matched by a result? | C-EVIDENCE | abstract, summary |
| P-15 | Are values beyond established limits or literature values acknowledged? | C-EVIDENCE | Q_tr |
| P-16 | Are samples and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY | Table I, pp. 4–5 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–3 |
| P-19 | Are separately presented measurements distinct data? | C-CONSISTENCY | Fig. 2 |
| P-20 | Is the number of samples and repeats stated? | C-STATISTICS | p. 2, Fig. 2 |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | Fig. 2 |
| P-22 | Are analysis choices disclosed? | C-STATISTICS | p. 3 |
| P-23 | Is the scatter consistent with the error bars? | C-STATISTICS | Fig. 2 |
| P-24 | Is the lattice constant extraction from a centre-of-mass shift valid when phases are unresolved? (Mattern et al., Photoacoustics 31, 100503, arXiv:2302.14116) | ad hoc | p. 2 |
| P-25 | Is the assumption of laterally clamped, quasi-one-dimensional expansion justified by the pump footprint? (same benchmark) | ad hoc | p. 2 |
| P-26 | Is the latent heat consistent with calorimetry (Cooke et al., PRL 109, 255901) and with Clausius–Clapeyron? | ad hoc | p. 3 |
| P-27 | Is ∂Ttr/∂P the measured hydrostatic value (Vinokurova et al. 1976)? | ad hoc | p. 1, Eq. (6) |
| P-28 | Is the equilibrium reference temperature for a hysteretic first-order transition chosen and justified, with its effect on the result? (unverified judgement) | ad hoc | p. 2 |

## Part B: Reference triage

Record check by `verify_citations.py` on the DOIs hyperlinked in the PDF.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 45 Cooke 2012 | heat capacity of FeRh | p. 3 | matches | none | high |
| 35 Vinokurova 1976 | source of ∂Ttr/∂P | p. 1 | matches | none | high |
| 37 Mattern 2025 | samples, model calibration, pathway | pp. 1–3 | matches | none | high |
| 24 Liu 2016 | source of b | p. 4 | matches | none | high |
| 23 Cherifi 2014 | source of b | p. 4 | matches | none | high |
| 47 Kim 2016 | form of the shape term | p. 4 | matches | none | high |
| 36 Mattern 2024 | pathway, expansion formula | pp. 1–2 | matches | none | medium |
| 34 Arregi 2020 | τ0, substrate clamping | pp. 2, 4 | matches | none | medium |
| 33 Zsoldos 1967 | expansion coefficients | p. 3 | matches | none | medium |
| 44 Pressacco 2016 | residual FM phase | p. 3 | matches | none | medium |
| 48 Muraoka 2002 | VO2 comparison | pp. 4–5 | matches | none | medium |
| 19 Mattern 2023 | expansion formula, t_l | pp. 1, 2, 4 | matches | none | medium |
| 31 Pressacco 2021 | non-equilibrium pathway | pp. 1, 2 | matches | correction, doi:10.1038/s41467-023-38263-5 | medium |
| 43 White 1966 | α_MgO | p. 2 | matches | none | medium |
| 51 data set | data availability | p. 5 | not found (doi.org handle not registered) | none | high |

Background or method, low priority: 1–18, 20–22, 25–30, 32, 38–42, 46, 49, 50, 52–54. Records checked for 5, 12, 14, 17, 20, 21, 38, 42, 46: all match. The rest were not checked.

- Placeholder citations: none seen.
- Uncited relevant work: Richardson, Melville and Ricodeau, Phys. Lett. A 46, 153 (1973), the latent-heat source used in ref [36], is not cited here although a different latent heat is used (opened only as cited within ref [36]).
