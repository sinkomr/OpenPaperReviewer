# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: magnetometry with Brillouin-function fitting; angle- and field-dependent magnetotransport; phenomenological spin-disorder modelling; single-crystal XRD. Ad hoc items written for the first three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available in a repository? | C-AVAILABILITY 1 | p. 9 |
| P-2 | Is the analysis described enough to redo? | C-AVAILABILITY 2 | pp. 4, 7, 15 |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY 2 | Figs. 2, 3, S3 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-6 | Separate measurements, separate data? | C-CONSISTENCY 4 | Figs. 3b, S3e |
| P-7 | Control where the effect should be absent? | C-CONTROLS 1 | Fig. 3 |
| P-8 | Ordinary alternatives tested by measurement? | C-CONTROLS 3 | pp. 6-9 |
| P-9 | Evidence in proportion for tier-3 claims? | C-EVIDENCE 1 | abstract |
| P-10 | Independent lines of evidence? | C-EVIDENCE 2 | pp. 6-9 |
| P-11 | Conclusions matched to results? | C-EVIDENCE 3 | abstract, summary |
| P-12 | Processing steps described and robust? | C-PROCESSING 1, 3 | Figs. 2b, 3, S3 |
| P-13 | Number of samples stated? | C-STATISTICS 1 | p. 3 |
| P-14 | Scatter and fit residuals consistent with the data? | C-STATISTICS 4 | Figs. 2, S3 |
| P-15 | Uncertainties stated and carried through? | C-UNCERTAINTY 1, 2 | g, r_AMR, f, alpha |
| P-16 | Calibration described? | C-UNCERTAINTY 3 | p. 3 |
| P-17 | Is MR compared with magnetization (does rho depend on M alone for both field directions)? | ad hoc, transport modelling; benchmark Yosida 1957 (MR approximately proportional to M^2), C-001 | Figs. 2, 3b, S3 |
| P-18 | Is the spin-disorder term's temperature dependence that of the cited theory (constant in the paramagnetic regime)? | ad hoc, transport modelling; benchmark Wysocki et al. 2009, C-002 | Eq. (2) |
| P-19 | Is negative longitudinal MR checked against current-distribution artefacts (contact geometry)? | ad hoc, magnetotransport; benchmark dos Reis et al. 2016, C-003 | p. 6 |
| P-20 | Is the dopant content measured and an impurity phase excluded? | ad hoc, magnetometry; unverified judgement | p. 3 |

No core card was dropped. C-CONTROLS 2 (blinding, randomization) is not applicable to this kind of measurement.

## B. Reference triage

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 32 Yosida 1957 | theoretical basis of Eq. (2) | p. 6 | matches | high |
| 33 Wysocki 2009 | theoretical basis of Eq. (2) | p. 6 | matches | high |
| 36 Ishio 1999 | number (~68%) | p. 9 | matches | high |
| 35 Genish 2004 | comparison (1.5%) | p. 9 | matches | high |
| 13 Yang 2021 | comparison (EuTe2) | pp. 1, 9 | matches | medium |
| 34 McGuire 1975 | comparison (0.2-2%) | p. 9 | matches | medium |
| 7 Baxter 2002, 8 Wang 2005, 9 Rushforth 2007 | comparison, (Ga,Mn)As | pp. 1, 9 | matches | medium |
| 10 Foygel 2007 | support for "large AMR reported" | pp. 1, 9 | matches | medium |
| 4 Katsumoto 1998 | support for "large AMR reported" | p. 1 | script lookup failed on the SICI characters; Crossref (encoded DOI) and OpenAlex return the matching record | medium |
| 23 Inohara 2017 | consistency of undoped rho(T) | p. 5 | matches | medium |

Background, low priority: 1, 2, 3, 5, 6, 11, 12, 14-22, 24-31. Record check by scripts/verify_citations.py: 2, 3, 5, 6, 11, 12, 15, 16, 18, 21, 24-29, 31 match; 19 and 30 lookup failed (HTTP 429); 1, 14, 17, 20, 22 not checked (no DOI obtained). No notices reported.

Incomplete or placeholder citations: none. Relevant work not cited: none that can be named with confidence.
