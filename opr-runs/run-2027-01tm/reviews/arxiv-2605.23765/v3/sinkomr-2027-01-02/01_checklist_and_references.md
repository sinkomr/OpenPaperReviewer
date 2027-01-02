# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: Hall magnetotransport and two-component AHE analysis; minor loops/FORC; XRD and composition; magnetometry and exchange bias; interface controls. Ad hoc items were written for the first, second, third and fifth.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and analysis code accessible? | C-AVAILABILITY | p. 14 |
| P-2 | Do reported quantities carry uncertainties, and are the processing constants stated? | C-UNCERTAINTY | Figs. 1-4, S8 |
| P-3 | Is there a control where the effect should be absent, for each headline result? | C-CONTROLS | Fig. S6 |
| P-4 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | pp. 8-11 |
| P-5 | Is every step from raw to plotted data described and robust? | C-PROCESSING | Figs. 2-4, S8 |
| P-6 | Is the evidence proportionate to the tier-3 claim, with independent lines? | C-EVIDENCE | pp. 10-14 |
| P-7 | Do text, captions, figures and supplement agree; can numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-8 | Do panels presented as the same data show the same data? | C-CONSISTENCY | Fig. 2a,b,d |
| P-9 | Are sample numbers and choice of representative data stated? | C-STATISTICS | pp. 4, 8 |
| P-10 | In a superposition analysis, are the component weights, fit form and background stated and the fit shown against data? (Benchmark: Tai et al., ref. 36) | ad hoc | Fig. 2d, S8 |
| P-11 | Do minor-loop/FORC data separate two AHE from a THE, and under what assumptions? (Benchmark: Stephen et al., ref. 26) | ad hoc | Fig. 3 |
| P-12 | Is the Mn excess measured, and is it in the range where low-temperature triangular order has been reported? (Benchmark: Gas et al., ref. 13) | ad hoc | pp. 3, 11 |
| P-13 | Is a proximity or interface origin supported by controls that hold thickness, anneal and chemistry fixed, and by a size estimate? (Unverified judgement: no single benchmark) | ad hoc | pp. 8-11 |

No core card was dropped; the expectation-protection item of C-CONTROLS (blinding) is not applicable to this kind of measurement.

## Part B: Reference triage

Record check: DOIs for refs. 1-18, 19-49 that carry one were looked up in one batch (`verify_citations.py`); all looked up matched; none reported a notice.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| 13 Gas 2025 | sole support for low-T triangular phase in these films | pp. 2, 6, 11 | matches | high |
| 42 Juergens 2017 | theoretical basis of the mechanism | pp. 10 | matches | high |
| 30 Kim 2017 | sole support for the gap mechanism | p. 7 | matches | high |
| 26 Stephen 2025 | basis of FORC method; prior data on the same system | pp. 5, 8, 9 | matches | high |
| 45 Van Haren 2024 | sole support for bulk freeze-out argument | p. 12 | matches | high |
| 12 Khadka 2020 | phase transition below 200 K | pp. 2, 6 | matches | medium |
| 36 Tai 2022 | two-component AHE | pp. 8, 9 | matches | medium |
| 31-34 | prior THE reports | p. 8 | matches | medium (31 read) |
| 18 Higo 2022 | domain-wall reading of rho_xx | p. 12 | matches | medium |
| 15 Yano 2024 | lattice shift with Mn excess | p. 20 | matches | low |

Background, low priority, records match: 1-11, 14, 16, 17, 19-25, 27-29, 35, 37-41, 43, 44, 46-48. Ref. 49 is the paper's own journal version.

Incomplete citations: none in the text. Citation form: refs. 35 and 41 carry malformed title or DOI strings (cosmetic).

Relevant uncited work: none named.
