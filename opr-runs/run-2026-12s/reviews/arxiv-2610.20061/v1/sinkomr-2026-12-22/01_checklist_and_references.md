# Phase 1: Checklist and reference triage

Techniques central to the headline: magneto-optical polarimetry (Kerr rotation) under rotating field (ad hoc items P-14 to P-18); first-principles Berry-curvature calculation (P-19, P-20). Film growth and magnetometry were not given separate ad hoc items.

## Part A: Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Data for main results available and where? | C-AVAILABILITY | p. 15 |
| P-2 | Analysis and code described well enough? | C-AVAILABILITY | Figs. 3d, 4 |
| P-3 | Uncertainty stated on reported quantities? | C-UNCERTAINTY | Figs. 2, 3 |
| P-4 | Uncertainty and assumptions propagated to derived results? | C-UNCERTAINTY | Fig. 3d |
| P-5 | Calibration of instruments described? | C-UNCERTAINTY | Methods |
| P-6 | Control where effect should be absent? | C-CONTROLS | Fig. 2 |
| P-7 | Alternatives tested by measurement? | C-CONTROLS | Figs. 2, 3 |
| P-8 | Processing steps described and robust? | C-PROCESSING | antisymmetrization, fits |
| P-9 | Evidence in proportion to tier-3 claims, independent lines? | C-EVIDENCE | abstract |
| P-10 | Conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-11 | Same values and labels everywhere? | C-CONSISTENCY | Figs. 2, 3 |
| P-12 | Figures show what the text says; separate panels separate data? | C-CONSISTENCY | all |
| P-13 | Sample number, replication and scatter stated and sensible? | C-STATISTICS | Figs. 2, 3 |
| P-14 | Is the in-plane-field signal separated from polar Kerr due to field tilt (angle harmonics, high field)? Benchmark: in-plane AHE analysis, Nakamura et al. (arXiv:2405.16722), which subtracts the one-fold out-of-plane component. | ad hoc | Figs. 2, 3b |
| P-15 | Are 60° twin domains quantified? Benchmark: same source (single-domain films stated essential). | ad hoc | Methods |
| P-16 | Is the odd-in-B rotation separated from linear birefringence by polarization angle? Benchmark: unverified judgement. | ad hoc | Fig. 3a |
| P-17 | Are saturation fields and anisotropy used consistently? Benchmark: arXiv:2405.16722. | ad hoc | Figs. 3b, 3d |
| P-18 | Does the angular dependence of a normal-incidence in-plane-M Kerr signal relate to prior reports? Benchmark: Pan et al. (arXiv:2412.09857). | ad hoc | abstract |
| P-19 | Do computed Ωz maps obey the point-group symmetry? Benchmark: unverified judgement (symmetry logic). | ad hoc | Fig. 4 |
| P-20 | Is a DC Berry curvature compared with a finite-frequency response on a stated basis? Benchmark: unverified judgement. | ad hoc | pp. 8 |

## Part B: Reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 20 Nakamura et al., PRL 133, 236602 (2024) | growth, structure; closest prior work | pp. 4, 5 | matches | none found | high |
| 18 Watanabe et al., arXiv:2603.12502 | theoretical basis of spin-induced ferroaxiality | pp. 2, 4, 9 | matches | none found | high |
| 17 Yang, Huang, Cheong, JPCM 37, 195801 (2025) | theoretical basis | pp. 2, 4 | matches (title, authors, volume) | none found | medium |
| 21 Soh et al., PRB 98, 064419 (2018) | structure, magnetic order | p. 4, 5 | matches | none found | medium |
| 19 Ohno et al., PRB 105, L201101 (2022) | lattice parameters for calculation | pp. 4, 15 | matches | correction on record (2023-12-11); content not read | medium |
| 35 Perdew, Ernzerhof, Burke, J. Chem. Phys. 105, 9982 (1996) | cited for PBE | p. 15 | matches its own record but is not the PBE functional paper | none found | low |

Background, low priority: 1–16, 22–34, 36–41 (record lookup was run on 5, 6, 8, 10, 11, 15, 26; ref. 5 matches by Crossref title search, doi:10.1038/s41535-020-0235-3; others not checked).

Placeholder citations: none seen.

Relevant work not cited:

- Pan et al., "Orthogonal Geometry of Magneto-Optical Kerr Effect…", arXiv:2412.09857: normal-incidence Kerr rotation odd in in-plane magnetization with 120° periodicity. A reader expects it next to a claim that this effect is new.
- Nakamura et al., arXiv:2507.21458: in-plane AHE in EuCd₂Sb₂ films, linear in field above saturation. It bears directly on Fig. 3b.
- Ref. 20 is cited, but its in-plane anomalous Hall result in the same material is not mentioned.
