# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available for the main results? | C-AVAILABILITY | Data availability |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | fits of Sec. III |
| P-3 | Do headline quantities carry uncertainties, carried through to derived values? | C-UNCERTAINTY | Fig. 3, Table I |
| P-4 | Is the drive-line calibration described and how it enters? | C-UNCERTAINTY | App. A, factor k |
| P-5 | Is there a comparison where the claimed effect should be absent? | C-CONTROLS | Sec. III |
| P-6 | Are ordinary alternatives to each interpretation tested by measurement? | C-CONTROLS | Secs. III, IV |
| P-7 | Were exclusions and analysis choices disclosed? | C-STATISTICS, C-PROCESSING | fits |
| P-8 | How many independent devices or cooldowns? | C-STATISTICS | whole paper |
| P-9 | Do abstract and conclusions match results? | C-EVIDENCE | Abstract, Sec. V |
| P-10 | Is each headline claim supported by independent lines of evidence? | C-EVIDENCE | headline claims |
| P-11 | Do figures, text, tables and captions agree? | C-CONSISTENCY | all |
| P-12 | Are the fitted circuit parameters identifiable (profile likelihood or correlations)? | ad hoc (model fitting); benchmark Raue et al. 2009 [C-005] | Table I, Fig. 5 |
| P-13 | Are absolute drive-line amplitudes calibrated, including frequency-dependent transmission? | ad hoc (crosstalk measurement); benchmark Kosen et al. 2024 [C-002] | k, Fig. 4 |
| P-14 | Are induced (free-mode) drive channels of floating qubits treated and credited? | ad hoc (circuit modelling); benchmark Zhao et al. 2022 [C-001] | App. B |
| P-15 | Is a model-based design prediction tested on a structure whose parameters were set in advance? | ad hoc (design validation); unverified judgement | Sec. IV |

No core card was dropped; C-EVIDENCE items on tier-3 claims and beyond-limit values do not apply (no tier-3 claim). Techniques with ad hoc items: resonant Rabi crosstalk measurement, lumped-circuit modelling, nonlinear model fitting. None written for spectroscopy or JAZZ, which the headline does not turn on.

## Part B: Reference triage

Records checked with `verify_citations.py` on refs [1]–[24].

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| [10] Kosen 2024 | support: PCB-mediated crosstalk; flip-chip study | Sec. I | matches | medium |
| [12] Song 2026 | support: box-mode crosstalk | Sec. I | matches | medium |
| [20] Zhao 2022 | support: J_eff cancellation as explanation | Sec. III | matches | medium |
| [22] Yan 2018 | basis of Eq. 22 | Sec. III | matches | high |
| [24] dataset | data and code | Data availability | not in the DOI registry queried; the record was opened directly on Zenodo | high |
| [16] Fors 2024 | method: state identification, ZZ | Sec. II, App. K | matches (title on arXiv record differs) | low |
| [19] Goldman 2014 | basis of high-frequency expansion | Sec. II B | matches | medium |

Background, low priority: [1]–[9], [11], [13]–[15], [17], [18], [21], [23], [25]–[35]. Notices: [1] has a published correction (doi:10.1038/s41586-026-10559-8); [23] has a correction on its record. No claim of this paper leans on either. [4] is listed with year 2026, the year of the latest arXiv version (first posted 2024); not an error. [25]–[35] were not looked up.

Incomplete or placeholder citations: none seen.

Relevant work not cited: P. Zhao et al., "Spurious microwave crosstalk in floating superconducting circuits", arXiv:2206.03710 [C-001]. It shows, for floating transmons, a drive-crosstalk channel that exists without any stray drive-to-qubit capacitance, which is the "key consequence" stated in Appendix B.
