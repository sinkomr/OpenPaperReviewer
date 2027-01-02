# 01 Checklist and references

## Part A: Checklist

Core cards (all seven apply; dropped: blinding and randomization within C-CONTROLS item 2, not applicable to a transport measurement; image-duplication wording kept for computed panels).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or reproducible? | C-AVAILABILITY | whole paper |
| P-2 | Same samples and values everywhere? | C-CONSISTENCY | text vs Figs. 2, 4, 5, S2 |
| P-3 | Can derived numbers be recomputed? | C-CONSISTENCY | nH, µH, σxy |
| P-4 | Do figures show what the text says? | C-CONSISTENCY | S1, Fig. 7 |
| P-5 | Do separate curves show separate data? | C-CONSISTENCY | Fig. 7 |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | LMR, AHE |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | LMR, AHE |
| P-8 | Is the evidence proportionate, with independent lines? | C-EVIDENCE | headline claims |
| P-9 | Do conclusions match results? | C-EVIDENCE | abstract, conclusions |
| P-10 | Are processing steps described and robust? | C-PROCESSING | AHE subtraction, symmetrization |
| P-11 | How many samples per condition? | C-STATISTICS | dose series |
| P-12 | Are trend fits quantified? | C-STATISTICS | Fig. 4 |
| P-13 | Are uncertainties given and propagated? | C-UNCERTAINTY | all quantities |
| P-14 | Ad hoc: is negative LMR shown not to be current jetting, by contact-position or squeeze tests? Benchmark: Liang et al. 2018 [C-003]; dos Reis et al. 2016 [C-004]. | ad hoc (longitudinal transport) | Fig. 3b,f |
| P-15 | Ad hoc: is the field-angle dependence of the LMR measured? Benchmark: Hirschberger et al. 2016 [C-001]. | ad hoc (longitudinal transport) | Fig. 3 |
| P-16 | Ad hoc: is the ordinary Hall background at low T computed with the low-T ρxx? Benchmark: σxy = ρxy/(ρxx² + ρxy²), as in Zhu et al. [C-005]. | ad hoc (AHE extraction) | S2, Fig. 5 |
| P-17 | Ad hoc: is the Fermi level fixed by an independent probe (quantum oscillations, thermopower)? Benchmark: Hirschberger et al. 2016 [C-001]. | ad hoc (Fermi level) | S3 |

Techniques with ad hoc items: longitudinal magnetotransport, Hall analysis, Fermi-level determination.

## Part B: Reference triage

Records were looked up for all references with a DOI (`verify_citations.py`): 51 match; [44] and [53] were flagged on the first author only because of accented characters in the text extraction (same authors); [27] was split by line wrapping and is confirmed through its arXiv copy; [46] (report, no DOI) not checked. One notice: a correction on [6] (doi:10.1038/s41586-020-2304-y), a background reference.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [9] Hirschberger | basis of Weyl interpretation; jetting exclusion; LMR(nH) comparison | pp.3,6,7,10,12 | matches | high |
| [10] Shekhar | AHE comparison; Weyl node count | pp.3,11,12 | matches | high |
| [27] Liang | jetting exclusion | p.7 | matches | high |
| [35] Zhu (TbPtBi) | basis of AHE extraction | p.11, S2 | matches | high |
| [20] Sun | pressure comparison | pp.3,4,6 | matches | medium |
| [21] Ishihara | irradiation comparison | pp.3,6,12 | matches | medium |
| [12] Suzuki | AHE background and band structure | pp.3,10,11 | matches | medium |
| [18] Son & Spivak | chiral anomaly theory | p.3, p.9 | matches | low |

Background, low priority, records match: [1]–[8], [11], [13]–[17], [19], [22]–[26], [28]–[34], [36]–[45], [47]–[55].

Incomplete citations: none found.

Relevant work not cited: dos Reis et al., New J. Phys. 18, 085006 (2016), arXiv:1606.03389, on current jetting producing apparent negative LMR [C-004].
