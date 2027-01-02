# Checklist and references

## Part A: Checklist

Techniques: ABAA resistance tuning with in-situ room-probe readout; Al/AlOx/Al shadow-evaporated junction geometry; breakdown counting. Ad hoc items were written for all three. No core card dropped entirely; C-STATISTICS 3 (stopping rule part) and C-PROCESSING 3 have little scope here because no fitting or filtering is shown.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis available? | C-AVAILABILITY | whole paper |
| P-2 | Are uncertainties given, defined and carried through? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Is there a comparison in which the effect should be absent? | C-CONTROLS | ABAA runs |
| P-4 | Are ordinary alternatives tested for each headline interpretation? | C-CONTROLS | pp. 3–4 |
| P-5 | Are processing steps from R to ΔRN/RN stated? | C-PROCESSING | p. 2 |
| P-6 | Does each conclusion follow from a result, no more strongly? | C-EVIDENCE | abstract, conclusion |
| P-7 | Is there more than one independent line of evidence for each mechanism? | C-EVIDENCE | pp. 3–4 |
| P-8 | Do values and samples agree between figures and text? | C-CONSISTENCY | Figs. 2–4 |
| P-9 | Do figures carry labels and units that allow checking? | C-CONSISTENCY | Figs. 1–4 |
| P-10 | Is n stated, with the unit of replication? | C-STATISTICS | Figs. 2–4 |
| P-11 | Are exclusions (broken or outlying junctions) disclosed? | C-STATISTICS | Figs. 2–4 |
| P-12 | Are heated-only, unbiased junctions compared with ABAA-treated ones? (benchmarks: Pappas et al., Communications Materials 2024; Kennedy et al., PRL 2025) | ad hoc | Fig. 2, all ΔRN/RN |
| P-13 | Is resistance drift or relaxation after tuning measured? (benchmark: Wang et al., arXiv:2407.06425) | ad hoc | framework claim |
| P-14 | Are actual junction dimensions measured for the area and aspect-ratio series? (benchmark: Korshakov et al., Sci. Rep. 2024, which tabulates sidewall contribution; its use of measured sizes is not a requirement it states, so this item is unverified judgement) | ad hoc | Fig. 4 |
| P-15 | Is barrier thickness measured or bounded before it is used as a cause? (benchmark: Zeng et al., J. Phys. D 2015) | ad hoc | p. 4 |
| P-16 | Is breakdown defined, with counts and intervals? (no benchmark verified: unverified judgement) | ad hoc | Fig. 3b |

## Part B: Reference triage

Record checks by `scripts/verify_citations.py` on the identifiers in the arXiv source's bibliography; no notices were reported for any.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [36] Pappas 2024 | ABAA method; sub-micron temperature and area behaviour (main outside support) | pp. 1–4 | matches | none found | high |
| [37] Kennedy 2025 | creep regime and pulse timing; area dependence | pp. 1, 2, 4 | matches | none found | high |
| [12] Wang 2024 | ABAA protocol; temperature dependence | pp. 1, 2 | matches | none found | high |
| [33] Korshakov 2024 | aspect-ratio/sidewall sensitivity | p. 4 | matches | none found | medium |
| [38] Cabrera–Mott 1949, [46] Cai 2012 | theoretical basis of thicker barrier with exposure | p. 4 | matches | none found | medium |
| [6] Ambegaokar–Baratoff | Ic ∝ 1/RN | p. 1 | matches | none found | low |
| [42]–[45] | exposure = pressure × time | p. 4 | matches | none found | medium |
| [16], [21], [39], [40] | fabrication technique | p. 2 | matches | none found | medium |

Background, low priority: [1]–[5], [7]–[11], [14], [15], [17]–[20], [22]–[30], [32], [34], [35], [41] match; [13] (arXiv:2602.23888) and [31] (arXiv:2402.17395) lookups timed out: [13] was opened directly, [31] is not checked.

Incomplete or placeholder citations: none seen.

Relevant work not cited: Križan et al., arXiv:2602.20002 (room-temperature electrical tuning of Al junctions, with post-tuning relaxation), bearing on the statement about room-temperature response and on the control framework; Zeng et al., J. Phys. D 48, 395308 (2015), on how barrier thickness depends on pressure and time.
