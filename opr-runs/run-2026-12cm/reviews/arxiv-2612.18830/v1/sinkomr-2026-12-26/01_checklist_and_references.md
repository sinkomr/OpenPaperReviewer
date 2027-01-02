# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: Langmuir–Blodgett AFM (LB-AFM), in-situ GISAXS, drop-tensiometry adsorption kinetics with dual-mode fitting, and the glass-versus-gel assignment. Ad hoc items were written for all four.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | pp. 25–33 |
| P-3 | Do headline quantities carry uncertainties and are they propagated? | C-UNCERTAINTY | Figs. 1, 3, 4 |
| P-4 | Are instruments calibrated (q scale, tensiometer)? | C-UNCERTAINTY | Methods |
| P-5 | Is there a comparison where the claimed effect should be absent (a known gel, a known non-glass, bare interface)? | C-CONTROLS | Figs. 2–4 |
| P-6 | Is each ordinary alternative tested by measurement? | C-CONTROLS | Results, Discussion |
| P-7 | Is every processing step described (smoothing, weighting, regularization, thresholds)? | C-PROCESSING | Eqs. 1–18 |
| P-8 | Are unprocessed data shown for headline results? | C-PROCESSING | Ext. Data Fig. 4 |
| P-9 | Do the features survive reasonable changes of fit constraints and thresholds? | C-PROCESSING | Figs. 3, 4 |
| P-10 | Is the evidence proportional to the tier-3 claims, with independent lines? | C-EVIDENCE | Abstract |
| P-11 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | Abstract, title |
| P-12 | Are samples, values and labels consistent everywhere? | C-CONSISTENCY | whole paper |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-14 | Are separate measurements shown by separate data? | C-CONSISTENCY | Figs. 1, 3 |
| P-15 | Is the unit of replication stated and adequate? | C-STATISTICS | Figs. 1, 3, 4 |
| P-16 | Is the scatter in keeping with the measurement? | C-STATISTICS | Supp. Fig. 12d,e |
| P-17 | LB-AFM: are transfer and drying artefacts excluded (transfer ratio, in-situ comparison)? | ad hoc; unverified judgement | Fig. 1 |
| P-18 | GISAXS: are resolution limit, fitting range and radiation damage addressed? | ad hoc [C-014, record only; unverified judgement] | Figs. 2, 3 |
| P-19 | Adsorption: is diffusion control tested against a transport model? | ad hoc [C-013] | Eq. 12 |
| P-20 | Relaxation fits: are functional forms discriminated from alternatives, with identifiable parameters? | ad hoc; unverified judgement | Fig. 4 |
| P-21 | Glass versus gel: is there a mechanical or dynamical measurement that separates them (for example a gel-point rheology criterion)? | ad hoc [C-012] | Abstract |

No core-card item was dropped. The blinding item of C-CONTROLS is folded into P-15 (no blinding is mentioned for AFM analysis).

## Part B: Reference triage

Record check by `verify_citations.py` on 53 references: 46 match, 7 have no identifier (8, 11, 28, 31, 39, 51, 52); no correction or retraction was reported.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 29 Vu et al. | source of the gel criterion n ≈ 1.5; surface-fractal rule | pp. 13, 11 | matches | high |
| 34 Cipelletti et al. | gels show compressed exponentials | p. 14 | matches | high |
| 35 Bouchaud & Pitard | same | p. 14 | matches | high |
| 12 Sagis et al. | stretched relaxation at interfaces | Introduction | matches | high |
| 15, 16, 17 | plant proteins form disordered solid-like layers | Introduction | matches | medium |
| 37, 38 | native structure retained at air–water interfaces | Discussion | matches | medium |
| 18 Cangialosi | vitrification and α/β aging | Introduction | matches | medium |
| 19 Johari & Goldstein | Arrhenius secondary relaxation | Introduction, Eq. 14 | matches | medium |
| 5 Graham & Phillips | diffusion-controlled √t law | pp. 13, 30 | matches | medium |
| 20, 52 | VFT law | Introduction, Eq. 15 | 20 matches; 52 no identifier | low |
| 21 Boonkor et al. | reused data for MBG, PPG | Fig. 1 | matches | low |

Background, low priority: 1–4, 6–11, 13, 14, 22–28, 30–33, 36, 39–53 (not otherwise listed). Records of those with identifiers match.

Incomplete or placeholder citations: ref. 39 has no venue; "Source Data Fig. 4" and "Table 1" are cited but not in the document; a heading carries the note "(551 words)".

Relevant work not cited: P. Cicuta, E. J. Stancik and G. G. Fuller, Phys. Rev. Lett. 90, 236101 (2003) [C-005], which describes a protein (β-lactoglobulin) monolayer at the air–water surface as close to a two-dimensional soft glass, on rheological evidence.
