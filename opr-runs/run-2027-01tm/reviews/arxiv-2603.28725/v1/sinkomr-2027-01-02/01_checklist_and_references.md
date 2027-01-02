# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: time- and angle-resolved photoemission (TrARPES) with mid-infrared pumping; lineshape fitting of energy distribution curves (EDCs); Floquet modelling. Ad hoc items were written for all three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY 1 | p.23 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Methods |
| P-3 | Does each headline quantity carry an uncertainty and say how it was obtained? | C-UNCERTAINTY 1 | Δ, Δ(φ) |
| P-4 | Are uncertainties and model assumptions carried into derived quantities? | C-UNCERTAINTY 2 | field, β, Δ(cal.) |
| P-5 | Are calibrations (time zero, E_F, resolution, fluence, beam size) described? | C-UNCERTAINTY 3 | Methods |
| P-6 | Is there a control where the gap should be absent, shown absent with a limit? | C-CONTROLS 1 | s-pol, φ=0, ±300 fs |
| P-7 | Were choices protected against expectation (fixed fit model)? | C-CONTROLS 2 | Figs. 2–4 |
| P-8 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | gap, sidebands |
| P-9 | Is every processing and fit step described? | C-PROCESSING 1 | EDC fits |
| P-10 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | Figs. 2–4 |
| P-11 | Do results survive other reasonable fit choices? | C-PROCESSING 3 | Δ, Δ(0°) |
| P-12 | Is the evidence strong enough for the tier-3 claim (exact nodes)? | C-EVIDENCE 1 | Fig. 4 |
| P-13 | Does more than one independent measurement support each headline? | C-EVIDENCE 2 | all |
| P-14 | Do abstract and conclusions match results? | C-EVIDENCE 3 | abstract, discussion |
| P-15 | Do values exceed established limits without comment? | C-EVIDENCE 4 | field, gap |
| P-16 | Same samples and values everywhere? | C-CONSISTENCY 1 | ED Table 1, captions |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Methods |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | all |
| P-19 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Fig. 4f, fits |
| P-20 | Is the number of independent samples or runs stated? | C-STATISTICS 1 | Methods |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | scaling, Δ |
| P-22 | Are analysis choices disclosed? | C-STATISTICS 3 | fits |
| P-23 | Does scatter fit the measurement? | C-STATISTICS 4 | Fig. 4f |
| P-24 | Is a gap shown against the equilibrium spectrum with a model-independent or model-compared fit (peak count, lineshape)? | ad hoc, TrARPES/fitting; benchmark: Zhou et al., black phosphorus [C-010] | Figs. 2–4 |
| P-25 | Are Volkov (photon-dressed final state) contributions to sidebands separated, e.g. by polarization? | ad hoc, TrARPES; benchmark: Mahmood et al. [C-016] | Fig. 3 |
| P-26 | Is the field at the sample derived with boundary conditions for the actual layer stack? | ad hoc, pumping; benchmark: unverified judgement (textbook thin-film optics) | Methods p.22 |
| P-27 | Does the Floquet model include the sample's equilibrium band structure, including any Dirac-point gap? | ad hoc, Floquet; benchmark: Zhou et al. 2007 [C-001] | Fig. 4, p.11 |
| P-28 | Are instrumental, pump-induced (space charge, heating) and lineshape explanations for a splitting excluded? | ad hoc, TrARPES; benchmark: Aeschlimann et al. [C-004] | Figs. 2, 3 |

No core-card item was dropped.

## Part B: Reference triage

Records were checked with `verify_citations.py` for the 23 references listed below with a DOI; all matched.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 43 Zhou 2007 | basis for the equilibrium Dirac-point gap | pp.5, 13 | matches | none | high |
| 26 Choi | prior work; parameter comparison | pp.3, 8, 29 | matches | none | high |
| 27 Merboldt | prior work; parameter comparison | pp.3, 8, 29 | matches | none | high |
| 19 Aeschlimann | prior null; comparison | pp.3, 29 | matches | none | high |
| 46 Mahmood | basis of the Volkov argument and scaling | pp.8, 10 | matches | none | high |
| 47 Fregoso | basis of the symmetry argument and model | pp.10, 11, 23 | matches | none | high |
| 52 Tikuišis | supplies the index n = 4.32 | p.22 | matches | none | high |
| 16 Gierz | scattering timescale | pp.3, 13, 20 | matches | none | medium |
| 30 Zhou 2023 | prior gap in black phosphorus; scaling | pp.3, 10 | matches | none | medium |
| 44 Kim | origin of the Dirac-point gap | pp.5, 13 | matches | none | medium |
| 5 Oka; 3 Syzranov | theoretical basis | pp.2, 11 | matches | none | medium |
| 45 Zhong | energy resolution | pp.7, 20 | matches | none | medium |
| 24 McIver; 29 Wang | prior work | p.3 | matches | none | medium |

Background, low priority: 1, 2, 4, 6–15, 17, 18, 20–23, 25, 28, 31–42, 48–51. Of those checked (6, 14, 15, 25, 36, 38, 48, 51), all matched; [25] carries an Author Correction (doi:10.1038/s41586-023-05709-1), and no claim leans on the corrected work. The others were not checked.

No placeholder citations were found. Relevant uncited work: none named.
