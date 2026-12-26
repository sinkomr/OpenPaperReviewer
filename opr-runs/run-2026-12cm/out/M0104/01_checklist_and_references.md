# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: sputter depth profiling by secondary-ion detection on an ion mill (items P-20 to P-23); grain-boundary diffusion analysis (P-24 to P-27); XRD peak-width analysis (P-28). Dropped: blinding/randomization (not meaningful here).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Sec. 2, 3.2.3 |
| P-3 | Do reported quantities carry defined uncertainties? | C-UNCERTAINTY | d0, D, Q |
| P-4 | Are uncertainties propagated? | C-UNCERTAINTY | Q, D0 |
| P-5 | Are depth, intensity and composition calibrations described? | C-UNCERTAINTY | Sec. 2 |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | SIMS |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. 3 |
| P-8 | Is every processing step described? | C-PROCESSING | Sec. 2.2 |
| P-9 | Is unprocessed data shown for headline results? | C-PROCESSING | Figs. 2–4 |
| P-10 | Do features survive other processing choices? | C-PROCESSING | tail fits |
| P-11 | Does evidence match claim size? | C-EVIDENCE | headline claims |
| P-12 | Is there a second independent line of evidence? | C-EVIDENCE | GB transport, D |
| P-13 | Do conclusions match results? | C-EVIDENCE | abstract, summary |
| P-14 | Are values within established limits? | C-EVIDENCE | D0, Q |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY | all |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY | Tables S1, S3–S6 |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 3, S10 |
| P-18 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 3, S9, S10 |
| P-19 | Are sample size, analysis choices and scatter stated and consistent? | C-STATISTICS | Tables S3–S5 |
| P-20 | Is depth resolution (ion mixing, roughness) small against reported depths? | ad hoc (unverified judgement) | Figs. 2, 3 |
| P-21 | Is profile broadening or redeposition from a surface oxide excluded? | ad hoc (unverified judgement) | baseline |
| P-22 | Are matrix effects on O yield addressed? | ad hoc (unverified judgement) | composition comparison |
| P-23 | Is the sputter rate established per layer and material? | ad hoc (unverified judgement) | depth axis |
| P-24 | Does the profile solution match the boundary condition and regime? | ad hoc; Mishin et al. 1997 (C-009, abstract) | Eq. (1) |
| P-25 | Is the fitted D independent of the fit window? | ad hoc (unverified judgement) | Figs. 4, S12 |
| P-26 | Is the fitted D independent of anneal time? | ad hoc (follows from Eq. (1)) | Tables S3–S5 |
| P-27 | Is the Harrison regime checked with numbers? | ad hoc; C-009 | Sec. 3.2.3 |
| P-28 | Is the XRD width converted to the dimension the argument needs? | ad hoc (unverified judgement) | Table S1 |

## Part B: Reference triage

Record check by Crossref bibliographic query and, for the reading list, by `verify_citations.py` (22 of 22 identifiers matched). No correction or retraction was reported for any record found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 41 Harrison 1961 | theoretical basis | 3.2.3 | matches | high |
| 16 Mishin 1997 | GB transport background/theory | Intro | matches | high |
| 9 Li 2022 (IUS) | support for O at grain boundaries | 3.2.2 | matches | high |
| 30 Li 2022 (APL) | surface oxide forms in air | 3.2.1 | matches | medium |
| 8 Rehm 2025 | Sc-related oxidation | Intro, 3.2.3 | matches | medium |
| 44 Sandu 2019 | Sc enrichment at boundaries | 3.2.3, Summary | matches | medium |
| 33 More-Chevalier 2020 | ScN oxide limits oxidation | 3.2.1 | matches | medium |
| 37 Yoshikawa 2016; 38 Stolyarchuk 2018 | polarity and reactivity | 3.2.2 | matches | medium |
| 40 Navickas 2017 | template dislocations accelerate O diffusion | 3.2.2 | matches | medium |
| 31 Barton 1975; 32 Pobedinskas 2012 | √t scaling | 3.2.1, Summary | matches | medium |
| 27 Moe 2023; 17 Wolff 2024 | MOCVD growth, single crystal | Intro, 2.1 | matches | medium |
| 39 Gallardo-Mödinger 2025 | Sc effect on oxidation | 3.2.2 | matches | medium |
| 10 Korbutowicz 2017 | self-limiting oxidation | Intro | matches | low |

Background, low priority, record found and matching: 1–7, 11, 13–15, 19–25, 28, 29, 34–36, 40, 42, 43, 45–51. Ref 18: the search returned a different conference paper; no identifier for the cited CS MANTECH paper, not checked. Refs 12, 26: not checked. Ref 35: Crossref returned the supplement DOI of the same work.

Citation-form notes: ref 31 as listed is a book review in Physics Bulletin of Crank's The Mathematics of Diffusion, not the book. Ref 32 is a paper on thickness-dependent residual stress in AlN and is also cited for the √t law and for an isotope-tracer proposal.

Placeholders or missing entries: none found. Relevant uncited work: none named (the SI cites De Souza and Martin on SIMS diffusion analysis).
