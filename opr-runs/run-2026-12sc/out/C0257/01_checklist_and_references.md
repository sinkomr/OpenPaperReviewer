# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: VSM magnetometry (M(H) after ZFC and FC; remanence against temperature), TEM with FFT filtering and SAED, SEM, XRD, XPS. Ad hoc items were written for magnetometry and TEM.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and the analysis available in enough detail to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do magnetization values, loop offsets and the trapped moment carry uncertainties and calibration (field, moment, holder)? | C-UNCERTAINTY | Figs. 6, 7, S5 |
| P-3 | Is there a control in which the effect is absent, processed identically? | C-CONTROLS | three samples |
| P-4 | Is each ordinary alternative (magnetic impurity, pinned uncompensated moments, field or holder offset) tested by measurement? | C-CONTROLS | Sec. 2.2 |
| P-5 | Are image filtering steps described, and do the features appear in raw images? | C-PROCESSING | Figs. 2-4, S2-S4 |
| P-6 | Is the evidence strong enough for a room-temperature superconductivity claim, with independent lines of evidence? | C-EVIDENCE | abstract, conclusion |
| P-7 | Do text, figures, captions and SI agree on values, units, temperatures and protocols? | C-CONSISTENCY | whole paper |
| P-8 | Are the number of samples and the replication stated, with data? | C-STATISTICS | p. 13, conclusion |
| P-9 | Does the trapped or remanent moment behave as a critical state requires (history erased by a large enough reversed field; FC moment set by the cooling field below full penetration)? | ad hoc; Prozorov, doi:10.1088/1361-6668/ad86f0 [C-004] | Figs. 6, 7 |
| P-10 | Is remanence distinguished from ferromagnetic or pinned-moment remanence (time dependence, cooling-field dependence, protocol comparisons)? | ad hoc; Bud'ko et al., arXiv:2606.23738 [C-019] | Fig. 7 |
| P-11 | Is the sample warmed above the claimed Tc before each cooling protocol? | ad hoc; Prozorov [C-004] (FC is cooling below Tc in field) | protocol |
| P-12 | Is magnetic impurity content bounded at the level the signal requires (ppm)? | ad hoc; Sepioni et al., arXiv:1007.0423 [C-020] | p. 13 |
| P-13 | Are wrinkles identified by a method sensitive to height (AFM, STM, tilt series), with counts per area across samples? | ad hoc; Xu et al., doi:10.1021/nl902729p [C-005] (wrinkles characterized by STM height) | Figs. 2-4 |

No core card was dropped.

## Part B: Reference triage

All 42 references carry DOIs. `verify_citations.py` found all 42 records matching (run 2026-12-26); it reported no correction or retraction on any. Refs. [20] and [32] are the same paper.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [13] Kopelevich 2024 | main outside support for wrinkle superconductivity | pp. 2, 12, 13, 14 | matches | high |
| [39] Saad 2018 | replication of the trapped flux; Co-contaminated sample | pp. 12, 13 | matches | high |
| [40] Saad 2023 | replication | p. 13 | matches | high |
| [41] Prozorov 2024 | theoretical basis (critical state) | p. 15 | matches | high |
| [15] Xu 2009; [14], [16] | resistance reduction with wrinkles | p. 3 | matches | medium |
| [17] Gupta 2025 | wrinkling and spin, localized superconductivity | p. 3 | matches | medium |
| [18]-[22], [28]-[32] | line defects induce room-temperature superconductivity | p. 3 | matches | medium |
| [33] Singh 2010 | wrinkle formation mechanism; FFT method | pp. 4, 6, 9 | matches | medium |
| [27] Zhu 2018 | annealing temperature and mechanism | pp. 3, 9, 10, 16 | matches | medium |
| [7], [10], [12], [38] | prior flux trapping or superconductivity in graphite | pp. 2, 12 | matches | medium |

Background, low priority (records match): [1]-[6], [8], [9], [11], [23]-[26], [34]-[37], [42].

Incomplete citations: "exchange bias [ ]" in the SI (p. 27) has no reference.

Relevant work not cited: Sepioni et al., Phys. Rev. Lett. 105, 207205 (2010), arXiv:1007.0423, which sets out the impurity control at the ppm level for magnetometry on graphene laminates made from HOPG [C-020]; Mumtaz et al., arXiv:nlin/0604027, on vertical loop shifts from pinned spins [C-009].
