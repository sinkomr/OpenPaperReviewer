# Phase 1: Checklist and reference triage

## A. Checklist

Core cards (all apply; C-STATISTICS items on allocation and C-CONTROLS blinding are read as "analysis choices fixed or disclosed"):

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and analysis detail available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, propagated into derived ones, with calibrations described? | C-UNCERTAINTY | Fig. 4, S1, S3 |
| P-3 | Is there a control or null in which the effect should be absent, and are alternatives tested by measurement? | C-CONTROLS | detection, T2* |
| P-4 | Is every processing step described, raw data shown, and results robust to choices? | C-PROCESSING | S1 |
| P-5 | Is evidence proportional, are conclusions matched to results, and do values exceed known limits? | C-EVIDENCE | abstract, conclusion |
| P-6 | Are samples and values consistent, recomputable, and figures as described? | C-CONSISTENCY | all |
| P-7 | Are sample sizes, selection rules and thresholds disclosed, and does scatter match noise? | C-STATISTICS | S1, Figs. 3, 4 |

Ad hoc items. Techniques: SWAP spectroscopy with flux control; periodogram-seeded damped-sinusoid fitting; dressed-state decoherence analysis. Items written for the last two and for flux control.

| Item | Question | Benchmark | Where |
|---|---|---|---|
| P-8 | Is each oscillation detection tested against a false-alarm or non-oscillatory null? | VanderPlas, arXiv:1703.09824 (periodogram false-alarm probability) [C-010] | S1 |
| P-9 | Do ωosc and the decay rates follow the dressed-state detuning dependence across the chevron? | Müller, Shnirman, Makhlin, PRB 80, 134517 [C-008] | Fig. S1 |
| P-10 | Is the reference dephasing rate used for "protection" measured on the same qubit and bias? | Makhlin and Shnirman, PRL 92, 178301 (linear against quadratic coupling) [C-009] | S3 |
| P-11 | Is flux-pulse distortion characterised on the time scales the data use? | Hellings et al., arXiv:2503.04610 [C-006] | p. 2 |

Dropped: none.

## B. Reference triage

Record check: all 38 references with a DOI or arXiv identifier were looked up with `verify_citations.py`; 38 match. Ref. [21] is a footnote. One notice: ref. [26] (Burnett et al. 2019) carries a correction (doi:10.1038/s41534-019-0178-3); it supports only the choice of fit model.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| [12] | prior work on weakly coupled and coherent surface TLSs | pp. 1, 2, 4 | high |
| [18] | comparison (coupling range, prior coherent detection) | pp. 1, 3, 4; Fig. 4 | high |
| [14] | comparison (same) | pp. 1, 3, 4; Fig. 4 | high |
| [19] | theoretical basis | pp. 1–4, S2 | high |
| [39] | related dressed-state work | Note added | high (bears on priority claims) |
| [20] | quadratic-coupling formula | pp. 2, 4, S2 | medium |
| [22] | state of the art in flux calibration | p. 2 | medium |
| [17] | weak-coupling regime, coherent/incoherent criterion | pp. 1, 4 | medium |
| [36] | long-lived TLSs near symmetry points | p. 4 | medium |

Background, low priority (records match): [1]–[11], [13], [15], [16], [23]–[35], [37], [38]; [26] carries the correction noted above.

Incomplete or placeholder citations: none found.

Uncited work: none that changes a finding. The most relevant earlier report of sub-MHz coherent swaps is already in the reference list as [12].
