# Checklist and reference triage

## Part A: Checklist

Techniques: STM topography, spatially resolved core-level photoemission, micro-ARPES (including temperature series). Ad hoc items are written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Are analysis steps described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Figs. 1–3 |
| P-3 | Is there a control in which the effect should be absent, measured like-for-like? | C-CONTROLS | Fig. 3 |
| P-4 | Is each ordinary alternative to a headline interpretation tested? | C-CONTROLS | STM and ARPES assignments |
| P-5 | Does more than one independent measurement support each headline claim on the same region? | C-EVIDENCE | phase assignment |
| P-6 | Is each abstract statement traceable to a result at the same strength? | C-EVIDENCE | abstract, conclusion |
| P-7 | Are samples and values the same everywhere? | C-CONSISTENCY | whole paper |
| P-8 | Can derived numbers be recomputed? | C-CONSISTENCY | c-axis, STM height, temperatures |
| P-9 | Do figures show what the text says, with correct labels? | C-CONSISTENCY | Figs. 1–3 |
| P-10 | Are numbers of cleaves, spots and repeats stated, and how representative examples were chosen? | C-STATISTICS | all measurements |
| P-11 | Do quantities carry uncertainties? | C-UNCERTAINTY | 0.5 Å, transition temperature |
| P-12 | Are instruments calibrated (STM scanner, E_F, temperature)? | C-UNCERTAINTY | Figs. 1–3 |
| P-13 | STM: is the phase assignment based on more than periodicity and apparent height (composition-sensitive or spectroscopic evidence)? | ad hoc; benchmark: published STM of Fe5−xGeTe2 finding 1×1 regions that are Fe5 (UUU) [C-003] | Fig. 1 |
| P-14 | XPS: is composition supported by core-level intensity ratios, not only binding-energy shifts? | ad hoc; benchmark Shard 2020 [C-013] | Fig. 2 |
| P-15 | ARPES: are temperature changes separated from matrix-element, geometry, broadening and position effects? | ad hoc; benchmark Sobota et al. 2021 [C-012] | Fig. 3 |

The core cards' tier-3, blinding and statistical-threshold items were dropped (no tier-3 claim, no statistical test).

## Part B: Reference triage

Record check: DOIs were found through Crossref and checked with `verify_citations.py`; 45 of 46 references match their records, ref. [23] could not be looked up (rate limit). No notices were reported for those checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [24] May 2019 ACS Nano | basis for transition, neutron and Mössbauer statements | p. 4 | matches | none found | high |
| [36] May 2019 PRMaterials | transition, resistivity shape, c-axis | pp. 2, 4 | matches | none found | high |
| [37] Luo 2025 | corroboration of the phase assignment | p. 2 | matches | none found | high |
| [31] Ly 2021 | corroboration of the phase assignment | p. 2 | matches | none found | high |
| [35] Seo 2020 | Fe4GeTe2 structure and transition; stability | pp. 2, 4 | matches | none found | high |
| [29] Ni 2026 | off-stoichiometry | p. 1 | matches | none found | high (prior phase separation) |
| [39],[43] Co substitution | transition suppressed by Co | p. 4 | matches | none found | medium |
| [3],[4],[8],[45],[46] | phase separation in alloys | p. 5 | matches | none found | medium |
| [42] Gao 2020 | transition seen in electron diffraction | p. 4 | matches | none found | medium |
| [44] Xu 2020 | Fe3GeTe2 comparison | p. 4 | matches | none found | medium |
| [23] Gao 2026 | listed among applications | p. 1 | not checked | not checked | medium (prior ARPES) |

Background, low priority: [1], [2], [5]–[22], [25]–[28], [30], [32]–[34], [38], [40], [41]; all records match ([41] resolves to its preprint record).

- Placeholder or missing citations: none.
- Citation placement: [14] (Fe3GeTe2/graphene) is cited with [24] for Fe5GeTe2 ferromagnetism up to 300 K, and [14, 20] for spin–orbit torques.
- Relevant work not cited: Wu et al., Nat. Commun. 15, 2739 (2024) [C-019] and Wu et al., arXiv:2508.03029 [C-005], temperature-dependent ARPES of two Fe5−xGeTe2 site-order phases; Sinha et al., arXiv:2603.06539 [C-004], STM/STS of coexisting 1×1 and √3 regions.
