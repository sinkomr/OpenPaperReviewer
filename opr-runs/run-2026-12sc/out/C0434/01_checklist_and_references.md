# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: zero-field 75As NQR lineshapes and intensity; 75As NMR; dipole-field lineshape simulation. Ad hoc items written for NQR, NMR and the simulation.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis inputs available? | C-AVAILABILITY | whole paper |
| P-2 | Is the simulation code or enough detail given? | C-AVAILABILITY | Figs. 4, S3, S4 |
| P-3 | Do derived fields, TN, beta carry uncertainties? | C-UNCERTAINTY | Fig. 2 |
| P-4 | Is temperature calibrated under the measurement conditions? | C-UNCERTAINTY | Fig. 2, SM II |
| P-5 | Are there comparisons where the effect should be absent? | C-CONTROLS | normal state |
| P-6 | Are alternatives tested by measurement? | C-CONTROLS | p.2-3 |
| P-7 | Are processing steps (FWHM, fits, broadening) described? | C-PROCESSING | Figs. 2-4 |
| P-8 | Does the evidence match the size of each claim; independent lines? | C-EVIDENCE | abstract, conclusion |
| P-9 | Are the same samples and values used everywhere? | C-CONSISTENCY | whole paper |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | pp.2-3, Fig. 4 |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4, S1-S4 |
| P-12 | Is the number of crystals stated; how many replications? | C-STATISTICS | p.1 |
| P-13 | Is the scatter consistent with the stated errors? | C-STATISTICS | Fig. 2 |
| P-14 | Is RF heating tested at the power used for every dataset (benchmark: Ishida et al. 2020, arXiv:1907.12236)? | ad hoc (NQR) | Fig. 2, S2 |
| P-15 | Are frequency shifts in a mixed Zeeman-quadrupole regime computed by exact diagonalization (benchmark: Ogata et al. 2024, arXiv:2412.10148)? | ad hoc (NMR) | p.3 |
| P-16 | Are early and new internal fields compared under the same method (benchmark: Kibune et al. 2022, arXiv:2112.07081)? | ad hoc (NQR) | p.2 |
| P-17 | Is a structure inferred from a broadened line shown to be unique against other field distributions (unverified judgement)? | ad hoc (simulation) | pp.3-5 |
| P-18 | Do simulation parameters reproduce the plotted spectra and labels (unverified judgement)? | ad hoc (simulation) | Fig. 4 |

Dropped core-card items: randomization and blinding (single-crystal spectroscopy); significance thresholds (none used).

## Part B: Reference triage

Record checks by `verify_citations.py` (28 DOI/arXiv records match; no notices reported). [8] has no identifier here; its arXiv copy 2504.15112 matches in authors and subject (PRB 112, L060501). [25] is the supplemental material. [28] lacks a volume number in the list (not checked).

| Ref | Role | Cited | Record | Priority |
|---|---|---|---|---|
| [6] | sample method; higher TSC, T0 | p.1 | matches | medium |
| [10] | muSR: field from T0 | pp.1-2 | matches | high |
| [11] | micro-Hall: field at T0 | pp.1,4 | matches | medium |
| [13] | earlier NQR: TN, early spectra, comparison | pp.1-2, Fig. 1, S1 | matches | high |
| [14] | specific-heat anomaly below TSC | p.1 | matches | medium |
| [15] | A-type structure, cancellation | pp.1-3 | matches | high |
| [16] | A-type (theory) | p.1 | matches | medium |
| [17] | 16 mT comparison; field suppression | pp.1-2 | matches | high |
| [21] | RF heating method | pp.2, 7 | matches | medium |
| [26], [27] | incommensurate q near (pi,pi) | p.3 | matches | medium |
| [29] | UPt2Si2 analogy | p.3 | matches | medium |
| [30], [31] | CeCu2Si2 analogy | p.4 | matches | medium |

Background, low priority, records match where checked: [1]-[5], [7], [9], [12], [18]-[20], [22]-[24], [28] (not checked).

Placeholder citations: none found. Fig. 1(a) caption cites [24] (drawing software) after "Magnetic structure", which reads as a source for the structure.

Relevant work not cited: none beyond statements inside [10] that the paper does not report (see B and E claims).
