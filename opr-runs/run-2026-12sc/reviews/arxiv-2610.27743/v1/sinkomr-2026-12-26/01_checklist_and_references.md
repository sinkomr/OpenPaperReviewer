# Checklist and reference triage

## A. Checklist

Techniques behind the headline: parametric gain/bandwidth measurement, compression measurement, noise calibration. Ad hoc items written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Do all sections state the same values, ranges and definitions? | C-CONSISTENCY | abstract, pp. 1–5, supplement |
| P-2 | Are uncertainties given for headline quantities, including calibration systematics? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Is the instrument calibration documented well enough to reproduce? | C-UNCERTAINTY | supplement II, III |
| P-4 | Are there controls or nulls that separate the claimed effect from artefacts? | C-CONTROLS | gain, noise |
| P-5 | Are processing steps (normalisation, fits, exclusions, windows) stated and their effect shown? | C-PROCESSING | Figs. 2, 4 |
| P-6 | Is the evidence proportionate to each claim, particularly superlatives and applications? | C-EVIDENCE | abstract, conclusion |
| P-7 | Are sample size, selection of windows and averaging rules stated and fair? | C-STATISTICS | noise averages, P1dB maximum |
| P-8 | Are data, code and supplement available? | C-AVAILABILITY | back matter |
| P-9 | Is the model/data agreement an independent test, or are compared quantities fitted from the same data? | ad hoc (gain) | Fig. 2c; benchmark: finite-gain NDPA theory, supplement I, re-derived by this review (unverified judgement as to practice) |
| P-10 | Is paramp gain referred to the input, or only pump-on/pump-off, when internal loss matters? | ad hoc (gain) | p. 2; unverified judgement |
| P-11 | Is noise calibrated against a source at the device input plane (e.g. a shot-noise tunnel junction or switched load), with its systematic error? | ad hoc (noise); benchmark Simoen et al. [26], which uses a shot-noise tunnel junction | Fig. 4, supplement III |
| P-12 | Is P1dB accompanied by the gain at which it was taken and an absolute input-power uncertainty? | ad hoc (compression); benchmark Sivak et al. JAMPA [23], which quotes P1dB at 20 dB gain | Fig. 3 |

No core card dropped.

## B. Reference triage

All records with a DOI or arXiv identifier were run through `verify_citations.py` on 2026-12-26: 26 match, none shows a notice. The titles of journal references are not printed, so titles were not compared.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] Hao | comparison (broadest range); prior work | pp. 1, 5 | matches | none found | high |
| [11] Wang | comparison; prior work | pp. 1, 5 | matches | none found | high |
| [12] Zhao | comparison; prior work | pp. 1, 5 | matches | none found | high |
| [13] Gilles | comparison; prior work (search result; see deep-dive) | pp. 1, 5 | not checked by script (no identifier at first); found as doi:10.1103/zhzr-bxy1 | none found | high |
| [15] Frattini 2018 | basis of method (K^(2), nonlinear coefficients) | pp. 2–4, 8 | matches | none found | high |
| [2] Anferov | sole support, qubits above 200 mK | p. 1 | matches | none found | medium |
| [3] Nesterov, [4] Kurilovich | support for suppression of transitions | p. 1 | matches | none found | medium |
| [23] Sivak JAMPA | prior method | p. 1 | matches | none found | medium |
| [26] Simoen | basis of noise method | p. 4 | matches | none found | medium |

Background, low priority: [1], [5]–[9], [14], [16], [18], [20]–[22], [24], [25], [27], [28], supplement [4] match. [17], [19] and supplement [2], [3] were not checked (no identifier resolved).

Incomplete citations: none; no placeholder. References are numbered twice (main and supplement lists).

Uncited work a reader would expect: none named with certainty.
