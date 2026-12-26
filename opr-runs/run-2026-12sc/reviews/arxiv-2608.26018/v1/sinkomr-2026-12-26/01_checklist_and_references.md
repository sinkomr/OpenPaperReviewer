# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (T1) parametric reservoir engineering with a pumped two-mode-squeezing interaction; (T2) relaxation and coherence-time measurement with dispersive readout; (T3) randomized benchmarking (RB); (T4) Lindblad simulation, including the ancilla simulations of SI VI. Ad hoc items were written for T1, T2, T3 and T4.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available, and where? | C-AVAILABILITY | p.6 |
| P-2 | Are analysis code and detail enough to redo the analysis? | C-AVAILABILITY | SI III, V |
| P-3 | Same values and samples everywhere? | C-CONSISTENCY | all |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | Table I, Eq. (3), Tables S3, S4 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4, S7, S11-S14 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 2, 3, S3, S4 |
| P-7 | Is there a comparison with the effect absent? | C-CONTROLS | gain-off points |
| P-8 | Is expectation bias limited (ordering, blinding, fixed analysis)? | C-CONTROLS | acquisition |
| P-9 | Is each ordinary alternative tested by measurement? | C-CONTROLS | T1 limits, T2 loss |
| P-10 | Is evidence in proportion to each claim? | C-EVIDENCE | headline claims |
| P-11 | More than one independent line of evidence? | C-EVIDENCE | gain calibration |
| P-12 | Conclusions no stronger than results? | C-EVIDENCE | abstract, p.5-6, SI VI |
| P-13 | Any value beyond an established limit? | C-EVIDENCE | T1, F |
| P-14 | Is every processing step described? | C-PROCESSING | readout, fits |
| P-15 | Are unprocessed traces shown or available? | C-PROCESSING | Figs. 3d, 3f, 4 |
| P-16 | Do results survive processing choices (fit form)? | C-PROCESSING | Table S3 |
| P-17 | Sample size and unit of replication stated? | C-STATISTICS | one device, one cooldown |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS | Table I |
| P-19 | Analysis choices and exclusions disclosed? | C-STATISTICS | interleaved runs |
| P-20 | Scatter consistent with measurement noise? | C-STATISTICS | Figs. 3, S10 |
| P-21 | Uncertainty stated and how obtained? | C-UNCERTAINTY | all values |
| P-22 | Uncertainty carried into derived quantities? | C-UNCERTAINTY | ggain, ratios |
| P-23 | Calibration described (readout, pump)? | C-UNCERTAINTY | SI V.A |
| P-24 | (T1) Is the pump-frequency selectivity analysed with the correct resonance condition for the number of pump photons? Benchmark: the paper's own Eq. (S44); no outside source needed | ad hoc | Eq. (S79), Fig. S7 |
| P-25 | (T2) Are steady-state populations and leakage out of the encoded subspace measured under the drive? Benchmark: unverified judgement | ad hoc | Fig. 3 |
| P-26 | (T3) Are RB decay curves, sequence numbers, gate set and fidelity definition given? Benchmark: Magesan et al., PRL 106, 180504 (2011) [C-006] | ad hoc | Fig. 4 |
| P-27 | (T4) Does the simulation reproduce the measured steady state as well as the time constant? Benchmark: unverified judgement | ad hoc | Fig. 3c,d |
| P-28 | (T4) Are compared schemes given the same number of repetitions and resources? Benchmark: logic | ad hoc | SI VI |

No core-card item was dropped.

## Part B: Reference triage

Record checks were run with `verify_citations.py` in this phase.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [32]-[34] | support: prior noise-biased qubits use specialized elements | p.1 | matches (DOIs) | medium |
| [35], [36] | basis of κgain formula / reservoir engineering | p.2 | matches | medium |
| [37], [38] | multi-photon transitions as candidate cause | p.3, p.6 | [37] arXiv record dated 2025, journal 2026; [38] matches | medium |
| [39] | echo refocuses low-frequency noise | p.4 | matches | low |
| [40], [41] | two-photon g-f drive | p.4 | [40] found under doi:10.1103/yx15-jyl7; [41] first DOI tried was wrong, work read as arXiv:2306.10162 (record later confirmed in Phase 7 as doi:10.1038/s41467-025-67766-6) | medium |
| [45] | RB method (with [43], [44]) | p.5 | matches | medium |
| [47] (= [61]) | 0.1 % thermal population | p.6 | matches | high |
| [50] | exponential bit-flip suppression in |g⟩-|n⟩ extension | p.6 | no identifier in the list; found as arXiv:2608.25959 | medium |
| [51] | ancilla-syndrome framework | p.6, SI VI | matches | medium |
| [53] | bias-preserving CX no-go for two-level systems | p.6 | matches | high |

Background (low priority): [1]-[31] except those above, [42]-[44], [46], [48], [49], [52], [54]-[60], [62]-[79]. Of those looked up, [10], [17], [19], [30], [46], [49], [54], [60], [62], [67], [6], [22] match; [13] is listed by the arXiv record under a collaboration name, not "Abraham" (the same identifier). The others have no identifier in the reference list and were not checked. No retraction or correction notice was reported by the lookup.

- Incomplete or placeholder citations: [50] has no identifier ("arXiv preprint (submitted)"). [47] and [61] are the same work.
- Uncited work: none that the review can name from a source opened in this run.
