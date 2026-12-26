# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: planar tunneling spectroscopy with high-field normalization (ad hoc items written), gap extraction by model fit (ad hoc items written), determinant QMC with maximum-entropy continuation (ad hoc items written), DC transport (core items only).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and, if used, code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Sec. "The gap at high disorder", App. A, B |
| P-3 | Does each reported value carry an uncertainty? | C-UNCERTAINTY | Fig. 1b, 1d, 2c |
| P-4 | Are uncertainties carried into derived quantities (model dependence of the gap)? | C-UNCERTAINTY | Fig. 1b |
| P-5 | Is the calibration of the measurement chain described? | C-UNCERTAINTY | App. A |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS | Figs. 2a, 3d |
| P-7 | Were analysis choices protected from expectation? | C-CONTROLS | fits |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Figs. 1-3, 6 |
| P-9 | Is each processing step described? | C-PROCESSING | Figs. 1a, 2, 3d, 5 |
| P-10 | Are unprocessed data shown for the headline results? | C-PROCESSING | Fig. 5 |
| P-11 | Do features survive other processing choices? | C-PROCESSING | normalization, fit |
| P-12 | Is the evidence for tier-3 claims proportionate? | C-EVIDENCE | B-05, F-02, F-03 |
| P-13 | Is there a second independent line of evidence? | C-EVIDENCE | headline claims |
| P-14 | Do conclusions match results? | C-EVIDENCE | abstract, summary |
| P-15 | Does any value lie beyond an established limit or far beyond earlier values? | C-EVIDENCE | Fig. 1b, 1d |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY | pp.2, 7 |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY | factor of two, Fig. 1b |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-3 |
| P-19 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 1a, 2a, 5 |
| P-20 | Are sample size and unit of replication stated? | C-STATISTICS | Fig. 1b |
| P-21 | Are effect sizes given with uncertainties? | C-STATISTICS | Fig. 1b |
| P-22 | Are exclusions and the choice of shown examples disclosed? | C-STATISTICS | Fig. 7 ("successful" samples) |
| P-23 | Does the scatter fit the measurement? | C-STATISTICS | Figs. 1b, 2c |
| P-24 | Is the high-field reference free of a residual superconducting gap and field-independent otherwise? | ad hoc; benchmark Sherman et al. 2012, arXiv:1112.0776 (normalization and its two assumptions) | Figs. 1-3, 5, 6 |
| P-25 | Is the junction shown to be a tunnel junction with a normal counter-electrode (resistance ratio, Al Tc)? | ad hoc; benchmark arXiv:1112.0776 | Methods |
| P-26 | Is the gap model fit shown, with all parameters and alternatives? | ad hoc; benchmark Dentelski et al., arXiv:1706.06601 | Fig. 1b |
| P-27 | Are maximum-entropy spectra checked (sum rules, test spectra, which energies are reliable)? | ad hoc; benchmark Bouadim et al., arXiv:1011.3275 | Figs. 1-3, 8 |
| P-28 | Is the simulation benchmarked against earlier results for the same model, with filling stated? | ad hoc; benchmark arXiv:1011.3275 and Ghosal et al., arXiv:cond-mat/0012304 | Fig. 1d |

No core-card item was dropped.

## Part B: Reference triage

Record check: `verify_citations.py` on DOIs found for the reference list (the paper prints no DOIs). Notices: none reported by the script for any checked record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [37] Sherman 2012 | basis of method; prior gap in insulating InO | intro, App. A | matches | high |
| [38] Sherman 2014 | basis of method; prior result | intro, App. A | matches | high |
| [39] Bouadim 2011 | theoretical basis; predicted gap growth | intro, p.3 | matches | high |
| [40] Dentelski 2018 | model that gives every gap value | p.2, Fig. 1b | matches | high |
| [42] Ghosal 2001 | mean-field basis | App. C | matches | high (benchmark for Fig. 1d) |
| [41] Tromp 2023 | comparison with cuprates | p.4 | matches | medium |
| [20] Sacépé 2011 | prior gap near SIT | intro | matches | medium |

Background, low priority: [1]-[19], [21]-[36]. All records match except as follows: [29] no DOI identified by the review, not checked. [1] the author list is printed in a scrambled order ("M. R. Norman S. Uchida B. Keimer, ..."; the record's first author is Keimer). [6] the title is missing and author names appear in its place ("Kammerer, and j.e crow"); the record title is "Destruction of Superconductivity in Disordered Near-Monolayer Films".

Incomplete citations in the text: "David et al. in 2018" (App. A) uses a first name for ref. [40].

Relevant work not cited: none named. The most directly relevant earlier measurement is the paper's own ref. [37].
