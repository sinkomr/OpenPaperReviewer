# Phase 1: Checklist and reference triage

## Part A: Checklist
Techniques: flux-tuned single-tone spectroscopy with circuit-model fit; three-wave-mixing gain measurement; noise visibility ratio; coupled-mode gain modelling. Ad hoc items are given for the last three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | all |
| P-2 | Is the analysis code available or fully described? | C-AVAILABILITY | theory curves, fits |
| P-3 | Are the same samples and values given everywhere? | C-CONSISTENCY | abstract, Fig. 6, p.8 |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | Figs. 3, 6 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 5, 6 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | Fig. 6a, 6c |
| P-7 | Is there a control in which the effect should be absent (identical-SNAIL array, same resonator)? | C-CONTROLS | bandwidth claims |
| P-8 | Were alternative explanations of broadband gain tested? | C-CONTROLS | mechanism |
| P-9 | Is each processing step described (pump-off reference, Gmax extraction)? | C-PROCESSING | Figs. 5, 6 |
| P-10 | Are unprocessed pump-on and pump-off traces shown? | C-PROCESSING | Fig. 6 |
| P-11 | Is evidence proportionate for the tier-3 claim? | C-EVIDENCE | mechanism |
| P-12 | Do abstract and conclusions match the results? | C-EVIDENCE | abstract, Sec. IV |
| P-13 | Is the number of devices stated? | C-STATISTICS | Fig. 6 |
| P-14 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | bandwidths, fit parameters |
| P-15 | Is the gain calibration (pump-off as unity-gain reference) justified? | C-UNCERTAINTY | Fig. 6 |
| P-16 | Is the resonator linewidth κ measured and reported for each device (as in Ref. [30], Table II)? | ad hoc: gain measurement | bandwidth claims |
| P-17 | Is ripple in the line impedance seen by the amplifier excluded (Ref. [30], discussion of Fig. 5)? | ad hoc: gain measurement | Fig. 6 |
| P-18 | Are the matching-model circuit elements derived from the device and the gain model consistent with its cited source (Ref. [36])? | ad hoc: coupled-mode model | Figs. 3, 6a |
| P-19 | Is NVR shown with gain at the same operating point (as in Ref. [4], Fig. A9)? | ad hoc: NVR | Fig. 6 |

Dropped: randomization and blinding (C-CONTROLS 2), significance thresholds (C-STATISTICS 2), scatter-versus-uncertainty (no replicated data).

## Part B: Reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [36] Roy 2015 | theoretical basis of Eqs. 7, 9, 10 and of the matching concept | Sec. II B, IV | matches (doi:10.1063/1.4939148) | none found | high |
| [30] Frattini 2018 | single-SNAIL bandwidth benchmark; theory basis | Secs. II, III | matches | none found | high |
| [4] Joshi 2025 | NVR benchmark | Sec. III B | open copy arXiv:2505.02740 found by title; journal DOI not checked | none seen | medium |
| [16] Mutus 2014, [28] Moskaleva 2024 | ~10% state-of-the-art bandwidth | p.8 | [16] matches; [28] found as arXiv:2408.06154 | none found | medium |
| [15] Kaufman 2025 | background (low-noise JPAs); rf-SQUID-array bandwidth without matching is relevant | p.1 | open copy arXiv:2402.19435 | none seen | medium |
| [18] Kaufman 2023 | arrays for saturation power | p.9 | matches | none found | low |

Background, low priority (record matches unless named): [1–3], [5–14], [16], [17], [27], [29], [31], [34]. [35]: the DOI the reviewer tried has no registry record, so not checked (the paper prints no DOI). [19–26], [32], [33], [37–40]: no identifier printed; not checked.

Incomplete citations: none seen.

Relevant uncited work: none named.
