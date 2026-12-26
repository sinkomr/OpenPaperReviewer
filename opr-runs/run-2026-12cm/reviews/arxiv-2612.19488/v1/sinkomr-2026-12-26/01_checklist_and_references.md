# Checklist and reference triage

## Part A: Checklist

Core cards C-AVAILABILITY, C-CONSISTENCY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-STATISTICS and C-UNCERTAINTY all apply. No user concerns.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available, with an identifier that resolves? | C-AVAILABILITY | p. 26 |
| P-2 | Is code available or the analysis described well enough? | C-AVAILABILITY | Methods S2–S6 |
| P-3 | Same samples and values everywhere? | C-CONSISTENCY | all |
| P-4 | Can quoted numbers be recomputed? | C-CONSISTENCY | text, figures |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–5 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 1–3 |
| P-7 | Is there a control where the effect should be absent? | C-CONTROLS | Figs. 1–3, 5a |
| P-8 | Randomization, blinding or frozen analysis? | C-CONTROLS | decoder |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS | H2 modulation, TEM |
| P-10 | Is every processing step described? | C-PROCESSING | Methods |
| P-11 | Is raw data shown for headline results? | C-PROCESSING | Figs. 2, 3 |
| P-12 | Robust to processing choices? | C-PROCESSING | thresholds, cutoffs |
| P-13 | Evidence in proportion to claim; independent lines? | C-EVIDENCE | headline claims |
| P-14 | Conclusions matched to results? | C-EVIDENCE | abstract, discussion |
| P-15 | Values beyond established limits? | C-EVIDENCE | TEM, rates |
| P-16 | Independent units stated; effect sizes and intervals? | C-STATISTICS | all |
| P-17 | Exclusions and analysis choices disclosed; scatter plausible? | C-STATISTICS | all |
| P-18 | Uncertainties stated and carried through? | C-UNCERTAINTY | quantities |
| P-19 | Calibration described? | C-UNCERTAINTY | gas, ADC, TEM |
| P-20 | Noise-based sensing: is the response compared with a fluctuation-amplitude measure and prior fluctuation-enhanced sensing? Benchmark: Kish et al., arXiv:0705.0160 (C-001). | ad hoc | Fig. 4 |
| P-21 | Threshold counting: is the sampling fast enough that counts are events, not a saturating noise statistic? Unverified judgement. | ad hoc | Figs. 1–4 |
| P-22 | Classifier: is the baseline given comparable normalization, features and capacity? Unverified judgement. | ad hoc | Fig. 4c |
| P-23 | Classifier: can a schedule or time variable predict the labels, and is it controlled? Unverified judgement. | ad hoc | Fig. 4 |
| P-24 | Environmental TEM: beam-only control, dose reported, gas conditions matched to the device test? Benchmark for gas conditions: Darmadi et al. 2020 (C-002); beam control is unverified judgement. | ad hoc | Fig. 5a |

Ad hoc items were written for: threshold-counting of conductance noise, machine-learning classification, and environmental TEM.

## Part B: Reference triage

The reference list gives no DOIs. Identifiers were found for the references below and checked with verify_citations.py; all matched and no notice was reported.

| Ref. | Role | Where | Record | Priority |
|---|---|---|---|---|
| 41 Wu et al. 2023 | theoretical support (bias-driven evolution) | Discussion | matches | medium (on reading list) |
| 39 Debot et al. | comparison | Discussion | matches | medium (on reading list) |
| 40 Alkazaz et al. | comparison | Discussion | matches | medium (on reading list) |
| 35 Darmadi et al. | support for CO poisoning | Results | matches | medium (on reading list) |
| 20 Mallinson et al. | premise: activity under d.c. bias | Introduction | matches | high (on reading list) |
| 30 Sattar et al. | gap-mediated switching | Results (model) | matches | high (on reading list) |
| 32 Pike et al. | atomic-scale dynamics | Results | matches | medium; not reachable |
| 19 Ma et al. | neuromorphic sensing | Introduction | matches | low; full text not reached |
| 26 Narayan et al. | H–Pd interaction | Introduction | matches | low |
| 4 Nugroho et al. | poisoning | Introduction | matches | low; not reached |

Other references (1–3, 5–18, 21–25, 27–29, 31, 33, 34, 36–38, 42–51): background, low priority, not checked (no DOI or arXiv identifier given).

Placeholders: "[ACCESS TO PHYSICAL SAMPLES TO BE CONFIRMED.]" (p. 26) is an unfinished statement, not a citation.

Relevant work not cited: fluctuation-enhanced gas sensing, in which noise statistics carry the chemical information (Kish et al., arXiv:0705.0160, C-001). A reader would expect it because the paper's continuous-increment decoder is a fluctuation statistic.
