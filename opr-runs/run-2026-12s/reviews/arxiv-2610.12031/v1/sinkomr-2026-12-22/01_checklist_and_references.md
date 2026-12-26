# Phase 1: checklist and reference triage

## Part A: checklist

Techniques that matter to the headline: XRD structural analysis, current-induced switching, harmonic Hall voltage, DFT spin Hall conductivity. Ad hoc items were written for all four.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do headline values carry uncertainties and calibration? | C-UNCERTAINTY | Figs. 1-4 |
| P-3 | Are there controls where the effect should be absent (undistorted or symmetric film)? | C-CONTROLS | pp. 6-9 |
| P-4 | Is each processing step (fits, derived K_U, SR, J_c) described? | C-PROCESSING | Figs. 1-3 |
| P-5 | Do conclusions match results, and is evidence proportional to the claim? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values agree between text, figures and equations, and recompute? | C-CONSISTENCY | whole paper |
| P-7 | Are the number of devices and films, and the scatter, stated? | C-STATISTICS | Figs. 2, 3 |
| P-8 | Is the in-plane lattice constant measured (reciprocal-space map), as strain claims require? Benchmark: C-006 reports both a and c against thickness. | ad hoc (XRD) | Fig. 1 |
| P-9 | Does the harmonic analysis treat the planar Hall correction and thermoelectric terms? Benchmarks: C-009, C-010. | ad hoc (harmonic Hall) | Eq. (1), Fig. 3 |
| P-10 | Are interfacial spin-orbit torques from the substrate or cap excluded? Benchmarks: C-011, C-001. | ad hoc (switching / torque) | p. 8 |
| P-11 | Does the bulk torque per unit thickness behave as a bulk torque should? Benchmark: C-010. | ad hoc (torque) | Fig. 3d |
| P-12 | Are the SHC tensor component, k-mesh convergence, disorder treatment and strain geometry given? Unverified judgement: no benchmark source was opened. | ad hoc (DFT) | Fig. 4 |

## Part B: reference triage

Records were looked up with Crossref and `verify_citations.py`; 34 of the 38 entries matched by script, [36] is a repository URL (not checked), and three lookups failed with rate limits after a Crossref search had returned a matching record.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [17] | bulk SOT in a single layer; comparison | p. 2 | matches | none found | medium |
| [23] | Co2MnGa SHE; strain-driven self-induced torque | p. 2 | matches | none found | high |
| [26] | sole group for "Co2MnGa large SHE" | p. 2 | matches | erratum (Phys. Rev. Lett. 122, 059901) | high |
| [27], [28] | same statement | p. 2 | matches | none found | high |
| [31] | PMA from distortion; Al cap | pp. 3 | matches | none found | medium |
| [32] | Mn content, lattice expansion, distortion | pp. 3, 4 | matches | none found | medium |
| [33] | 1/t contrast; PMA | pp. 3, 4, 7 | title differs: cited "Mn1+xCo1-xAl", record "Mn1+xCo2-xAl" | none found | medium |
| [37] | basis of the harmonic analysis | p. 6 | matches | none found | high |
| [38] | theory for large SHC in Heusler compounds | p. 9 | matches | none found | high |

Background, low priority (records match): [1]-[16], [18]-[22], [25], [29], [30], [34], [35]. [24] carries a publisher correction (doi:10.1002/advs.202504185). [36] not checked.

Incomplete citations in text: none found. The text has no entry for the S1-S7 supplementary items.

Relevant work not cited: Chen et al., Nat. Commun. 7, 13802 (2016) [C-011] reports an interfacial spin-orbit torque at a single-crystal Fe/GaAs(001) interface; a reader would expect it because these films are grown on GaAs(001).
