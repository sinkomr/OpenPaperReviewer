# 01 Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: wide-field single-particle tracking (ad hoc items written); quantitative comparison with an FCS result through an excitation-intensity scale (ad hoc items written).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available where stated? | C-AVAILABILITY | p. 6 |
| P-2 | Is the analysis code available or fully described? | C-AVAILABILITY | Methods |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY | p. 3 |
| P-4 | Are intensity, localisation and temperature calibrated, and carried into comparisons? | C-UNCERTAINTY | p. 5-6 |
| P-5 | Is there a control where an effect is absent, or a positive control showing it could be seen? | C-CONTROLS | p. 3-4 |
| P-6 | Were order, blinding or a fixed analysis used? | C-CONTROLS | Fig. 3 |
| P-7 | Are ordinary explanations of the null excluded by measurement? | C-CONTROLS | p. 3-4 |
| P-8 | Is every processing step described? | C-PROCESSING | p. 5-6 |
| P-9 | Are the results robust to the selection and exclusion choices? | C-PROCESSING | p. 5-6 |
| P-10 | Do conclusions match results in scope? | C-EVIDENCE | title, abstract |
| P-11 | Is there more than one line of evidence? | C-EVIDENCE | p. 3 |
| P-12 | Are any values beyond established limits? | C-EVIDENCE | D∥/D⊥ |
| P-13 | Are samples, values and ranges the same everywhere? | C-CONSISTENCY | all |
| P-14 | Do derived numbers recompute? | C-CONSISTENCY | p. 3-6 |
| P-15 | Do figures, captions and units agree with the text? | C-CONSISTENCY | Figs 1-3 |
| P-16 | What is the unit of replication and its number? | C-STATISTICS | p. 3, 6 |
| P-17 | Are null results stated with effect sizes and intervals? | C-STATISTICS | p. 3 |
| P-18 | Are exclusion rules disclosed and the scatter as expected? | C-STATISTICS | Fig. 1a |
| P-19 | Are static and dynamic localisation errors handled, and the number of MSD points justified? | ad hoc: Savin & Doyle 2005; Michalet 2010 | p. 3, 6 |
| P-20 | Is the detected population the same at every condition (brightness and depth selection)? | ad hoc: Savin & Doyle 2005 (noise-matched comparison) | p. 3, 6 |
| P-21 | Is the imaged signal identified as emission of the species studied? | ad hoc: ref. 1 spectra and tracking filter | p. 5 |
| P-22 | Are the intensity definitions of the two studies equivalent at the particle? | ad hoc: ref. 1 methods and Table ST9 | p. 4-6 |
| P-23 | Is near-wall hydrodynamics treated with a theory that gives the quantity used? | ad hoc: Dvinsky & Popel 1987; Li & Tang 2004 | p. 4 |

No core card was dropped. No user concerns.

## Part B: Reference triage

Record check by `verify_citations.py` on 2026-12-26; no notices were reported for any record.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 1 Kistwal 2026 | result tested; source of numbers; comparison | throughout | matches | high |
| 8 Michalet 2010 | basis of method | p. 3, 6 | matches | medium |
| 9 Tirado 1984 | benchmark for anisotropy | p. 4 | matches | medium |
| 10 Dvinsky & Popel 1987 | sole support for wall explanation | p. 4 | no identifier printed; found by title as doi:10.1016/0045-7930(87)90031-4 | medium |
| 11 Li & Tang 2004 | method for length estimate | p. 7 | matches | medium |
| 7 Savin & Doyle 2005 | basis of method | p. 3 | matches | medium |

Background, low priority, all records matching: 2, 3, 4, 5, 6.

Incomplete citations: ref. 10 has no identifier; no placeholders. No uncited work is proposed.
