# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: STM topography, STS (dI/dV), spectral fitting, LEED, ARPES. Ad hoc items are written for STS and fitting, which carry the headline spectroscopic claims. All core cards are kept.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis files available? | C-AVAILABILITY | whole paper |
| P-2 | Do quoted quantities carry uncertainties and calibration (lateral, height, energy)? | C-UNCERTAINTY | Figs. 2, 6 |
| P-3 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS | Sec. III.2 |
| P-4 | Is each alternative to the headline interpretations tested by a measurement? | C-CONTROLS | Sec. III.2 |
| P-5 | Is every processing and fitting step described with its parameters? | C-PROCESSING | Fig. 6 |
| P-6 | Do the features survive other reasonable fit models? | C-PROCESSING | Fig. 6 |
| P-7 | Does each conclusion match a result in the body? | C-EVIDENCE | Abstract, IV |
| P-8 | Is there a second independent line of evidence? | C-EVIDENCE | Sec. III.2 |
| P-9 | Do values agree between text, captions, figures and cited sources? | C-CONSISTENCY | whole paper |
| P-10 | Do figures carry correct units and scale bars? | C-CONSISTENCY | Figs. 5, 8 |
| P-11 | Are numbers of spectra, positions, tips and preparations given? | C-STATISTICS | whole paper |
| P-12 | Is the structure in each spectrum wider than thermal plus lock-in broadening, and are separated components further apart than it? | ad hoc (unverified judgement: standard Fermi-function and lock-in broadening, derived in 05_methods.md) | Figs. 4, 6 |
| P-13 | Are tip-distance effects (tip-induced shift, changed hybridization, changed tunneling ratio) considered and separated? | ad hoc; benchmark Wölfle et al. (C-007) | Fig. 6 |
| P-14 | Is a Fano analysis reported with all of q, E0, Γ and its temperature dependence? | ad hoc; benchmark Figgins and Morr (C-006) | Eq. 1 |

## Part B: Reference triage

Record checks were made with verify_citations.py on DOIs for [1, 3, 5, 8, 9, 13, 18, 34, 35, 36, 40, 41, 42, 43, 47, 48]; all match.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [35] | sole support for Yb desorption | III.1 | matches | none found | high |
| [34] | ARPES 4f/5d bands; preparation method | II, III.2 | matches | none found | high |
| [5] | theoretical basis (bands, surface states) | I, III.2 | matches | none found | high |
| [47], [48] | surface Kondo scale | III.2 | matches | none found | high |
| [42], [43] | co-tunneling interpretation of q | III.2 | matches | none found | high |
| [41] | co-tunneling lineshape | III.2 | matches | none found | medium |
| [40] | bulk photoemission near -0.5 eV | III.2 | matches | none found | medium |
| [36] | prior tunneling on YbB12 | I | matches | none found | medium |
| [13], [18] | SmB6 analogy for in-gap states | III.2 | matches | [18]: publisher correction, doi:10.1038/s41567-020-01092-0 | medium |

Background, low priority (not checked, no identifier given by the paper): [2], [4], [6], [7], [10]-[12], [14]-[17], [19]-[33], [37]-[39], [44]-[46]; [1], [3], [8], [9] match.

Incomplete or placeholder citations: none found. Uncited work: none identified.
