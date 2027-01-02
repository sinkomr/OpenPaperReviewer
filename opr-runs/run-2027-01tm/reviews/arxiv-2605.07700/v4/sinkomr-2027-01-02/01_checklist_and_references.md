# Checklist and references

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Dropped: randomisation and blinding (C-CONTROLS 2) as a separate item.

Techniques: STM topography, submonolayer deposition with coverage calibration, LEED, AES. Ad hoc items written for STM and coverage calibration.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Do heights, periods and coverages carry uncertainties? | C-UNCERTAINTY | Figs. 1–3 |
| P-3 | Are lateral and coverage calibrations described and carried through? | C-UNCERTAINTY | Sec. II |
| P-4 | Is there a control that separates the claimed causes (temperature, rate)? | C-CONTROLS | Fig. 3 |
| P-5 | Are ordinary alternatives tested for each headline interpretation? | C-CONTROLS | Secs. III, IV |
| P-6 | Is processing described, and raw data shown for key results? | C-PROCESSING | Figs. 1(c), 2(e,f), 3 |
| P-7 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, Sec. IV |
| P-8 | Is there a second line of evidence for headline claims? | C-EVIDENCE | Sec. IV |
| P-9 | Do text, labels, numbers and figures agree? | C-CONSISTENCY | whole paper |
| P-10 | Are numbers of preparations, islands and defects stated? | C-STATISTICS | whole paper |
| P-11 | Does each atomic-resolution period agree with the known substrate constant a = 0.426 nm? Benchmark C-001. | ad hoc (STM) | Figs. 1(g), 3(e) |
| P-12 | Is the coverage scale checked against the imaged covered area? Benchmark C-004, which calibrates coverage from STM images. | ad hoc (coverage) | Sec. II, Fig. 3 |
| P-13 | Are defect species assigned by registry, bias dependence and calculation? Benchmark C-001. | ad hoc (STM) | Fig. 1(d,e) |
| P-14 | Is apparent height treated as bias dependent when compared between systems? Benchmark C-004. | ad hoc (STM) | Fig. 3(l–n) |

## Part B: Reference triage

Records checked with verify_citations.py using identifiers supplied by the reviewer (the paper gives few). "matches" means the Crossref record for that identifier agrees with the paper's entry.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 10 | sole support: first β-bismuthene | Sec. I | matches | none | high |
| 47 | defect species and bias dependence; lattice | Sec. III | matches | none | high |
| 22–26 | Bi on Bi2Te3 | Sec. I, III | 22–25 match; 26 not checked | none found | medium |
| 27, 28 | Bi on Bi2Se3; literature heights | Sec. I, III | 27 matches; 28 matches doi:10.1063/1.4931390 | none | high |
| 25, 32 | comparison: triangles on Bi2Te3/Bi2Se3 | Sec. III | match | none | high |
| 55–57 | freestanding BL height 0.39 nm | Sec. III | 55, 56 match; 57 not checked (record not found by title search) | none | medium |
| 5 | prediction of β-bismuthene | Sec. I | matches | none | medium |
| 37 | proximity effects | Sec. I | matches | none | medium |
| 30 | Bi on Bi2Te2Se | Sec. I | matches | none | medium |
| 2 | topology of Bi | Sec. I | matches | two corrections on the record (doi:10.1038/s41567-018-0308-4, doi:10.1038/s41567-020-0902-0); no claim rests on it alone | low |

Background, low priority: 1, 3, 4, 6, 7, 9, 11, 12, 14, 15, 18, 19, 33, 58, 59 (records match); 8, 13, 16, 17, 20, 21, 29, 31, 34–36, 38–46, 48–54, 60 (not checked).

Incomplete citations: [39] has a placeholder URL. [5] and [9] are printed without full page data.

Relevant work not cited: a conference abstract on Bi(111) bilayers grown on Sb2Te3 (C-013) appeared in web search results. It could not be opened, so nothing rests on it.
