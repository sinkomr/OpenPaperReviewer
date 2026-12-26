# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. Dropped items: C-CONTROLS 2 (blinding/randomization; engineering device characterization) and the image-duplication question of C-CONSISTENCY 4 is kept only as "different panels show different data".

Techniques: dispersive single-shot readout, randomized benchmarking, T1 against Purcell model. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | back matter |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | readout, RB, T1 |
| P-3 | Does each quantity carry a defined uncertainty? | C-UNCERTAINTY | fidelities, T1 |
| P-4 | Are uncertainties carried into derived quantities (Purcell limit)? | C-UNCERTAINTY | Eq. (3), Fig. 3c |
| P-5 | Is calibration described (S21 reference level)? | C-UNCERTAINTY | Fig. 1d,h |
| P-6 | Is there a comparison without the filter? | C-CONTROLS | T1, readout, gates |
| P-7 | Are ordinary alternatives to each interpretation tested? | C-CONTROLS | order dependence |
| P-8 | Is every processing step described? | C-PROCESSING | readout classification, T1 fits |
| P-9 | Do features survive processing choices? | C-PROCESSING | T1 at the dissipation mode |
| P-10 | Are conclusions no stronger than results, with independent support? | C-EVIDENCE | abstract, discussion |
| P-11 | Do values and samples agree across text, figures and supplement? | C-CONSISTENCY | whole paper |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY | Eqs. (1)-(2), Table I |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 3, 4, S4 |
| P-14 | Are sample sizes and the unit of replication stated? | C-STATISTICS | all averages |
| P-15 | Are effects judged by size and spread? | C-STATISTICS | Fig. 3b |
| P-16 | Are exclusions and representative choices disclosed? | C-STATISTICS | Figs. 2, 3c |
| P-17 | Is the readout fidelity definition, shot count and integration time stated? | ad hoc; Walter et al. [C-006] | Fig. 2 |
| P-18 | Is the RB error stated per Clifford or per gate, with gate length and uncertainty? | ad hoc; Magesan et al. [C-007] | Fig. 2d,g |
| P-19 | Is the Purcell comparison made against a filterless limit with stated g, detuning, κ, and multimode effects considered? | ad hoc; Houck et al. [C-005] | Fig. 3c |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [39] Ding et al. | prior HPF/LPF diplexer; "dissipation mode" | intro, design, reset | matches (arXiv:2407.21332) | none found | high |
| [40] Smitham et al. | high-pass filter cited for the diplexer | intro | matches (arXiv:2503.10750) | none found | high |
| [22] Sete et al. | Purcell limit, Eq. (3) | p. 4 | matches (doi:10.1103/PhysRevA.92.012325) | none found | high |
| [26] Bronn et al. | example of earlier Purcell filters | intro | matches (doi:10.1063/1.4934867) | none found | medium |
| [49] Nigg et al. | black-box quantization, Eq. (4) | p. 5 | matches (doi:10.1103/PhysRevLett.108.240502) | none found | medium |
| [9] Houck et al. | Purcell channel | intro, p. 4 | matches (doi:10.1103/PhysRevLett.101.080502) | none found | medium |
| [15] Chen et al. | multilevel readout | p. 4 | matches (doi:10.1038/s41534-023-00689-6) | correction on record (doi:10.1038/s41534-023-00709-5) | medium |
| [43] Pozar | filter synthesis | pp. 2-3 | not checked (book; the entry is garbled) | not checked | medium |

Background, low priority: [1]-[8], [10]-[14], [16]-[21], [23]-[25], [27]-[38], [41], [42], [44]-[48], [50]-[54] and Supplementary [1]-[6]. Records of [16], [18], [20], [21], [24], [32]-[35], [37], [38], [54] match on arXiv (first author and year; titles not printed in the paper). The other entries carry no DOI or arXiv identifier and were not checked.

Incomplete citations: [43] is printed as "D. M. Pozar, Fourth Editions, University of Massachusetts at Amherst, John Wiley & Sons, Inc, 26 (2012)", without the book title.

Relevant work not cited: none added. The closest prior work found, [39] and [40], is in the list.
