# 01 Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: bright-field 4D-UEM bend-contour analysis; guided-wave dispersion and FDTD; spatial decay-length fitting. All seven core cards apply.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p23 |
| P-2 | Do headline quantities carry complete uncertainties, including between-scan spread? | C-UNCERTAINTY | Table 1, Fig. 2, Fig. 4 |
| P-3 | Is there a control where the effect should be absent (uniform region, no step)? | C-CONTROLS | Figs. 2–4 |
| P-4 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS | Results, Discussion |
| P-5 | Is every processing step described and shown not to create the features? | C-PROCESSING | S1, S3 |
| P-6 | Do results survive reasonable processing and fit-range choices? | C-PROCESSING | Table S2, Fig. S1C, Fig. S7 |
| P-7 | Does evidence match the size of each tier-3 claim, with independent lines? | C-EVIDENCE | abstract |
| P-8 | Do values agree between text, tables, figures and supplement? | C-CONSISTENCY | all |
| P-9 | What is the unit of replication (steps, specimens, scans)? | C-STATISTICS | Table S1 |
| P-10 | Were exclusions and analysis choices fixed or disclosed? | C-STATISTICS | 125 nm cut, SNR thresholds, ROI |
| P-11 | Is the mapping from contour intensity to displacement and frequency checked against dynamical diffraction and specimen bending? Benchmark: Du & Flannigan 2020 [C-018]; Feist et al. 2018 [C-017] | ad hoc | Fig. S3 |
| P-12 | Do the observed (k, f) points and packet speeds lie on the dispersion branches used to explain them, and does the forward simulation place power there? Benchmark: dispersion theory, checked here by an independent solve; unverified judgement | ad hoc | Fig. 3, Fig. S6 |
| P-13 | Is the FDTD verified on a case with a known answer (unstepped lossless plate), and is the plotted Q the same quantity as the measured one? Benchmark: Virieux 1986 [C-019] for the scheme; the comparison test is unverified judgement | ad hoc | Fig. 5, S5 |
| P-14 | Are uncertainties on spatially correlated decay lengths robust to block length and fit model? Benchmark: Künsch 1989 [C-020] | ad hoc | Fig. 4 |
| P-15 | Does a static elasticity decay length apply to the spatial profile of a GHz dynamic mode frequency? Unverified judgement | ad hoc | Eq. 2, S2 |

## Part B: Reference triage

Records were checked with `verify_citations.py` using identifiers found for the references (the paper prints none). "matches" means authors, year and title agree.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 7 | losses in suspended cavities; guided-wave loss | p2, p16 | matches | none | medium |
| 10 | all elastic constants | p4, p9, p11, Methods | matches | none | high |
| 16 | Q 55–150 benchmark; standard 1D prediction | p2, p6, p15 | matches | none | high |
| 17 | sheet speed, guided-wave losses | p9, p16 | matches | none | high |
| 18 | optical pump-probe statement | p2 | matches | none | medium |
| 19 | all-optical Q benchmark | p2, p6 | matches | none | high |
| 20 | thickness; earlier step softening; dilation | throughout | matches | none | high |
| 22 | prior waves, 7.8 km/s | p8, p9 | matches | none | high |
| 24 | step scattering into guided waves | p2 | matches | none | medium |
| 31, 39 | sliding stress and barrier | p16 | matches | none | medium |
| 34–36 | Saint-Venant strip theory | p11, S2 | match | none | medium |
| 43 | basis of 4D-UEM; prior step-launched wavefronts | p3, p17 | matches | none | high |
| 50 | vibrational EELS edge states | p3 | matches | none | medium |
| 51 | prior UEM with passive steps | p3, p8, p15 | matches | none | medium |

Background, low priority: refs. 1–6, 8, 9, 11–15, 21, 23, 25–30, 32, 33, 35, 37, 38, 40–42, 44–49, 52, 53. All records with identifiers match. Ref. 3 and ref. 32 each carry a published correction (doi:10.1038/s41467-019-12471-4; doi:10.1038/s41563-019-0578-y); no claim rests on either. Supplementary refs. 54–58: not checked.

Placeholder citations in the text: none found.

Relevant work not cited as such: Cremons et al. 2016 is cited (ref. 43) but not for its report of wavetrains nucleating at step edges [C-003], which bears on the novelty sentences.
