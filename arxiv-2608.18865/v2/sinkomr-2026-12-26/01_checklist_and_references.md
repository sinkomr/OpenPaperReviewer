# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: synchrotron powder XRD with Pawley refinement; four-probe transport in a diamond anvil cell (DAC), including in field; Raman pressure metrology. Ad hoc items were written for all three, plus the field extrapolation.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with identifiers? | C-AVAILABILITY 1 | p. 16 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2 | §II, §V |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | whole paper |
| P-4 | Do derived numbers recompute? | C-CONSISTENCY 2 | Table I, §II |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–5, S1–S17 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 5, S14, S16 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | Fig. S6, S8 |
| P-8 | Were steps taken against expectation effects? | C-CONTROLS 2 | §V |
| P-9 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | §II, §III |
| P-10 | Do independent lines of evidence support each headline claim? | C-EVIDENCE 2 | §II, §III |
| P-11 | Are conclusions no stronger than the results? | C-EVIDENCE 3 | abstract, §IV |
| P-12 | Do values exceed known limits or best values? | C-EVIDENCE 4 | Tc, Hc2 |
| P-13 | Are processing steps described and raw data available? | C-PROCESSING 1–2 | XRD, R(T) |
| P-14 | Do features survive other processing choices (Tc criterion, fit form)? | C-PROCESSING 3 | Table I, Fig. 4, S11 |
| P-15 | Is the number of independent samples stated? | C-STATISTICS 1 | two DACs |
| P-16 | Are effects given as sizes with uncertainties? | C-STATISTICS 2 | §III |
| P-17 | Are selection choices (contacts, frames, sweep direction) disclosed? | C-STATISTICS 3 | Figs. 2, S7, S8 |
| P-18 | Does the scatter fit the measurement? | C-STATISTICS 4 | Figs. 2, S9 |
| P-19 | Do quantities carry uncertainties, propagated, with calibration stated? | C-UNCERTAINTY 1–3 | P, V, Tc, Hc2 |
| P-20 | Is the H content bounded from volume with a stated pressure gauge, and are two gauges compared? (benchmark: Laniel et al., C-006) | ad hoc | Figs. 1c, 5b, S2, S3 |
| P-21 | Is superconductivity shown by zero resistance and field suppression? (benchmark: Drozdov et al., C-001) | ad hoc | Figs. 2, 3, S9, S10 |
| P-22 | Is the Hc2(0) model written out, with the resistance criterion? (benchmark: Drozdov et al., C-001) | ad hoc | Fig. 4, Table I |
| P-23 | Is the transition-width trend shown with stated criteria over the measured field range? (benchmark: Talantsev et al., C-008) | ad hoc | Fig. S11 |

No core card was dropped whole. C-CONTROLS 2 has little bearing on this kind of work.

## Part B: Reference triage

Record check: `verify_citations.py` on 36 references with identifiers, run in this run: 35 match, 1 mismatch ([27]: first author on arXiv is Dalladay-Simpson; the paper lists Gorelli first). No retraction or correction notice was reported. [12], [16], [19], [28], [38], [41] were not in that run; [16] was located at doi:10.1038/s41467-026-76475-7.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [2] Drozdov 2019 | benchmark for Tc, volume, Hc2, field step, LaH3, spontaneous formation | §I–III, Table I | matches | high |
| [9] Sun 2021 | benchmark for Hc2, slope | §II.C, Table I | matches | high |
| [15] Zhou 2025 | the decomposition result being contested | §I, §III | matches | high |
| [16]/[36] Minkov 2026/2025 | prior long-term stability | §I, §III | [36] matches; [16] found | high |
| [17] Laniel 2022 | volume data, DFT equation of state, phase coexistence | §II, §III | matches | high |
| [14] Errea 2020 | theory agreement for Tc | §II.B | matches | medium |
| [23] Kruglov 2020 | structure searches | §II.A | matches | medium |
| [27] 2025 preprint | support for low-Tc assignment | §II.B | mismatch (author order) | medium |
| [33] Talantsev 2022 | universal Fermi velocity | §II.C | matches | medium |
| [34] Talantsev 2024 | width narrowing then broadening | §II.C | matches | medium |

Background, low priority: [1], [3]–[8], [10], [11], [13], [18]–[22], [24]–[26], [28]–[32], [35], [37]–[42]. [16] and [36] are the published and preprint versions of one work.

**Incomplete citations:** none found in the text.

**Uncited work:** none named. A search for earlier film-precursor LaH10 synthesis found none.
