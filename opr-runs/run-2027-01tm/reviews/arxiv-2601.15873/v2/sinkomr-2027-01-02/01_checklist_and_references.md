# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) spectroscopic-imaging STM/STS of vortex cores; (ii) multi-peak fitting and level-quantization statistics; (iii) vortex-to-stripe registry analysis; (iv) lattice Bogoliubov-de Gennes modelling. Ad hoc items are written for all four.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and analysis code available in a usable form? | C-AVAILABILITY | [70] |
| P-2 | Do gaps, level spacings, vortex positions and d carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 2, 4 |
| P-3 | Is there a control where stripes or the zero mode should be absent and are? (above Tc, above Hc2, another tip, field off) | C-CONTROLS | Figs. 1, S4, S13 |
| P-4 | Are ordinary alternatives (QPI, Friedel oscillation, trivial near-zero states) tested by measurement? | C-CONTROLS | main text |
| P-5 | Is every processing step (symmetrization, fitting, normalization, classification) described and robust? | C-PROCESSING | Figs. 1-4, S8, S12 |
| P-6 | Does the evidence for tier-3 claims exclude ordinary explanations, by more than one method? | C-EVIDENCE | all |
| P-7 | Do conclusions match results in scope? | C-EVIDENCE | abstract, p. 8 |
| P-8 | Do values, labels and captions agree; do figures show what the text says? | C-CONSISTENCY | all |
| P-9 | Are sample sizes, selection and exclusion rules stated; does scatter fit the measurement? | C-STATISTICS | Figs. 3c, 4a, S10 |
| P-10 | Is the energy resolution (thermal plus modulation) stated and smaller than the level spacing and peak widths used? | ad hoc (i) [B1] | Figs. 2, 3 |
| P-11 | Is a claimed static charge order seen independently of the in-gap states (topography, above-gap maps at matching period, dispersion over a wide energy range)? | ad hoc (i) [B2] | Figs. 1, S4 |
| P-12 | Is a zero-bias peak shown unsplit in space, with its width against resolution and its behaviour with tunneling barrier? | ad hoc (i) [B1] | Figs. 2, S7, S8 |
| P-13 | Is the integer or half-integer assignment made by a stated rule that could have failed (free offset fitted to level energies)? | ad hoc (ii) [B1] | Figs. 2d, 3c |
| P-14 | Is the positional uncertainty of vortex centre and stripe phase small compared with the class width (λ/8)? | ad hoc (iii), unverified judgement (matter of logic) | Fig. 4a |
| P-15 | Is a lattice Dirac model free of fermion doubling, and does its zero-mode count respect the odd-winding parity? | ad hoc (iv), unverified judgement, tested by reviewer calculation (05_methods.md) | Fig. S14 |

Benchmarks: [B1] Kong et al., arXiv:1901.02293 (same measurement on Fe(Te,Se): states resolution, modulation, peak widths, barrier dependence). [B2] Yim et al., arXiv:1802.05019 (stripe order established in topography and maps in LiFeAs).

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 19 LiFeAs (M. Li) | contrast for "charge order elusive", MZM candidates | pp. 2-4 | matches (arXiv) | high |
| 20 EuRbFe4As4 | "elusive"; wavevector comparison | pp. 2, 7 | matches | medium |
| 24 P. Zhang | TDS/TSS in iron-based | p. 2 | matches (preprint year differs) | medium |
| 30 Hayashi | quantum-limit oscillation; central argument against CdGM interference | pp. 4, 7 | matches | high |
| 31 X. Y. Chen | same argument; Δ²/EF | pp. 2, 4, 5, 7 | matches | high |
| 34 Kong | integer/half-integer dichotomy precedent | pp. 2, 7 | matches | high |
| 45 Nandi | bulk Tc, structure | p. 3 | matches (preprint year differs) | medium |
| 48 Yin | bulk crystals show subgap states | pp. 3, 4 | matches (preprint year differs) | low |
| 50 Hosur | integer levels, TSS topology | pp. 5, SM | matches (preprint year differs) | medium |
| 46 M. Q. Ren | film growth, Tc | p. 3 | not checked (no open copy found) | low |
| 70 data deposit | data availability | p. 9 | DOI resolves in the handle system; deposit not opened | low |

Background, low priority, records not checked (no identifier given in the paper): 1-18, 21-23, 25-29, 32, 33, 35-44, 47, 49, 51-69. The paper's own DOI (10.1103/6f1z-dvc6) matches its record; no correction or retraction was reported on it.

Incomplete citations: [44] "See Supplemental Material at [url]" is a placeholder.

Relevant work not cited:

- Li et al., arXiv:1408.0057: charge-stripe order in FeTe.
- Yim et al., arXiv:1802.05019: strain-stabilised unidirectional charge order in LiFeAs (the paper cites only [19] for LiFeAs stripes).
- Yuan et al., arXiv:2104.06822: incommensurate stripe phase in 2-UC FeSe/SrTiO3.

A reader would expect these because the paper states that charge order "has remained elusive" in iron-based superconductors.
