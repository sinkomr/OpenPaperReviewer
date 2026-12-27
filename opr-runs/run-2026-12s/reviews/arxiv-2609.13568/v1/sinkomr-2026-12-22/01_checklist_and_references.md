# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards all used. Dropped: C-CONTROLS item 2 (blinding and randomization; not meaningful for a deposition series). Ad hoc items were written for hopping-transport analysis, upper-critical-field analysis and XRD/SEM structure–transport comparison.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY 1 | whole |
| P-2 | Are fits and processing described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | III |
| P-3 | Do headline quantities carry uncertainties, propagated? | C-UNCERTAINTY 1, 2 | Figs. 3, 4, 7, 8 |
| P-4 | Are thermometry, field and thickness calibrations stated? | C-UNCERTAINTY 3 | II |
| P-5 | Is there a comparison where the claimed effect is absent? | C-CONTROLS 1 | III |
| P-6 | Is each ordinary alternative tested by measurement or analysis? | C-CONTROLS 3 | III |
| P-7 | Do features survive other processing choices (fit window, smoothing, Tc criterion)? | C-PROCESSING 3 | Figs. 4–7 |
| P-8 | Are raw data shown for processed results? | C-PROCESSING 2 | Figs. 1, 4, 6 |
| P-9 | Is the evidence proportionate to each claim, with more than one line? | C-EVIDENCE 1, 2 | III |
| P-10 | Do conclusions match specific results? | C-EVIDENCE 3 | abstract, IV |
| P-11 | Does any value lie beyond an established limit? | C-EVIDENCE 4 | Figs. 4, 7 |
| P-12 | Same samples, conditions and values everywhere? | C-CONSISTENCY 1 | whole |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | III |
| P-14 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-15 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 3, 6 |
| P-16 | Is the number of samples stated for each result? | C-STATISTICS 1 | Figs. 3, 7, 8 |
| P-17 | Are effect sizes and analysis choices disclosed? | C-STATISTICS 2, 3 | III |
| P-18 | Is scatter in keeping with the measurement? | C-STATISTICS 4 | Figs. 3, 7 |
| P-19 | Does the fitted T0 satisfy Mott's own conditions (hop longer than the localization length, hopping energy above kT)? | ad hoc; benchmark C-001 | Figs. 5–7 |
| P-20 | Is the exponent discriminated against other laws (ln T, power law), e.g. by d ln σ/d ln T? | ad hoc; benchmark C-002 | Fig. 5 |
| P-21 | Is the stated Hc2 criterion the one plotted, and is it varied? | ad hoc; unverified judgement | Fig. 4 |
| P-22 | Is the zero-temperature Hc2 compared with the Pauli limit and with other fit forms? | ad hoc; benchmark C-010 | Fig. 4 |
| P-23 | Is composition measured when nitrogen content is said to drive the effect? | ad hoc; unverified judgement | III |

## Part B: Reference triage

Record checks by DOI lookup (scripts/verify_citations.py); the 17 references looked up all match.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [4] | IBAS raises Tc and texture in TiN | I, III | matches | none found | medium |
| [8] | source of comparison value ξ = 7 nm | III | matches | none found | high |
| [18] | IBAS in NbN | I, III | matches | none found | medium |
| [19]/[20] | N-rich disorder (same paper listed twice) | III | matches | none found | medium |
| [23] | structure zone diagram | III | matches | erratum (doi:10.1016/j.tsf.2024.140574), content not opened | medium |
| [26], [27] | WHH theory | III | match | none found | medium |
| [28], [29] | lower deposition temperature gives more insulating films | III | match | none found | medium |
| [24], [25] | parabolic form | III | match | none found | low |

Background, record matches: [1], [2], [9], [21]. Background, not checked (no identifier looked up): [3], [5]–[7], [10]–[17], [22], [31], [32], [34]–[36].

**Citation-list problems.** [19] and [20] are the same article; [22] repeats [1]. References [30]–[36] appear in the list and are not cited in the text ([30] and [33] were looked up and match).

**Incomplete citations in text:** none.

**Relevant work not cited in the text:** A. B. Mei et al., J. Vac. Sci. Technol. A 31, 061516 (2013) (listed as [30] but never cited): epitaxial ZrN with Tc 10.4 K and ρ(300 K) 12 µΩ·cm [C-009], the natural baseline for films with Tc of 2 to 4 K.
