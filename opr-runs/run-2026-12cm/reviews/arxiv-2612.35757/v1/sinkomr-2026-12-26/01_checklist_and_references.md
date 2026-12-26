# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: feedback-tracked Coulomb-peak charge sensing with jump detection; coincidence counting between two sensors; Poisson electrostatic simulation. Ad hoc items are written for the first two (C-002, C-004 as benchmarks).

| # | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code or full detail available? | C-AVAILABILITY 2 | App. A, B |
| P-3 | Does each quantity carry a stated uncertainty? | C-UNCERTAINTY 1 | rates, fractions, τ |
| P-4 | Are uncertainties and model assumptions propagated? | C-UNCERTAINTY 2 | 1.4%, 94%, 5.7% |
| P-5 | Is the voltage-to-charge calibration described? | C-UNCERTAINTY 3 | Sec. II |
| P-6 | Is there a control where the effect should be absent (dark, shifted time, blocked light)? | C-CONTROLS 1 | Figs. 2, 7 |
| P-7 | Were choices fixed before seeing results? | C-CONTROLS 2 | cuts, window |
| P-8 | Is each ordinary alternative tested? | C-CONTROLS 3 | Secs. III, IV |
| P-9 | Is every processing step described? | C-PROCESSING 1 | App. A–B |
| P-10 | Are raw data shown for headline results? | C-PROCESSING 2 | Figs. 1d, 5 |
| P-11 | Do results survive other processing choices? | C-PROCESSING 3 | window, threshold, cross-talk cut |
| P-12 | Is evidence in proportion and conclusion matched to results? | C-EVIDENCE 1–3 | abstract, conclusion |
| P-13 | Are values within established limits? | C-EVIDENCE 4 | rates, ΔQ0 |
| P-14 | Same samples and values everywhere? | C-CONSISTENCY 1 | text vs figures |
| P-15 | Do derived numbers recompute? | C-CONSISTENCY 2 | p. 4–5 |
| P-16 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-17 | Do separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2–4 |
| P-18 | Are independent units and sample sizes stated? | C-STATISTICS 1 | pulses, cooldowns |
| P-19 | Are effect sizes with uncertainties used? | C-STATISTICS 2 | sign bias |
| P-20 | Are exclusions and analysis choices disclosed? | C-STATISTICS 3 | cross-talk, 0.029 e cut |
| P-21 | Is scatter consistent with counting statistics? | C-STATISTICS 4 | Fig. 2a |
| P-22 | Is the accidental coincidence background estimated and subtracted from the correlated counts (e.g. from time-shifted data)? | ad hoc (coincidence); benchmark: Wilen et al. 2021, C-002 | Sec. III, App. B–C |
| P-23 | Is sensor cross-talk measured independently and the cut validated? | ad hoc (two-sensor); benchmark: logic, unverified judgement | Sec. III |
| P-24 | Is the detection threshold/efficiency of jumps characterized? | ad hoc (jump detection); unverified judgement | App. A |

No core card was dropped; C-CONSISTENCY item 4 applies only weakly.

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 36 Bowden & Sinton | sole support, carrier recombination depth | Sec. II | matches | medium |
| 37 Schäffler | support for carriers reaching the top; dislocation network | Secs. II, III | matches | medium |
| 40 Andrews et al. | source of the 5.7% estimate | Sec. V | matches | high |
| 22 Wolfe et al. | interface trapping; bias of trapping by fields | Intro, Secs. IV | matches | high |
| 25 Benson et al. | interface trapping; field bias | Intro, Sec. IV | matches (arXiv; year not in my query string) | medium |
| 39 Walelign et al. | interface trapping | Sec. IV | matches (same) | medium |
| 38 Ahn et al. | interface traps | Sec. IV | matches doi:10.1063/1.370927 (the DOI I first tried was my own wrong guess) | medium |
| 41 Lou et al. | complementary work | note added | matches (same) | high (bears on correlated fraction) |
| 7 Wilen et al. | motivation; correlated charge jumps | Intro, Sec. V | matches | medium |
| 6 Vepsäläinen et al. | motivation | Intro | matches; a correction is registered (doi:10.1038/s41586-020-2754-2), not read | low |

Background, low priority: [1–5] not checked (background); [8, 9, 21, 24, 30, 34] match; [10–20, 23, 26–29, 31–33, 35, 42, 43] not checked (no identifier given in the paper; background or tools).

Incomplete or placeholder citations: none found. [13] lacks an article number (only a DOI) and one author is listed; [17], [25], [39], [41] are arXiv preprints.

Uncited work: none that I can name with a specific reason.
