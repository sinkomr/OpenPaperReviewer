# Phase 1: Checklist and reference triage

Techniques: XRD/φ-scan, XPS/EDS, SQUID magnetometry, magnetotransport (AHE scaling, MR, topological Hall), DFT/Berry curvature. Ad hoc items written for magnetometry, transport and topological Hall, and structure.

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis (Hall decomposition, K_eff, fits) described well enough to repeat? | C-AVAILABILITY | Sec. Hall, magnetization |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY | abstract, text, figures |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | D, F values |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3-6 |
| P-6 | Are headline quantities given with uncertainties? | C-UNCERTAINTY | AHC, AHA, ρ_THE, K_eff |
| P-7 | Is there a control in which the claimed effect should be absent? | C-CONTROLS | THE, LMR |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | THE, LMR, AHE |
| P-9 | Are processing steps described and raw data shown? | C-PROCESSING | Hall subtraction |
| P-10 | Do features survive reasonable processing choices? | C-PROCESSING | ρ_THE |
| P-11 | Is evidence proportional to tier-3 claims, with independent lines? | C-EVIDENCE | textures, Weyl, chiral anomaly |
| P-12 | Do conclusions match results? | C-EVIDENCE | abstract, conclusion |
| P-13 | Number of films/devices and replication stated? | C-STATISTICS | all measurements |
| P-14 | Is the Hall-to-magnetization mismatch tested for a two-component AHE (minor loops, same-piece M) before assigning a topological Hall effect? Benchmark: Kimbell et al., Commun. Mater. 3, 19 (2022); Tai et al., arXiv:2103.09878 | ad hoc | Fig. 6 |
| P-15 | Is phase purity established against phases whose reflections overlap the substrate's? Benchmark: Jenichen et al., arXiv:1506.05357 | ad hoc | Fig. 1(e) |
| P-16 | Is a negative MR in a ferromagnet tested against magnon suppression before a chiral anomaly? Benchmark: Raquet et al., PRB 66, 024433 (2002) | ad hoc | LMR |
| P-17 | Does the AHE scaling separate intrinsic from extrinsic terms with an independently varied residual resistivity? Benchmark: Tian, Ye, Jin, arXiv:0903.5360 | ad hoc | Fig. 4(g) |
| P-18 | Is the computed conductivity tensor component the one measured for this film orientation? Benchmark: unverified judgement (tensor symmetry) | ad hoc | Fig. 4(c) |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

Record check: Crossref search for each entry followed by `verify_citations.py`; 53 records matched and one ([17]) differed only in the year, which [17] as printed does not give. The record for [51] is doi:10.1103/physrevlett.108.267201.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [18] Belashchenko | source of a number (spin Hall angle) and of a claim | pp. 3, 12 | matches | none found | high |
| [17]/[22] Feng et al. (one work, listed twice) | sole support for skyrmions in Fe5Si3 | pp. 3, 10, 11, 15 | matches | none found | high |
| [38] Tian, Ye, Jin | basis of scaling method | p. 14 | matches | none found | high |
| [16] Zeng et al. | background (Mn5Ge3) | p. 3 | matches | none found | medium |
| [25] Skomski, [26] Seo | T_C of Fe5Si3; metallic transport | pp. 9, 11 | matches | none found | medium |
| [6] Li, [7] Bhattacharya, [8] Xu | comparison values | pp. 2, 14, 17 | matches | none found | medium |
| [30], [31], [32] | chiral-anomaly background | p. 11 | matches | none found | low |
| [34] Li et al., [36] Guin et al. | support for E_F shifting with T | p. 12 | matches | [34] has a published correction (doi:10.1038/s41467-020-18687-z) | medium |
| [20] Tao, [21] Wen | precedent for the epitaxy | p. 8 | matches | none found | low |

Background, low priority: [1]-[5], [9]-[15], [19], [23], [24], [27]-[29], [33], [35], [37], [39]-[54]. Records match; [44] has a published correction (doi:10.1073/pnas.1619858114).

Citation problems in the text: [17] and [22] are the same paper, as are [40] and [54]. The statement on an "observed large spin Hall angle (~0.15)" carries no citation at that point.

Relevant uncited work a reader would expect: Cao et al., Adv. Phys. Res. 2, 2200047 (2023) on the temperature window in which Fe5Si3 is stable.
