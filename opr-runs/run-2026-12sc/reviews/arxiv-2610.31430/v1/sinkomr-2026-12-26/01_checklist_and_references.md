# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (a) GW-to-electromagnetic transduction in a static field; (b) resonant LC plus SQUID noise modelling; (c) ring-down Q measurement. Ad hoc items are written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the results available? | C-AVAILABILITY 1 | Data availability |
| P-2 | Is the code, or a complete description, available to repeat the optimization? | C-AVAILABILITY 2 | Sec. V |
| P-3 | Does each measured quantity carry an uncertainty? | C-UNCERTAINTY 1 | Sec. IV |
| P-4 | Are uncertainties and model assumptions carried into the projections? | C-UNCERTAINTY 2 | Secs. V, VI |
| P-5 | Is the calibration of instruments and constants (C at 4.2 K) described? | C-UNCERTAINTY 3 | Sec. IV |
| P-6 | Is there a comparison in which a claimed loss mechanism is absent? | C-CONTROLS 1 | Fig. 3 |
| P-7 | Are ordinary alternatives for headline interpretations tested? | C-CONTROLS 3 | Secs. II, IV |
| P-8 | Is every step from raw traces to Q described? | C-PROCESSING 1 | Fig. 3 |
| P-9 | Is the unprocessed data shown? | C-PROCESSING 2 | Fig. 3 |
| P-10 | Do tier-3 claims have evidence excluding ordinary explanations? | C-EVIDENCE 1 | Secs. II, V |
| P-11 | Is each headline claim supported by more than one independent line? | C-EVIDENCE 2 | all |
| P-12 | Do conclusions match results? | C-EVIDENCE 3 | abstract, Sec. VII |
| P-13 | Is any value beyond an established limit or best demonstration? | C-EVIDENCE 4 | Secs. IV, V |
| P-14 | Same values everywhere? | C-CONSISTENCY 1 | all |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Secs. IV, V |
| P-16 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3–5 |
| P-17 | Is the number of independent measurements stated? | C-STATISTICS 1 | Sec. IV |
| P-18 | Is the GW-to-flux coefficient derived for the stated mechanical boundary conditions (rigid, resonant or free magnet and pickup)? Benchmark: Domcke, Ellis, Rodd, arXiv:2408.01483 (C-001). | ad hoc | Sec. II |
| P-19 | Is the direct electromagnetic response's power of ωL, including symmetry cancellation, stated? Benchmark: Domcke et al., arXiv:2306.03125 (C-002). | ad hoc | Sec. II |
| P-20 | Is effective temperature from feedback treated as not improving signal-to-noise? Benchmark: Vinante et al., arXiv:0803.0470 (C-004). | ad hoc | Intro, Sec. V |
| P-21 | Are Q values demonstrated under conditions (field, shield, frequency) of the projected detector? Benchmark: Alesini et al., arXiv:1903.06547 (C-006). | ad hoc | Sec. IV |
| P-22 | Is the assumed SQUID energy resolution compared with demonstrated values? Benchmark: Vinante et al. 2002, doi:10.1088/0264-9381/19/7/402 (C-010). | ad hoc | Secs. III, V |

Dropped: C-CONTROLS 2 (randomization and blinding), C-CONSISTENCY 4 as a separate item (panels of Fig. 3 were compared under P-16), C-STATISTICS 2–4 (no significance tests; scatter is covered by P-9).

## Part B: Reference triage

Record checks by `verify_citations.py` on the 43 references with arXiv identifiers: all resolve to the cited work. The 15 flagged mismatches are differences between the arXiv year and the journal year. No notices were reported. References without an identifier were not looked up except where listed.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [36] Domcke, Ellis, Rodd (Magnets are Weber bars) | theoretical basis; sole support with [23] for "dominant contribution" | p. 3 | matches (year differs) | high |
| [23] Domcke et al., selection rules | theoretical basis | pp. 2, 4 | matches | high |
| [20] Vinante et al., feedback cooling | support for effective mK temperatures | pp. 2, 12 | matches | high |
| [29] Pappas et al., ABRACADABRA GW | circuit-technology benchmark | p. 2 | matches | medium |
| [45] Alesini et al., NbTi cavity | support for NbTi in field | p. 9 | matches | high |
| [46] Utschick thesis | sole support for HTS Q ∼ 10^7 at 14 T | p. 9 | not checked (no identifier) | high |
| [43], [44] Falferi, Bonaldi resonators | support for Q > 10^6 | pp. 7, 9 | looked up | medium |
| [26] Kolevatov et al. | Q ≃ 2.1e6 | p. 9 | matches (year differs) | medium |
| [19] Baggio et al. | benchmark | pp. 2, 5 | matches | medium |
| [38] Vinante et al. SQUID | readout technology | p. 4 | looked up | medium |
| [53] Bignotto et al. | isolation benchmark | p. 13 | looked up | low |
| [57], [59], [61] | magnet drift benchmarks | pp. 13–14 | [59], [61] match | low |
| [22], [42], [24], [30]–[35], [25], [37], [39]–[41], [49]–[52] | background and method | various | those with identifiers match | low |

Background, low priority: [1]–[18], [21], [27], [28], [47], [48], [54]–[56], [58], [60].

Incomplete or placeholder citations: none seen.

Relevant uncited work: none added. The points that matter are contained in references the paper already cites.
