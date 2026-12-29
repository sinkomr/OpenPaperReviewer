# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: high-resolution ARPES, spin-resolved ARPES, DFT/Wannier slab calculations. Ad hoc items were written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Are processing steps (fits, normalization, backgrounds) described and raw data visible? | C-PROCESSING | Figs. 3, 4 |
| P-3 | Are conclusions stated no more strongly than the results, with ordinary alternatives tested? | C-EVIDENCE, C-CONTROLS | abstract, conclusion |
| P-4 | Do numbers and figures agree across the paper? | C-CONSISTENCY | whole paper |
| P-5 | Do measured values carry uncertainties and calibration? | C-UNCERTAINTY | kF, vF, spin |
| P-6 | Are temperature, energy and momentum resolution stated and adequate for meV-scale statements? | ad hoc [C-011] | B-06, B-07 |
| P-7 | Are dispersions extracted (MDC/EDC) and overlaid with calculation for quantitative comparison? | ad hoc [C-011] | C-01 to C-03 |
| P-8 | Is the momentum scale calibrated? | ad hoc [C-011] | B-03 |
| P-9 | Are slab thickness, relaxation and broadening of the calculation given? | ad hoc (unverified judgement) | A-02, C-01 |
| P-10 | Are terminations identified independently, and are results reproduced across cleaves and photon energies? | ad hoc (unverified judgement); C-STATISTICS | B-10, B-11 |
| P-11 | Are spin data checked against symmetry (time-reversal pairs, mirrors), Sherman function and reversals reported? | ad hoc [C-009] | D-group |
| P-12 | Is topology or degeneracy tested by a criterion that trivial states would fail? | ad hoc [C-009]; C-CONTROLS | D-02, E-group |
| P-13 | Are matrix-element (final-state) spin effects tested by photon energy or light polarization, with statistics? | ad hoc [C-009], [C-010] | D-05 |
| P-14 | Is the energy scale against which bandwidths are judged stated? | C-EVIDENCE | F-04, F-05 |

Core cards used: all seven. Dropped items: randomization and blinding (not applicable to spectroscopy); image-duplication check gave nothing to report.

## Part B: Reference triage

Record checks by identifier lookup (scripts/verify_citations.py) for references with a DOI or arXiv id that the review could determine; the reference list prints no DOIs.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [12] | prior dispersion, kF, i-wave, gap ratio | pp. 1-5 | matches | none found | high |
| [47] | prior dispersion of both faces | p. 3 | arXiv record matches (year differs only in lookup) | none found | high |
| [20] | pairing theory, bandwidth criterion | pp. 1, 4, 5 | arXiv record matches | none found | high |
| [19] | chiral p-wave argument | pp. 1, 4 | matches (doi:10.1103/47vs-qgzk) | erratum, doi:10.1103/5l47-72d8 | medium |
| [29] | nomenclature, structure, hybridization | pp. 2, 4 | matches | correction listed on the record | medium |
| [25] | structure; spin splitting in PtBi2 | p. 2 | matches | none found | medium |
| [11] | arcs, kF, superconductivity | pp. 1-4 | matches | none found | high |
| [43] | prior kF | p. 3 | checked against arXiv:2505.09347 | none found | medium |

Background, low priority (record matches where looked up, no notice seen): [1], [7], [10], [13], [25], [44], [45], [46], [52], [53], [54], [58]. [14]: the arXiv record now carries a different title ("Surface-extended Andreev bound states…"), consistent with a later version. All others: not checked.

Incomplete citations: [37], the supplemental material, is "[URL to be inserted by publisher]".

Relevant work not cited: none that the argument depends on. For interpreting spin-ARPES, a reader would expect work on final-state spin effects [C-009], [C-010].
