# Checklist and reference triage

## Part A: checklist

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1-3, 8 and the tables available? | C-AVAILABILITY | Data availability |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Secs. III, V; SI |
| P-3 | Are uncertainties given for measured and derived values? | C-UNCERTAINTY | Tables I, II; bound |
| P-4 | Are model assumptions carried into derived values? | C-UNCERTAINTY | sigma_twin, mu_twin |
| P-5 | Are calibrations described (geometry factors, EDS, STS)? | C-UNCERTAINTY | SI I, II |
| P-6 | Is there a comparison where the effect should be absent (twin-free film; parallel field)? | C-CONTROLS | Secs. III, V |
| P-7 | Are alternatives to each headline interpretation tested by measurement? | C-CONTROLS | Secs. III, V |
| P-8 | Is each processing step described and robust? | C-PROCESSING | STS fits; 13-14 T slope |
| P-9 | Are conclusions no stronger than the results? | C-EVIDENCE | Abstract, Sec. VI |
| P-10 | Is there more than one independent line of evidence per headline claim? | C-EVIDENCE | twin conduction |
| P-11 | Do tier-3 claims exclude ordinary explanations? | C-EVIDENCE | twin TSS, conduction |
| P-12 | Do any values exceed established limits? | C-EVIDENCE | n2D |
| P-13 | Same samples and values everywhere; figures match text? | C-CONSISTENCY | Figs. 1, 2; Tables |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY | mu, HLN, mu_twin |
| P-15 | Is the number of independent samples stated? | C-STATISTICS | twin density, films |
| P-16 | Are selections (representative images, fit windows) disclosed? | C-STATISTICS | Figs. 6, 8 |
| P-17 | Is the Hall analysis valid if more than one carrier type or channel is present? | ad hoc (magnetotransport), unverified judgement | Table II, Eq. 9 |
| P-18 | Does the HLN fit state channel number and exclude bulk WAL? Benchmark: Liao et al., doi:10.1038/ncomms16071; Steinberg et al., doi:10.1103/PhysRevB.84.233101 | ad hoc (WAL) | Sec. III |
| P-19 | Is STS band-edge and Dirac-point assignment resolvable at room temperature? | ad hoc (STS), unverified judgement | Fig. 1 |
| P-20 | Are DFT cell, relaxation and k-mesh adequate for a DOS at E_F? | ad hoc (DFT), unverified judgement | SI III |

Techniques: magnetotransport and WAL analysis, STS, HAADF-STEM/EDS, DFT, tight binding. Ad hoc items written for transport, WAL, STS and DFT; none for STEM or tight binding beyond the core cards. No core card dropped.

## Part B: reference triage

Records were checked with verify_citations.py (DOI). No notices were reported for those checked.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 16 Kim 2016 | support for twin carriers in Bi2Te3; benchmark for DFT density | Intro, Sec. V | matches | high |
| 23 Weyrich 2016 | benchmark for carrier concentrations | Sec. III | matches | high |
| 26 Liu 2016 | source of pp transport numbers | Table II | matches | high |
| 4 Zhang 2011 | background; band gap comparison | Intro, Sec. III | matches | medium |
| 27 Liao 2017 | p value and charge puddles | Sec. III | matches | medium |
| 29 Cha 2012 | alpha = 0.5 per channel | Sec. III | matches | medium |
| 30 Urkude 2017 | alpha = 0.5 per channel | Sec. III | DOI 10.1088/1361-648X/aa9918 as guessed by this review from the journal citation has no record; the paper prints no DOI, so the record is treated as not checked | medium |
| 31 Steinberg 2011 | surface-bulk coupling | Sec. III | matches | medium |
| 34 Shao 2018 | antimonene honeycomb structure | Sec. IV | matches | medium |
| 14 Ran 2009 | conduction via defects rarely considered | Intro | matches | low |

Background, low priority (records not all checked): 1-3, 5-13, 15, 17-22, 24, 25, 28, 32, 33, 35-37. Of these 15, 17, 19, 28, 35 and 37 were checked and match.

Incomplete citations: none found. The tight-binding and DFT citations are in the SI list.
Relevant uncited work: none named.
