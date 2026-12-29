# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards applied: all seven. Dropped items: C-CONTROLS 2 (blinding, randomization; not meaningful for this kind of measurement). Ad hoc items were written for: thin-film transport superconductivity, magnetic screening (TDO), topotactic nickelate synthesis, ARPES, and upper-critical-field analysis. There were no user concerns.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat, and is the supplement available? | C-AVAILABILITY | Methods, supplement |
| P-3 | Do headline quantities carry uncertainties, carried into derived values? | C-UNCERTAINTY | p, gamma, xi, d_sc, Tc |
| P-4 | Are calibrations described? | C-UNCERTAINTY | TDO, ARPES, composition |
| P-5 | Is each effect absent in a control where it should be? | C-CONTROLS | TDO, spacer, Ca/Sr films |
| P-6 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | intrinsic SC, disconnection |
| P-7 | Are processing steps described and robust? | C-PROCESSING | MDC fits, Fig. 4a map, Hc2 |
| P-8 | Do the headline claims rest on independent lines of evidence? | C-EVIDENCE | B, E groups |
| P-9 | Do conclusions go no further than results? | C-EVIDENCE | abstract, Discussion |
| P-10 | Is any value beyond established limits, and accounted for? | C-EVIDENCE | Hc2 above Pauli |
| P-11 | Are samples and values the same everywhere? | C-CONSISTENCY | Figs. 1-4 |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY | HP, gamma, xi, d_sc |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | all figures |
| P-14 | Do separate panels show separate data? | C-CONSISTENCY | all figures |
| P-15 | Are the number of films and the unit of replication stated per composition? | C-STATISTICS | B, C groups |
| P-16 | Are representative curves chosen by a stated rule, with scatter between films shown? | C-STATISTICS | Figs. 1, 2 |
| P-17 | Is the cation composition of each film measured, not only nominal? | ad hoc; C-004 (stoichiometry and quality matter for parent-film superconductivity) | p.1, p.3 |
| P-18 | Is residual apical oxygen (or hydrogen) after reduction excluded by measurement? | ad hoc; C-004 | p.2-3 |
| P-19 | Is diamagnetic screening shown with sign, background and field dependence? | ad hoc; unverified judgement | Fig. 1f |
| P-20 | Are ARPES resolution, Luttinger-fit procedure and error stated, and is linewidth sensitive enough for the disorder argument? | ad hoc; unverified judgement | Fig. 3 |
| P-21 | Is Hc2 anisotropy compared at the same reduced temperature and criterion? | ad hoc; C-010 (50 % criterion used in the comparison work) | Fig. 4b |

## Part B: Reference triage

Records were looked up with `verify_citations.py`. The reference list prints no DOIs; the DOIs used in the lookup were supplied by the reviewer. One supplied DOI for [15] resolved to another work (the reviewer's DOI was wrong; the paper's reference is correct, DOI 10.1021/acs.nanolett.4c06557). [11] and [20] were located by search. No notices were reported for any reference looked up.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [4] | Literature dome, Fig. 4a points, Hall comparison | p.1, p.3, p.4, Fig. 4 | matches | high |
| [7] | Hall comparison, Ca dome, xi values | p.3, p.5 | matches | high |
| [8] | Prior parent-limit signatures, Hall | p.1, p.3 | matches | high |
| [9] | Hall comparison | p.3 | matches | high |
| [12] | p of parent and doped films (Fig. 4a axis) | p.1, Fig. 4 | matches | high |
| [13], [14] | Novelty statement, prior parent films | p.1 | matches | high |
| [22] | Comparison data in Fig. 4b, anisotropy | p.5 | matches | high |
| [25] | Explanation of Hc2 upturn, anisotropy | p.5 | matches | medium |
| [35] | Electron-doped scenario | p.5-6 | matches | medium |
| [10] | Self-doping origin | p.1 | matches | medium |
| [11] | p and Fermi surface of NdNiO2 | p.1, p.3 | located (arXiv:2507.04378) | medium |
| [23] | R_H of NdNiO2 | p.3 | matches | medium |
| [15] | Novelty statement | p.1 | paper correct | medium |
| [2], [3] | Ca does not degrade quality | p.4 | matches | medium |
| [26], [28] | Anisotropy and xi comparison | p.5 | matches | medium |
| [34] | d+is proposal | p.5 | matches | medium |
| [18] | Literature point in Fig. 4a | Fig. 4 | matches | medium |

Background, low priority, records match: [1], [5], [6], [16], [17], [19], [21], [24], [27], [29], [30], [31], [32], [33]. Background, located by search only: [20].

Incomplete citations: none found. [35] prints its identifier twice (cosmetic).

Relevant work not cited: none named; searches in this run found no earlier report of zero resistance in uncapped parent films.
