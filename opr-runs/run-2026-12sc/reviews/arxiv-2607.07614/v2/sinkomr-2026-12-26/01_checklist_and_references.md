# Phase 1: checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Dropped: protection against expectation (blinding, randomization) from the controls card.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to rewrite? | C-AVAILABILITY | App. B |
| P-3 | Does each headline quantity carry an uncertainty with components? | C-UNCERTAINTY | Sec. III, App. B |
| P-4 | Are calibration uncertainties carried through? | C-UNCERTAINTY | eta, App. B |
| P-5 | Is each calibration described? | C-UNCERTAINTY | SNTJ, MR, path loss |
| P-6 | Is there a like-for-like comparison with and without the HEMT? | C-CONTROLS | Figs. 2-3 |
| P-7 | Are alternative explanations tested? | C-CONTROLS | Sec. III.C |
| P-8 | Are all processing steps described and raw data shown? | C-PROCESSING | Figs. 3-4 |
| P-9 | Do conclusions match results? | C-EVIDENCE | Abstract, Sec. V |
| P-10 | Is there a second independent measurement for headline claims? | C-EVIDENCE | noise, power |
| P-11 | Same values everywhere? | C-CONSISTENCY | eta, noise, bandwidth |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY | dissipation, beta, gain |
| P-13 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4 |
| P-14 | Do scatter and error bars agree? | C-STATISTICS | Figs. 3-4 |
| P-15 | Is the number of independent measurements stated? | C-STATISTICS | Sec. III |
| P-16 | (noise, SNTJ) Is the idler-port input noise included in the fit? Benchmark: Malnou 2021 [C-002], Malnou 2024 [C-004] | ad hoc | Eqs. 12, B2-B3 |
| P-17 | (noise) Is the reference plane defined with one measured transmission? Benchmark: [C-004] | ad hoc | Eq. 17, B3 |
| P-18 | (noise source) Is the fit range in the stated asymptotic regime, and the source temperature reported? Benchmark: [C-004] | ad hoc | Fig. 4 |
| P-19 | (dissipation) Is heat counted at every cold stage, including pump attenuators and bias resistors? Benchmark: Malnou 2022 [C-003] | ad hoc | Sec. I, Fig. 5 |
| P-20 | (compression) Is OP1 quoted at the operating gain and tuning used? Benchmark: unverified judgement | ad hoc | Eq. 1, Fig. 2c |

Techniques: microwave gain/compression (P-20), SNTJ Y-factor noise (P-16, P-17), MR noise source (P-18), cryogenic power budget (P-19).

## Part B: Reference triage

Record lookups were run on the references listed in Phase 4 with identifiers (all match, no notices reported).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [7] Howe 2025 | SNTJ transmission, pump power, OP1, KTWPA noise | Secs. I, III, App. | matches | high |
| [5] Malnou 2021 | KTWPA noise, method | Secs. I-III | matches | high |
| [24] Malnou 2022 | 4 K operation and dissipation | Sec. I | matches | high |
| [3] Malnou 2024 | noise-calibration method | Secs. II-III | matches | high |
| [26] LNF datasheet | HEMT power, OP1 | Sec. I | not checked (site blocked) | medium |
| [52] Bergeal 2012 | basis of MR source | Sec. IV | matches | medium (no open copy) |
| [18] Gaydamachenko 2025 | JTWPA background | Sec. I | matches | medium |
| [36] Lilja 2026 | prior multi-stage chains | Sec. I | matches | medium |

Background, low priority (not individually checked unless listed): [1], [4] (match), [2], [6], [8]-[17], [19]-[23], [20], [25] (match where looked up), [27]-[35], [37]-[51], [53], [54].

Incomplete citations: none seen. Uncited work: none named.
