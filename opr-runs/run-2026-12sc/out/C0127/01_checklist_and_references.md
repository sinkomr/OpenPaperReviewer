# Phase 1: Checklist and reference triage

## A. Checklist
Core cards all apply.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data or code available? | C-AVAILABILITY | whole paper |
| P-2 | Do Tq, ε, P(1\|0) and T1 carry uncertainties? | C-UNCERTAINTY | Figs. 3, 4, S3 |
| P-3 | Are readout-correction and calibration uncertainties carried into ε and Tq? | C-UNCERTAINTY | p.4, p.13 |
| P-4 | Is there a control (no-reset or off-resonant pulse) for the reset effect? | C-CONTROLS | Figs. 3, 4 |
| P-5 | Are alternatives to a colder dissipator or process-error reading tested? | C-CONTROLS | p.4 |
| P-6 | Are processing steps (bootstrap, fits, correction) described? | C-PROCESSING | pp.4, 13 |
| P-7 | Is the evidence proportionate, and from more than one method? | C-EVIDENCE | headline claims |
| P-8 | Do abstract and summary match the results? | C-EVIDENCE | abstract, p.5 |
| P-9 | Do values agree between text, captions, figures and SM? | C-CONSISTENCY | all |
| P-10 | Do quoted numbers recompute from their inputs? | C-CONSISTENCY | Eq. (3), Figs. 2–4 |
| P-11 | Are sample size (one qubit; 6 vs 2) and scan selection disclosed? | C-STATISTICS | pp.3, 4, 11 |
| P-12 | Is the scatter consistent with shot noise? | C-STATISTICS | Fig. 3(d) |
| P-13 | Is the reset error separated from state-preparation and measurement error? (benchmark: self-consistent error algebra; Guo et al. 2025 on initialization errors in readout mitigation, arXiv:2510.08687) | ad hoc | p.13 |
| P-14 | Is the residual population compared with published unconditional resets? (benchmark: Magnard 2018, arXiv:1801.07689; Zhou 2021, arXiv:2103.11315; Kim 2025, arXiv:2411.02950) | ad hoc | pp.4–5 |
| P-15 | Is leakage to the second excited state measured? (benchmark: McEwen 2021, doi:10.1038/s41467-021-21982-y; unverified judgement, not opened) | ad hoc | protocol |
| P-16 | Is the Purcell and T1 impact checked against the circuit's own parameters? (benchmark: Reed 2010, arXiv:1003.0142) | ad hoc | p.3, SM |

Ad hoc items were written for: dissipative reset, process tomography, circuit design. None for the spectroscopy and RB.

## B. Reference triage
Record check run with verify_citations.py on 2026-12-26.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [9] | init errors degrade readout mitigation | p.1 | year differs (2026 cited, arXiv 2025 record) | medium |
| [17] | Purcell T1 formula | p.10 | matches | medium |
| [23] | reset baseline, readout-resonator dissipator | p.1 | matches | medium |
| [25],[27] | dissipative-reset context | p.1 | matches | low |
| [28] | cited for readout resonator as dissipator | p.1 | matches | medium |
| [29],[30] | control lines as thermalization channel | p.1 | matches | high |
| [33] | rate formulae, Eq. (1), (S14) | pp.2, 10 | matches | high |
| [35] | ωc/2π = 1 THz | p.10 | matches | medium |
| [20] | reset baseline | p.1 | matches | medium |

Background, low priority: [1]–[8], [10]–[16], [18], [19], [21], [22], [24], [26], [31], [32], [34], [36]. Notes: [3] identifier not found by the registry (DOI contains characters the lookup truncates; not treated as an error); [6] record carries a correction notice (no claim leans on it); [10] is listed as Chen et al., while the registry's first author is the collective "Google Quantum AI"; [32] has no identifier, not checked.

Placeholder citations: none found. [32] is an incomplete-looking entry ("M. H. Devoret and L. Houches, Session lxiii: Quantum fluctuations…"): "L. Houches" is the school, not an author.

Relevant work not cited:
- M. A. Aamir et al., thermally driven quantum refrigerator (arXiv:2305.16710): a transmon reset to about 22 mK, with a list of 40–49 mK state of the art. A reader comparing 35 mK would expect it.
- J. Ding et al., arXiv:2407.21332 (partly the same institute): reset through a mode below the maximum qubit frequency, with a measured dissipator temperature of 49 mK.
