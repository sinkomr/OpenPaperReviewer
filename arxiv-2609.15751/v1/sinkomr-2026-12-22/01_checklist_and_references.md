# Phase 1: Checklist and reference triage

## A. Checklist

Techniques: EDSR Rabi spectroscopy of exchange-coupled spins (ad hoc items written); exchange calibration by decoupled CZ (ad hoc); two-spin rotating-frame modelling (ad hoc). Core items dropped: C-CONSISTENCY 4 is kept; C-CONTROLS 2 (blinding) is noted only, as not plainly relevant to this kind of measurement.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Figs. 2, 4 |
| P-3 | Do τnode, Ω, J carry uncertainties? | C-UNCERTAINTY | Fig. 2 |
| P-4 | Are uncertainties carried into derived relations? | C-UNCERTAINTY | Fig. 2b |
| P-5 | Are J, drive frequency and Rabi calibrations described? | C-UNCERTAINTY | p. 2 |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS | Figs. 1b, 3a, 4a |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | heating, shifts |
| P-8 | Is every processing and fitting step described? | C-PROCESSING | Eq. (1) |
| P-9 | Do fitted features survive other reasonable analysis choices? | C-PROCESSING | τnode |
| P-10 | Is the evidence in proportion to each claim? | C-EVIDENCE | all |
| P-11 | Do conclusions match results in scope? | C-EVIDENCE | conclusions |
| P-12 | Are values within established limits? | C-EVIDENCE | all |
| P-13 | Are the same conditions and values used throughout? | C-CONSISTENCY | J, Ω, f |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY | h/J, J/Ω |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-16 | Do separate panels show different data? | C-CONSISTENCY | Figs. 3, 4 |
| P-17 | Is the number of repetitions stated? | C-STATISTICS | all |
| P-18 | Are effect sizes given with uncertainty? | C-STATISTICS | Fig. 2b |
| P-19 | Are analysis choices and shown examples disclosed? | C-STATISTICS | Fig. 2a |
| P-20 | Is the scatter in keeping with the noise? | C-STATISTICS | Figs. 1, 2 |
| P-21 | Are model predictions overlaid on the data at the measured parameters? | ad hoc (benchmark: Zajac et al., Science 359, 439 (2018), arXiv:1708.03530, unverified judgement as to "standard") | Figs. 2, 3 |
| P-22 | Is crosstalk between simultaneous drives (frequency shifts, decay) tested with off-resonant drive controls? | ad hoc (benchmark: Xue et al., PRX 9, 021011 (2019); Undseth et al., PRX 13, 041015 (2023)) | p. 2 |
| P-23 | Are exchange-induced gate errors quantified when gate mitigation is proposed? | ad hoc (benchmark: Heinz and Burkard, arXiv:2105.10221) | conclusions |
| P-24 | Is J calibrated under the same pulse conditions as the driven data? | ad hoc (unverified judgement) | p. 2 |

## B. Reference triage

The arXiv and DOI records were checked with `verify_citations.py`; all that returned a record match on first author and year. [13] and [16] (paper numbering) gave HTTP 429 on lookup and are not checked by identifier. [30] is the Supplemental Material note. A correction notice is attached to the record of [2] (background).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [15] Takeda 2026, arXiv:2608.11072 | source of "J kept below 10 kHz" | p. 1 | arXiv page matches | medium |
| [18] Xue 2019 | sole or joint support: heating and off-resonant excitation dominate shifts | pp. 1, 2 | matches | medium |
| [19] Undseth 2023 | same | pp. 1, 2 | matches | medium |
| [25] Zajac 2018 | basis of strong-coupling level scheme | p. 3 | matches | medium |
| [13] Xue 2022, [24] Watson 2018 | basis of J calibration | pp. 1, 2 | [24] matches; [13] not checked | medium |
| [22] Janda 2026 | basis of init/readout | p. 1 | arXiv page matches | medium |
| [16] Philips 2022, [17] Takeda 2022 | on-off ratio constrained | p. 1 | [17] matches; [16] not checked | low |
| [30] | strong-coupling simulation | p. 3 | not supplied | high (missing) |
| [1]-[12], [14], [20], [21], [23], [26]-[29], [31] | background or device/method description | various | no mismatch found ([2] carries a correction) | low |

No placeholder citations were found.

Relevant work not cited: I. Heinz and G. Burkard, "Crosstalk analysis for single-qubit and two-qubit gates in spin qubit arrays" (arXiv:2105.10221), and I. Heinz et al., "Analysis and mitigation of residual exchange coupling in linear spin qubit arrays" (arXiv:2308.11308). Both treat residual exchange under drive and propose timing or Rabi-synchronization mitigation, so a reader would expect them beside the paper's mitigation proposals.
