# Phase 1: Checklist and reference triage

## A. Checklist
| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Data behind Figs. 2-3 available? | whole paper |
| P-2 | C-AVAILABILITY | Analysis described well enough to repeat? | SM |
| P-3 | C-UNCERTAINTY | Uncertainties stated and origin given? | Figs. 2, 3 |
| P-4 | C-UNCERTAINTY | Uncertainty propagated into eta/Bz, including n1, angle? | Fig. 2c |
| P-5 | C-UNCERTAINTY | Polarimeter calibrated? | SM |
| P-6 | C-CONTROLS | Null measurement (bare substrate, unmagnetized) shown? | Figs. 2, 3 |
| P-7 | C-CONTROLS | Alternatives to headline interpretations tested? | p.2-5 |
| P-8 | C-PROCESSING | Transform, windowing, thresholds described? | p.2, Fig. S5 |
| P-9 | C-EVIDENCE | Independent second measurement agrees? | Fig. S4 |
| P-10 | C-EVIDENCE | Conclusions no stronger than results? | Abstract, Conclusion |
| P-11 | C-CONSISTENCY | Same sample and values everywhere; unused figures? | all |
| P-12 | C-CONSISTENCY | Derived numbers recomputable? | Eqs. 2, 39, SM |
| P-13 | C-STATISTICS | Number of repeats and samples stated? | Figs. 2, 3 |
| P-14 | ad hoc (THz polarimetry) | Is precision demonstrated by repeat scans/nulls, and is the imaginary part consistent with zero or explained? Benchmark: Tagay et al. [C-006] | Fig. S5 |
| P-15 | ad hoc (THz polarimetry) | Would timing drift or delay between Ex and Ey channels mimic a frequency-linear Im part? Benchmark: C-006 | Fig. S5, SM feasibility |
| P-16 | ad hoc (magneto-optics of TI films) | Is the extracted Hall response compared with dc transport and any difference explained? Benchmark: Okada et al. [C-002] (complex conductance analysis) | Fig. 3, S4 |

Techniques: THz-TDS polarimetry (P-14, P-15), magneto-optics of TI films (P-16), dc transport (core cards), transfer-matrix modelling (checked by independent recomputation).
Dropped core items: protection against expectation (no selection or scoring step that blinding would address).

## B. Reference triage
Records checked with the lookup script: 26 of the main and SM references with identifiers match; none carries a notice in the lookup. SM [7] and [8] DOIs tried from memory were not in the registry; those two are cited by journal, volume and page in the paper, so this is not a mismatch of the paper's record (SM [7] was then read on arXiv).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [4] Qi-Hughes-Zhang 2008 | theory basis | p.1 | matches | high |
| [15] Okada 2016 | gap energy; prior optical work | p.1-2 | matches | high |
| [21] Wu 2016 | prior optical work | p.2 | matches | high |
| [14] Li 2026 | transport comparison, Fig. 1d | p.1 | matches | high |
| SM [6] Mogi 2022 | statement about prior work | SM p.12 | matches | high |
| SM [7] Tagay 2024 | sensitivity projection | SM p.13-14 | matches (DOI checked in Phase 7) | high |
| [11] Zhuo 2023 | 100 nm axion insulator | p.5 | matches | medium |
| [25] Ji 2022 | sample system | p.2 | matches | medium |
| [13] Li 2025 | transport charge measurement | p.1 | matches | medium |
| [1-3,5-10,12,16-20,22-24,26], SM [1-5,8] | background | | match or not checked | low |

Incomplete citations: none seen. Fig. S9 is not cited in any text.
Relevant uncited work: Maciejko, Qi, Drew and Zhang, Phys. Rev. Lett. 105, 166803 (2010), proposes an optical measurement of the quantized TME [C-001]; a reader would expect it next to the statement that no such technique has been proposed.
