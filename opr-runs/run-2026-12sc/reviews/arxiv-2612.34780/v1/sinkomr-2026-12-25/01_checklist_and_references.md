# Checklist and reference triage

## Part A: Checklist

Techniques: magneto-optical imaging (ad hoc items), dc SQUID magnetometry (ad hoc items), transport-current pulsing (ad hoc items), lithography and sputtering (no items: routine).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available in a repository? | C-AVAILABILITY | p. 10 |
| P-2 | Is the analysis (thresholds, fits) described well enough to repeat? | C-AVAILABILITY | Figs. 2h, 4 |
| P-3 | Do thresholds carry uncertainties with a stated origin? | C-UNCERTAINTY | Figs. 2h, 4 |
| P-4 | Are instruments (thermometer, field) calibrated or described? | C-UNCERTAINTY | Sec. 2 |
| P-5 | Is there a comparison where each effect should be absent (no pulse, no warming)? | C-CONTROLS | Figs. 3-5 |
| P-6 | Are ordinary alternatives to each interpretation tested? | C-CONTROLS | Secs. 3.2, 3.3 |
| P-7 | Is image processing (difference, contrast) described? | C-PROCESSING | Figs. 1, 3 |
| P-8 | Do at least two techniques support each headline claim? | C-EVIDENCE | Secs. 3.1-3.3 |
| P-9 | Are conclusions no stronger than results? | C-EVIDENCE | Abstract, Sec. 4 |
| P-10 | Do values agree across text, figures and techniques? | C-CONSISTENCY | Figs. 2-5 |
| P-11 | Do axes and units allow checking? | C-CONSISTENCY | all figures |
| P-12 | Are numbers of repeats stated and the unit of replication clear? | C-STATISTICS | Figs. 3-5 |
| P-13 | Is the scatter consistent with the error bars? | C-STATISTICS | Fig. 4 |
| P-14 | Were stochastic avalanche thresholds measured repeatedly? Benchmark: Denisov et al. 2006 (C-002), four repeats, scatter up to 30 % | ad hoc | Fig. 4 |
| P-15 | Are MOI and magnetometry thresholds cross-checked on the same sample? Benchmark: Colauto et al. 2007 (C-003) | ad hoc | Figs. 2, 5 |
| P-16 | Is the zero-current reference taken on the same geometry as the current-driven points? Benchmark: unverified judgement | ad hoc | Fig. 4 |
| P-17 | Is pulse heating (contacts, film) excluded and the pulse shape stated? Benchmark: Bobyl et al. 2002 (C-001) | ad hoc | Sec. 3.2 |
| P-18 | Is the current-field superposition consistent with thin-strip critical-state theory? Benchmark: Zeldov et al. 1994 (C-010) | ad hoc | Sec. 3.2 |

Card items dropped: blinding and randomization (C-CONTROLS 2), not meaningful for this imaging study; separate-measurement data duplication is covered in P-10 (panels compared, no duplication seen); values beyond established limits, none quoted.

## Part B: Reference triage

Record checks with scripts/verify_citations.py (identifiers for URL-only entries were located by the reviewer). No correction or retraction notice was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [19] Bobyl 2002 | prior current-pulse result; basis of method | Intro | matches (doi:10.1063/1.1485304) | high |
| [35] Denisov 2006 | benchmark for width dependence | Sec. 3.2 | matches | high |
| [26] Colauto 2007 | sole support for jump-avalanche correspondence; basis of H-T mapping | Sec. 3.1 | matches | high |
| [18] Colauto 2008 | basis of the instability-region method in Nb | Intro | matches | high |
| [17] Colauto 2021 | review; instability region | Intro | matches | medium |
| [27] Vestgården 2013 | simulation background | Intro | matches | medium |
| [34] Hortensius 2012 | current crowding | Sec. 3.2 | matches | medium |
| [36] Park 1992 | pinning weakens with T | Sec. 3.3 | matches | medium |
| [37] Aladyshkin 2025 | same | Sec. 3.3 | not checked (site not reachable, no DOI) | medium |
| [30],[31] | edge enhancement | Sec. 2 | match | medium |
| [32],[33] | sharp corners | Sec. 3.2 | match | medium |

Background, low priority: [1]-[16], [20]-[25], [28], [29]; all with identifiers match; [28] not checked (book series chapter, no identifier).

Incomplete or placeholder citations: none. Uncited work: none that the argument needs.
