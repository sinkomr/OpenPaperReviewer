# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: magnetometry (M-H loops, ZFC/FC), XPS with depth profiling and overlayer thickness, magnetic dead-layer analysis. Ad hoc items are written for these three. XRD, XRR and TEM are supporting and are covered by the core cards.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and in what form? | C-AVAILABILITY | Declarations |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Secs. 2, 3.1.3, 3.2 |
| P-3 | Does each quantity have one value in abstract, text, tables, figures and captions? | C-CONSISTENCY | all |
| P-4 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY | delta, inactive thickness, interpolations, ratios |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY | Figs. 4-11 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 6, 9 |
| P-7 | Is there a comparison in which the claimed effect should be absent (capped or unoxidized film)? | C-CONTROLS | oxide claims |
| P-8 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | pinning, two-step, exchange bias |
| P-9 | For tier-3 claims, is the evidence strong enough? (no tier-3 claim was identified) | C-EVIDENCE | - |
| P-10 | Do independent kinds of measurement support each headline? | C-EVIDENCE | layer-resolved claims |
| P-11 | Are conclusions no stronger than the results? | C-EVIDENCE | Abstract, Sec. 4 |
| P-12 | Is each processing step described and the raw data shown? | C-PROCESSING | loops, derivatives, XPS fit |
| P-13 | Do the features survive reasonable changes of processing? | C-PROCESSING | loop shift, XPS ratio |
| P-14 | Is the number of independent samples stated? | C-STATISTICS | all |
| P-15 | Are effect sizes given with uncertainties? | C-STATISTICS | shift, delta, D |
| P-16 | Does the scatter fit the measurement? | C-STATISTICS | loops, ZFC, XPS |
| P-17 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY | Table 1, delta, tox |
| P-18 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY | tox, delta, layer thicknesses |
| P-19 | Are instrument offsets (magnet remanence, field calibration) measured? | C-UNCERTAINTY | loop shift |
| P-20 | XPS: are components fitted with area-consistent doublets, a stated background and references for the line positions? | ad hoc (benchmark: Biesinger et al. 2011, C-002; not opened, so unverified judgement) | Fig. 5b |
| P-21 | XPS overlayer thickness: is the intensity ratio an area ratio with density and IMFP corrections, under a uniform-overlayer model? | ad hoc (benchmark: Strohmeier 1990, C-003; abstract read) | Sec. 3.1.3 |
| P-22 | Exchange bias: is the loop shift set by a field-cooling protocol, with sign reversal on reversing the cooling field? | ad hoc (benchmark: Radu and Zabel review, C-004) | Sec. 3.2.3 |
| P-23 | Exchange bias: does the shift sign agree with the magnetic state during cooling? | ad hoc (benchmark: C-004, C-005) | Sec. 3.2.3 |
| P-24 | ZFC without a field: is the remanent state before cooling controlled and reported? | ad hoc (benchmark: Bufaiçal and Bittar review, C-006) | Figs. 6, 9, 11 |
| P-25 | Dead-layer analysis: is the fitted equation consistent with the stated geometry (number of layers and interfaces, normalization volume) and do its residuals fit the data? | ad hoc (unverified judgement: algebraic consistency) | Sec. 3.2.1 |

No core card was dropped. The statistics card applies to a one-sample-per-thickness series.

## Part B: Reference triage

Record checks used Crossref lookups and `verify_citations.py` (70 matches, 1 mismatch that is only the accent in "Santamaría" for ref. 1). Refs. 36 and 37 are ICDD cards (no DOI; year field printed empty). Ref. 51 (1962) has no DOI record: not checked. Ref. 17 lacks volume and pages. Ref. 24 carries a correction notice (doi:10.1063/5.0054656); it supports only background.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 46 Strohmeier 1990 | basis of the oxide thickness (headline number) | Sec. 3.1.3 | matches | none found | high |
| 47 Tanuma et al. 2011 | IMFP, source of a number | Sec. 3.1.3 | matches | none | high |
| 48 Biesinger et al. 2011 | Co2+ and CoO assignment | Sec. 3.1.3 | matches | none | high |
| 59 Nogués and Schuller 1999 | basis for pinning, 1/t scaling, blocking | Secs. 3.2.2, 3.2.3 | matches | none | high |
| 70 Wang et al. 2011 | remanence sets bias direction | Sec. 3.2.3 | matches | none | high |
| 71 Bufaiçal and Bittar 2024 | same | Sec. 3.2.3 | matches | none | high |
| 75 Ambrose and Chien 1996 | reduced blocking temperature of thin CoO | Sec. 3.2.3 | matches | none | high |
| 14 Singh and Kumar 2022 | dead-layer model, Eq. (2) | Sec. 3.2.1 | matches | none | medium |
| 33 Parkin 1991 | Ir coupling range | Secs. 1, 3.2 | matches | none | medium |
| 45 Herzer 1990 | exchange length argument | Secs. 3.1.2, 3.2.2 | matches | none | medium |
| 52 Zhang and Willis 2001 | reduced Curie temperature | Sec. 3.2.1 | matches | none | medium |
| 53 Sharma et al. 2007 | M0 and volume interpretation | Sec. 3.2.1 | matches | none | medium |
| 65 Mamiya 2005; 66 Bruvera 2015 | derivative definition of Tsw | Eq. (3) | match | none | medium |
| 76 Demirci et al. 2011 | 1/t scaling | Sec. 3.2.3 | matches (year 2011 online, 2012 issue) | none | medium |
| 77 Skumryev 2003 | clusters biased by CoO | Sec. 3.2.3 | matches | none | medium |
| 8, 9, 57 | XRR relation, ZFC protocol, HC formula | Secs. 3.1.1, 3.2 | 9, 57 match; 8 not checked | none | medium |
| 20 Roy et al. 2023 | Co-Si intermixing | Secs. 1, 3.1 | matches | none | low |

Background, low priority (records checked, match unless noted): 1-7, 10-13, 15-19, 21-32, 34, 35, 38-44, 49-51, 54-56, 58, 60-64, 67-69, 72-74. (Ref. 17 incomplete; ref. 24 has a correction; refs. 38 and 51 not checked; ref. 43 was matched in Phase 7.) Ref. 44 is cited for the lognormal fit and its record is a study of Ni on GeSn; ref. 50 (cited for the ZFC/FCW protocol) is a study of Co-doped ZnS nanoparticles.

### Incomplete or placeholder citations

Refs. 36 and 37 print "()" for the year; ref. 17 has no volume or pages. No "[ref]" placeholder was found in the extracted text.

### Relevant work not cited

- F. Radu et al., "Interfacial domain formation during magnetization reversal in exchange biased CoO/Co bilayers" (C-005): air-oxidized CoO on sputtered Co, exchange bias with blocking near 186 K, inverse Co-thickness scaling, and a small positive shift just below blocking. A reader would expect it because it is the closest prior case to a native oxide on a sputtered Co film.
