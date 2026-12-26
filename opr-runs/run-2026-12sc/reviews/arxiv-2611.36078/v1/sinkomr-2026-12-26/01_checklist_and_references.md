# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: STM topography/surface assignment, tunneling spectroscopy of the gap, vortex imaging, step-edge bound-state spectroscopy. Ad hoc items written for all four. Benchmarks are sources opened in this run.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and supplementary material available? | C-AVAILABILITY | all |
| P-2 | Do headline quantities carry uncertainties and calibration (temperature, resolution, lateral/height calibration)? | C-UNCERTAINTY | Figs. 1-4 |
| P-3 | Is there a control where each effect should be absent (T > Tc, non-superconducting surface)? | C-CONTROLS | (001), termini |
| P-4 | Are ordinary alternatives for each interpretation tested by measurement? | C-CONTROLS | H6-H9 |
| P-5 | Are normalisation, tilt correction and offsets described and harmless? | C-PROCESSING | Figs. 2-4 |
| P-6 | Is evidence proportionate for the tier-3 claim? | C-EVIDENCE | H9 |
| P-7 | Do text, captions and figures agree, and do recomputed numbers follow? | C-CONSISTENCY | Fig. 3j, (013) geometry |
| P-8 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2-4 |
| P-9 | How many crystals, cleaves, vortices and termini, and how were examples chosen? | C-STATISTICS | all |
| P-10 | Is the surface index fixed by angle, periodicity and step height together? (benchmark: the geometry of the lattice itself) | ad hoc, topography | Fig. 2 |
| P-11 | Is a superconducting gap shown by temperature and field dependence, not only by line shape? (benchmark: Jiao et al., arXiv:1908.02846) | ad hoc, spectroscopy | Figs. 1h, 2f |
| P-12 | Is vortex counting done with a stated area and field component? (benchmark: Sharma et al., arXiv:2503.17450) | ad hoc, vortex imaging | Fig. 3j |
| P-13 | Is a zero-bias peak's superconducting origin shown by disappearance at Tc and behaviour in field, as for UTe2 step edges? (benchmark: Jiao et al.) | ad hoc, bound states | Fig. 4 |
| P-14 | Does the Andreev-bound-state argument meet its geometric conditions: a reflecting boundary and a quasi-1D or specified Fermi surface? (benchmark: Sengupta et al., arXiv:cond-mat/0010206) | ad hoc, bound states | Fig. 4d |

No core card was dropped.

## Part B: Reference triage

Record check by `verify_citations.py` on DOIs found for the printed references (the paper prints none, except the arXiv link of [12]).

| Ref | Role | Where cited | Record | Notice | Priority |
|---|---|---|---|---|---|
| [9] Gu et al. 2025 | pairing context; B3u nodes along a | p. 1, 6 | matches | none | high |
| [18] Jiao et al. 2020 | step-edge states, comparison | p. 2, 5 | matches | none | high |
| [30] Sengupta et al. 2001 | theoretical basis of the Andreev argument | p. 6 | matches | none | high |
| [31] Kashiwaya & Tanaka 2000 | theoretical basis | p. 6 | matches | none | medium |
| [22] Yang et al. 2025 | (0-11) vortices | p. 2 | matches | none | medium |
| [23] Sharma et al. 2025 | (0-11)/(011) vortices | p. 2 | matches | none | medium |
| [24] Yin et al. 2026 | (011) vortices | p. 2 | matches | none | medium |
| [27] Xu et al. 2015 | Y-shaped vortex spectra | p. 5 | matches | none | medium |
| [28] Liang et al. 2021 | Y-shaped vortex spectra | p. 5 | matches | none | medium |
| [29] Li et al. 2022 | intervortex coupling explanation | p. 5 | matches | none | medium |
| [32] Christiansen et al. 2025 | B3u nodes | p. 6 | DOI guessed by the reviewer not found; work located as arXiv:2505.01404 | none seen | medium |
| [26] Miao et al. 2020 | a-axis lattice constant | p. 3 | matches | none | low |

Background, low priority, records match: [2]-[7], [10]-[17], [19]-[21]. [8] (Lewin et al. review) matches and carries a correction (doi:10.1088/1361-6633/adb04d); cited only as background. [1] has no identifier in the paper and the DOI the reviewer tried was not found: not checked.

Placeholder citations: [25] points to a generic Supplemental Material URL.

Relevant work not cited:
- Zhu et al., arXiv:2604.04883 (site-dependent superconductivity on Te sites attributed to topological surface states): a reader would expect it beside the site-dependent gap of Fig. 2.
- Weinberger et al., arXiv:2307.00568 (quasi-2D Fermi surface): bears on the quasi-one-dimensional reflection picture.
