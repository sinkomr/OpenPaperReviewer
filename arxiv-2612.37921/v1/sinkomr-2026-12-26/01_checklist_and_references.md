# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: MTPS, LFA on a porous solid, density/porosity, SEM/TEM, CT, SAXS/XRD. Ad hoc items written for SEM/TEM, CT, SAXS, MTPS and LFA. No core card was dropped; no user concern. C-PROCESSING applies.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Fig. 4 and the CT results available? | C-AVAILABILITY | Data statement |
| P-2 | Is the analysis (in-house CT scripts, LFA fit settings) available or described fully? | C-AVAILABILITY | Experimental, SI |
| P-3 | Is there a reference in which the claimed effect should be absent (pure hectorite; EPS), and is it shown? | C-CONTROLS | p. 12; p. 5 |
| P-4 | Were allocation, blinding or a fixed analysis plan used or stated? | C-CONTROLS | whole paper |
| P-5 | Are ordinary alternatives (calibration offset, radiation, Knudsen effect, density error) tested by measurement? | C-CONTROLS | p. 13-15 |
| P-6 | Is the evidence for below-gas conductivity strong enough to exclude ordinary explanations? | C-EVIDENCE | Figs. 4b, 4c |
| P-7 | Does more than one independent method support each headline claim? | C-EVIDENCE | Figs. 1-4 |
| P-8 | Does each abstract and conclusion statement match a result, no more strongly? | C-EVIDENCE | Abstract; Conclusion |
| P-9 | Do values beyond physical limits get acknowledged and accounted for? | C-EVIDENCE | Fig. 4; p. 14 |
| P-10 | Are samples and values the same in text, figures and SI, and do derived numbers and figure descriptions agree? | C-CONSISTENCY | Fig. 4; S2; S13 |
| P-11 | Is the number of independent samples and repeats stated for each result? | C-STATISTICS | Fig. 4 caption; S2 |
| P-12 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | Fig. 4; p. 13 |
| P-13 | Do k values have an uncertainty budget including density, cp, thickness and calibration? | C-UNCERTAINTY | p. 5-6; Fig. 4 |
| P-14 | Are processing steps (LFA penetration model, segmentation, smoothing) described and robust, with raw data such as detector signals shown? | C-PROCESSING | p. 5-6; SI |
| P-15 | Are wall-thickness sampling and coating correction stated? | ad hoc (TEM/SEM) | p. 4-5; Fig. S2 |
| P-16 | Are resolution and segmentation threshold sensitivity reported? | ad hoc (CT) | SI |
| P-17 | Is orientation quantified by an order parameter or width for each composition? | ad hoc (SAXS) | Figs. S8-S11 |
| P-18 | Is the method checked on a certified reference of similar low conductivity, with the result reported? (benchmark ASTM D7984 [C-009], not opened: unverified judgement) | ad hoc (MTPS) | p. 5 |
| P-19 | Are gas, solid and radiation contributions separated and consistent with each other and with a Knudsen estimate? [C-001] | ad hoc (LFA on porous solids) | Fig. 4c; p. 14 |

## Part B: Reference triage

Record check of the 44 entries with a DOI (scripts/verify_citations.py): 42 matched; 2 reported first-author mismatches (44, 45) that come from the text extraction of the 'ff' ligature (the page image reads Cuffe and Jaffe), so both match. Reference [13] has no listed problem. Notice found: [2] (Hasanzadeh et al.) has an erratum, doi:10.1016/j.tsep.2024.102979 [C-010]; it is background and no claim rests on it. No retraction or expression of concern found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 8 | comparison | intro, p. 14 | matches | medium |
| 10 | comparison; anisotropy background | intro, p. 14 | matches | medium |
| 22 | comparison | intro, p. 14 | matches | low |
| 25 | prior stacks, composition choice, cp, d-spacing | p. 4, 6, 11, 12, S5 | matches | high |
| 26 | wall conductivity, cp | p. 6, 14, S2 | matches | high |
| 40, 41, 42 | comparison | p. 14 | match | low |
| 43, 44, 45 | support for confinement | p. 14 | match (44, 45 see above) | medium |

Background, low priority, records match: 1-7, 9, 11-21, 23, 24, 27-39.

- Incomplete or placeholder citations: none found. Figure S13 is cited for EDS where S14 is meant (p. 6, p. 12); not a reference problem.
- Uncited work a reader would expect: none named.
