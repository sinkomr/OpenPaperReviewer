# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available, and is the analysis described well enough to repeat? | C-AVAILABILITY | Declarations, Sec. III, App. A |
| P-2 | Do gaps, p, kink energies carry uncertainties, with their origin stated and propagated? | C-UNCERTAINTY | Figs. 1–3 |
| P-3 | Are energy zero, resolution and momentum calibration described? | C-UNCERTAINTY | Sec. II |
| P-4 | Is there a comparison where the claimed effect should be absent (other region, normal state)? | C-CONTROLS | Sec. III |
| P-5 | Are alternatives to the headline interpretations tested by measurement or calculation? | C-CONTROLS | Secs. III, IV |
| P-6 | Are processing steps (bare band, fit windows, MDC fits) stated and the results robust to them? | C-PROCESSING | Sec. III |
| P-7 | Is evidence proportionate, and do conclusions match results? | C-EVIDENCE | Abstract, Sec. V |
| P-8 | Do values agree across text, figures and tables, and can derived numbers be recomputed? | C-CONSISTENCY | all |
| P-9 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs. 1–3 |
| P-10 | Is the number of regions, cleaves and cuts stated, and selection of representatives disclosed? | C-STATISTICS | Secs. II, III |
| P-11 | Is the scatter consistent with the quoted error bars? | C-STATISTICS | Figs. 2, 3 |
| P-12 | ARPES self-energy: is the extracted feature independent of the assumed bare band, by a test that could have failed? Benchmark: Lee et al. [15] (C-007). | ad hoc | Sec. III |
| P-13 | Non-detection of a secondary feature: is the detectable size stated against the predicted size? Benchmark: unverified judgement; example of such a feature being reported in Ideta et al. [21] (C-003). | ad hoc | Secs. III–V |
| P-14 | Model–data comparison: are the calculated self-energies compared quantitatively with the measured ones? Benchmark: unverified judgement. | ad hoc | Sec. IV |
| P-15 | Intergrowth ARPES: is the region shown to be single-phase and its layer number established? Benchmark: spatial mapping in Ref. [28] (C-001). | ad hoc | Sec. II |

Ad hoc items cover ARPES self-energy analysis, Eliashberg-type modelling and intergrowth ARPES. No core card was dropped.

## Part B: Reference triage

Records were checked with verify_citations.py (DOIs found by Crossref search). "matches" means first author and year agree.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 21 Ideta 2013 | comparison for layer-dependent kinks and interband feature | Secs. I, III | matches | none | high |
| 28 Chen, NatComm 17, 6195 | layer assignment, gapless IP0 benchmark, novelty | Secs. I, II | matches | none | high |
| 29 Luo, NatComm 17, 8841 | gap comparison | Sec. II | matches | none | medium |
| 19 Sandvik 2004 | basis of model | Secs. I, III, IV | matches | none | high |
| 15 Lee 2008 | bare-band method | Sec. III | matches | none | medium |
| 36 Hepting 2022 | alternative high-energy phonon | Sec. III | matches | none | medium |
| 32 Wang 2026 | spot size and intergrowth measurement | Sec. II | matches | none | medium |
| 18 Johnston 2010 | mode assignment | Secs. I, III | matches | none | medium |
| 23, 24 | layer assignment, sharp inner-plane states | Secs. I–III | matches | none | medium |
| 22 Chen, Chin. Phys. B 34, 077404 | background | Sec. I | not checked (no DOI retrieved) | — | low |

Other references, background, low priority: [1–14, 16, 17, 20, 25–27, 30, 31, 33–35, 37–39]; records of those looked up match except: [16] carries a published correction (doi:10.1038/s41598-020-69656-x), background use only; [37], [38] (Migdal, Eliashberg) not checked, no DOI retrieved.

Incomplete or placeholder citations: none seen.
Uncited relevant work: none that can be named from sources opened in this run.
