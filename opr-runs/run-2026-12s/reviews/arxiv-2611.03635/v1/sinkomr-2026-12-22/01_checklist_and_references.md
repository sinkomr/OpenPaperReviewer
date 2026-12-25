# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) chirped-pulse spectral encoding of time at an FEL, (ii) forbidden-reflection diffraction as a bond-charge probe, (iii) global phenomenological kinetic fitting. Ad hoc items were written for all three. No core card was dropped. No user concerns (standard review).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available and the analysis reproducible? | C-AVAILABILITY | p. 19, SM |
| P-2 | Do quantities carry uncertainties, propagated including calibration and model assumptions? | C-UNCERTAINTY | Table S1, p. 23 |
| P-3 | Are the time axis, time zero, fluence and dose calibrations described? | C-UNCERTAINTY | pp. 21-24 |
| P-4 | Is there a measurement in which the effect should be absent (no dose, or unchirped beam, same energy scan)? | C-CONTROLS | Fig. 4B |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | pp. 6-7 |
| P-6 | Is every processing step (background, threshold, hysteresis shift, ratio of means) described and robust? | C-PROCESSING | pp. 24-25 |
| P-7 | Is the evidence proportionate to the tier-3 claims? | C-EVIDENCE | pp. 1-2, 7-8 |
| P-8 | Do conclusions match results? | C-EVIDENCE | abstract, p. 8 |
| P-9 | Are any values beyond established limits (suppression against excited-carrier number)? | C-EVIDENCE | Table S1, p. 6 |
| P-10 | Do text, figures, captions, SM and listing agree, and can numbers be recomputed? | C-CONSISTENCY | all |
| P-11 | Are sample size, independent units and fit statistics adequate? | C-STATISTICS | p. 27, Table S1 |
| P-12 | Does the chirp map (t against E) and the slice bandwidth at fixed energy support a linear intensity ramp and the quoted time resolution? Benchmark: the paper's own Fig. 3 (no outside source; reviewer judgement). | ad hoc (chirped encoding) | p. 11, p. 26 |
| P-13 | Is the fitted response time deconvolved from the instrument response? Benchmark: ref. 31 fit, which includes a width for time resolution. | ad hoc (chirped encoding / kinetic fit) | Eq. S4 |
| P-14 | Does an X-ray-induced electronic effect scale with dose and vanish as dose goes to zero? Benchmark: ref. 44 simulations (excited electrons fall with shorter pulse and lower fluence). | ad hoc (forbidden reflection) | Fig. 4B |
| P-15 | Is the number of excited valence electrons (dose divided by pair-creation energy, about 3.6 eV) enough for the observed suppression? Benchmark: Scholze et al., J. Appl. Phys. 84, 2926 (1998), doi:10.1063/1.368398. | ad hoc (forbidden reflection) | p. 6 |
| P-16 | Is the coherent phonon assignment allowed by symmetry and significant against alternatives? Benchmark: Hase et al. preprint arXiv:1309.3358 (mode seen only in the Γ25' geometry). | ad hoc (kinetic fit) | p. 6, Fig. 4C |

## Part B: Reference triage

Record check: `verify_citations.py` on the 55-entry list (Crossref, arXiv). Entries 16 and 22 were checked by DOI separately (match). Ref. 35 lookup failed (HTTP 429), ref. 24 has no DOI and its URL is blocked here (not checked). Ref. 37: year in the list (2007) differs from the record (2006). Ref. 49 (Zenodo data DOI) is not in Crossref, and zenodo.org and DataCite are blocked here: not verified. Notices: ref. 39 has a correction (doi:10.1038/s41586-024-08093-6); ref. 55 has a correction (doi:10.1107/s1600577519005654). Neither affects a claim.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 8 | source of damage thresholds (0.65, 0.9 eV/atom) | pp. 6, 24 | matches | high |
| 12 | support for selective (222) suppression by X-rays | pp. 3, 6 | matches | high |
| 31 | support that hard X-rays drive the (222) optical phonon | p. 6 | matches | high |
| 29 | phonon frequency and identification | p. 6 | matches | high |
| 34 | few-femtosecond electronic response | p. 6 | matches | high |
| 32, 33 | few-femtosecond electronic response | p. 6 | matches | medium |
| 44 | basis for attosecond pulses as solution | p. 8 | matches | high |
| 19, 20 | origin of forbidden intensity | p. 3 | matches | medium |
| 11 | delayed ionic motion | p. 2 | matches | medium |
| 9 | X-ray-induced disorder | p. 2 | matches | low |
| 23 | chirped broadband generation | p. 4 | matches | medium |
| 54 | structure factors | p. 25 | matches | low |

Background (record matches unless noted above): 1-7, 10, 13-18, 21, 22, 24-28, 30, 35-43, 45-53, 55.

Incomplete or placeholder citations in the text: none found. The list includes two references (54, 55) cited only in the SM.

Relevant uncited work: none named.
