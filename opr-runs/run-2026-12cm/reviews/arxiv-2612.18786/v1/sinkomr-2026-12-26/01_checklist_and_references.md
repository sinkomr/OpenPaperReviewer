# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: tr-2PPE and rate-equation modelling of exciton dynamics (ad hoc items written for both); DRS (supporting, no ad hoc items).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | model, background |
| P-3 | Do fitted and assumed quantities carry uncertainties? | C-UNCERTAINTY | R_ee, D, τ, n_e |
| P-4 | Are uncertainties carried into derived values? | C-UNCERTAINTY | n_e, R_ee |
| P-5 | Are calibrations described (coverage, energy, fluence)? | C-UNCERTAINTY | methods, SI |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | 2.10 eV pump, 1 ML, fluence |
| P-7 | Are alternative explanations tested by measurement? | C-CONTROLS | fast decay |
| P-8 | Is each processing step stated? | C-PROCESSING | SI |
| P-9 | Do results survive other processing choices? | C-PROCESSING | background under exciton |
| P-10 | Is evidence proportional to the claim? | C-EVIDENCE | R_ee, delocalization |
| P-11 | Is each headline supported by an independent line? | C-EVIDENCE | headline claims |
| P-12 | Do conclusions match results? | C-EVIDENCE | abstract, conclusions |
| P-13 | Are values beyond established ranges acknowledged? | C-EVIDENCE | R_ee |
| P-14 | Same samples and values everywhere? | C-CONSISTENCY | text, SI, figures |
| P-15 | Can quoted numbers be recomputed? | C-CONSISTENCY | D, n_e, fractions, A, B |
| P-16 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2b, 3a, S8 |
| P-17 | Are sample numbers and repeats stated? | C-STATISTICS | dynamics |
| P-18 | Are analysis choices disclosed? | C-STATISTICS | model parameters |
| P-19 | Is annihilation identified by the dependence of the decay on excitation density? | ad hoc (benchmark: Daniel et al., arXiv:cond-mat/0311655, which uses a fluence series) | Fig. 3 |
| P-20 | Is the annihilation model's dimensionality matched to the sample, and is the fitted radius physically plausible? | ad hoc (benchmark: same) | Eq. 1 |
| P-21 | Is a time constant near the cross-correlation separated from it and from substrate electrons? | ad hoc (unverified judgement) | 3 ML |
| P-22 | Is the tr-2PPE signal free of spectral shifts that move intensity out of the integration window? | ad hoc (benchmark: Varene et al., PRL 109, 207601, which reports an energetic stabilization; abstract read) | Fig. 3 |
| P-23 | Are model parameters separated into fixed, literature and fitted, with the fit criterion stated? | ad hoc (unverified judgement) | Eqs. 1, 2 |

No core card was dropped. Items on randomization and blinding do not apply to this kind of measurement.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 8 Theilen 2026 | delocalization over several molecules | intro, p. 7 | matches (10.1103/3zmg-276c) | high |
| 9 Varene 2012 | prior work on the same system | intro, pp. 3, 5 | matches | high |
| 19 Stallberg 2019 | source of Γ and r^-3 law | p. 6 | matches | high |
| 34 Scarbath-Evers 2020 | interlayer distance, second-layer geometry | pp. 3, 6 | matches | medium |
| 6 Marks 1998 | τ_rad = 700 ps | pp. 1, 6 | matches (printed "Lunedi" for Lunedei) | medium |
| 25 Bronsch 2019 | morphology, coverage, crystallite coverage | pp. 2-7 | matches | medium |
| 31 Tavazzi 2006 | Davydov assignment | pp. 2, 5 | matches | medium |
| 39 Fennel 2015 | basis of the EEA model | p. 6 | matches | medium |
| 41 Jang 1995 | basis of the derivation | p. 6, SI | matches | medium |
| 42 Mikhnenko 2015 | "typical" D | p. 7 | matches | medium |
| 43 Lim 2004, 44 Sharma 2020 | delocalization over ≥10 molecules | p. 7 | match | medium |

Background (record matches unless stated): refs 7, 38, 40, 45. Ref. 45 is a study of α-6T on Ag(110), cited together with ref. 24 for an observation discussed for Au(111). Refs 1-4, 10-18, 20-24, 26-30, 32, 33, 35-37 and ref. 5: record not checked (no identifier given in the paper). No notice was found on any checked record.

Placeholder or missing citations: none found.

Relevant work not cited: A. Mani et al., J. Phys. Chem. B 109, 4829 (2005), doi:10.1021/jp045916x, reports an exciton diffusion length of 60 ± 5 nm in α-6T films, a quantity the model's D and τ_rad imply a value for.
