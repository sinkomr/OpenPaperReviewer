# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (i) planar EM simulation and circuit synthesis of superconducting CPW filters; (ii) CPW layout and junctions; (iii) frequency-scaled superconducting test devices; (iv) cryogenic S-parameter measurement by reference-line normalization. Ad hoc items were written for all four.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are measured data or design files available? | C-AVAILABILITY | whole paper |
| P-2 | Is the design/analysis procedure described well enough to redo? | C-AVAILABILITY | Sec. II-D |
| P-3 | Do the same devices and values appear consistently? | C-CONSISTENCY | Secs. III, IV |
| P-4 | Do derived numbers recompute from the inputs given? | C-CONSISTENCY | Tables I–IV |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 5, 6, 8 |
| P-6 | Is there a control in which a claimed benefit is absent (lossy vs lossless ground)? | C-CONTROLS | Sec. IV |
| P-7 | Are ordinary alternatives for measured features tested? | C-CONTROLS | Fig. 8 |
| P-8 | Do conclusions match results in scope? | C-EVIDENCE | Abstract, Sec. V |
| P-9 | Does more than one line of evidence support the validation claim? | C-EVIDENCE | Sec. IV |
| P-10 | Is every processing step (normalization) described and raw data shown? | C-PROCESSING | Fig. 8 |
| P-11 | How many devices and cool-downs stand behind the measurement? | C-STATISTICS | Sec. IV |
| P-12 | Do measured quantities carry uncertainties and a described calibration? | C-UNCERTAINTY | Fig. 8 |
| P-13 | Is the superconductor's kinetic inductance represented, and tested by the validation? Benchmark: Göppl et al. 2008 [C-001]; Suzuki et al. 2012 [C-002] | ad hoc (i, iii) | Secs. II, IV |
| P-14 | Is the cryogenic two-port calibration referred to the device plane, or its error bounded? Benchmark: Ranzani et al. 2013 [C-003]; Yeh & Anlage 2013 [C-004] | ad hoc (iv) | Sec. IV-C |
| P-15 | Are CPW ground planes tied (air bridges) wherever the slot-line mode can be excited? Benchmark: Chen et al. 2014 [C-005]; Endo et al. [C-006] | ad hoc (ii) | Figs. 2, 6 |
| P-16 | Are cascaded-element and ideal-junction models checked against full-structure EM? Benchmark: unverified judgement | ad hoc (i) | Secs. II-D, III-B |
| P-17 | Are conductor, dielectric and radiation loss or optical efficiency addressed? Benchmark: Ding et al. 2021 abstract names metallic loss [C-007] | ad hoc (i) | Secs. II, III |

Dropped core items: protection against expectation (no human-judged data); effect sizes/significance thresholds, stopping rules and scatter statistics (no statistical inference); separate-measurement duplication (one measured curve); values beyond established limits (none claimed).

## Part B: Reference triage

Records checked with `verify_citations.py`: the nine references with a DOI ([1]–[7], [10], [17]) match; no correction or retraction was reported for them.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [6] Kumar 2009 | comparison: microstrip lumped filters | Sec. I, II-A | matches | none | medium |
| [7] Suzuki 2012 | source of numbers in Table V | Sec. I, II-A, Table V | matches | none | medium |
| [9] Suzuki thesis 2013 | source of numbers in Table V | Table V | not checked | not checked | medium |
| [10] Ding 2021 | prior CPW filter demonstration | Sec. I | matches | none | medium |
| [12] Nomura & Kobayashi 1996 | basis of method | Sec. II-A, Fig. 1 | not checked (no DOI; CiNii link not opened) | not checked | high |
| [17] Cameron & Yu 2007 | method choice (manifold) | Sec. III-B | matches | none | medium |

Background, low priority, records match or not checked (no identifier): [1]–[5], [8], [11], [13]–[16], [18].

No placeholder citations. Relevant work not cited: the DESHIMA CPW filter-bank design, which reports that air bridges across CPW filters are required to suppress the slot-line mode [C-006].
