# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: zero-loss filtered 4D-SCED; detection statistics on polar diffraction patterns (harmonics, GLRT, sector dark field, peak finding); injection benchmark. Ad hoc items are written for all three. Core-card items dropped: randomization or blinding of allocation (C-CONTROLS 2, no subjects; the analysis-choice part is kept under P-9) and instrument-independent confirmation is folded into P-3.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are raw data and code available for the main results and the replica checks? | C-AVAILABILITY | Data statement |
| P-2 | Do numbers agree across abstract, text, tables, captions and supplement, and can derived numbers be recomputed? | C-CONSISTENCY | Whole paper |
| P-3 | Is each headline claim supported by replicate areas or an independent line of evidence? | C-EVIDENCE | Tables 2, 3, S4 |
| P-4 | Do the conclusions claim no more than the results show? | C-EVIDENCE | Abstract, Conclusions |
| P-5 | Is there a null or control where the effect should be absent (reflection-free bands, unfiltered scan)? | C-CONTROLS | Methods, Tables 2, S9 |
| P-6 | Is every processing step described, and do results survive other choices (noise reference, ZB model, arc width)? | C-PROCESSING | Methods, Tables S3, S8 |
| P-7 | Do reported quantities carry uncertainties, including area-to-area variation? | C-UNCERTAINTY | Tables 2–4 |
| P-8 | Is the unit of replication stated (area, film, block)? | C-STATISTICS | Methods |
| P-9 | Are analysis choices (bands, thresholds, areas shown) disclosed, and were they tuned on the data tested? | C-STATISTICS | Methods |
| P-10 | Does pooling over neighbouring probe positions change the meaning of a detection fraction? | ad hoc, unverified judgement (spatial filtering enlarges point-like detections) | Eq. 2, Discussion |
| P-11 | Is the false-alarm rate calibrated in the band where detections are counted? | ad hoc, unverified judgement (detection theory) | Threshold rule, Table S9 |
| P-12 | Does an injection benchmark avoid favouring the method whose template generated the signal? | ad hoc, unverified judgement | Table 4, S3 |
| P-13 | Is the comparison method run as its source describes it? | ad hoc; benchmark: Wu et al. 2022 [C-003] | Reference methods |
| P-14 | Are inelastic-fraction and thickness numbers consistent with a measured mean free path? | ad hoc; benchmark: Chou & Libera 2003 [C-001] | Results |

## Part B: Reference triage

Record lookup by `verify_citations.py` (38 entries including Chen et al. 2024, split from a merged line): 36 match, 1 year difference (Mardia & Jupp, *Directional Statistics*, cited 2000, record 1999/2008; a book-series record), 1 without identifier (Kay 1998). No retraction or correction notice was reported. DECTRIS (2024) application note has no identifier.

| Ref (short) | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| Kraus et al. 2026 | specimens, critical dose, as-cast morphology, structure | Methods, Results, Discussion | matches | high |
| Wu et al. 2022 | 4D-SCED method; vDF comparator "as published" | Methods, Results | matches | high |
| Chou & Libera 2003 | mean free path used for thickness | Introduction, Results | matches | high |
| DECTRIS 2024 | multiplicity 1.51 behind the noise-factor argument | Methods, Discussion | not checked | high |
| Houben et al. 2025 | support for the benefit of filtering | Introduction | matches | medium |
| Savitzky et al. 2021 | peak-finding comparator | Methods | matches | medium |

Background, low priority, record as above: Balhorn 2022, Beyer 2020, Bustillo 2021, Chaney 2022, Chen 2024, DeLongchamp 2025, Egerton 2011, Fatermans 2019, Goodman 2015, Kahl 2019, Kamijo 2026, Kay 1998, Khaykelson 2026, Köntges 2020, Kuei 2021, Leijten 2017, Li 2021, Liu 2013, Marchese 2026, Mardia 2000 (year), Ophus 2019, Ophus 2022, Panova 2016, Panova 2019, Pfannmöller 2015, Robert 2022, Sigworth 2004, Steinberger 2026, Treacy 2005, Tsarfati 2025, Wochner 2009, Wu 2023, You 2026, Zhu 2022.

Incomplete citations: none seen. Uncited relevant work: none named.
