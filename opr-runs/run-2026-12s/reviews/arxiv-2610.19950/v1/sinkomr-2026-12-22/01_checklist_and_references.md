# Phase 1: Checklist and reference triage

## A. Checklist
Techniques central to the headline: (T1) real-time single-charge counting by resonance fluorescence; (T2) factorial-cumulant sign test; (T3) waiting-time fits and rate-equation modelling. Ad hoc items written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis description sufficient to check the work? | C-AVAILABILITY | p. 6, App. A, D |
| P-2 | Are rates and cumulants given with uncertainties, and are they carried into the model? | C-UNCERTAINTY | Table I, Fig. 3 |
| P-3 | Is there a control where no violation should appear? | C-CONTROLS | 0 T, 10 T |
| P-4 | Are alternatives to interaction tested by measurement? | C-CONTROLS | abstract, Sec. VI |
| P-5 | Are binning, thresholding and interval cutting described and robust? | C-PROCESSING | Sec. III, App. D |
| P-6 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. VI |
| P-7 | Do figures, tables and text agree, with correct units? | C-CONSISTENCY | Fig. 4, Table I, Fig. 3 |
| P-8 | Is the number of samples and repeats stated, and exclusions disclosed? | C-STATISTICS | 6 T |
| P-9 | Is the record stationary over 900 s (split-record cumulants)? Benchmark: C-007 (bimodal statistics from slow switching) | ad hoc, T1/T2 | all fields |
| P-10 | Are missed and false events quantified, and their effect on cumulants shown at every field? Benchmark: C-010 | ad hoc, T1 | App. D |
| P-11 | Is the sign violation judged against statistical errors from the finite record? Benchmark: C-009 | ad hoc, T2 | Fig. 3 |
| P-12 | Is counting unidirectional, as the sign rule in Eq. 6 requires? Benchmark: C-002 | ad hoc, T2 | Sec. II |
| P-13 | Do the fitted waiting-time curves and rates agree numerically? Benchmark: C-009 | ad hoc, T3 | Fig. 4 |

No core card was dropped.

## B. Reference triage
| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [3] Abanov & Ivanov 2009 | theoretical basis of the argument | p. 1 | matches | high |
| [12] Kambly et al. 2011 | basis of the sign test | p. 2 | matches | high |
| [20] Kleinherbers et al. 2023 | model, rate extraction, errors, 6 T argument | pp. 4-6 | matches | high |
| [32] Komijani et al. 2013 | background; bears on novelty | p. 3 | matches (title contains markup) | medium |
| [23] Kleinherbers et al. 2022 | time-resolution method; resilience claim | pp. 5, 9, 10 | matches | medium |
| [21] Kurzmann et al. 2019 | readout method | p. 2 | matches | medium |
| [49] Maisi et al. 2014 | bosonic-explanation statement | p. 6 | matches | medium |
| [39] Brange et al. 2019 | bosonic-explanation statement | p. 6 | matches | low |
| [51] data record | data availability | p. 6 | DOI resolves to data.tu-dortmund.de; host unreachable | medium |

Records looked up and matching: [3], [6]-[10], [12]-[14], [16]-[24], [26]-[28], [30], [32], [34], [39], [43], [45], [49], [50] (the year flag on [50] came from a truncated reference string). [42] lookup failed (HTTP 429). Background, low priority, not checked: [1], [2], [4], [5], [11], [15] (unpublished), [25], [29], [31], [33], [35]-[38], [40], [41], [44], [46]-[48], [52]-[56]. No notice was reported by the lookup for any record checked.

Incomplete citations: [15] is "(unpublished)" and is the only source for the normalization rule.

Relevant work a reader would expect in connection with the novelty claim: Fricke et al., Phys. Rev. B 76, 155307 (2007), arXiv:0705.2420 (super-Poissonian single-electron counting; C-007); Gustavsson et al., Phys. Rev. B 74, 195305 (2006), arXiv:cond-mat/0605365 (C-008). Ref. [28] is a related Letter by the Gustavsson group and is cited only for counting.
