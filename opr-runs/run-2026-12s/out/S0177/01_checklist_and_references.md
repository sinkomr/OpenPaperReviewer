# Checklist and references

## Part A: checklist
Techniques: THz pump generation, optical Faraday rotation, trXRD with structure-factor analysis, time-resolved XMCD, driven-oscillator and envelope modelling. Ad hoc items were written for the last four. No core-card item was dropped except blinding (C-CONTROLS 2), which does not apply to these pump-probe measurements beyond the fit choices covered by P-12.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Are samples and values consistent everywhere? | C-CONSISTENCY | abstract, Fig. 3, text |
| P-4 | Do quoted numbers recompute? | C-CONSISTENCY | moments, bounds, fields |
| P-5 | Do figures show what the text says, with units? | C-CONSISTENCY | Figs. 1-4 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | XMCD, XRD panels |
| P-7 | Are there controls where the effect should be absent? | C-CONTROLS | optics, XMCD |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | optics, XMCD null |
| P-9 | Is evidence proportional, with independent lines? | C-EVIDENCE | conclusions |
| P-10 | Do conclusions match results in scope? | C-EVIDENCE | abstract, p.11 |
| P-11 | Are processing steps, raw data and robustness given? | C-PROCESSING | XRD, XMCD |
| P-12 | Are effect sizes, fit choices and replication stated? | C-STATISTICS | XMCD bounds |
| P-13 | Are uncertainties stated, propagated and calibrated? | C-UNCERTAINTY | moments, bounds |
| P-14 | Does the diffraction inversion state eigenvector, effective charges and amplitudes? (benchmark: Mankowsky et al. arXiv:2607.01841, C-004) | ad hoc | pp.5-6 |
| P-15 | Does an XMCD null come with a drive shown to excite the target motion at the probing setup? (unverified judgement) | ad hoc | M5 |
| P-16 | Does an XMCD null include a helicity reversal and a static calibration of the dichroism? (unverified judgement) | ad hoc | Fig. 3 |
| P-17 | Is Faraday rotation given in absolute units and separated from non-magnetic third-order responses? (benchmark: Sellati et al. arXiv:2605.27127, C-009) | ad hoc | Fig. 1e, 4a |
| P-18 | Are competing model curves compared with equal free parameters and a goodness of fit? (unverified judgement) | ad hoc | Fig. 4a |

## Part B: reference triage
The paper prints no DOIs; identifiers were supplied by this review and records looked up with verify_citations.py and Crossref. Where a guessed DOI did not resolve, the record was searched by title; that is not an error in the paper.

| Ref | Role | Cited at | Record | Notices | Priority |
|---|---|---|---|---|---|
| [2] | theory of DM, ErFeO3 value | pp.2,3,8,10 | matches | none found | high |
| [3] | SrTiO3 moment benchmark | pp.2,3,10,11 | matches | none found | high |
| [19] | film phase behaviour, TO2 frequency | pp.3,6 | matches | addendum (doi:10.1038/nature10219) | high |
| [29] | eigenvector for the ionic moment | pp.5,6 | matches | none found | high |
| [31] | TO1 oxygen dominance; comparison | pp.7,11 | matches | none found | high |
| [34] | L2 XMCD calibration | p.8 | matches (doi:10.1051/jp4/1997056) | none found | high |
| [35] | M5 XMCD calibration | p.8 | matches (doi:10.1063/1.1688653, found by search) | not checked | high |
| [28] | susceptibility comparison | pp.4,11 | matches | none found | medium |
| [41] | Curie-Weiss susceptibility | p.9 | matches (doi:10.1088/1361-648x/aa58c6) | not checked | medium |
| [12] | spin response in paramagnets | p.3,11 | matches | none found | medium |
| [6] | debate; non-magnetic rotation | p.2 | matches | none found | medium |

Background, low priority (records checked, matching unless noted): [1], [4] (lookup failed, rate limit), [5], [7], [8], [9] (not checked), [10] (found at doi:10.1016/0378-4363(77)90079-1), [11], [13]-[17], [18] (not checked: no DOI confirmed), [20]-[23], [24] (found at doi:10.1038/s41535-025-00799-8), [25]-[27], [30], [32], [33] (web page, not checked), [36]-[40], [42], [43], [44] (not checked), [45], [46].

Incomplete citations: none seen. Relevant uncited work: none relied on. An EuO time-resolved study first listed here was removed in Phase 7 (07_verification.md).
