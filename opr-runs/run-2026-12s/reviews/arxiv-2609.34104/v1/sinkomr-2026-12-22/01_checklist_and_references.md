# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (none dropped):

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data available, and where? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Figs. 2–4 |
| P-3 | Are uncertainties stated and their meaning given? | C-UNCERTAINTY | Figs. 2–4 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | 19 %, strain, Fig. 4e |
| P-5 | Are calibrations (image scale, energy) described? | C-UNCERTAINTY | Fig. 2e,f |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | 2.3° sample, unstrained region |
| P-7 | Were selection and analysis protected against expectation? | C-CONTROLS | site masks |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | localization, strain |
| P-9 | Are all processing steps described? | C-PROCESSING | ADF filtering, EELS background |
| P-10 | Are raw data shown for headline results? | C-PROCESSING | Fig. 4c,d |
| P-11 | Do features survive other processing choices? | C-PROCESSING | Fig. 4c |
| P-12 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE | headline claims |
| P-13 | Is there a second independent method? | C-EVIDENCE | localization |
| P-14 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-15 | Are values within established limits? | C-EVIDENCE | spatial resolution |
| P-16 | Are samples and values the same everywhere? | C-CONSISTENCY | Figs. 2–4, text |
| P-17 | Do derived numbers recompute? | C-CONSISTENCY | text |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4 |
| P-19 | Do separate panels show separate data? | C-CONSISTENCY | all |
| P-20 | Is the number of independent samples stated? | C-STATISTICS | all |
| P-21 | Are effect sizes with uncertainties used? | C-STATISTICS | area ratio, 15 % |
| P-22 | Are analysis choices disclosed? | C-STATISTICS | region and cell choice |
| P-23 | Does the scatter fit the measurement? | C-STATISTICS | Fig. 3e, 4e |

Ad hoc items (techniques: monochromated STEM-EELS, ADF-STEM strain analysis, optical reflectance fitting, GW-BSE; items written for the first two and GW-BSE):

| Item | Question | Source | Benchmark |
|---|---|---|---|
| P-24 | Is inelastic delocalization at the exciton energy compared with the site spacing, with the collection geometry stated? | ad hoc (STEM-EELS) | arXiv:2510.09444 |
| P-25 | Is site-to-site EELS contrast normalized against thickness and elastic-scattering intensity? | ad hoc (STEM-EELS) | unverified judgement |
| P-26 | Is strain compared with a calibrated or internal lattice standard? | ad hoc (ADF-STEM) | unverified judgement |
| P-27 | Is a measured strain consistent with the spectral shift through a known gauge factor? | ad hoc (strain) | arXiv:2006.06660 |
| P-28 | Are exciton wavefunctions compared with published ones for the same system? | ad hoc (GW-BSE) | arXiv:2201.02562 |

## Part B: Reference triage

Record check by `verify_citations.py` on DOIs looked up for this run. The paper prints no DOI for most entries.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 12 Jin 2019 | basis of "multiple peaks as hallmark" | pp. 1, 10 | matches | author correction (10.1038/s41586-019-1206-3) | high |
| 13 Naik 2022 | comparison for exciton wavefunctions | pp. 2, 8, 10 | matches | none found | high |
| 22 Susarla 2022 | prior real-space EELS of the same system | pp. 2, 8, 10 | matches | none found | high |
| 29 Hagel 2024 | "earlier predictions" the paper contrasts itself with | p. 2 | matches | none found | high |
| 45 Carrascoso 2021 | support for strain redshift | p. 8 | matches | none found | medium |
| 46 Kumar 2015 | reflectance averages strained and unstrained regions | p. 11 | matches | none found | medium |
| 23, 27 | reconstruction background | p. 1 | matches | none found | low |
| 30, 37 | imaging background | pp. 3, 7 | matches | none found | low |
| 44 Lee 2022 | strain values of nanobubbles (the record is on hBN interface bubbles) | p. 6 | matches | none found | medium |

Background, low priority: refs 1, 7, 9, 10 checked and matching; refs 2–6, 8, 11, 14–21, 24–26, 28, 31–36, 38–43, 47–54 not checked (no DOI printed).

Incomplete citations: ref. 28 is garbled and duplicates ref. 42; refs 5 and 6 lack article numbers; ref. 49 is listed but not seen cited in the text.

Uncited relevant work: none named.
