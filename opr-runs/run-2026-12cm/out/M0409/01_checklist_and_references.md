# Checklist and reference triage

## Part A: Checklist

Core cards (all apply):

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis choices available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties that include extrapolation and model choice? | C-UNCERTAINTY | Table S2-S4, Fig. 7 |
| P-3 | Is calibration described (temperature, cell, DSC)? | C-UNCERTAINTY | Sec. 2 |
| P-4 | Is there a comparison that separates Phex from other causes (pure components, bias field)? | C-CONTROLS | Sec. 3.2-3.3 |
| P-5 | Are alternatives for headline interpretations tested by measurement? | C-CONTROLS | Sec. 3 |
| P-6 | Are fitting and extrapolation steps described and robust? | C-PROCESSING | Figs. 3, 6-9 |
| P-7 | Does each conclusion correspond to a result, no more strongly? | C-EVIDENCE | Abstract, Sec. 5 |
| P-8 | Do independent techniques support each headline claim? | C-EVIDENCE | whole paper |
| P-9 | Do text, tables and figures agree, and can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-10 | Do separate panels show different data? | C-CONSISTENCY | Figs. 3, S1, S16 |
| P-11 | Number of independent samples and exclusion rules? | C-STATISTICS | Sec. 2, Fig. 8 |

Ad hoc items (techniques: DSC, BDS, phase identification; POM has none):

| Id | Question | Source | Benchmark |
|---|---|---|---|
| P-12 | Is an Arrhenius or VFT extrapolation to 100 s checked against the data range, given model error on extrapolation? | ad hoc (BDS) | Mauro et al. 2009 [C-008] |
| P-13 | Where PH replaces α for Tg, is it treated as an approximation? | ad hoc (BDS) | Deptuch et al., arXiv:2604.13653 [C-004] |
| P-14 | Is the hexatic phase identified by structure (wide-angle X-ray sharpening)? | ad hoc (phase ID) | Deptuch et al., arXiv:2411.02060 [C-005] |
| P-15 | Are glass-transition steps shown enlarged or as derivative, with the construction and rate dependence? | ad hoc (DSC) | unverified judgement |
| P-16 | Are dielectric process assignments tested (bias field, geometry, pure compounds)? | ad hoc (BDS) | Kolek et al. 2020 used a bias field [C-007] |

No core-card item was dropped.

## Part B: Reference triage

Record check: the DOIs of the reference list were run through `verify_citations.py` (39 of 41 had a parsable DOI; all 39 matched; no notices reported). [10] and [25] have DOIs broken across lines and were not in that run; [25] was checked separately through OpenAlex and matches.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| [4] | theoretical basis for BOO phason | Sec. 1 | matches | high |
| [11] | support for Phex as BOO phason | Sec. 1, 3.2 | matches | high |
| [19] | comparison data for Eq. 6; earlier Phex | Sec. 1, 3.3 | matches | high |
| [35] | theory for MWS-conductivity link | Sec. 3.2 | matches | high |
| [15] | s-process Ea; MHPB(H)PBC behaviour | Sec. 1, 3.2, 3.3 | matches | medium |
| [20], [21] | comparison data for Eq. 6 | Sec. 3.3 | matches | medium |
| [22] | MHPOBC shows no separate Phex | Sec. 1, 3.3 | matches | medium |
| [16], [17], [18] | component behaviour, DFT barriers | Sec. 1, 3 | matches | medium |
| [25] | MHPOBC transition temperatures | Sec. 1 | matches | medium |
| [30] | MHPOBC compound | Sec. 2 | DOI matches; last author printed "P.-S. Weng", record gives Pao-Swu Cheng | medium |
| [9] | low-frequency shift in SmX* | Sec. 1 | DOI matches; journal printed "J. Chem. Phys. B", record gives J. Phys. Chem. B | low |

Background, low priority: [1]-[3], [5]-[8], [10], [12]-[14], [23], [24], [26]-[29], [31]-[34], [36]-[41] (record matches where checked).

Incomplete citations: [30] lacks a journal name. No "[ref]" placeholders. No uncited relevant work is named.
