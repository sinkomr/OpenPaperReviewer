# Phase 1: Checklist and reference triage

Techniques behind the headlines: dc magnetization, longitudinal/Hall/angle-dependent magnetotransport, XRD/EDX, DFT+U with Wannier topology and Kubo SHC. Ad hoc items written for transport and for magnetic DFT.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are raw data or a repository available? | C-AVAILABILITY | all |
| P-2 | Can the calculations and fits be repeated from what is given? | C-AVAILABILITY | methods |
| P-3 | Do measured and derived values carry uncertainties? | C-UNCERTAINTY | Figs. 3-7, S2 |
| P-4 | Are uncertainties carried into fit parameters? | C-UNCERTAINTY | Fig. 4 |
| P-5 | Are calibration and geometry described? | C-UNCERTAINTY | transport |
| P-6 | Is there a null comparison (above TN; symmetry-required isotropy)? | C-CONTROLS | Figs. 6, 7 |
| P-7 | Are ordinary alternatives for the angle dependence and Hall shape tested? | C-CONTROLS | Figs. 4, 6, 7 |
| P-8 | Are antisymmetrization, normalization, offsets and fits described? | C-PROCESSING | Figs. 3-7 |
| P-9 | Is the evidence for the exceptional claim in proportion? | C-EVIDENCE | abstract |
| P-10 | Do conclusions match the results? | C-EVIDENCE | conclusions |
| P-11 | Same values everywhere (lattice, velocities, Weyl count, RRR)? | C-CONSISTENCY | all |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY | two-band fit, RRR |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2, 6, 7, 8 |
| P-14 | How many crystals were measured? | C-STATISTICS | transport, magnetization |
| P-15 | Do multi-carrier fit parameters regenerate both ρxx(H) and ρxy(H)? Benchmark: the two-band expressions as in the paper's Eqs. 2-3, checked by direct evaluation (unverified judgement as to external benchmark) | ad hoc | Fig. 4 |
| P-16 | Do angle scans respect the crystal symmetry in the paramagnetic state (Neumann's principle)? Unverified judgement (textbook) | ad hoc | Figs. 6, 7 |
| P-17 | Is the assumed magnetic structure measured or tested against incommensurate order? Benchmark: Nakano et al. on GdAlSi, arXiv:2503.14768 | ad hoc | DFT |
| P-18 | Do the calculated up and down channels obey the symmetry that defines the altermagnet? Benchmark: Šmejkal et al., PRX 12, 031042 | ad hoc | Figs. 2, 8, S8 |
| P-19 | Is the Weyl-point set closed under the magnetic point group, with energies and convention given? Unverified judgement | ad hoc | Tables S2-S3 |

No core card was dropped as a whole; the item on duplicated data (C-CONSISTENCY 4) found no repeated panels and is folded into P-13.

## Reference triage

Record check by `verify_citations.py` (DOIs supplied by the reviewer where the paper gives none); no correction or retraction notice was reported for any record checked.

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| [24] | same authors' earlier polycrystal study; claimed consistent | pp. 2, 4, 7 | matches (doi:10.1103/v2f2-hjvy) | high |
| [23] | GdAlSi transport comparison; AM characteristics | pp. 2, 5, 7 | matches | high |
| [25] | GdAlSi altermagnet; chiral anomaly not universal | pp. 4, 6 | matches | high |
| [8] | GdAlSi thin films | p. 2 | mismatch: listed as "A. Pogrebna et al."; DOI record 10.1021/jacs.4c14891 has first author Parfenov | medium |
| [39] | Fermi-level sensitivity | p. 8 | matches (arXiv; year field differs only) | medium |
| [34] | two-band precedent in PrAlSi | p. 7 | matches | medium |
| [42] | SHC benchmark | p. 13 | matches | medium |
| [41], [43] | SHC benchmarks | p. 13 | matches | low |
| [37], [38] | "no sign reversal" in related compounds | p. 7 | matches | medium |
| [16] | CrSb Weyl altermagnet | pp. 1-2 | matches by arXiv:2405.14777 | low |
| [31] | negative MR not universal | p. 6 | matches | low |
| [27] | spin-space group tool | p. 2 | matches (arXiv) | low |

Background, low priority: [1]-[7], [9]-[15], [17]-[22], [26], [28]-[30], [32], [33], [35], [36], [40], [44]. Of these [1], [2], [6], [9], [10], [18] matched; the others were not checked. [7] repeats [6], [22] repeats [17], [28] repeats [10].

Placeholder citations: "transport and topology []" (p. 2).

Relevant work not cited: Nakano et al., arXiv:2503.14768, report an incommensurate cycloid, not collinear order, in the sister compound GdAlSi. A reader would expect it because the paper's magnetic structure is assumed by analogy and calculation.
