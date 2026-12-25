# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: FTIR transflection and VIS backscatter spectroscopy with baseline correction; learning-curve (scaling-law) analysis; inverse design with neural and diffusion models; radiative-cooling performance assessment. Ad hoc items are written for the first, second and fourth.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is code or analysis detail enough to re-implement? | C-AVAILABILITY | 4.5-4.7 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Figs. 4, 5 |
| P-4 | Are uncertainties carried into fits and estimates? | C-UNCERTAINTY | Fig. 4d, thickness |
| P-5 | Are FTIR and VIS calibrations described? | C-UNCERTAINTY | 4.4 |
| P-6 | Is there a null or baseline against which the models are compared? | C-CONTROLS | Fig. 4, 5 |
| P-7 | Were test data and validation fixed independently of the result? | C-CONTROLS | 4.7 |
| P-8 | Are alternative explanations of headline interpretations tested? | C-CONTROLS | 2.4-2.6 |
| P-9 | Is every processing step described with its parameters? | C-PROCESSING | 4.6 |
| P-10 | Are raw spectra shown or available? | C-PROCESSING | Fig. 2b, 5 |
| P-11 | Do results survive reasonable processing choices? | C-PROCESSING | baseline correction |
| P-12 | Is each tier-2 claim backed in proportion, with independent evidence? | C-EVIDENCE | all |
| P-13 | Do conclusions match results? | C-EVIDENCE | abstract, 3 |
| P-14 | Are values and sample lists consistent everywhere? | C-CONSISTENCY | Figs. 4-6 |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | fits, throughput, thickness |
| P-16 | Do figures show what the text says, with units? | C-CONSISTENCY | Figs. 2, 4, 6 |
| P-17 | Is the unit of replication and n stated? | C-STATISTICS | 11,520 spots, 2,880 mixtures; validation coatings |
| P-18 | Are exclusions and selections disclosed? | C-STATISTICS | 27 failed cases; DM1-DM10 |
| P-19 | Is the learning curve measured on a fixed held-out set with repeats over training draws, and is the power-law region separated from small-data and irreducible-error regimes? | ad hoc; Hestness et al., arXiv:1712.00409 | Fig. 4 |
| P-20 | Is the exponent compared across methods with its uncertainty, given that architectures can change it? | ad hoc; Batzner et al., doi:10.1038/s41467-022-29939-5 | p. 8, 16 |
| P-21 | Is radiative-cooling performance reported as solar-weighted reflectance over about 0.3-2.5 um and window emittance? | ad hoc; Song et al., doi:10.1038/s41467-022-32409-7 | title, Fig. 5 |
| P-22 | Are band assignments backed by reference spectra, and do transflection artefacts limit the absorptivity? | ad hoc; unverified judgement | Fig. 2b, 4.6 |

No core-card item was dropped; C-AVAILABILITY covers no supplementary material because none is referred to.

## Part B: Reference triage

Record check by scripts/verify_citations.py on 2026-12-22 (47 identifiers; 11 and 19 retried).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [7] Merchant 2023 | support for scaling in computational materials | p. 2, 8 | matches | none | medium |
| [11] Batzner 2022 | same | p. 2, 8 | matches (on retry, see below) | none found | medium |
| [12] Ohnishi 2025 | same (thermal conductivity) | p. 2, 8 | not checked by script (no identifier); arXiv:2504.21245 opened | none seen | medium |
| [10] Kaplan 2020 | scaling laws in NLP | p. 2, 8 | matches | none | low |
| [33] Mandal 2018 | literature thickness; porosity about 50% | p. 12 | matches | none | medium |
| [35] Song 2022 | literature thickness; scattering | p. 6, 12 | matches | none | medium |
| [36] Li 2021 | literature thickness | p. 12 | matches | none | medium |
| [42], [43] | transflection artefacts | p. 7 | matches | none | low |
| [44] Peng 2010 | basis of baseline method | p. 7 | matches | none | low |
| [50] Zhang (TABSYN) | basis of the DM | p. 21 | not checked by script; arXiv:2310.09656 exists with this title | none seen | low |

Background, low priority, record checked: [1]-[6], [8], [9], [13]-[32], [34], [37]-[41], [45], [46], [48], [49]. All match. [21] carries a correction notice (doi:10.1038/s41586-025-09992-y); it is background only. [47] (ASTM G173-03) not checked.

Incomplete citations: [9], [10], [8], [12] give no venue or identifier in the list; [12] has no link. Superscript citations "7" and "12" on p. 8 appear without brackets.

Relevant work not cited: Y. Zhang and C. Ling, "A strategy to apply machine learning to small datasets in materials science", npj Comput. Mater. 4, 25 (2018), doi:10.1038/s41524-018-0081-z, which reports power-law learning curves for materials data including experimentally measured band gaps.
