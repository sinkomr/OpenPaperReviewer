# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: femtosecond pump-probe reflectance / optical Stark spectroscopy (ad hoc items written), gate-dependent reflectance (ad hoc item written), PL and PLE (core items only).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available, or described well enough to redo? | C-AVAILABILITY | whole paper |
| P-2 | Does each headline quantity carry an uncertainty with a stated origin? | C-UNCERTAINTY | Table I, p. 2-4 |
| P-3 | Are input-parameter and model uncertainties carried into derived quantities? | C-UNCERTAINTY | U1s1s, Table S3 |
| P-4 | Is the peak-intensity calibration described? | C-UNCERTAINTY | p. 9-10 |
| P-5 | Is there a measurement where the claimed effect should be absent? | C-CONTROLS | Fig. 1, 2, S9, S10 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | MoS2 incoherent signal, doping |
| P-7 | Is every processing step described and shown to be robust? | C-PROCESSING | SM VI |
| P-8 | Does each conclusion match a result in scope? | C-EVIDENCE | abstract, conclusion |
| P-9 | Do independent samples or methods support headline values? | C-EVIDENCE, C-STATISTICS | WS2, MoS2 |
| P-10 | Do values agree between text, tables, figures and SM? | C-CONSISTENCY | whole paper |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | Fig. 1e, 2, 4, Table I |
| P-12 | Is the scatter consistent with the stated error bars and fits? | C-STATISTICS | Fig. 3, S8 |
| P-13 | Is the biexciton zero crossing independent of pump intensity and compared with the pump bandwidth and linewidths? | ad hoc (ref. [36]) | Fig. 1e, S10 |
| P-14 | Is the pump free of real excitation (no residual shift or broadening at negative and positive delay)? | ad hoc (ref. [36]) | SM IV, VI |
| P-15 | Does the XP + XX detuning decomposition describe the data, and is the input Bohr radius stated? | ad hoc (refs. [36], [25]) | Eq. (1)-(3) |
| P-16 | Is charge neutrality shown at the measurement voltage with and without pump? | ad hoc (ref. [36]) | SM IV |

No core card was dropped.

## Part B: Reference triage

Record checks were run with the skill's verify_citations script on 2026-12-26.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| [36] Wegerhoff et al., PRL 2025 | method, WSe2/MoSe2 values, theory for ratio | p. 1-5, Table I | matches | high |
| [10] Shahnazaryan et al. 2017 | theory estimate of U | p. 1, 3, 5 | matches | high |
| [25] Goryca et al. 2019 | Bohr radii, exciton binding energies (input to U) | p. 1, 4, 5, S2 | matches | high |
| [44] Conway et al. 2022 | comparison, WS2 BX | p. 2 | matches | medium |
| [45] Kylänpää, Komsa 2015 | theory benchmark, screening | p. 2, 3 | matches | medium |
| [46] Cam et al. 2022 | theory benchmark | p. 2 | matches | medium |
| [47] Sie et al. 2015 | comparison, MoS2 BX | p. 2 | matches | medium |
| [48] Szyniszewski et al. 2017 | theory benchmark | p. 3 | matches | medium |
| [49] Mostaani et al. 2017 | theory benchmark | p. 3 | matches | medium |
| [50] Varga et al. 1998 | positronium analogy | p. 3 | matches | medium |
| [52] Barachati et al. 2018 | comparison, WS2 U | p. 4 | matches | medium |
| [55] Noh et al. 2014 | defect formation energy | p. 5 | matches | medium |
| [57] Jeong et al. 2019 | defect formation energy, densities | p. 5 | matches | medium |
| [58] Sigger et al. 2022 | defect absorption small | p. 5 | matches | medium |

Background, low priority, record matches where checked: [5], [24], [30], [31], [34], [42], [43], [53], [54], [56]. Background, low priority, not checked (no identifier given in the paper and none looked up): [1]-[4], [6]-[9], [11]-[23], [26]-[29], [32], [33], [35], [37]-[41], [51], [59]-[72]. No notices were reported for any checked record.

Incomplete or placeholder citations: none found. Uncited relevant work: none named.
