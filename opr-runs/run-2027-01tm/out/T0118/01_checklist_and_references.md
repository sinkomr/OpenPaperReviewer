# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: dual-gated magnetotransport (R_xx, R_xy, Landau fans), activation analysis, cut-and-stack fabrication with optical alignment, continuum-model band and Chern-number calculation, DFT (supplement only). Ad hoc items are written for the first four.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and code behind the main results available? | C-AVAILABILITY | p. 18 |
| P-2 | Do extracted values (C, Δ, R_xy fraction, θ, Φ) carry uncertainties and a calibration? | C-UNCERTAINTY | pp. 8-14 |
| P-3 | Is there a comparison in which the effect should be absent (bare cTDBG; same θ, other Φ), shown in full? | C-CONTROLS | p. 12 |
| P-4 | Are the processing steps for R_xx and R_xy (symmetrization, masking) described? | C-PROCESSING | Figs. 3, 4 |
| P-5 | Does each headline claim rest on evidence in proportion, with ordinary alternatives tested? | C-EVIDENCE, C-CONTROLS | abstract |
| P-6 | Do samples, values and panels agree throughout the paper? | C-CONSISTENCY | Figs. 2-4; Methods |
| P-7 | How many devices stand behind each statement, and are their data shown? | C-STATISTICS | p. 12 |
| P-8 | Is a Chern number assigned from a fan slope matching Středa, with R_xy near h/Ce² and small R_xx over a stated field range? | ad hoc (He et al., arXiv:2109.08255) [C-007] | Fig. 4a-d, f |
| P-9 | Is an activation gap fitted over a temperature range where the resistance follows the activated law, with the convention (Δ/k or Δ/2k) stated? | ad hoc (Shen et al., Nat. Phys. 16, 520) [C-011] | p. 9 |
| P-10 | Is crystal alignment verified independently, given that facets scatter by some degrees and can be armchair or zigzag? | ad hoc (Kolumbus et al.) [C-008] | p. 13 |
| P-11 | Is the model fully specified (all hoppings), and are the bands carrying a quoted Chern number isolated by a stated gap, with convergence shown? | ad hoc (Koshino, Phys. Rev. B 99, 235406) [C-004] | pp. 14-17 |
| P-12 | Is the assumed twist-angle law of λI and λR consistent with the cited calculations? | ad hoc (Naimer et al.; Zollner et al.) [C-002, C-003] | p. 16 |

No user concerns (standard review). No core card was dropped; the card items on randomization and blinding do not apply to this kind of experiment.

## Part B: Reference triage

The 63 records were checked by DOI with `verify_citations.py`: all 63 match (authors, year, title). Notices: corrections on [4] (doi:10.1038/s41586-020-2237-5) and [6] (doi:10.1038/s41563-020-00917-w), both background.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [27] Koshino 2019 | basis of the model; cTDBG topology | pp. 3, 4, 15 | matches | high |
| [35] Gmitra & Fabian 2017 | source of λI, λR | p. 16 | matches | high |
| [42] Li & Koshino 2019 | Φ dependence of SOC | p. 3 | matches | high |
| [44] Naimer et al. 2021 | basis of eqs. (12), (13) | pp. 3, 16 | matches | high |
| [46] Zhang et al. 2025 | experimental Φ tuning | p. 3 | matches | high |
| [50] Su et al. 2023 | prior TDBG/WSe2 work | pp. 3, 4 | matches | high |
| [57] Zollner et al. 2023 | Φ dependence of SOC | p. 5 | matches | high |
| [63] Kolumbus et al. 2018 | source of the 3° facet spread | p. 13 | matches | high |
| [55] Kuiri et al. 2022 | prior TDBG time-reversal breaking | p. 4 | matches | medium |
| [56] Li et al. 2022 | cTDBG structure and fabrication | pp. 4, 5, 12 | matches | medium |
| [23], [31] He; Shen | TDBG correlated states | pp. 2, 3 | matches | medium |
| [43], [45] | Φ dependence of SOC | p. 3 | matches | medium |
| [33], [37], [38] | SOC strengths | pp. 3, 16 | matches | medium |

Background, low priority, records match: [1]-[22], [24]-[26], [28]-[30], [32], [34], [36], [39]-[41], [47]-[49], [51]-[54], [58]-[62].

Incomplete citations: the p. 8 statement about "previous TDBG studies without proximity-induced SOC" has no citation.

Relevant work not cited: M. He et al., "Symmetry-broken Chern insulators in twisted double bilayer graphene", arXiv:2109.08255 [C-007]. It reports Chern insulators in AB-BA TDBG without WSe2, which a reader would expect next to a claim that topology in this system is set by the WSe2 alignment.
