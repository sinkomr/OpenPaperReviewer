# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: cryogenic handling and transfer; cryo-PFIB lift-out; laser-pulsed APT (ranging, reconstruction). Ad hoc items were written for cryo handling and APT.

| Id | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are raw APT data and ranging files available? | C-AVAILABILITY | Data statement |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Methods |
| P-3 | Do compositions and counts carry uncertainties? | C-UNCERTAINTY | Fig. 7, 9, S7 |
| P-4 | Is mass calibration and reconstruction calibration described? | C-UNCERTAINTY | Methods |
| P-5 | Is there a matched control for each specimen? | C-CONTROLS | Fig. S6 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Fig. 7, 9 |
| P-7 | Are processing steps and parameters given? | C-PROCESSING | Fig. 6-9 |
| P-8 | Is the evidence proportionate to each claim? | C-EVIDENCE | Abstract, Conclusion |
| P-9 | Does more than one technique support each headline? | C-EVIDENCE | all |
| P-10 | Are samples and values the same everywhere? | C-CONSISTENCY | all |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Fig. 7, 9 |
| P-12 | Is the number of specimens and attempts stated? | C-STATISTICS | all |
| P-13 | Is the frozen specimen protected from air and frost, and checked for ice? | ad hoc (cryo). Benchmark: Mulcahy et al. 2025, C-003, which notes frost build-up in cold-block freezing | Sec. 3.1 |
| P-14 | Are peak assignments checked against overlaps and isotope ratios? | ad hoc (APT). Benchmark: isotope abundances; unverified judgement | Table S1, Fig. 9a |
| P-15 | Is the frozen-electrolyte composition compared with the expected stoichiometry? | ad hoc (cryo-APT). Benchmark: Kim et al., C-001 | Fig. S7 |
| P-16 | Is Li migration under the field addressed? | ad hoc (APT of Li). Benchmark: Johansen et al. 2024, C-007 | Sec. 3.1 |
| P-17 | Is the origin of coating, weld and redeposited metals distinguished from the sample? | ad hoc (FIB-APT). Unverified judgement | Fig. 7, 9 |

Dropped core-card items: randomisation and blinding, significance thresholds, values beyond established limits (no such value is claimed), repeated-data scatter (no error bars or replicate traces).

## Part B: Reference triage

Records were looked up at Crossref by title; DOIs found were checked with `verify_citations.py`. All records located exist. Two differ only in year (26: cited 2012, record 2011; 60: cited 2023, record 2022). No retraction or correction was reported by the lookup. References 9, 22 and 52 were checked by a title search.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 4 | basis of the freezing and FIB workflow; support for "artefacts minimal" | p. 3, 5, 6, 10 | matches | none found | high |
| 6 | support for air-exposure statement | p. 2, 6 | matches | none found | high |
| 33 | support for "<2 min" statement | p. 6 | matches | none found | high |
| 53 | source for CxHyOz assignments | p. 15 | matches | none found | high |
| 39 | basis of Cr attachment and fill-in | p. 10, 13 | matches | none found | medium |
| 40 | basis of metallic coating | p. 10 | matches | none found | medium |
| 48 | Cr coating, Li migration | p. 13 | matches | none found | medium |
| 20 | sequential arrangement preferred | p. 4 | matches | none found | medium |
| 57 | edge plating mechanism | p. 18 | matches | none found | medium |
| 19, 21, 25, 50, 51 | method or mechanism support | p. 4, 13, 18 | matches | none found | low |

Background, low priority: 1-3, 5, 7-18, 22-24, 26-32, 34-38, 41-47, 49, 52, 54-56, 58-61; no record problems beyond the years above.

Incomplete citations: none found. Reference 16 lacks page numbers and reference 3 gives "N/A-N/A" for pages.

Relevant work not cited: S.-H. Kim et al., "Understanding the degradation of a model Si-anode in Li-ion battery at the atomic-scale", arXiv:2207.08154 (C-001). It reports cryo-APT of frozen LiPF6 carbonate electrolyte, including Li segregation on freezing, and is the natural reference spectrum and composition for the wetted-electrode test.
