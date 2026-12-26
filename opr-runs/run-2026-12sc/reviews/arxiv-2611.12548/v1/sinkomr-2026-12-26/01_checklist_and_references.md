# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: scanning SQUID flux imaging; structure-factor and template analysis of occupancy maps; XY-model ground-state calculation; dV/dI transport. Ad hoc items are written for the first three and transport.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p. 5 |
| P-2 | Do filling factors, fractions and fields carry uncertainties and a stated calibration? | C-UNCERTAINTY | Figs. 3g, 4, S8 |
| P-3 | Are there control images (integer filling, other protocols) that separate equilibrium order from pinning or tip disturbance? | C-CONTROLS | S4, S5 |
| P-4 | Is every processing step (flux to occupancy, window, offsets) described and robust? | C-PROCESSING | S7, S8 |
| P-5 | Is the number of images and thermal cycles behind each statement given? | C-STATISTICS | Figs. 2–4, S6 |
| P-6 | Do panels presented as separate measurements show different data, and do device labels agree across figures? | C-CONSISTENCY | Figs. 2, 3, S6, S7 |
| P-7 | Do abstract and summary claims match specific results at the same strength? | C-EVIDENCE | abstract, summary |
| P-8 | Is each assigned unit cell shown to be the lowest-energy state, or one of the degenerate ones, and is the set of degenerate states listed? | ad hoc (Halsey 1985, C-002; Straley and Barnett 1993, C-004) | Fig. 3f, S9 |
| P-9 | Are imaged domain walls identified by type (which domains they separate)? | ad hoc (Denniston and Tang 1998, C-006) | Fig. 4b |
| P-10 | Is the claimed absence of a transport signature shown at a stated sensitivity and temperature comparable with imaging? | ad hoc (judgement; no verified benchmark) | Figs. 1, S3 |
| P-11 | Is novelty stated against earlier real-space imaging of vortex lattices in arrays and networks? | ad hoc (Vu et al. 1993, C-007; Runge and Pannetier 1993, C-009) | p. 1 |
| P-12 | Is the SQUID's own disturbance of the vortices tested? | ad hoc (judgement) | S4 |

No core card was dropped.

## Part B: Reference triage

Record checks were run with verify_citations.py.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [2] Teitel, Jayaprakash 1983 | theory basis: predicted lowest-energy states | pp. 1, 3, 5 | matches | high |
| [6] Kolahchi, Straley 1991 | theory: staircase structures | pp. 1, 5 | matches | high |
| [7] Straley, Barnett 1993 | sole support: f = 1/4 degeneracy in prior work | pp. 1, 4 | matches | high |
| [3] Halsey 1985 | theory basis | p. 1 | matches | medium |
| [30] Wang et al. 2026 | weak transport signatures follow reduced coherence | pp. 1, 5 | matches | high |
| [45] Denniston, Tang 1998 | herringbone excitations; S(q) method | pp. 4–5 | matches | high |
| [34] Vu et al. 1993 | prior imaging | p. 1 | matches as cited (no DOI in paper) | high (bears on novelty) |
| [33] Hallen et al. 1993 | prior imaging | p. 1 | matches | medium |
| [12] Poccia 2015; [19] Lankhorst 2018; [23] Bøttcher 2023 | current-driven minima-to-maxima | p. 2 | [12], [19] match; [23] first-author flag from the diacritic only | medium |
| [42] Stan et al. 2004 | vortex expulsion from narrow strips | p. 2 | matches | medium |
| [43] Bai et al. 2026 | same | p. 2 | not checked by script (no DOI in paper); Crossref lists 10.1103/b9sm-nl9c with matching title and article number | low |
| [18] Tesei, Théron 2009 | screening varies with temperature | p. 2 | matches | low |
| [44] Bishop-Van Horn, Moler 2022 | SuperScreen | S5 | matches | low |

Background, record matches unless noted: [1], [8], [10], [15], [17], [20] (the record carries a correction notice; no claim leans on it), [25] (cited under an earlier title; arXiv:2406.13819 v2 is titled "Spontaneous supercurrents and vortex depinning in two-dimensional arrays of φ0-junctions"), [29], [32], [37], [46]. Not checked (no identifier): [41]. Not checked (no identifier given and not looked up): [4], [5], [9], [11], [13], [14], [16], [21], [22], [24], [26]–[28], [31], [35], [36], [38], [39].

- Incomplete or placeholder citations: [40] "[URL will be inserted by publisher]".
- Relevant work not cited: K. Runge and B. Pannetier, EPL 24, 737 (1993), doi:10.1209/0295-5075/24/9/007, real-space decoration of vortex configurations in superconducting networks near low rational frustrations, with domain walls (C-009).
