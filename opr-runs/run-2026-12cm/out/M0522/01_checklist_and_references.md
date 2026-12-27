# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (i) cantilever pull-off force; (ii) high-speed impact ("catapult") energy measurement; (iii) a lumped bridge model. Ad hoc items were written for all three.

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data and code available, or the analysis reproducible from the description? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry a defined uncertainty, carried into derived values (mass, velocity)? | C-UNCERTAINTY | Figs. 3, 5, 6 |
| P-3 | Are cantilever and camera calibrations described and consistent? | C-UNCERTAINTY | Fig. 1, §4 |
| P-4 | Is there a control for release by something other than the impact (acceleration, rebound)? | C-CONTROLS | §4.1 |
| P-5 | Are ordinary alternatives for the force–energy difference tested (rate, bridge volume, preload, dwell)? | C-CONTROLS | §4–5 |
| P-6 | Are fitting procedures described, with range and robustness? | C-PROCESSING | Figs. 3, 5, 6 |
| P-7 | Is the evidence in proportion to "fundamental" and "equally critical"? | C-EVIDENCE | abstract |
| P-8 | Do abstract and conclusion match specific results? | C-EVIDENCE | §6 |
| P-9 | Are samples and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-10 | Can quoted numbers be recomputed from the paper's inputs? | C-CONSISTENCY | Eq. (1), E_detach, App. D |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–6, D.11 |
| P-12 | Are numbers of independent pairs and shots stated per material? | C-STATISTICS | §3.3, §4.2, §5 |
| P-13 | Does the scatter fit the stated uncertainty? | C-STATISTICS | Figs. 2, 5 |
| P-14 | Is pull-off force tested against load, dwell, speed and repeats for each material? | ad hoc (benchmark: review of direct adhesion measurements, C-001) | §3.4 |
| P-15 | Is the threshold velocity defined by the attached/detached boundary, with its width? | ad hoc (benchmark: critical-velocity analysis of wet impacts, C-002) | §4.2 |
| P-16 | Is the bridge rupture distance, not the coating thickness, used to estimate capillary work? | ad hoc (benchmarks: C-001, C-002) | §4.3 |
| P-17 | Does the model's detach criterion not depend on an arbitrary cutoff? | ad hoc (unverified judgement; an elementary property of the equations) | App. D |

Separate-data (duplicate panel) item: applied, nothing found. Core-card items on randomisation and blinding were dropped as not applicable to these single-operator physical measurements beyond noting pair selection is not described.

## Part B: Reference triage

The reference list gives no identifiers except for [7].

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [29] Gans, Pouliquen, Nicolas 2020 | basis of coating, Eq. (2), comparison of γ and B, model parameters | §2, §3.5, App. A, D | matches | none found | high |
| [28] LaMarche et al. 2021 | support for energy as control parameter and "agglomeration energy" | §4, §4.3 | matches | none found | high |
| [10] Pitois et al. 2000 | basis of the bridge-force model | §1, App. D | matches | none found | medium |
| [33] Moratille et al. 2022 | basis of PEHA synthesis | §2, App. B | not checked | not checked | medium |
| [9] Sharma & Sauret 2025 | background on force methods | §1 | matches (arXiv copy) | none found | low |
| [7] Castellanos 2005 | background | §1 | matches | none found | low |

Background, low priority, not checked (no identifier given): [1]–[6], [8], [11]–[27], [30]–[32], [34]–[36].

Incomplete or placeholder citations: none seen. [22] (a book on intermolecular and surface forces) is cited for thin glass-beam cantilevers in cell biophysics; this may be a numbering slip and was not checked.

Relevant uncited work: critical-velocity and energy-loss measurements in wet impacts, e.g. Gollwitzer et al. (C-002), which extract a critical energy from rebound against impact velocity, the same kind of analysis as Fig. 5b.
