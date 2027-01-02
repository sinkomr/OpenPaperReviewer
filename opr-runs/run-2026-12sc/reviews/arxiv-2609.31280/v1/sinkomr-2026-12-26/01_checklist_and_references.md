# Checklist and reference triage

## Part A: Checklist

Techniques: transition-rate noise spectroscopy with a noise budget (ad hoc items P-9, P-10); excited-population measurement (P-11); TLS spectroscopy and STM analysis (P-12, P-13).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or fully described? | C-AVAILABILITY | whole paper |
| P-2 | Do values and samples agree between text, figures and supplement? | C-CONSISTENCY | Figs. 2–4, S3, S5 |
| P-3 | Is there a control in which each effect should vanish? | C-CONTROLS | Figs. 2, 3 |
| P-4 | Is each conclusion no stronger than a result shown? | C-EVIDENCE | abstract, summary |
| P-5 | Are processing steps and thresholds stated and robust? | C-PROCESSING | Figs. 3e–f, 4e |
| P-6 | Are sample size and exclusions stated? | C-STATISTICS | Fig. 4e, one device |
| P-7 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Figs. 2–4 |
| P-8 | Do derived numbers recompute from their inputs? | C-CONSISTENCY | p. 4, p. 10 |
| P-9 | Is the modelled classical noise checked by injecting or removing noise? | ad hoc, unverified judgement | Fig. 2c, Sec. IV |
| P-10 | Is every element of the noise budget (losses, couplings) stated with a value? | ad hoc, unverified judgement | Sec. IV |
| P-11 | Are residual excited-state populations separated from readout error? | ad hoc, unverified judgement | Fig. 2 |
| P-12 | Are the counted resonances shown to be two-level defects (tuning by strain or field, saturation)? | ad hoc; benchmark: Müller, Cole and Lisenfeld review (C-010) | Figs. 3, 4 |
| P-13 | Are the STM relations used in their standard form and tested against data? | ad hoc; benchmark: Yu (C-002) | Eqs. 2–4, Secs. VII–VIII |

No core card was dropped.

## Part B: Reference triage

Records were looked up with `verify_citations.py`; all 39 references with a DOI or arXiv identifier match. [28] is the supplement itself.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 20, 21, 22 | sole support for the prior-work claim; [22] also the density benchmark | pp. 1, 4 | matches | none found | high |
| 32 | theoretical basis of Eq. 4 | p. 4 | matches | none found | high |
| 33 | theoretical basis (TLS model) | pp. 4, 10 | matches | none found | medium |
| 35, 36, 37, 38 | support for the headline gate-performance claim | p. 5 | matches | none found | high |
| 9 | support for the contrast with calibration | p. 5 | matches | none found | medium |
| 29 | theoretical basis (STM) | p. 4 | matches | none found | medium |
| 30, 31 | source of the dielectric volume | p. 4 | matches | [30] has a published correction (doi:10.1038/s41598-020-61788-4) | medium |
| 34 | source of a number (QEC cycle) | p. 5 | matches | none found | low |

Background, low priority (records match): [2]–[8], [10]–[19], [23]–[27], [39], [40]; [1], which has a published correction (doi:10.1038/s41534-019-0178-3).

Incomplete citations: [28] reads "[URL will be inserted by publisher]".

Relevant work not cited: Odeh et al., long-lived TLSs observed with a transmon (C-001), which bears directly on the paper's statement that such TLSs had only been reported in fluxonium.
