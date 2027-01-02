# Checklist and reference triage

## Part A: Checklist

Techniques: field-sweep Hall-bar magnetotransport (ad hoc items), angular magnetoresistance and Hall sweeps (ad hoc items), AFM thickness (core items only).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do reported quantities carry uncertainties, carried through? | C-UNCERTAINTY | Figs. 2a, 3c, 3d, 5 |
| P-3 | Is there a control or null where hysteresis should be absent, shown to be absent? | C-CONTROLS | Fig. 1c (D1), Fig. 2b (25 K) |
| P-4 | Is each headline interpretation tested against ordinary alternatives by measurement? | C-CONTROLS | p. 4-5 |
| P-5 | Are processing steps (symmetrization, integration, loop closure, cos²θ fit) described and visible against raw data? | C-PROCESSING | p. 2-4 |
| P-6 | Do values agree between figures, and can derived numbers be recomputed from plotted data? | C-CONSISTENCY | Figs. 1-5 |
| P-7 | Are separate measurements shown by separate data? | C-CONSISTENCY | Figs. 1-4 |
| P-8 | Are conclusions no stronger than results, with more than one line of evidence? | C-EVIDENCE | abstract, conclusion |
| P-9 | Number of independent devices per result, and how shown data were chosen | C-STATISTICS | Fig. 2a, Figs. 3-5 |
| P-10 | Is the septuple-layer number (and parity) of each flake determined? Benchmark: Yang et al., PRX 11, 011003 (2021) | ad hoc | Fig. 2a |
| P-11 | Are the critical fields compared with bulk and surface spin-flop fields? Benchmarks: Yan et al., PRMaterials 3, 064202 (2019); Sass et al., PRL 125, 037201 (2020) | ad hoc | Fig. 3 |
| P-12 | Is the coherent-rotation reference model valid below saturation (single cos²θ, no rotational hysteresis)? Benchmark: Stoner and Wohlfarth (1948) | ad hoc | Figs. 4, 5 |
| P-13 | Is the hysteresis area normalized so that devices of different resistance and geometry can be compared? (unverified judgement) | ad hoc | Fig. 2a |
| P-14 | Are sweep rate, field history and repeat cycles given, to exclude lag and drift? (unverified judgement) | ad hoc | p. 2, p. 4 |

No core card was dropped. No user concerns.

## Part B: Reference triage

Record check: all 36 references were looked up by DOI with `verify_citations.py`; all match, and no correction or retraction was reported.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [30] Lei 2020 | D1 surface-induced linear MR, Bc1/Bc2 | p. 2 | medium |
| [31] Zhu 2020 | same, co-cited | p. 2 | medium |
| [32] Ge 2022 | Chern-insulator state with two edge states | p. 2 | medium |
| [33] Liu 2020 | same, co-cited | p. 2 | medium |
| [34] Kim 2025 | main outside support for the domain-wall scenario | p. 5 | high |
| [35] Sass 2020 | same | p. 5 | high |
| [36] Shi 2024 | same | p. 5 | high |

Background, low priority, records match: [1]-[29].

Incomplete or placeholder citations: none.

Relevant work not cited, which a reader would expect: Yang et al., PRX 11, 011003 (2021), on odd-even layer-number dependence of hysteresis and spin-flop in MnBi2Te4 flakes; Sass et al., PRL 125, 037201 (2020), on surface spin-flop fields; Yan et al., PRMaterials 3, 064202 (2019), on the bulk spin-flop field.
