# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: differential-conductance spectroscopy of an S–N device; QPC conductance with series and parallel corrections; current-biased switching; excess-current extraction. Ad hoc items are written for all four.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, or a place to get them, stated? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | Figs. 2–4 |
| P-3 | Are the same values and samples used everywhere? | C-CONSISTENCY 1 | whole paper |
| P-4 | Do derived numbers recompute from the stated inputs? | C-CONSISTENCY 2 | pp. 2, 4, 5 |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 2c, 4a (same quantity) |
| P-7 | Is there a control where the effect is absent? | C-CONTROLS 1 | 1.7 K, B⊥ = 40 mT |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | H2, H3, H6 |
| P-9 | Does more than one measurement support each headline? | C-EVIDENCE 2 | H2–H7 |
| P-10 | Are conclusions no stronger than results? | C-EVIDENCE 3 | abstract, p. 5 |
| P-11 | Are values within established limits? | C-EVIDENCE 4 | Δ, G_s/G_n, I_exc |
| P-12 | Is every processing step described? | C-PROCESSING 1 | corrections, integration, derivative |
| P-13 | Is unprocessed data shown for headline results? | C-PROCESSING 2 | Figs. 2–4 |
| P-14 | Do features survive reasonable processing choices? | C-PROCESSING 3 | R∥, baseline of I_exc |
| P-15 | Is the number of devices stated and shown? | C-STATISTICS 1 | p. 4 |
| P-16 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | Δ, τ, I_exc, P_c |
| P-17 | Are data selections disclosed? | C-STATISTICS 3 | V_CG = 11 V |
| P-18 | Do uncertainties accompany quantities and carry through? | C-UNCERTAINTY 1, 2 | p. 3–5 |
| P-19 | Is calibration (series/parallel resistance, field zero) described? | C-UNCERTAINTY 3 | p. 2, Fig. 2 |
| P-20 | Is I_exc defined against a normal-state I–V measured or shown parallel to the high-bias branch? | ad hoc; Naidyuk & Gloos, arXiv:1712.06903 | Fig. 4 |
| P-21 | Does the heating model use stated resistances and test constant critical power? | ad hoc; Tomi et al., arXiv:2106.07503 | Fig. 3 |
| P-22 | Is the normal-state QPC quantization shown with the series-resistance subtraction stated? | ad hoc; Overweg et al., arXiv:1707.09282 | Fig. 1c |
| P-23 | Is the transparency obtained from a model that fits the line shape? | ad hoc; BTK zero-temperature formula, unverified judgement (original not opened) | p. 2 |

Dropped core-card items: C-CONTROLS 2 (randomization and blinding), not applicable to a single-device transport measurement; C-STATISTICS 4 is folded into P-13.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [24] Kraft 2018 | background for graphene junctions; bears on a novelty claim | p. 1 | matches | high |
| [54] Naidyuk & Gloos 2018 | source of the excess-current formula | p. 5 | matches (arXiv:1712.06903; DOI 10.1063/1.5030447 per search) | high |
| [26] Blonder, Tinkham, Klapwijk 1982 | theoretical basis | pp. 1–5 | matches | high; not opened (no open copy found) |
| [51] Tomi 2021 | heating mechanism | pp. 3–4 | matches | high |
| [41] Choi 2010 | gap reduction, dips, heating | pp. 3–4 | matches | high |
| [37] Court 2007 | bulk-like gap of 40 nm Al | p. 3 | matches | medium |
| [53] Shpagina 2024 | heating mechanism | p. 4 | matches | medium |
| [35] Delfanazari 2024 | field behaviour comparison | p. 2 | matches | medium |
| [36] Gao 2025 | field behaviour comparison | p. 2 | matches (DOI 10.1103/bwp9-7dsd) | medium |
| [52] Ibabe 2023 | heating mechanism, one of four | p. 4 | matches | low |
| [39] Martinis 2000 | reduced gap in bilayers | p. 3 | matches | medium; not opened |

Other references checked by record and matching, background, low priority: [2], [4], [15], [23], [25], [28], [33], [38], [42], [43]. [44] not checked (no confirmed DOI). The remaining references ([1], [3], [5]–[14], [16]–[22], [27], [29]–[32], [34], [40], [45]–[50]) have no printed identifier and are marked not checked.

- **Placeholder citations:** none. Ref. [26] prints "G. Blonder, m. M. Tinkham"; [40] prints "s. Dutta" (typesetting).
- **Uncited related work:** M. Kjaergaard et al., arXiv:1603.01852, reports quantization doubling through a gate-defined QPC next to an Al-covered 2D electron gas; a reader would expect it where QPC plateau enhancement is discussed.
