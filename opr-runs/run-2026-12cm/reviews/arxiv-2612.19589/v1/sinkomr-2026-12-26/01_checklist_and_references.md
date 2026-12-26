# Checklist and reference triage

## Part A: Checklist

Techniques: (i) confocal droplet detection and sizing; (ii) power-law exponent extraction; (iii) particle tracking and MSD; (iv) mean-field coagulation theory and particle simulation. Ad hoc items were written for all four.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties, carried into gamma and the exponents? | C-UNCERTAINTY | Figs. 2, 5, S3, S5 |
| P-3 | Is the length calibration consistent across figures? | C-UNCERTAINTY | Figs. 2, 3, 5 |
| P-4 | Is there a comparison in which the 2D effect is absent (3D imaging of the same system, or varied geometry)? | C-CONTROLS | main claim |
| P-5 | Are ordinary alternatives (pinning, drift, ripening, arrest) tested by measurement? | C-CONTROLS | pp. 2, 7 |
| P-6 | Are processing steps and fit forms described and robust? | C-PROCESSING | SI S2, S3 |
| P-7 | Is each headline claim supported by independent lines of evidence? | C-EVIDENCE | abstract |
| P-8 | Do conclusions match the results and their scope? | C-EVIDENCE | abstract, conclusion |
| P-9 | Same samples and values everywhere; do numbers recompute? | C-CONSISTENCY | whole paper |
| P-10 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4, S4 |
| P-11 | How many independent runs per condition? | C-STATISTICS | Fig. 2 |
| P-12 | Does the scatter fit the measurement; are calculated curves marked? | C-STATISTICS | Figs. 3C, 4 |
| P-13 | Do exponents from radius and number agree with volume conservation? | ad hoc (benchmark: Berry et al. 2015 report both and the volume fraction, C-001) | Fig. 2 |
| P-14 | Is MSD-based D corrected or tested for localization error and drift? | ad hoc (benchmark: Savin and Doyle 2005, C-014) | Fig. 5 |
| P-15 | Is the mean-field, dilute-collision assumption valid at the coverages used? | ad hoc (unverified judgement) | SI S5 |
| P-16 | Do simulations cover the experimental parameters and state theirs? | ad hoc (unverified judgement) | SI S6, Figs. S5, S6 |

No core card was dropped; the item of C-CONTROLS on blinding and randomization does not apply to this physics measurement and no item was written for it.

## Part B: Reference triage

References in the paper carry no DOI or arXiv identifier. Identifiers for the ones below were found by bibliographic search (Crossref, OpenAlex) and checked with `verify_citations.py`.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [3] Berry 2015 | classical 1/3 in vitro; coalescence dominance | pp. 1, 7 | matches | none reported by lookup | high |
| [6] Agarwal 2022 | classical 1/3 in vitro | p. 7 | matches | none reported | medium |
| [7] Hochmair 2022 | classical 1/3 and slow-down | p. 7 | matches | none reported | high |
| [8] Muñoz-Gil 2022 | classical 1/3 "in vitro" and slow-down | p. 7 | matches | none reported | high |
| [9] Wilken 2023 | slow-down | pp. 1, 7 | matches | none reported | high |
| [10] Chen 2024 | classical 1/3 | pp. 1, 7 | matches | none reported | medium |
| [11] Banerjee | slow-down | p. 7 | cited as bioRxiv 2024; published as eLife (doi:10.7554/eLife.101777) | none reported | medium |
| [12] von Hofe 2025 | slow-down; scaling function | pp. 1, 4, 7 | matches | none reported | high |
| [15] Sundararajan 2026 | slow-down | pp. 1, 7 | matches by search (PRX Life 4, 043001) | not checked | high |
| [18] Tateno 2026 | coalescence dominance; method | p. 1, SI | matches | none reported | medium |
| [46] Jeon 2018 | density difference of about 5 kg/m^3 | p. 3 | matches | none reported | high |
| [52] Sholl 1996 | theory basis, scaling function | pp. 5, 6, 8 | matches | none reported | high |
| [53] White 2025 | scaling-function form | pp. 4, 6, 8 | matches | none reported | high |
| [62] Meakin 1990 | prior derivation of exponents | p. 5 | identifier found in Phase 7 (doi:10.1016/0378-4371(90)90238-n); metadata only | not checked | high |
| [67] Steyer 1991 | listed as established theory | p. 7 | matches | none reported | medium |

Background, low priority, record not checked: [1], [2], [4], [5], [13], [14], [16], [17], [19]-[45], [47]-[51], [54]-[59], [60], [61], [63]-[66], [68] ([60] and [64] were matched by bibliographic search only).

Incomplete or placeholder citations: none seen. [51] is the paper's own SI.

Relevant work not cited: none that can be named from a source opened here; [62] and [67], which the paper does cite, are the obvious prior work.
