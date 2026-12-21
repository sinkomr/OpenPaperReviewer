# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards all apply. Ad hoc items were written for: self-organizing-map clustering, inverse device modeling, and MD/plasma forward simulation. Ad hoc benchmarks are unverified judgement (no source opened as a benchmark).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available in a repository? | C-AVAILABILITY | Data statement |
| P-2 | Is analysis code available or fully described? | C-AVAILABILITY | SOM, KDE, CIC, MD |
| P-3 | Do headline numbers carry uncertainties, propagated to derived values? | C-UNCERTAINTY | Figs. 5, 6, 8 |
| P-4 | Are instruments calibrated and described? | C-UNCERTAINTY | I-V measurement |
| P-5 | Is there a comparison where the effect should be absent? | C-CONTROLS | Regimes, radial trend |
| P-6 | Were alternatives to headline interpretations tested? | C-CONTROLS | Sec. III |
| P-7 | Is every processing step described and robust? | C-PROCESSING | Normalization, KDE, re-centering |
| P-8 | Do conclusions match results in strength? | C-EVIDENCE | Abstract, IV |
| P-9 | Is there independent evidence for each headline claim? | C-EVIDENCE | Descriptor, Cu coupling |
| P-10 | Do any values exceed established limits? | C-EVIDENCE | Defect densities |
| P-11 | Are values and samples consistent throughout? | C-CONSISTENCY | Text vs figures |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY | Eq. 1, Fig. 6b |
| P-13 | Are independent units and counts per condition stated? | C-STATISTICS | 50,000 curves, 50 wafers |
| P-14 | Are analysis choices disclosed? | C-STATISTICS | class aggregation |
| P-15 | Is cluster number and continuity tested against a null or stability measure? | ad hoc (SOM, unverified judgement) | II A |
| P-16 | Are inverse-model parameters identifiable (unique fit, sensitivity)? | ad hoc (inverse modeling, unverified judgement) | II B |
| P-17 | Are inverse-model inputs independent of the data they are later compared with? | ad hoc (inverse modeling, unverified judgement) | II B |
| P-18 | Is forward simulation run over the conditions it is used to explain (power, O2)? | ad hoc (simulation, unverified judgement) | II C |
| P-19 | Are forward predictions compared quantitatively with measurement? | ad hoc (simulation, unverified judgement) | II C |

Dropped: none.

## Part B: Reference triage

Record checks with DOIs were run with verify_citations.py (14 of 14 matched; no correction or retraction reported).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [32] Yarragolla et al., arXiv:2609.10799 | basis of CIC model and of the defect densities | I, III, V B | matches | high |
| [40] Brusa 2003 | support for MD density trend | II C | matches | high |
| [43] Bell and Ley 1988 | comparison for transition | III | matches | medium |
| [38] Šimurka 2018 | comparison for density and stress | II C | matches | medium |
| [39] Bhatt 2007 | comparison for stress | II C | matches | low |
| [44] Lefèvre 2001 | comparison for densification | III | matches | medium |
| [45] Guzman 2015 | support for Cu transport dependence | III | matches | medium |
| [31] Lamprecht 2026 | Cu pancakes, area dependence | I, III | matches | medium |
| [30] Lamprecht 2025 | device stack | I | matches | low |
| [37] Ugwumadu 2023 | SiO2-like regime | II C | matches | medium |
| [41] Strand 2024 | caveat on V_O meaning | III | matches | low |
| [58],[59] | O2 fraction tuning window | V B | [58] matches; [59] not checked | low |

Background, low priority (not checked unless listed above): [1]-[29] except as noted, [33]-[36], [42], [46]-[57], [60]-[91]. [27] and [29] were checked and match.

Incomplete citations: none found as placeholders. [50] prints "\. Duchesnay" (formatting).

Uncited relevant work: none named.
