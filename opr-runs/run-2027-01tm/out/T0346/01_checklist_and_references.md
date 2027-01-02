# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (i) magnetofingerprint UCF analysis (amplitude scaling, correlation field); (ii) four-probe and non-local transport in mesoscopic Hall bars. Ad hoc items were written for both.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the results available, and is the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do δGrms, Lφ, α, β, B_c carry uncertainties, carried into conclusions? | C-UNCERTAINTY | pp. 6–7, Fig. 2 |
| P-3 | Are current levels and electron temperature established for every data point? | C-UNCERTAINTY | Fig. S4, p. 24 |
| P-4 | Is there a control in which the claimed effect should be absent (noise floor, non-magnetic reference, instrumental background)? | C-CONTROLS | Figs. 1–4 |
| P-5 | Are ordinary alternatives tested by measurement (noise, heating, geometry, cool-down change)? | C-CONTROLS | pp. 5–8 |
| P-6 | Are background subtraction and field windows described, and are results robust to them? | C-PROCESSING | Figs. 1–3, S1–S3 |
| P-7 | Is tier-3 evidence strong enough to exclude ordinary explanations? | C-EVIDENCE | abstract |
| P-8 | Do abstract and conclusion match specific results? | C-EVIDENCE | pp. 2, 9 |
| P-9 | Do values exceed established limits (δG ≫ e²/h; α) without account? | C-EVIDENCE | pp. 3–6 |
| P-10 | Same values and labels across text, figures, captions, supplement? | C-CONSISTENCY | whole paper |
| P-11 | Do quoted numbers follow from the inputs (LT, Ltr, ratios)? | C-CONSISTENCY | pp. 7–8 |
| P-12 | How many independent devices, segments and points stand behind each law? | C-STATISTICS | Fig. 2d |
| P-13 | Is δGrms of a segment with L < Lφ in a four-probe layout compared with the expected voltage-probe behaviour (length-independent voltage fluctuations), so that δG = δR/R² is not read as a conductance of the segment? | ad hoc; benchmark Benoit et al., PRL 58, 2343 (1987), doi:10.1103/PhysRevLett.58.2343; Skocpol et al., PRL 58, 2347 (1987), doi:10.1103/PhysRevLett.58.2347 | Figs. 1, 2d |
| P-14 | Are the self-averaging exponent and the B_c ↔ Lφ relation compared with standard theory for the sample's dimensionality (W, t against Lφ, LT)? | ad hoc; benchmark Lee, Stone, Fukuyama, PRB 35, 1039 (1987), doi:10.1103/PhysRevB.35.1039 (used as unverified judgement unless opened) | pp. 5–7 |
| P-15 | Is thermal averaging (LT against Lφ) allowed for when Lφ is taken from δGrms(T)? | ad hoc; same benchmark, as applied in Vila et al., PRL 98, 027204 (2007), doi:10.1103/PhysRevLett.98.027204 | p. 7 |
| P-16 | Does the field window hold enough correlation fields for δGrms and B_c to be defined, especially in the IP and AFM cases? | ad hoc; unverified judgement | Figs. 3, S2, S3 |

No core card was dropped.

## Part B: Reference triage

Record checks by `verify_citations.py` (Crossref/arXiv).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 10 Wagner 2006 | source for GaMnAs UCF, Lφ ≈ 30 nm comparison | pp. 2, 4 | matches | none found | high |
| 11 Vila 2007 | main comparison (Lφ, β ≈ 0.75, quasi-1D α) | pp. 2, 4, 6, 9 | matches | none found | high |
| 16 Granada 2015 | T-independent fast UCF from magnetism | pp. 3, 5, 8 | matches | none found | medium |
| 26 Andersen 2023 | prior UCF in MnBi2Te4 | pp. 3, 5 | matches (DOI 10.1021/acs.nanolett.3c02932) | none found | high |
| 27 Lee, Stone, Fukuyama 1987 | theory basis for scaling | pp. 4, 6 | matches | none found | high |
| 29 Skocpol 1987, 30 Benoit 1987 | non-local contributions | pp. 4, 8 | matches | none found | high |
| 33 Dufouleur 2016 | anisotropic scattering, Ltr/le | pp. 6–8 | matches | none found | medium |
| 36 Wissmann 2025 preprint | le ≈ 11 nm | p. 7 | matches (arXiv:2512.04063) | none found | medium |
| 6 Lee 2004, 7 Wei 2006 | short Lφ in ferromagnetic metals; relevant to the 4.2 K priority claim | p. 2 | matches | none found | medium |
| 12 Neumaier 2007 | GaMnAs Lφ | p. 2 | matches | none found | medium |
| 28 Tan 2020 | magnetization behaviour | p. 4 | matches | none found | low |
| 38, 39 Dufouleur | confinement in TI wires | p. 8 | matches | none found | low |

Background, low priority: 1–5, 8, 9, 13–15, 17–25, 31, 32, 34, 35, 37, 40–46. Records that match: 1, 2, 3, 6–9, 13–23, 25, 32, 34, 35, 37, 39–46. Ref 31 carries a published correction (doi:10.1038/s41567-021-01205-3); no claim rests on it. Not resolved to a record (not checked): 4, 5, 24.

Incomplete or placeholder citations: none.

Relevant work not cited: none named at this stage; see Phase 4 for prior coherence lengths.
