# Checklist and reference triage

## Part A: Checklist
Techniques with ad hoc items: HR-TEM/STEM misfit-dislocation analysis and moiré analysis.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available, with an identifier? | C-AVAILABILITY | p. 9 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | p. 3–4, Tab. 1–2 |
| P-3 | Does each quantity carry an uncertainty? | C-UNCERTAINTY | Tab. 1–2 |
| P-4 | Are uncertainties propagated into distances and strains? | C-UNCERTAINTY | Tab. 1–2 |
| P-5 | Is image scale calibration described? | C-UNCERTAINTY | Fig. 2–5 |
| P-6 | Is there a reference measurement (unstrained core or shell region, known spacing)? | C-CONTROLS | Fig. 2 |
| P-7 | Are alternatives to misfit dislocations and misfit moiré (rotation moiré, thickness or bending contrast, GPA artefacts) tested? | C-CONTROLS | Fig. 2–5 |
| P-8 | Are image processing steps described and raw images shown? | C-PROCESSING | Fig. 2–4 |
| P-9 | Does each conclusion match a result in the body? | C-EVIDENCE | Sec. 4 |
| P-10 | Is there more than one independent line of evidence for strain? | C-EVIDENCE | Sec. 3 |
| P-11 | Are sample compositions and values the same everywhere? | C-CONSISTENCY | all |
| P-12 | Can tabulated values be recomputed from the stated inputs and equations? | C-CONSISTENCY | Tab. 1–2 |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Fig. 1–5 |
| P-14 | Is the number of wires and dislocations stated? | C-STATISTICS | Sec. 3 |
| P-15 | Are the lattice planes paired in each mismatch the pair that lies in the interface along the stated direction? | ad hoc; benchmark ref. 12 (Dad et al. 2024) | Tab. 1–2 |
| P-16 | Do moiré spacings follow d1·d2/\|d1−d2\| with consistent units? | ad hoc; benchmark Haapamaki et al., arXiv:1111.7259 | p. 7, Tab. 1–2 |
| P-17 | Are reference lattice constants for wz GaAs and the shell stated? | ad hoc; benchmark Jacobsson et al. 2015 | Tab. 1–2 |
| P-18 | Is strain defined against a stated relaxed reference? | ad hoc; benchmark ref. 12 | Tab. 1–2 |

Dropped: core items on expectation protection and statistical thresholds (no statistical test or group comparison), and separate-data duplication beyond P-13 (no panels presented as separate measurements look identical).

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 12 Dad 2024 | source of mismatch range, growth method | p. 2, 3 | matches | none found | high |
| 7 Hsieh 2012 | cited for an observation | p. 2 | matches | correction (doi:10.1038/ncomms2844) | medium |
| 13 Liu 2021 | "surpasses thin films" | p. 2 | matches | none found | medium |
| 14 Pollard 1992 | same | p. 2 | matches (10.1063/1.350421) | none found | medium |
| 15 Sulich 2022 | same | p. 2 | matches (10.1039/d1tc05733b) | none found | medium |
| 5/37 Zeljkovic 2015 | strain affects topology | p. 2–3 | matches | none found | low |
| 38 Hÿtch 1998 | GPA method | p. 4 | matches | none found | low |

Background, low priority, record matches: 1, 2, 4, 9, 10, 11 (10.1186/s11671-015-1097-7). Ref. 8 matches and carries a correction (doi:10.1038/ncomms12505). Not checked (no identifier in the list, background): 3, 6, 16–36 (except those above), 39, 40.

## Citation problems and omissions
- Refs. 5 and 37 are the same paper.
- Tanaka et al., Nature Physics 8, 800 (2012) reports the observation on SnTe(001) that the text attributes to ref. 7.
- Reference 12 gives the lattice constants, plane pairings and expected dislocation spacings for the same system; the paper cites it but does not compare its tables with it.
