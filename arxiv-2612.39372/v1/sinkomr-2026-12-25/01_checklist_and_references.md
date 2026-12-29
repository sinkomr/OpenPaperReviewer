# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: SFQ shift-register margin testing; flux-trapping testing by thermal cycling.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties stated for margins, field and failure probabilities? | C-UNCERTAINTY | Figs. 6–8, p. 4 |
| P-3 | Are instruments (clock source, magnetometer) and calibration described? | C-UNCERTAINTY | p. 4 |
| P-4 | Is there a control for moats and openings (no moats, other field, no openings)? | C-CONTROLS | Sec. IV.C |
| P-5 | Are ordinary alternatives tested for failures and margin changes? | C-CONTROLS | Sec. IV.C |
| P-6 | Is every processing and pass/fail step described? | C-PROCESSING | Figs. 5–8 |
| P-7 | Is evidence in proportion to each conclusion, and are conclusions matched to results? | C-EVIDENCE | abstract, Sec. V |
| P-8 | Do samples, values and geometry agree across text, table, figures and captions? | C-CONSISTENCY | whole paper |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 6–8 |
| P-11 | Are the number of chips and the unit of replication stated? | C-STATISTICS | Sec. IV |
| P-12 | Are exclusion rules disclosed, and were they set in advance? | C-STATISTICS | p. 4–5 |
| P-13 | Are margins reported per register length, with the pattern, clock rate and temperature, and on more than one chip? Benchmark: Semenov et al., arXiv:1701.03837 (C-001). | ad hoc | Sec. IV.A–B |
| P-14 | Does the flux-trapping test state the field, cooling rate, number of cooldowns and the fraction of fully operational cooldowns? Benchmark: Golden et al., arXiv:2501.03343 (C-002). | ad hoc | Sec. IV.C |
| P-15 | Is trapping in moats distinguished from trapping elsewhere (cell-resolved thresholds, field dependence)? Benchmarks: C-001, C-002, Kapur et al., arXiv:2602.18345 (C-005). | ad hoc | Sec. IV.C |

No core card was dropped. The "separate measurements, separate data" item was checked: Figs. 7 and 8 share the pattern of failures at or below 4.25 mA, as expected for nested register sections, and differ above it.

## Part B: Reference triage

Records of the 22 references with a DOI were looked up with verify_citations.py: all 22 match, with no correction or retraction reported.

| Ref | Role; where | Record | Notices | Priority |
|---|---|---|---|---|
| [16] Golden et al. 2025 | comparison baseline (abstract, Table I, conclusion); moat efficiency | matches | none | high |
| [1] Semenov et al. 2017 | cell design and margin method; earlier large registers | matches | none | high |
| [13] Meninger & Tolpygo 2025 | sole support for attributing margin changes to trapping outside moats | matches | none | high |
| [25] Tolpygo & Semenov 2020 | earlier 250 nm register design; novelty statement | matches | none | medium |
| [27] Kapur et al. 2026 | moat efficiency | matches | none | medium |

Background, low priority: [3]–[6], [9]–[12], [14], [15], [17]–[21], [23], [26] (records match); [2], [7], [8], [22], [24], [28] (no record lookup: not checked).

- Incomplete or placeholder citations: none found in the text. [8] is listed without a page range beyond the article number.
- Uncited relevant work: none named.
