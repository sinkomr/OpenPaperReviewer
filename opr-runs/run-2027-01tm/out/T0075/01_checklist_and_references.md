# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Dropped: C-CONTROLS question 2 as a separate item (randomisation and blinding do not apply to a growth optimisation loop), C-CONSISTENCY question 4 (no two panels are offered as separate measurements of different samples).

Techniques with ad hoc items: surrogate-model validation, Bayesian/sequential optimisation, random-forest importances, thin-film XRD and EDS.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the growth table and code available? | C-AVAILABILITY | p. 8–9 |
| P-2 | Do scores, errors and importances carry uncertainties? | C-UNCERTAINTY | Figs. 3, 4 |
| P-3 | Are flux, temperature and EDS calibrated? | C-UNCERTAINTY | Sec. II |
| P-4 | Is there a baseline (mean predictor, random or human choice) where the claimed skill should be absent? | C-CONTROLS | Sec. III |
| P-5 | Are processing and scoring steps complete enough to repeat? | C-PROCESSING | Sec. II B, C |
| P-6 | Is each conclusion as strong as its result and no stronger? | C-EVIDENCE | Abstract, Sec. IV |
| P-7 | Do sample counts, ranges and values agree throughout? | C-CONSISTENCY | all |
| P-8 | Is n and the unit of replication stated, with any repeat growth? | C-STATISTICS | Sec. III |
| P-9 | Are cross-validation errors given with their spread, and is LOOCV not presented as forecasting error? (benchmark: Varoquaux 2018 [C-012]) | ad hoc | Fig. 4 |
| P-10 | Is the surrogate compared with a properly specified GP (anisotropic kernel, noise term)? (benchmark: Liang et al. 2021 [C-011]) | ad hoc | Sec. III A |
| P-11 | Are impurity-based importances checked for bias and stability? (benchmarks: Altmann et al. 2010 [C-009], Strobl et al. 2007 [C-013]) | ad hoc | Fig. 3(d) |
| P-12 | Is optimisation progress shown as measured quality against iteration, against a baseline? (benchmark: Liang et al. 2021 [C-011]) | ad hoc | Sec. III D |
| P-13 | Is phase purity and in-plane orientation shown by wide-range and azimuthal XRD? (unverified judgement: standard practice, no source opened) | ad hoc | Fig. 2(b) |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 17 | comparison: 24 runs | Sec. I, IV | matches | none found | high |
| 18 | sole support with [24] for "single-element" prior work | Sec. I, III A, IV | matches | none found | high |
| 19 | comparison: run counts | Sec. I, IV | matches | correction 10.1038/s41524-022-00892-7 (content not read) | high |
| 20 | comparison: 44 runs | Sec. I, IV | matches | none found | high |
| 24 | support for "single-element" prior work | Sec. I, III A, IV | matches | none found | high |
| 26 | basis of method (SMBO) | Sec. I, II D | matches | none found | medium |
| 27 | growth recipe | Sec. II A | matches | none found | medium |
| 28 | phase diagram, Fe3Sn2 formation | Sec. I, II A, III C | matches | none found | high |
| 30 | Weyl ferromagnet background | Sec. II A | matches | none found | low |
| 33 | recipe; Sn desorption and Pt alloying | Sec. II A, III C | matches | none found | high |
| 39 | basis of importance measure | Fig. 3, Sec. III C | matches | none found | medium |

Background, low priority: [1]–[9], [11]–[14], [16], [21]–[23], [25], [29], [32], [34], [35], [37] not checked; [10], [15], [31], [36], [38] records match.

Incomplete or placeholder citations in the text: none seen.

Relevant work not cited: Liang et al., npj Comput. Mater. 7, 188 (2021), which compares random-forest and Gaussian-process surrogates in materials optimisation [C-011].
