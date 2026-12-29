# Checklist and reference triage

## A. Checklist

Techniques: PFM imaging and switching spectroscopy; bipolar P–E loops and J–E curves; PUND; domain-size scaling analysis. Ad hoc items are written for PFM, electrical polarization measurement and scaling.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and, if used, code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Fig. 1i, Fig. 2, Fig. 3 |
| P-3 | Do quantities carry uncertainties, propagated? | C-UNCERTAINTY | all |
| P-4 | Are instruments calibrated and described? | C-UNCERTAINTY | PFM, electrical |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | PFM, P–E, PUND |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | all headline |
| P-7 | Are unprocessed data shown and processing robust? | C-PROCESSING | Fig. 1–3 |
| P-8 | Do independent methods support headline claims? | C-EVIDENCE | all headline |
| P-9 | Do abstract and conclusions match results? | C-EVIDENCE | abstract, p.10 |
| P-10 | Does any value exceed established limits? | C-EVIDENCE | Fig. 2, 3 |
| P-11 | Are samples and values consistent throughout? | C-CONSISTENCY | whole paper |
| P-12 | Can quoted numbers be recomputed? | C-CONSISTENCY | Fig. 1i, 3 |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Fig. 1–3 |
| P-14 | Do separate panels show separate data? | C-CONSISTENCY | Fig. 2, 3 |
| P-15 | Is the number of independent samples stated? | C-STATISTICS | Fig. 1i, 3c |
| P-16 | Is scatter consistent with the error bars; choices disclosed? | C-STATISTICS | Fig. 1i |
| P-17 | Are PFM contrasts separated from electrostatic and background signals? Benchmark: Balke et al., ACS Nano 9, 6484 (2015), doi:10.1021/acsnano.5b02227; Vasudevan et al., Appl. Phys. Rev. 4, 021302 (2017), doi:10.1063/1.4979015 | ad hoc | Fig. 1 |
| P-18 | Is local switching shown with phase reversal and writing, not only loops? Benchmark: as P-17 | ad hoc | S3, F-02 |
| P-19 | Is switching charge separated from conduction and capacitance, and compared with 2Ps? Benchmark: the measured Ps of CIPS, doi:10.1007/s11467-020-0986-0 (review) | ad hoc | Fig. 2, 3 |
| P-20 | Is the scaling exponent tested against the alternative value over the thickness range? Benchmark: Catalan et al., Phys. Rev. Lett. 100, 027602 (2008), doi:10.1103/PhysRevLett.100.027602 | ad hoc | Fig. 1i |

C-CONTROLS item 2 (blinding and randomization) is dropped as not applicable.

## B. Reference triage

Record checks were run with verify_citations.py on 41 references with DOIs.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 6 Liu 2016 | prior CIPS thickness and PFM work | p.4 | matches | none found | high |
| 28 Chen 2019 | comparison for exponent | p.6 | matches | none found | high |
| 29 Zhou 2021 review | comparison for exponent | p.6 | matches | none found | high |
| 30 Catalan 2008 | basis for fractal-wall mechanism | p.6 | matches | none found | high |
| 20 Brehm 2020 | IPS segregation | p.4 | matches | none found | medium |
| 37 Jiang 2024 | Cu+ mechanism, J–E | p.7, p.9 | matches | none found | high |
| 38 Zhou 2023 | intralayer Cu+ motion | p.7 | matches once the line break in the printed DOI is removed | none found | medium |
| 40 Ming 2025 | field-enabled interlayer sites | p.7 | matches | none found | medium |
| 41 Zhang 2023 | frequency dependence of J–E | p.9 | matches (record lists no authors) | none found | medium |
| 43 Zhou 2020 | PUND basis | p.9, p.10 | matches | none found | medium |
| 16 Chyasnavichyus 2016 | substrate effects | p.3 | matches | none found | medium |
| 26, 27 Kittel; Mitsui–Furuichi | LLK theory | p.6 | matches | none found | low (textbook) |

Background, low priority (records match, no notices seen): 1–5, 7–12, 14, 15, 17–19, 21–23, 31–36, 39, 42. Ref 13: the printed year 2023 differs from the registry's 2022 (online date; the issue is 2023). Refs 24 and 25 have no identifier and were not checked.

Placeholder citations: none. Citations that do not fit their sentence: refs 3 (In2Se3 prediction) and 8 (ZrI2) are cited on p.2 for the statement that ferroelectricity in CIPS arises from Cu+ ions; this is judged from titles only.

Uncited work a reader would expect: the PFM artefact literature (the two P-17 benchmarks), since the paper raises artefacts itself on p.2–3.
