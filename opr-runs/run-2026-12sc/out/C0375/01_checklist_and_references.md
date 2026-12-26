# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: superconducting-qubit T1 measurement; microwave resonator Qi extraction; finite-element energy-participation simulation; superconducting bump-interconnect characterization; fabrication process-split study. Ad hoc items were written for the first four.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | p. 6 |
| P-2 | Do reported quantities carry uncertainties, propagated into derived ones (tan δ, participation)? | C-UNCERTAINTY | Table I, Figs. 3-4 |
| P-3 | Is there a control in which each claimed effect should be absent, and are alternatives tested by measurement? | C-CONTROLS | Figs. 3, 4, 7 |
| P-4 | Are fitting, selection and exclusion steps described? | C-PROCESSING | Figs. 2, 3f |
| P-5 | Is the evidence proportionate and does each conclusion match a result? | C-EVIDENCE | Abstract, Sec. IV |
| P-6 | Do values and samples agree between text, figures, tables and appendices? | C-CONSISTENCY | all |
| P-7 | Are sample numbers, units of replication and scatter stated and consistent? | C-STATISTICS | Table I, Fig. 3f |
| P-8 | Qubit coherence: is T2 reported alongside T1 where "coherence" is claimed, and the Purcell estimate shown? | ad hoc: Rosenberg et al., npj QI 3, 42 (2017), which reports T1 and T2,echo for flip-chip qubits against a planar control | Sec. III |
| P-9 | Resonator loss: fit model, photon number near the qubit regime, and power dependence to separate TLS from other loss? | ad hoc: Wang et al., APL 107, 162601 (2015); Chang et al., PRL 134, 097001 (2025) | Fig. 3 |
| P-10 | Participation: does the simulated geometry match the device, and does the inferred loss tangent follow from Q and p? | ad hoc: Wang et al. (2015) | Figs. 4, 8, Table II |
| P-11 | Interconnect: is series resistance bounded (bump at a current antinode, DC chain or field test with a control)? | ad hoc: Rosenberg et al. (2017); Granel et al., arXiv:2604.25871 | Fig. 3, App. C |

No core card was dropped.

## B. Reference triage

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [6] Rosenberg 2017 | comparison: resistive loss of evaporated bumps | Sec. III | matches | high |
| [15] Granel 2026 | comparison; field behaviour | Sec. III, App. C | matches | high |
| [30] Chang 2025 | sole support: in-situ Au improves resonators | Sec. III | matches | high |
| [36] Barends 2010 | benchmark for Step 1 | Sec. III | matches | medium |
| [37] Kroll 2019 | benchmark for Step 1 | Sec. III | matches | medium |
| [35] Wang 2015 | basis of participation analysis | Sec. III, App. D | matches | medium |
| [34] Wenner 2011 | basis of participation analysis | Sec. III | matches | medium |
| [32] Klimov 2018 | support for T1 fluctuations | Sec. III | matches (title not given in the check's extraction) | medium |
| [29] Bal 2024 | in-situ encapsulation | Sec. II | matches | medium |

Background, low priority: [1-5, 7-14, 16-28, 31, 33, 38, 39, 42]. Records checked by DOI or arXiv identifier. Mismatches: [1] first author listed as a collaboration on the record, and the record carries a correction (doi:10.1038/s41586-026-10559-8, labels in Fig. 3a) [C-012]; background only. [9] the DOI linked in the paper (10.1038/s41578-021-00362-4) resolves to an unrelated article on antimicrobial therapies (Kalelkar et al.) [C-011]; the intended work is doi:10.1038/s41578-020-00262-z. [26] is "in preparation"; [40], [41] are data and code links.

Incomplete citations: [26] (in preparation), [40] and [41] (no identifier printed; links embedded).

Uncited work: none named.
