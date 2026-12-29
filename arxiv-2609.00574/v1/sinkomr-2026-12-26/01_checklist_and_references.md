# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: single-crystal and powder XRD, transport at ambient and high pressure, DC magnetometry, DFT. Ad hoc items are written for XRD, high-pressure transport and magnetometry. All core cards apply; C-CONTROLS item 2 (blinding, randomization) is dropped as not applicable to a single-compound synthesis study.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | p. 15 |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | §4 |
| P-3 | Do reported quantities carry uncertainties? | C-UNCERTAINTY | Table 1, Figs. 1–3 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | angles, TDW, wt.% |
| P-5 | Are instrument calibrations described? | C-UNCERTAINTY | §4 |
| P-6 | Is there a comparison where the effect should be absent? | C-CONTROLS | Figs. 2, 3 |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | DW, insulating state, no SC |
| P-8 | Are processing steps described? | C-PROCESSING | derivatives, fits |
| P-9 | Is unprocessed data shown for headline results? | C-PROCESSING | Figs. 2, 3 |
| P-10 | Do features survive processing choices? | C-PROCESSING | TDW tangents |
| P-11 | Is the evidence proportionate for each claim? | C-EVIDENCE | all |
| P-12 | Do independent methods support each headline claim? | C-EVIDENCE | DW, structure |
| P-13 | Do conclusions match results? | C-EVIDENCE | abstract, §3 |
| P-14 | Is any value beyond established limits or far from others? | C-EVIDENCE | pellet ρ, Curie constant |
| P-15 | Are sample names and values consistent everywhere? | C-CONSISTENCY | all |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY | Table 1, angles, M units |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–4 |
| P-18 | Do separate panels show separate data? | C-CONSISTENCY | Fig. 2a/b, Fig. 3 |
| P-19 | Is the number of independent samples stated? | C-STATISTICS | transport, DAC |
| P-20 | Are effect sizes given, not only statements? | C-STATISTICS | suppression claims |
| P-21 | Are selection choices disclosed? | C-STATISTICS | crystals chosen |
| P-22 | Is the scatter consistent with the measurement? | C-STATISTICS | Figs. 2, 3 |
| P-23 | Is the SXRD model validated (residuals, twinning, occupancies, checkCIF-type alerts)? | ad hoc: A. L. Spek, Acta Cryst. D65, 148 (2009), doi:10.1107/S090744490804362X | Table 1 |
| P-24 | Is phase purity quantified and its effect on bulk measurements addressed? | ad hoc: unverified judgement | Figs. 1b, 2 |
| P-25 | Is the pressure-transmitting medium stated and its hydrostaticity considered? | ad hoc: S. Klotz et al., J. Phys. D 42, 075413 (2009), doi:10.1088/0022-3727/42/7/075413 | §4.2 |
| P-26 | Is the Curie-Weiss analysis checked against physically expected moments and Sm3+ Van Vleck terms? | ad hoc: S. Mugiraneza and A. M. Hallas, Commun. Phys. 5, 95 (2022), doi:10.1038/s42005-022-00853-y | Fig. 2c |
| P-27 | Is a claimed spin-glass state tested by frequency-dependent AC susceptibility? | ad hoc: same as P-26 | p. 7 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 68 of 69 references ([62] has no identifier). 66 matched at once; [23] and [46] matched after rejoining a DOI split across lines. Notices: [22] has a correction (doi:10.1038/s41586-026-10335-8); [24] has a correction (doi:10.1038/s41563-025-02394-5). Both are background here. [18] now carries a different title on arXiv ("Bulk superconductivity up to 96 K in pressurized nickelate single crystals") from the one listed; same record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [42] | La angle 165.6(6)°, Tc 30 K, transition 13–15 GPa | pp. 2, 4, 5, 9 | matches | high |
| [45] | Pr Tc 40.5 K, angle, transition >35 GPa | pp. 2, 4, 9 | matches | high |
| [54] | Nd angle in Fig. 1d | pp. 4, 5 | matches | medium |
| [55] | TDW–angle correlation | p. 7 | matches | high |
| [46] | DW suppression as prerequisite | p. 2 | matches | high |
| [31] | helium medium and La5Ni3O11 SC | p. 9 | matches | medium |
| [47] | La, Pr, Nd are the known single-Ln phases | p. 2 | matches | medium |
| [38] | monoclinic structure, angles | p. 2 | matches | medium |
| [50] | Pbca structure type | p. 5 | matches | medium |
| [35], [36] | Nd DW at 162 K, metal-to-metal | pp. 2, 7 | matches | medium |
| [32] | La DW at 136 K | pp. 2, 7 | matches | medium |
| [17] | tilt reduces overlap, raises resistivity | p. 7 | matches | medium |
| [10], [13], [14], [56] | oxygen deficiency and weak insulation | p. 7 | matches | medium |
| [40] | three dz2 bands in La4Ni3O10 | p. 10 | matches | medium |
| [48] | tolerance factor | pp. 2, 5 | matches | medium |
| [18] | La2SmNi2O7 Tc > 90 K | p. 2 | matches | medium |

Background, low priority: [1–9], [11], [12], [15], [16], [19–30], [33], [34], [37], [39], [41], [43], [44], [49], [51–53], [57–69].

Incomplete or placeholder citations: none found. Relevant uncited work: none named.
