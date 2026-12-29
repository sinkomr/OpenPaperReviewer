# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available for what rests on them? | C-AVAILABILITY | whole paper; p.10, p.13 |
| P-2 | Are calibration, criteria and uncertainties given for derived numbers? | C-UNCERTAINTY | Table 1, Figs. 5, 6, Fig. 3b |
| P-3 | Are there controls and nulls that separate the claimed effect from artefacts (parent crystal, surface removal, second geometry)? | C-CONTROLS | Fig. 2 |
| P-4 | Are extraction and fitting steps stated and justified (onset, fit ranges, demagnetization)? | C-PROCESSING | Figs. 3b, 5, 6a, 7b, 7d |
| P-5 | Is the evidence proportionate to the claim? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do text, figures, table and equations agree? | C-CONSISTENCY | whole paper |
| P-7 | How many samples were measured and is the spread shown? | C-STATISTICS | p.3, p.10 |
| P-8 | BKT: does R go to zero at TBKT, and does V∝I^α reach α=3 there? | ad hoc (BKT transport); benchmark: Saito, Nojima, Iwasa review [C-004] | Fig. 7c,d |
| P-9 | 2D Tinkham analysis: is the implied thickness below the coherence length, and are the angles and criterion shown? | ad hoc (angular critical field); benchmark: [C-004] | Fig. 7a,b |
| P-10 | Surface superconductivity: does the state share the bulk Tc, is Hc3/Hc2 taken with one criterion for one state, and is the surface altered to test it? | ad hoc (surface superconductivity); benchmark: Zeinali, Golod, Krasnov [C-005] | Fig. 6 |
| P-11 | Are second phases that superconduct near the observed temperature (Pb–Bi) excluded? | ad hoc (flux-grown crystals); benchmarks: [C-001], [C-002] | pp.5, 8 |
| P-12 | Heat capacity: does the normal-state fit conserve entropy, and could a jump at 8 K be resolved? | ad hoc (heat capacity); benchmark: thermodynamic identity (second-order transition), textbook, unverified | Fig. 3 |

Techniques: resistive transport, angular critical field, BKT analysis, heat capacity (items written); XRD, EDS, TEM, magnetometry (core cards only). No core card dropped.

## Part B: Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [16] Shang 2023 | parent-compound numbers for Table 1 | pp.6, 17–20 | matches | none | high |
| [32] Karn 2024 | Pb–Bi Tc; theory of origin | p.8 | matches | none | high |
| [33] Gutowska 2024 | Pb–Bi Tc | p.8 | matches | correction (10.1103/physrevb.110.214510 record) | high |
| [34] Xie 2023 | Pb–Bi films | p.8 | matches | correction on record | medium |
| [30] Guo 2020 | 2D–3D crossover analogy | p.6, p.9 | matches | none | medium |
| [31] Li 2007 | "coexistence in Bi2212" | pp.8, 13 | matches (record); content is La1.875Ba0.125CuO4 | none | medium |
| [40] Zeinali 2016 | surface superconductivity | pp.9, 24, 25 | matches | none | medium |
| [72] Saito 2016 | 2D analysis | pp.24, 25 | matches | none | medium |
| [14]/[23] Gati | pressure dependence (same work listed twice) | pp.2, 3 | matches | none | medium |
| [62]–[65] | Saint-James–de Gennes limit, Fig. 6b | p.21 | match | none | low |
| [74] Halperin–Nelson | BKT formula | p.25 | matches | none | medium |
| [24] Tinkham | GL theory | pp.20, 24 | book, not checked | — | medium |

Other references, background, low priority: [1]–[13], [15], [17]–[22], [25]–[28], [35]–[39], [41]–[61], [66]–[71], [73]. Records match where a DOI or arXiv id was checked, except [29] (Zhang et al.), whose DOI resolves to Shang et al. [16]. [1] and [24] were not checked (no identifier).

Citation-form problems:
- Fig. 6b labels do not match the list: LaRhSi3[61] (list: [63]), NbSe2[43] ([43] is Ru-doped CuIr2Te4), In2Bi[59] ([59] is FeSe), MgB2[60] ([60] is Clem), ZrB12[62] ([62] is MgB2), KxFe2−xSe2[50] ([50] is Stoner), CuxTiSe2[65] ([65] is MgB2).
- [14] and [23] are the same work.

Relevant work not cited: D. Saint-James and P. G. de Gennes, Phys. Lett. 7, 306 (1963), the origin of the 1.695 limit [C-009].
