# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques central to the headline: Raman thermometry, suspended-microbridge heat-flow analysis, finite-element inverse fitting. Ad hoc items are written for the first two (and the fit).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available with an identifier? | C-AVAILABILITY | data statement |
| P-2 | Do the values carry uncertainties with a stated origin, carried through to k? | C-UNCERTAINTY | Figs. 2-4 |
| P-3 | Is the thermometer calibration described and valid in the measured configuration (supported and suspended)? | C-UNCERTAINTY | S3, S6 |
| P-4 | Is there a zero-power control showing a flat profile? | C-CONTROLS | Fig. 4b, S6-16 |
| P-5 | Are ordinary alternatives to non-Fourier transport tested by measurement? | C-CONTROLS | Figs. 4, 5 |
| P-6 | Are processing steps (offsets, averaging, corrections) described and harmless? | C-PROCESSING | Fig. 4c-g |
| P-7 | Is the evidence in proportion to the claim, with independent support? | C-EVIDENCE | abstract |
| P-8 | Do values beyond established limits get acknowledged and tested? | C-EVIDENCE | k values |
| P-9 | Are samples, values and conditions consistent throughout? | C-CONSISTENCY | whole |
| P-10 | Can quoted numbers be recomputed from the paper's inputs? | C-CONSISTENCY | P, k, ΔT |
| P-11 | How many independent devices support each result? | C-STATISTICS | HS1-HS3 |
| P-12 | Does the scatter fit the stated noise? | C-STATISTICS | Figs. 4, S6 |
| P-13 | Is the heat flow through the sample measured or bounded independently of the fit? No benchmark source opened; unverified judgement on microbridge energy balance | ad hoc (microbridge) | Figs. 2, 3 |
| P-14 | Are Raman shifts from stress or substrate separated from temperature where T is read? Benchmark: Beechem et al. 2007, doi:10.1063/1.2738946 | ad hoc (Raman) | Figs. 3, 4 |
| P-15 | Is the fitted k compared with first-principles and measured bulk values at the same temperature? Benchmark: Yuan et al. 2019 | ad hoc (conductivity) | p.5, p.7 |
| P-16 | Is a hydrodynamic claim supported by size, width or temperature scaling, or wave-like response? Benchmark: Ding et al. 2018 | ad hoc (hydrodynamics) | Discussion |

No core card dropped. Randomisation and blinding (C-CONTROLS 2) do not apply.

## Part B: Reference triage
Numbers are those of the main reference list unless marked S.

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 54 (=20) Yuan 2019 | literature value; k(T) reference curve (S9, S7-20) | p.5, S | matches | none found | high |
| 9 Cai 2020 | comparison value 1009 ± 313 | p.3, p.5 | matches | none found | high |
| 55 Cai 2019 | comparison value 751 ± 340 | p.5 | matches | none found | medium |
| 19 Jo 2013 | comparison, suspended few-layer | p.2, S12 | matches | none found | high |
| S52 Jiang 2018 | bulk hBN out-of-plane and in-plane | S10 | matches | none found | medium |
| 53 (=21) Mercado 2020 | comparison value 630 | p.5 | matches | none found | medium |
| 47 Chen S 2012 | isotope doubling | p.4, p.6 | matches | none found | medium |
| 15 Ding 2018 | hydrodynamics background | p.2 | matches | none found | medium |
| 13 Huberman 2019 | second sound | p.2 | matches | none found | low |
| 51, 52 Si k | literature Si value | p.5 | matches (51); 52 not checked | none found | low |
| S39 Glassbrenner 1964 | Si k(T) in model | S7 | matches | none found | low |

Background, low priority (record matches, no notice): 1, 5, 7, 10/22, 11, 30, 42, 45, 48, 57, 59. Not checked (no identifier looked up): 2-4, 6, 8, 12, 14, 16-18, 23-29, 31-41, 43, 44, 46, 49, 50, 52, 56, 58 and the remaining supplementary references.

Incomplete citations: ref. 18 is a bare title with a university proxy URL; ref. 20 lacks an article number. Reference 42 means Vakulov (ballistic nanowires) in the main list and Yuan in the supplementary list.

Relevant work not cited: none named.
