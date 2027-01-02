# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Techniques that carry the headline: Hall-bar magnetotransport (mobility, percolation fit), Shubnikov-de Haas/Dingle analysis, gate-hysteresis testing, STEM/EDX of the cap. Ad hoc items are written for the first three and STEM.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p. 14 |
| P-2 | Is the analysis (fits, windows, parameters) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | p. 5 |
| P-3 | Do headline quantities carry uncertainties, propagated into derived values? | C-UNCERTAINTY | Figs. 2, 5, 6 |
| P-4 | Is calibration described (ellipsometry, density estimate, thermometry)? | C-UNCERTAINTY | p. 5 |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | Figs. 2-6 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | p. 6-13 |
| P-7 | Were selection of devices and blinding stated? | C-CONTROLS, C-STATISTICS | Figs. 2-6 |
| P-8 | Is the evidence in proportion, with independent lines? | C-EVIDENCE | headline claims |
| P-9 | Does each abstract and conclusion statement match a result? | C-EVIDENCE | p. 1, 13-14 |
| P-10 | Do values exceed established limits or best reports? | C-EVIDENCE | mobility, np |
| P-11 | Are samples and values the same everywhere? | C-CONSISTENCY | all |
| P-12 | Can quoted derived numbers be recomputed? | C-CONSISTENCY | Dingle, alpha, activation |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | all figures |
| P-14 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 2, 3, 6 |
| P-15 | Is the number of independent units stated and adequate? | C-STATISTICS | Figs. 2-6 |
| P-16 | Does the scatter fit the measurement, and are calculated curves marked? | C-STATISTICS | Figs. 5, 6 |
| P-17 | Percolation fit: exponent fixed (2D value about 1.31), same density window for all samples, window sensitivity shown? | ad hoc; benchmark Tracy et al. 2009 [31] | Figs. 2d, 5d, 6d-e |
| P-18 | Dingle analysis: linear plot with intercept consistent with the amplitude prefactor, fixed mass, density and electron temperature stated? | ad hoc; benchmark Coleridge 1991 [39] (abstract: non-linear Dingle plots indicate inhomogeneity) | Fig. 6b-c |
| P-19 | Mobility power law: fit range and uncertainty given; exponent compared with scattering theory? | ad hoc; benchmark Monroe et al. 1993 [36] | p. 12 |
| P-20 | Hysteresis comparison: same overdrive relative to threshold/saturation and same history for all devices? | ad hoc; benchmark Massai et al. 2024 [8] | Fig. 4 |
| P-21 | Charge history and thermal cycling controlled between temperature points? | ad hoc; benchmark Visser et al. 2026 [38] | Fig. 6 |
| P-22 | Residual-cap thickness measured with stated resolution at more than one site? | ad hoc; unverified judgement | Fig. 1, Table 1 |

## Part B: Reference triage

The paper prints no DOIs except an arXiv identifier for [38]. Identifiers used below were looked up in this run; records were checked with verify_citations.py.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 21 | Prior result for the same wafer flow; np and alpha comparison | p. 2, 6, 12 | matches (10.1063/5.0285958) | none found | high |
| 31 | Percolation method and remote-charge basis | p. 6, 13 | matches | none found | high |
| 32 | Percolation theory basis | p. 6 | matches | none found | medium |
| 33 | Remote-charge dominance in Si/SiGe | p. 6 | matches | none found | medium |
| 9 | Al2O3 vs SiO2 defect density | p. 10 | matches | none found | medium |
| 35 | Al2O3 vs SiO2 defect density | p. 10 | matches | none found | medium |
| 41 | Lower defect density of SiO2 | p. 13 | matches | none found | medium |
| 38 | Temperature dependence of mobility | p. 13 | matches | none found | high |
| 40 | Activation model | p. 13 | matches (10.1063/5.0305352) | none found | medium |
| 36, 37 | Power-law exponent theory | p. 12 | match | none found | medium |
| 39 | Dingle ratio | p. 13 | matches | none found | medium |
| 29, 30 | Surface-channel screening | p. 6, 10 | match | none found | medium |
| 20 | Cap-free termination | p. 2, 13 | matches | none found | medium |
| 28 | Density saturation by tunnelling | p. 6, 10 | matches | none found | medium |
| 8 | Trap filling screens gate field | p. 2, 6 | matches | none found | medium |
| 17 | SiOx interlayer under ALD Al2O3 | p. 2 | matches (10.1149/1.3628607) | none found | low |

Background, low priority: [1]-[7], [10]-[16], [18], [19], [22]-[27], [34]. Records checked by identifier for [1], [2], [3], [6], [15], [16]; the others are not checked (no identifier in the paper). The lookup for [1] reports a first-author difference only because the record lists the collaboration name differently.

Incomplete or placeholder citations: [22] has no volume or article number. No "[ref]" placeholders.

Relevant work not cited: none named. (Ref 17 and ref 40 are cited; no further source was verified as expected by a reader.)
