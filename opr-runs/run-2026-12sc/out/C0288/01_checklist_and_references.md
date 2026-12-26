# Checklist and reference triage

## Part A: Checklist

Techniques: TES pulse-height histogram fitting, detector tomography, accept-region analysis; ad hoc items were written for all three. Dropped from the core cards: blinding and randomisation, image duplication (no images of samples), significance thresholds.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available and located? | C-AVAILABILITY | F-01, F-11 |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY / C-PROCESSING | pp. 20-21 |
| P-3 | Does each fidelity carry an uncertainty? | C-UNCERTAINTY | Fig. 7 |
| P-4 | Are eta and fit uncertainties propagated into F_k and C_n? | C-UNCERTAINTY | p. 20 |
| P-5 | Is the detector calibration described? | C-UNCERTAINTY | p. 20 |
| P-6 | Do quoted numbers recompute from their inputs? | C-CONSISTENCY | pp. 10-22 |
| P-7 | Do text, captions and figures agree? | C-CONSISTENCY | Figs. 3, 5, 6, 7 |
| P-8 | Are claims of novelty set against prior work? | C-EVIDENCE | pp. 1, 3 |
| P-9 | Do conclusions follow from a specific result, no more strongly? | C-EVIDENCE | pp. 21-24 |
| P-10 | Are compared values constructed the same way (controls on the comparison)? | C-CONTROLS | Fig. 7 |
| P-11 | Are alternatives for discrepancies (fit scatter, residual errors) tested? | C-CONTROLS / C-STATISTICS | p. 20 |
| P-12 | (ad hoc) Is heralding quality computed as a posterior with a stated source prior? Benchmark: Humphreys et al. 2015 [C-004]. | ad hoc: detector tomography and heralding | pp. 9, 13, 14 |
| P-13 | (ad hoc) Is the reject rule well defined, with its yield reported? Benchmark: Schapeler et al. 2025, App. D [C-002]. | ad hoc: accept-region analysis | pp. 12-14, 21 |
| P-14 | (ad hoc) Is the response model (Gaussian) checked for tails, which change misidentification? Benchmark: Schapeler et al. [C-002]. | ad hoc: Gaussian peak modelling | p. 6 |

## Part B: Reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [6] | single-shot TES demonstration, prior work | p. 3 | matches (arXiv 2012.10158; venue Quantum 2024) | none seen | high |
| [7] | basis of the F_k equivalence | p. 3 | matches | none seen | high |
| [31] | source of MSPD numbers | pp. 19, 22 | matches (arXiv 2504.02202) | none seen | high |
| [33] | source of SNSPD numbers | pp. 19-22 | matches (arXiv 2510.00714) | none seen | high |
| [37] | source of TES efficiency | p. 20 | matches (doi:10.1063/5.0329056) | none seen | high |
| [19] | source of Eq. (14) | p. 17 | matches (arXiv 2212.05436) | none seen | medium |
| [13], [15] | erasure and loss thresholds | p. 12 | matches (arXiv 2201.03540, 1005.2456) | none seen | medium |
| [17] | DV photon-number range | p. 17 | matches (arXiv 2101.09310) | none seen | medium |

Background, low priority, records not checked (no identifier given in the paper): [1]-[5], [8]-[12], [14], [16], [18], [20]-[30], [32], [34]-[36].

Incomplete or placeholder citations: none seen.

Relevant work not cited: Humphreys et al., New J. Phys. 17, 103044 (2015), TES tomography with a loss-plus-response model and a posterior confidence [C-004]; Jonsson and Bjork, Phys. Rev. A 99, 043822 (2019), a figure of merit for correct prediction of photon number [C-006].
