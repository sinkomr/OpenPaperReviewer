# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Dropped: C-CONTROLS question 2 (blinding and randomization) does not apply to a transport measurement of single devices.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Data behind main results available with identifier? | C-AVAILABILITY | p. 7 |
| P-2 | Analysis code or enough detail? | C-AVAILABILITY | p. 7, S5, S7 |
| P-3 | Uncertainty on headline quantities, and how obtained? | C-UNCERTAINTY | Rxx, Ryx, slope, gaps |
| P-4 | Uncertainties propagated into derived values? | C-UNCERTAINTY | θ, gaps, slope |
| P-5 | Calibration of resistance, gate capacitance, gain described? | C-UNCERTAINTY | S1, S5 |
| P-6 | Comparison in which the effect should be absent? | C-CONTROLS | other devices, other states |
| P-7 | Ordinary alternatives tested by measurement? | C-CONTROLS | global gap |
| P-8 | Every processing step described? | C-PROCESSING | line cuts, fits |
| P-9 | Unprocessed data shown for headline results? | C-PROCESSING | Fig. 2, S7 |
| P-10 | Features robust to processing choices? | C-PROCESSING | fit range, symmetrization |
| P-11 | Evidence proportionate to tier-3 claim? | C-EVIDENCE | global gap |
| P-12 | Independent lines of evidence? | C-EVIDENCE | headline claims |
| P-13 | Abstract and conclusions matched to results? | C-EVIDENCE | abstract, discussion |
| P-14 | Values beyond established limits (e.g. Rxx < 0) accounted for? | C-EVIDENCE | S5, S9 |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY | devices, θ |
| P-16 | Derived numbers recomputable? | C-CONSISTENCY | Středa, percentages |
| P-17 | Figures show what text says? | C-CONSISTENCY | Fig. 2 |
| P-18 | Separate measurements show separate data? | C-CONSISTENCY | fans, cuts |
| P-19 | Number of independent devices and cool-downs stated? | C-STATISTICS | S8 |
| P-20 | Effect sizes rather than thresholds? | C-STATISTICS | quantization |
| P-21 | Data-selection and fit-range choices disclosed? | C-STATISTICS | Arrhenius, line cuts |
| P-22 | Scatter consistent with the measurement? | C-STATISTICS | line cuts |
| P-23 | Is Ryx antisymmetrized in B and Rxx symmetrized before quantization is quoted? | ad hoc (magnetotransport; unverified judgement) | Fig. 2, S7 |
| P-24 | Are all contact pairs and both current directions shown for the quantized state? | ad hoc (magnetotransport; benchmark C-001, Sec. VI on multiple probes) | device 1 |
| P-25 | Is the Arrhenius window at least a decade in Rxx, with fit-range sensitivity shown? | ad hoc (activation; unverified judgement) | S6 |
| P-26 | Are Chern numbers of Hofstadter gaps computed from eigenstates or otherwise checked? | ad hoc (Hofstadter; unverified judgement) | S7 |

Techniques: magnetotransport, thermal activation, Hofstadter calculation, orbital Zeeman model, TFM. Ad hoc items were written for the first three. None was written for TFM (illustrative only) or the orbital Zeeman model.

## Part B: Reference triage

Record checks were made with `verify_citations.py` on records identified by DOI or arXiv id. DOIs are not printed in the paper's list except for [36]; where this review supplied one, a failed lookup says nothing about the paper.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Bhattacharjee et al. | sole support: quantization needs fine tuning | pp. 2, 3, 6 | matches | none found | high |
| [5] Xia et al. | same device, AHE values, θ | pp. 1–7, 12 | matches | none found | high |
| [1] Devakul et al. | theory basis of domains | pp. 2, 12, 22 | matches | none found | high |
| [3] Kwan et al. | theory basis, Chern numbers | pp. 4, 14 | matches | none found | high |
| [4] Hoke et al. | domains, strain, thermal cycling | pp. 2, 18, 20 | not checked (journal record not found by this review's lookup; arXiv:2410.16269 opened) | none found | medium |
| [60] Fischer and Grayson | sole support: gain-drift error budget | p. 17 | matches the arXiv preprint's topic; authors and year agree (the DOI this review first tried was wrong) | none found | high |
| [36] Han et al. | comparison: C = −5 mechanism | p. 6 | matches | none found | medium |
| [38] Fox et al., [37], [39] | Bi2Te3 twin-domain analogy | p. 6 | [38] matches; [37] record and abstract, [39] record and abstract checked in Phase 7 | none found | medium |
| [61] Thouless et al. | Chern-number formalism | p. 19 | matches | none found | low |

Background, low priority: [2], [6]–[13], [15]–[35], [40]–[59]. Records checked and matching: [2], [6], [22], [28], [32], [33], [41], [45], [47], [48], [50], [51], [59]; [52] not found under the DOI this review tried (not checked further); the rest not checked.

Incomplete citations: [54] (data set) has no DOI or URL; [36] cites the journal by DOI without volume or page. No "[ref]" placeholder was found.

Uncited work: none named.
