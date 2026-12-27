# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: ToF-SIMS depth profiling (dual beam, unbunched); in situ contact-mode AFM; 3D volume reconstruction (interface detection, voxel remapping); linear unmixing; image registration. Ad hoc items are written for ToF-SIMS depth scale, registration and reconstruction validation.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY 1-2 | p.36 |
| P-2 | Do reported quantities carry uncertainties, carried through? | C-UNCERTAINTY 1-2 | Table 2, VIII |
| P-3 | Is calibration of each instrument described (AFM z, SIMS raster)? | C-UNCERTAINTY 3 | IV, VII-A |
| P-4 | Is there a comparison where a correction should fail or be absent (uncorrected baseline)? | C-CONTROLS 1 | IX |
| P-5 | Are alternatives to headline interpretations tested? | C-CONTROLS 3 | VII-IX |
| P-6 | Is every processing step described with parameters? | C-PROCESSING 1 | V-VIII |
| P-7 | Do results survive other processing choices (interface criterion, binning)? | C-PROCESSING 3 | VI, VIII |
| P-8 | Is evidence proportionate and are lines of evidence independent? | C-EVIDENCE 1-2 | IX |
| P-9 | Do conclusions match results? | C-EVIDENCE 3 | abstract, XI |
| P-10 | Are any values beyond established limits? | C-EVIDENCE 4 | whole |
| P-11 | Same values everywhere; derived numbers recompute; figures show what text says? | C-CONSISTENCY 1-3 | whole |
| P-12 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 4-7, S |
| P-13 | Number of independent samples stated? | C-STATISTICS 1 | IV-A |
| P-14 | Analysis choices (exclusions, regions) disclosed? | C-STATISTICS 3 | VI-D, IX |
| P-15 | Is scatter consistent with measurement noise? | C-STATISTICS 4 | Figs. 5, 6 |
| P-16 | Is the depth scale built from sputter rates or thicknesses checked independently for each material? | ad hoc; benchmark C-002 (Taylor et al. measure per-material rates on reference films) | VI, VIII |
| P-17 | Is lateral image shift corrected and residual reported? | ad hoc; benchmark C-004 (Graham and Gamble) | V-A |
| P-18 | Is the corrected volume tested on layer thicknesses, not only surfaces and selected interfaces? | ad hoc; unverified judgement | VIII-IX |

No core card was dropped. Core cards that cover human or animal design (randomization, blinding) do not apply.

## Part B: Reference triage

Record checks by Crossref bibliographic search (identifiers are not printed in the paper). No retraction or correction flag was returned for any record.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| 17 Moreno 2018 | basis of Tier 3 | III-D, VIII-A | matches | high |
| 26 Brunet 2025 | interface criterion; TIC method | III-B, VI-A | matches | high |
| 27 Taylor 2015 | position-dependent rates; per-layer calibration | II, Table 1 | matches | high |
| 29 Robinson 2012 | per-layer calibration | Table 1 | matches | high |
| 33 Shusterman and Ievlev 2026 | data and code | IV, XI | DOI registered; content not read | high |
| 15, 16, 20 | basis of Tier 2 | III-C, VII | match | medium |
| 19 Terlier 2018 | empirical sputter model | III-D | matches | medium |
| 24, 25 | SE-based method | III-B | match | medium |
| 32 Graham 2018 | registration | II, V-A | matches | medium |
| 14 Pimminger 1983 | differential sputtering | I, II | mismatch: listed by Crossref as published (Mikrochimica Acta / Progress in Materials Analysis, 1983), cited as "unpublished" | low |

Background, low priority: 1-13, 18, 21-23, 28, 30, 31. Records match as far as checked; ref. 3 is J. Electrochem. Soc. 167(4), doi:10.1149/1945-7111/ab7116, and the record is consistent; ref. 10 was not checked (no DOI printed; lookup was rate-limited).

Incomplete or placeholder citations: "[URL will be inserted by AIP Publishing]" for the supplement. 

Relevant uncited work: a data-only topography method from time-of-flight shifts [C-009], which would be expected in the classification of data-only approaches.
